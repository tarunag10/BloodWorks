import subprocess,json
msgs=[{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-11-25","capabilities":{},"clientInfo":{"name":"test","version":"1"}}},{"jsonrpc":"2.0","method":"notifications/initialized"},{"jsonrpc":"2.0","id":2,"method":"tools/list"},{"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"count_bytes","arguments":{"text":"café"}}}]
p=subprocess.run(["./app"],input="".join(json.dumps(x)+"\n" for x in msgs),text=True,capture_output=True,check=True,timeout=10)
r={x["id"]:x for x in map(json.loads,p.stdout.splitlines()) if "id" in x}
assert r[1]["result"]["serverInfo"]["name"]=="blood_mcp",r
assert r[2]["result"]["tools"][0]["name"]=="count_bytes",r
assert r[3]["result"]["content"][0]["text"]=="5",r
