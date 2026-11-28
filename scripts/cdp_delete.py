import json
import time
import urllib.request
import websocket

targets = json.load(urllib.request.urlopen("http://127.0.0.1:9222/json"))
page = next(t for t in targets if t["type"] == "page")
ws = websocket.create_connection(page["webSocketDebuggerUrl"], timeout=30)
next_id = [0]


def call(method, params=None):
    next_id[0] += 1
    mid = next_id[0]
    ws.send(json.dumps({"id": mid, "method": method, "params": params or {}}))
    while True:
        msg = json.loads(ws.recv())
        if msg.get("id") == mid:
            return msg.get("result", msg)


def ev(expr):
    r = call("Runtime.evaluate", {"expression": expr, "returnByValue": True, "awaitPromise": True})
    res = r.get("result", {})
    if res.get("subtype") == "error":
        raise RuntimeError(res.get("description"))
    return res.get("value")


print("URL:", ev("location.href"))
ev("document.getElementById('dialog-show-repo-delete-menu-dialog').click()")
time.sleep(2)
print("Dialogo 1 abierto:", ev("[...document.querySelectorAll('dialog')][4].open"))
ev("document.getElementById('repo-delete-proceed-button').click()")
time.sleep(2)
print("Dialogo 2 abierto:", ev("[...document.querySelectorAll('dialog')][4].open"))
ev("document.getElementById('verification_field').focus()")
time.sleep(1)
call("Input.insertText", {"text": "adanluna179098-netizen/examen-borrado-227O00989"})
time.sleep(2)
print("Valor:", ev("document.getElementById('verification_field').value"))
print("Boton deshabilitado:", ev("document.getElementById('repo-delete-proceed-button').disabled"))
ev("document.getElementById('repo-delete-proceed-button').click()")
time.sleep(6)
print("URL final:", ev("location.href"))
print("Texto:", str(ev("document.body ? document.body.innerText.replace(/\\s+/g,' ').slice(0,300) : ''")))
ws.close()
