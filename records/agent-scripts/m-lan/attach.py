import json, subprocess, os
W='$SIM_ROOT/persons/m-lan'
PH='$SIM_ROOT/private/m-lan/photos'
env=dict(os.environ, LEAFEN_SERVER='comm')
def call(tool, args):
    p=subprocess.run(['python3',W+'/tools/mcp.py','call',tool,'-'],input=json.dumps(args),capture_output=True,text=True,env=env)
    out=p.stdout; i=out.find('{'); return json.loads(out[i:]) if i>=0 else {'err':out+p.stderr}
rows=json.load(open(W+'/tmp/rows-out.json'))['results']
done=0; errs=[]
for r in rows:
    if r['No']=='M-05': continue
    ids=[]
    for f in [x.strip() for x in r['Photos'].split(',') if x.strip()]:
        u=call('notion-create-file-upload',{"filename":f,"content_type":"image/jpeg","workspace_id":"0bmz3pt0setuit4"})
        if 'upload_url' not in u: errs.append((f,str(u)[:200])); continue
        c=subprocess.run(['curl','-sS','-o','/dev/null','-w','%{http_code}','-F',f'file=@{PH}/{f};type=image/jpeg',u['upload_url']],capture_output=True,text=True)
        if not c.stdout.startswith('2'): errs.append((f,'upload '+c.stdout+c.stderr[:100])); continue
        ids.append(u['file_upload_id'])
    pid=r['url'].rsplit('/',1)[1]
    res=call('notion-update-page',{"page_id":pid,"command":"update_properties","properties":{"Photo files":ids}})
    if 'page_id' in res: done+=1
    else: errs.append((r['No'],str(res)[:300]))
print('rows updated',done); print('errors',errs[:5])
