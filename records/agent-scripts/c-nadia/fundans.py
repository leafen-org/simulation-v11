import json, os, subprocess
W=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
env=dict(os.environ, LEAFEN_SERVER='comm')
def call(tool,args):
    p=subprocess.run(['python3',os.path.join(W,'tools','mcp.py'),'call',tool,'-'],input=json.dumps(args),capture_output=True,text=True,env=env)
    t=p.stdout; return json.loads(t[t.find('{'):])
DS='collection://266f93a1-af0d-8f5f-886e-3372303266ee'
rows=call('notion-query-data-sources',{'data':{'mode':'sql','data_source_urls':[DS],'query':f'SELECT url, Code FROM "{DS}"'}})['results']
url={r['Code']:r['url'].rsplit('/',1)[1] for r in rows}
D="by Tue 8 Dec 17:00"
A={
'C-01':('HO-8','In review',[] ),
'C-02':('HO-12','In review',[]),
'C-03':('HO-14','In review',[]),
'C-04':('HO-16','In review',[]),
'C-05':('HO-19','MORE INFO '+D+': contractor quote for the jib (no unit rate for cranes); proof the co-op owns the crane (art. 6.2).',['Elvin','Johan']),
'C-06':('HO-20','In review',[]),
'C-07':('HO-23','MORE INFO '+D+': m2 floor under water and m2 wall below the water line; nets and gear list with prices; roller doors price or quote.',['Elvin','Nadia']),
'C-08':('HO-25','MORE INFO '+D+': m2 floor under water and m2 wall below the water line; furniture and computers list with prices.',['Nadia','Elvin']),
'C-09':('HO-27','MORE INFO '+D+': Duinlicht claim number, deductible and Duinlicht answer (what it will not pay); m2 hull damaged; price of wheelhouse window.',['Johan','Elvin']),
'C-10':('HO-28','In review',[]),
'C-13':('HO-29','MORE INFO '+D+': m2 hull damaged; price of wheelhouse window; confirm no hull insurance.',['Elvin','Nadia']),
'C-15':('HO-31','MORE INFO '+D+': contractor quote deck boards and piles; proof the co-op owns the jetty (art. 6.2).',['Elvin','Johan']),
'C-16':('HO-33','MORE INFO '+D+': m2 insulated panels both containers; quote for two cooling units; list of lost contents with prices; confirm water height (form 60 cm, photo ~86 cm - photo is right).',['Elvin','Nadia']),
'C-17':('HO-35','MORE INFO '+D+': wide + close photos with gauge; contractor quote; proof the co-op owns the weighbridge (art. 6.2).',['Elvin','Johan','Nadia']),
'C-18':('HO-37','MORE INFO '+D+': wide + close photo with gauge; number of crates lost and unit price (invoice or price list).',['Nadia']),
'C-19':('HO-40','In review',[]),
'C-20':('HO-41','MORE INFO '+D+': wide + close photos; m2 roof panels lost, m2 floor and wall wet; price of the sign; confirm shed 2 is a different building from the net store (HO-23).',['Elvin','Nadia']),
'C-21':('HO-42','In review',[]),
'C-22':('HO-43','MORE INFO '+D+': wide + close photos (water line inside, engine bay); registration number; motor insurance policy and whether it covers flood; garage quote or value of the van.',['Johan','Nadia']),
'C-11':('HO-45','MORE INFO '+D+': wide + close photos; m2 hull; quote or garage report for the engine; registration papers and proof the family fishes as a business (art. 6.1); confirm no hull insurance.',['Johan','Elvin']),
'C-12':('HO-47','MORE INFO '+D+': wide + close photos; m2 hull; registration papers and proof the family fishes as a business (art. 6.1); confirm no hull insurance.',['Johan','Elvin']),
'C-14':('HO-48','In review',[]),
}
for c,(no,ans,who) in A.items():
    props={'Intake no.':no,'Fund answer':ans,'Status':'more info needed' if who else 'sent','Who answers':json.dumps(who) if who else '[]'}
    r=call('notion-update-page',{'page_id':url[c],'command':'update_properties','properties':props})
    if 'error' in json.dumps(r)[:200].lower(): print(c, json.dumps(r)[:200])
print('done', len(A))
