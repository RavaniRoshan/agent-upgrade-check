import json, sys
from pathlib import Path
sys.path.insert(0, '/home/shiva/projects/agent-upgrade-replay')
from check_adapter import load_boundary, VERSIONS
from pydantic import ValidationError

root = Path('/home/shiva/projects/agent-upgrade-replay/upstream')
pairs = {t: load_boundary(root, t) for t in VERSIONS}

def run(item):
    out = {}
    for tag,(convert,adapter) in pairs.items():
        msg = convert(item)
        try:
            parsed = adapter.validate_python(msg)
            out[tag] = {"ok": True, "content": parsed.content, "type": type(parsed.content).__name__}
        except ValidationError as exc:
            out[tag] = {"ok": False, "errors": [{"loc": list(e["loc"]), "msg": e["msg"], "type": e["type"]} for e in exc.errors()]}
    return out

cases = {
  "codex_0.151_shape": {
    "type":"function_call_output","call_id":"call_plan",
    "output":[{"type":"input_text","text":"Wall time: 0.0007 seconds\nOutput:"},{"type":"input_text","text":"TEST_RESULT_82471"}]
  },
  "two_text_parts": {
    "type":"function_call_output","call_id":"call_1",
    "output":[{"type":"input_text","text":"PART_A"},{"type":"input_text","text":"PART_B"}]
  },
  "text_plus_image": {
    "type":"function_call_output","call_id":"call_2",
    "output":[{"type":"input_text","text":"TEXT_PART"},{"type":"input_image","image_url":"data:image/png;base64,AAAA"}]
  },
  "text_plus_input_file": {
    "type":"function_call_output","call_id":"call_3",
    "output":[{"type":"input_text","text":"TEXT_PART"},{"type":"input_file","file_id":"file-123"}]
  },
  "string": {
    "type":"function_call_output","call_id":"call_4","output":"TEXT_PART"
  },
}
res = {k: run(v) for k,v in cases.items()}
print(json.dumps(res, indent=2))
