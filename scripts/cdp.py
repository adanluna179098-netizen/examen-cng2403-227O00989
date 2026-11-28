import json
import sys
import urllib.request
import websocket

targets = json.load(urllib.request.urlopen("http://127.0.0.1:9222/json"))
page = next(t for t in targets if t["type"] == "page")
ws = websocket.create_connection(page["webSocketDebuggerUrl"], timeout=30)
expr = sys.argv[1]
ws.send(json.dumps({
    "id": 1,
    "method": "Runtime.evaluate",
    "params": {"expression": expr, "returnByValue": True, "awaitPromise": True},
}))
while True:
    msg = json.loads(ws.recv())
    if msg.get("id") == 1:
        result = msg.get("result", {}).get("result", {})
        value = result.get("value", result)
        if isinstance(value, str):
            print(value)
        else:
            print(json.dumps(value, ensure_ascii=False, indent=2))
        break
ws.close()
