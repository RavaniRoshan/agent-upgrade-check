"""Small substitute: validate recorded Codex tool outputs against the pinned SGLang schema slice."""
import json, sys
from pathlib import Path
sys.path.insert(0, '/home/shiva/projects/agent-upgrade-replay')
from check_adapter import load_boundary
from pydantic import ValidationError

upstream = Path('/home/shiva/projects/agent-upgrade-replay/upstream')
convert, adapter = load_boundary(upstream, 'v0.5.16')
for line in open(sys.argv[1]):
    r = json.loads(line)
    if r.get('case') != 'mcp_split':
        continue
    try:
        parsed = adapter.validate_python(convert(r['tool_item']))
        print(r['version'], r['rep'], 'accepted', 'TEST_RESULT_82471' in str(parsed.content))
    except ValidationError:
        print(r['version'], r['rep'], 'schema_reject')
