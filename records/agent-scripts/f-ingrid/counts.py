import json, subprocess, os, sys
C='collection://26965824-b630-8b50-895a-59fea2af4a48'
def q(sql):
    p=subprocess.run(['python3','tools/mcp.py','call','notion-query-data-sources','-'],input=json.dumps({"data":{"data_source_urls":[C],"query":sql}}),capture_output=True,text=True,env={**os.environ,'LEAFEN_SERVER':'fund'})
    return json.loads(p.stdout)['results']
grp="CASE WHEN Applicant LIKE 'Ondernemers%' THEN 'Ondernemers' WHEN Applicant LIKE 'Vissers%' THEN 'Vissers co-op' ELSE 'Others' END"
rows=q(f'SELECT {grp} g, Status, "Requested EUR" r, "Approved EUR" a, "Intake no." n FROM "{C}"')
from collections import defaultdict
G=defaultdict(lambda: defaultdict(float))
for x in rows:
    g=x['g']; s=x['Status']; r=x['r']; a=x['a']
    G[g]['items']+=1
    if a and s!='Approved': G[g]['assessed_not_approved']+=1; G[g]['assessed_eur']+=a
    if s=='Withdrawn': G[g]['withdrawn']+=1; continue
    if s=='Approved': G[g]['approved']+=1; G[g]['appr_eur']+=a or 0
    if r: G[g]['req_eur']+=r
    else: G[g]['no_amount']+=1
    for X in (25000,50000,100000):
        v = a if (s=='Approved' and a) else None
        if v is not None and v<=X: G[g][f'small{X}']+=1; G[g][f'cost{X}']+=v
        if r and r<=X: G[g][f'reqsmall{X}']+=1; G[g][f'reqcost{X}']+=r
    if s=='More info needed': G[g]['more_info']+=1
out={'groups':{k:dict(v) for k,v in G.items()},'total':len(rows)}
decl=[x for x in rows if x['n']=='HO-3']
out['HO-3']=decl
print(json.dumps(out,indent=1))
