import io,zipfile,subprocess,json
buf=io.BytesIO()
with zipfile.ZipFile(buf,"w",compression=zipfile.ZIP_DEFLATED) as z:
    z.writestr("[Content_Types].xml","<Types/>")
    z.writestr("word/document.xml","<document/>")
p=subprocess.run(["./app"],input=buf.getvalue(),capture_output=True,check=True,timeout=10)
assert json.loads(p.stdout)=={"kind":"docx","entries":2,"document_bytes":11}
assert subprocess.run(["./app"],input=b"bad",timeout=10).returncode==2
