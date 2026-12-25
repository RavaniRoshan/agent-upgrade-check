"""Run a fixed discovery panel. No inference. Pass directory of CLI builds and output file."""

import argparse
import concurrent.futures
import json
import subprocess
import sys
from pathlib import Path

VERSIONS = "0.142.5 0.143.0 0.144.0 0.146.1 0.147.0 0.150.0 0.151.0 0.152.0 0.153.0 0.154.0 0.155.0 0.160.0 0.170.0 0.180.0".split()


def run_one(v):
    (binary,) = list((args.clients / v / "package/vendor").glob("*/bin/codex"))
    cases = ["text", "mcp_split", "mcp_flat", "mcp_bare"]
    if v in ("0.142.5", "0.143.0"):
        cases.extend(["plain", "self"])
    cmd = [
        sys.executable,
        str(Path(__file__).with_name("replay.py")),
        "--cli",
        str(binary),
        "--runs",
        "3",
        "--cases",
        *cases,
    ]
    proc = subprocess.run(cmd, check=True, text=True, capture_output=True)
    rows = [json.loads(l) for l in proc.stdout.splitlines()]
    if len(rows) != 3 * len(cases) or any(r["version"] != v for r in rows):
        raise ValueError(f"Wrong version or incorrect run count: {v}")
    print(v, len(rows), "trials", flush=True)
    return proc.stdout


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("clients", type=Path)
    ap.add_argument("out", type=Path)
    args = ap.parse_args()
    if args.out.exists():
        ap.error("Choose a fresh output filename.")
    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
        records = list(pool.map(run_one, VERSIONS))
    with args.out.open("x") as f:
        f.writelines(records)
