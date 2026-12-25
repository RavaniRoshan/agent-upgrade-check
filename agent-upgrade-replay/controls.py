"""Hold the semantic marker constant and vary only its representation."""

import csv
import sys
from pathlib import Path

from check_adapter import VERSIONS, check, load_boundary


def controls(root):
    out = csv.writer(sys.stdout, lineterminator="\n")
    pairs = {tag: load_boundary(root, tag) for tag in VERSIONS}
    out.writerow(["controlled_format", *pairs])
    value = "TEST_RESULT_82471"
    for form, payload in [
        ("string", value),
        ("input_text_array", [{"type": "input_text", "text": value}]),
        ("text_array", [{"type": "text", "text": value}]),
        ("string_with_wrong_value", "MISSING"),
    ]:
        item = {
            "type": "function_call_output",
            "call_id": "call_test",
            "output": payload,
        }
        out.writerow([form, *(check(pair, item) for pair in pairs.values())])


if __name__ == "__main__":
    controls(Path(sys.argv[1]))
