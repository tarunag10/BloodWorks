import subprocess,json
p=subprocess.run(["./app"],input=b'id,value\n1,"a,b"\n2\n',capture_output=True,check=True,timeout=10)
assert json.loads(p.stdout)=={"rows":3,"columns":2,"ragged":1}
p=subprocess.run(["./app"],input=b'"unclosed',capture_output=True,timeout=10)
assert p.returncode==2
