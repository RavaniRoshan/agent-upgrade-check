"""Local, scripted Responses interoperability experiment. No model needed.
Pass one or more absolute Codex CLI binary paths with --cli, one flag per path.
Linux, Python 3.11+, stock Codex CLI. Local MCP lookup or update_plan only.
"""

import argparse
import json
import subprocess
import sys
import tempfile
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path


def squash(v):
    return json.dumps(v, separators=(",", ":"))


def one_run(binary, version, case, rep, verbose):
    result = dict(
        version=version,
        case=case,
        rep=rep,
        posts=0,
        observed_tool=False,
        tool_result="missing",
        replayed_namespace="absent",
        exit_code=None,
        final_ok=False,
    )
    use_mcp = case.startswith("mcp")

    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *args):
            pass

        def do_GET(self):
            self.send_error(404)

        def do_POST(self):
            if self.path != "/v1/responses":
                self.send_error(404)
                return
            result["posts"] += 1
            body = self.rfile.read(int(self.headers.get("Content-Length", 0)))
            if self.headers.get("Content-Encoding") == "zstd":
                import zstandard

                body = zstandard.ZstdDecompressor().stream_reader(body).read()
            query = json.loads(body)
            if result["posts"] == 1:
                result["observed_tool"] = case != "text" and any(
                    t.get("name") == "update_plan" for t in query["tools"]
                )
                result["namespaces"] = [
                    t["name"] for t in query["tools"] if t.get("type") == "namespace"
                ]
                result["functions"] = [
                    t["name"] for t in query["tools"] if t.get("type") == "function"
                ]
                if use_mcp:
                    result["observed_tool"] = False
            tools = list(query["tools"])
            deferred = False
            if use_mcp:
                for it in query.get("input", []):
                    if it.get("type") == "tool_search_output":
                        tools.extend(it.get("tools", []))
                ns = next(
                    (
                        t["name"]
                        for t in tools
                        if t.get("type") == "namespace"
                        and t["name"].startswith("mcp__fixture")
                        and any(u.get("name") == "lookup" for u in t.get("tools", []))
                    ),
                    None,
                )
                result["observed_tool"] = bool(ns) or result["observed_tool"]
                if ns:
                    result["seen_ns"] = ns
                deferred = (
                    result["posts"] == 1
                    and not ns
                    and any(t.get("type") == "tool_search" for t in tools)
                )
                if result["posts"] == 1:
                    result["deferred"] = deferred
            for item in query.get("input", []):
                if not isinstance(item, dict) or item.get("call_id") != "call_plan":
                    continue
                if item.get("type") == "function_call":
                    result["replayed_namespace"] = item.get("namespace", "absent")
                if item.get("type") == "function_call_output":
                    out = item.get("output", "")
                    # Save the synthetic result only. Do not persist complete prompts or headers.
                    result["output_type"] = (
                        "array"
                        if isinstance(out, list)
                        else "string"
                        if isinstance(out, str)
                        else "other"
                    )
                    result["tool_item"] = {
                        key: item[key] for key in ("type", "call_id", "output")
                    }
                    if verbose:
                        print("OUTPUT", str(out)[:220], file=sys.stderr)
                    result["tool_result"] = (
                        "accepted"
                        if (
                            ("TEST_RESULT_82471" in str(out))
                            if use_mcp
                            else (out == "Plan updated")
                        )
                        else "unsupported"
                        if "unsupported call" in str(out).lower()
                        else "other"
                    )
            call = (
                result["posts"] == (2 if result.get("deferred") else 1)
                and case != "text"
            )
            if deferred:
                part = dict(
                    type="tool_search_call",
                    id="ts_001",
                    call_id="call_t",
                    execution="client",
                    arguments={"query": "fixture lookup"},
                    status="completed",
                )
            elif call:
                part = dict(
                    type="function_call",
                    id="fc_plan",
                    call_id="call_plan",
                    name="update_plan",
                    arguments=squash(
                        {"plan": [{"step": "Test fixture", "status": "completed"}]}
                    ),
                    status="completed",
                )
                if use_mcp:
                    part["name"] = (
                        "lookup" if case != "mcp_flat" else "mcp__fixture__lookup"
                    )
                    part["arguments"] = "{}"
                    if case == "mcp_split":
                        part["namespace"] = result.get("seen_ns", "mcp__fixture")
                if case == "self":
                    part["namespace"] = "update_plan"
                if case == "other":
                    part["namespace"] = "other_fixture"
                if case == "null":
                    part["namespace"] = None
            else:
                part = dict(
                    id="msg_fixture",
                    type="message",
                    role="assistant",
                    status="completed",
                    content=[dict(type="output_text", text="OK", annotations=[])],
                )
            response = dict(
                id=f"resp_{result['posts']}",
                object="response",
                created_at=int(time.time()),
                model=query["model"],
                status="completed",
                output=[part],
            )
            start = {**response, "status": "in_progress", "output": []}
            events = [
                dict(type="response.created", response=start),
                dict(type="response.output_item.done", output_index=0, item=part),
                dict(type="response.completed", response=response),
            ]
            stream = "".join(
                "event: "
                + e["type"]
                + "\ndata: "
                + squash(dict(e, sequence_number=i))
                + "\n\n"
                for i, e in enumerate(events)
            ).encode()
            self.send_response(200)
            self.send_header("Content-Type", "text/event-stream")
            self.send_header("Content-Length", str(len(stream)))
            self.end_headers()
            self.wfile.write(stream)

    with (
        tempfile.TemporaryDirectory() as td,
        ThreadingHTTPServer(("127.0.0.1", 0), Handler) as server,
    ):
        root = Path(td)
        endpoint = f"http://127.0.0.1:{server.server_port}/v1"
        for d in ("home", "work", "codex"):
            (root / d).mkdir()
        config = f'''model = "gpt-5.4"
model_provider = "fixture"
check_for_update_on_startup = false
project_doc_max_bytes = 0
[analytics]
enabled = false
[model_providers.fixture]
name = "Local scripted replay"
base_url = "{endpoint}"
wire_api = "responses"
request_max_retries = 0
stream_max_retries = 0
'''
        if use_mcp:
            config += f"""
[mcp_servers.fixture]
command = {squash(sys.executable)}
args = [{squash(str(Path(__file__).with_name("mock_mcp.py").resolve()))}]
"""
        (root / "codex/config.toml").write_text(config)
        t = threading.Thread(
            target=server.serve_forever, kwargs={"poll_interval": 0.02}, daemon=True
        )
        t.start()
        env = {
            "HOME": str(root / "home"),
            "CODEX_HOME": str(root / "codex"),
            "PATH": "/usr/bin:/bin",
            "LANG": "C.UTF-8",
            "HTTP_PROXY": "http://127.0.0.1:1",
            "HTTPS_PROXY": "http://127.0.0.1:1",
            "NO_PROXY": "127.0.0.1,localhost",
        }
        cmd = [
            binary,
            "exec",
            "--ephemeral",
            "--skip-git-repo-check",
            "--sandbox",
            "read-only",
            "--json",
            "Call the fixture lookup tool and reply OK."
            if use_mcp
            else "This is a local test. Update the plan once, then reply OK."
            if case != "text"
            else "Reply OK.",
        ]
        try:
            cp = subprocess.run(
                cmd,
                cwd=root / "work",
                env=env,
                capture_output=True,
                stdin=subprocess.DEVNULL,
                text=True,
                timeout=20,
            )
            result["exit_code"] = cp.returncode
            if verbose:
                print(cp.stdout[:850], cp.stderr[-750:], file=sys.stderr)
            for line in cp.stdout.splitlines():
                try:
                    e = json.loads(line)
                except ValueError:
                    continue
                msg = e.get("item", {})
                if (
                    e.get("type") == "item.completed"
                    and msg.get("type") == "agent_message"
                ):
                    result["final_ok"] = msg.get("text") == "OK"
        except subprocess.TimeoutExpired:
            result["exit_code"] = "timeout"
        finally:
            server.shutdown()
            t.join()
    return result


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--cli", action="append", required=True)
    ap.add_argument("--runs", type=int, default=1)
    ap.add_argument("--verbose", action="store_true")
    ap.add_argument(
        "--cases",
        nargs="+",
        choices=[
            "text",
            "plain",
            "null",
            "self",
            "other",
            "mcp_split",
            "mcp_flat",
            "mcp_bare",
        ],
        default=["text", "mcp_split", "mcp_flat", "mcp_bare"],
    )
    a = ap.parse_args()
    for path in a.cli:
        binary = str(Path(path).resolve(strict=True))
        version = (
            subprocess.check_output(
                [binary, "--version"], text=True, env={"PATH": "/usr/bin:/bin"}
            )
            .strip()
            .split()[-1]
        )
        for rep in range(1, a.runs + 1):
            for case in a.cases:
                print(
                    squash(one_run(binary, version, case, rep, a.verbose)), flush=True
                )
