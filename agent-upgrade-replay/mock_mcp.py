"""Private localhost test tool. Offers a single, read-only synthetic response."""

import json
import sys

for line in sys.stdin:
    req = json.loads(line)
    if "id" not in req:
        continue
    method = req["method"]
    data = {"jsonrpc": "2.0", "id": req["id"]}
    if method == "initialize":
        data["result"] = {
            "protocolVersion": req["params"]["protocolVersion"],
            "capabilities": {"tools": {}},
            "serverInfo": {"name": "fixture", "version": "1.0.0"},
        }
    elif method == "tools/list":
        data["result"] = {
            "tools": [
                {
                    "name": "lookup",
                    "description": "Return a fixed test marker",
                    "inputSchema": {
                        "type": "object",
                        "properties": {},
                        "additionalProperties": False,
                    },
                    "annotations": {
                        "readOnlyHint": True,
                        "destructiveHint": False,
                        "openWorldHint": False,
                    },
                }
            ]
        }
    elif method == "tools/call" and req.get("params", {}).get("name") == "lookup":
        data["result"] = {"content": [{"type": "text", "text": "TEST_RESULT_82471"}]}
    elif method == "resources/list":
        data["result"] = {"resources": []}
    elif method == "resources/templates/list":
        data["result"] = {"resourceTemplates": []}
    elif method == "ping":
        data["result"] = {}
    else:
        data["error"] = {"code": -32601, "message": "Unknown fixture method"}
    print(json.dumps(data), flush=True)
