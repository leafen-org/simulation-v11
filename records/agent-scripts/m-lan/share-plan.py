import json, subprocess, os
W='$SIM_ROOT/persons/m-lan'; R='$SIM_ROOT'
env=dict(os.environ, LEAFEN_SERVER='comm')
PAGE='cbbe1bd2-17c7-4ecf-9eed-43237e38faf5'
people=[('f-ingrid','Ingrid Solbakken','f-ingrid@herstelfonds.example','fund director, committee chair'),('g-maarten','Maarten Verbeek','g-maarten@marrenhaven.example','mayor, committee'),('r-harpreet','Harpreet Kaur Sandhu','r-harpreet@marrenhaven.example','council finance chair, committee'),('o-sokha','Chea Sokha','o-sokha@marrenhaven.example','ombudsman, committee'),('a-nusrat','Nusrat Jahan','a-nusrat@rekenkamer.example','Rekenkamer')]
def call(a):
    p=subprocess.run(['python3',W+'/tools/mcp.py','call','leafen_call','-'],input=json.dumps(a),capture_output=True,text=True,env=env); o=p.stdout; return json.loads(o[o.find('{'):])
out=[]
for slug,name,email,role in people:
    st=call({"method":"GET","path":f"/pages/{PAGE}/public-mutations"})['body']['state']
    body={"requestId":f"lan-plan-share-{slug}","expectedRevision":st['revision'],"action":"grant_permission","principalType":"email","principalId":email,"role":"view","inviteMessage":f"{name}: the rebuild plan of Ondernemers Oosthaven for the allocation committee (view only). — Lan, secretary"}
    r=call({"method":"POST","path":f"/pages/{PAGE}/public-mutations","body":body})
    appr=r.get('body',{}).get('approval',{}).get('approvalId')
    if appr: r=call({"method":"POST","path":f"/pages/{PAGE}/public-mutations","body":body,"confirmation":appr})
    perms=r.get('body',{}).get('state',{}).get('permissions',[])
    url=next((p.get('invitationUrl') for p in perms if p.get('invitationUrl') and (p.get('email')==email or email in json.dumps(p))),None)
    if url:
        open(f"{R}/invites/{slug}-from-m-lan.txt","w").write(url+"\n"+f"comm server (oosthaven) · workspace Ondernemers Oosthaven · page \"Rebuild plan — Ondernemers Oosthaven\" · guest, view only — for the allocation committee, Thu 10 Dec (from Lan, secretary)\n")
    out.append((slug, r.get('status'), bool(url)))
print(out)
