"""Replay only synthetic function_call_output items through two historical
SGLang release source slices. Does not import an installed inference server.
All inputs must match the exact release source digests before extraction.
"""

import argparse
import csv
import hashlib
import json
import sys
from pathlib import Path

from pydantic import ValidationError

VERSIONS = {
    "v0.5.16": (
        "e032466bf673b4d2e61ba685d085596e44a906b64a1412255d27539255e37281",
        "a2e0ee02a0cdd36e51d3b7b983742ca50571394b23735d372ed1424a3126b359",
        (489, 676),
        (867, 961),
    ),
    "v0.5.23": (
        "7e21d4825126d3bc93b7eaba82507263d001761fac226ccb1d1617b5f72b8235",
        "72bbdd7ec1fae7ad1a059a2d5d8b3e804925d1df0c878b51d5ccda8e07a82c6c",
        (585, 862),
        (1534, 1659),
    ),
}


def verified(path, expected, region):
    data = path.read_bytes()
    if hashlib.sha256(data).hexdigest() != expected:
        raise ValueError(f"Wrong source bytes: {path}")
    return "\n".join(data.decode().splitlines()[region[0] - 1 : region[1]]) + "\n"


def load_boundary(root, tag):
    a, b, schema, converter = VERSIONS[tag]
    src = """from __future__ import annotations
from typing import *
from pydantic import (BaseModel, Field, AfterValidator, model_validator,
                      field_validator, model_serializer, TypeAdapter)
"""
    src += verified(root / tag / "protocol.py", a, schema)
    src += "\nclass Isolated:\n"
    src += verified(root / tag / "serving_responses.py", b, converter)
    src += "\nChatCompletionMessageGenericParam.model_rebuild()\n"
    src += "adapter=TypeAdapter(ChatCompletionMessageParam)\n"
    import types

    module = types.ModuleType("boundary_" + tag.replace(".", "_"))
    sys.modules[module.__name__] = module
    ns = vars(module)
    exec(compile(src, tag, "exec"), ns)
    return ns["Isolated"]._normalize_response_message_for_chat, ns["adapter"]


def check(pair, item):
    convert, adapter = pair
    message = convert(item)
    try:
        parsed = adapter.validate_python(message)
    except ValidationError as exc:
        if not any("content" in e["loc"] for e in exc.errors()):
            raise
        return "schema_reject"
    if parsed.tool_call_id != item["call_id"] or "TEST_RESULT_82471" not in str(
        parsed.content
    ):
        return "marker_or_id_lost"
    return "preserved"


def run(root, path):
    pairs = {t: load_boundary(root, t) for t in VERSIONS}
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(["client", "run", "output_type", *pairs.keys()])
    for row in map(json.loads, path.read_text().splitlines()):
        if row["case"] != "mcp_split":
            continue
        if row["tool_result"] != "accepted" or not row["observed_tool"]:
            raise ValueError("Cannot check an unsuccessful control")
        item = row["tool_item"]
        writer.writerow(
            [
                row["version"],
                row["rep"],
                row["output_type"],
                *(check(pair, item) for pair in pairs.values()),
            ]
        )


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("upstream", type=Path)
    ap.add_argument("observations", type=Path)
    args = ap.parse_args()
    run(args.upstream, args.observations)
