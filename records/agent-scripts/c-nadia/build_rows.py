import json, os, subprocess, sys
W=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PH='$SIM_ROOT/private/c-nadia/photos'
DS='collection://266f93a1-af0d-8f5f-886e-3372303266ee'
env=dict(os.environ, LEAFEN_SERVER='comm')
def call(tool, args):
    p=subprocess.run(['python3', os.path.join(W,'tools','mcp.py'),'call',tool,'-'],input=json.dumps(args),capture_output=True,text=True,env=env)
    t=p.stdout; i=t.find('{')
    return json.loads(t[i:]) if i>=0 else {'raw':t+p.stderr}
ins={'C-01':'Duinlicht - wind only (flood not covered)','C-09':'Duinlicht hull - wind and collision','C-10':'Duinlicht hull - wind and collision'}
items=json.load(open(os.path.join(W,'tmp','items.json')))
only=sys.argv[1:]
out=[]
for it in items:
    if only and it['code'] not in only: continue
    ids=[]
    for i in range(1,it['photos']+1):
        fn=f"{it['code']}-{i}.jpg"
        u=call('notion-create-file-upload',{'filename':fn,'content_type':'image/jpeg'})
        req=u.get('upload_request') or {}
        field=req.get('form_field','file')
        r=subprocess.run(['curl','-s','-X','POST',u['upload_url'],'-F',f"{field}=@{PH}/{fn};type=image/jpeg"]+sum([['-H',f'{k}: {v}'] for k,v in (u.get('upload_headers') or {}).items()],[]),capture_output=True,text=True)
        ids.append(u['file_upload_id'])
    held=it.get('hold')
    props={'Code':it['code'],'Item':it['item'],'Parcel':it['parcel'],'Photos':ids,
           'Insurance':ins.get(it['code'],'not insured'),
           'Filed as':'member business' if held else 'co-op item',
           'Status':'held' if held else 'sent',
           'Sent':'' if held else 'Mon 7 Dec 08:05-09:05 (phone, public form)',
           'Note':(it['member']+' - board decided 2 of 3; send Mon late morning') if held else ''}
    res=call('notion-create-pages',{'parent':{'data_source_id':DS},'pages':[{'properties':props}]})
    out.append((it['code'], (res.get('pages') or [{}])[0].get('url') or str(res)[:300]))
for o in out: print(*o)
