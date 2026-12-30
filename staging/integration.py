import subprocess,json,pathlib,sys
root=pathlib.Path.cwd()
for case in json.loads((root/"cases.json").read_text()):
    p=subprocess.run(["./app"],input=json.dumps(case["input"]),text=True,capture_output=True,check=True,timeout=10)
    assert json.loads(p.stdout)==case["expected"],(case,p.stdout)
for bad in ("{", "null", "garbage"):
    p=subprocess.run(["./app"],input=bad,text=True,capture_output=True,timeout=10)
    assert p.returncode==2,p
