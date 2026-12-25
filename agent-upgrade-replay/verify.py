"""Check completeness, controls and internal consistency of the saved pilot."""

import csv
import json
from collections import Counter
from pathlib import Path

from run_matrix import VERSIONS


def require(condition, label):
    if not condition:
        raise ValueError(label)


def read_csv(path):
    with path.open() as f:
        return list(csv.DictReader(f))


def main(root):
    cases = set()
    for i, v in enumerate(VERSIONS):
        for c in ["text", "mcp_split", "mcp_bare", "mcp_flat"] + (
            ["plain", "self"] if i < 2 else []
        ):
            for run in range(1, 4):
                cases.add((v, c, run))
    obs = [
        json.loads(line)
        for line in (root / "observations.jsonl").read_text().splitlines()
    ]
    require(len(cases) == len(obs) == 180, "180 CLI trials required")
    keys = [(r["version"], r["case"], r["rep"]) for r in obs]
    require(set(keys) == cases, "Incomplete scenario panel")
    split = {}
    for k, r in zip(keys, obs):
        require(r["exit_code"] == 0 and r["final_ok"], k)
        if r["case"] == "text":
            require(r["posts"] == 1 and "tool_item" not in r, k)
            continue
        require(r["observed_tool"], k)
        require(r["posts"] == (3 if r.get("deferred") else 2), k)
        item = r["tool_item"]
        require(
            item["type"] == "function_call_output" and item["call_id"] == "call_plan", k
        )
        output = item["output"]
        require(
            (r["output_type"] == "array" and isinstance(output, list))
            or (r["output_type"] == "string" and isinstance(output, str)),
            k,
        )
        if r["case"] == "mcp_split":
            require(
                r["tool_result"] == "accepted" and "TEST_RESULT_82471" in str(output), k
            )
            require(r["seen_ns"] == r["replayed_namespace"] == "mcp__fixture", k)
            split[r["version"], r["rep"]] = r["output_type"]
        elif r["case"] == "plain":
            require(r["tool_result"] == "accepted" and output == "Plan updated", k)
        else:
            require(
                r["tool_result"] == "unsupported" and "unsupported call" in str(output),
                k,
            )
    summary = read_csv(root / "adapters.csv")
    require(len(summary) == len(split) == 42, "42 MCP controls required")
    for r in summary:
        key = (r["client"], int(r["run"]))
        kind = split.pop(key)
        expected = "string" if VERSIONS.index(r["client"]) < 6 else "array"
        require(expected == kind == r["output_type"], key)
        require(
            r["v0.5.16"] == ("preserved" if kind == "string" else "schema_reject"), key
        )
        require(r["v0.5.23"] == "preserved", key)
    controls = read_csv(root / "controls.csv")
    expected = {
        "string": ("preserved", "preserved"),
        "input_text_array": ("schema_reject", "preserved"),
        "text_array": ("preserved", "preserved"),
        "string_with_wrong_value": ("marker_or_id_lost", "marker_or_id_lost"),
    }
    require(
        len(controls) == 4
        and {r["controlled_format"]: (r["v0.5.16"], r["v0.5.23"]) for r in controls}
        == expected,
        "Format controls changed",
    )
    print(
        "Panel complete. 14 releases, 180 local sessions, 42 tool results, 4 format controls."
    )
    for tag in ("v0.5.16", "v0.5.23"):
        print(tag, dict(Counter(r[tag] for r in summary)))


if __name__ == "__main__":
    main(Path(__file__).resolve().parent)
