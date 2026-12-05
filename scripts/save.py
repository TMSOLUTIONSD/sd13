import json,sys,base64,os
# usage: save.py <tool-result-json> ... ; writes to public/<path>
for src in sys.argv[1:]:
    d=json.load(open(src))
    p=os.path.join("public",d["path"])
    os.makedirs(os.path.dirname(p),exist_ok=True)
    data=base64.b64decode(d["content"]) if d.get("isBase64") else d["content"].encode()
    open(p,"wb").write(data)
    print(d["path"],len(data),"TRUNCATED" if d.get("truncated") else "ok")
