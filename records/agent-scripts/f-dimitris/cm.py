import sys,re,json
try: t=json.load(sys.stdin)["text"]
except Exception: print("ERR"); sys.exit()
out=[]
for p in t.split("<comment id=")[1:]:
    u=re.search(r'user-url="user://[^/]+/([^"@]+)@',p); d=re.search(r'datetime="([^"]+)"',p)
    who=u.group(1) if u else "?"
    if who=="f-dimitris": continue
    body=re.sub(r"<[^>]+>","",p.split(">",1)[1]).replace("\n"," ")
    ts=d.group(1)[11:16] if d else ""
    out.append(who+" "+ts+": "+body[:500])
print("\n   ".join(out))
