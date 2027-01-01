import json,math,io,contextlib,sys
sys.argv=['x','site','12','.55','.2']
src=open('wide/streets.py').read().replace("open('wide/streets.json','w')","io.StringIO().__class__()")
g={'io':io}
with contextlib.redirect_stdout(io.StringIO()): exec(src,g)
ll,samples,segd,main,date,FIRST=(g[k] for k in ('ll','samples','segd','main','date','FIRST'))
rows=json.load(open('site/streets.json'))
side=[((r[3][j],r[3][j+1]),(r[3][j+2],r[3][j+3])) for r in rows if len(r)<5 or r[4] in (0,1) for j in range(0,len(r[3])-3,2)]
cover=main+side
cell={}
for a,b in cover:
    for cx in range(int(min(a[0],b[0])-6)//40,int(max(a[0],b[0])+6)//40+1):
        for cy in range(int(min(a[1],b[1])-6)//40,int(max(a[1],b[1])+6)//40+1): cell.setdefault((cx,cy),[]).append((a,b))
def near(x,y): return any(segd((x,y),a,b)<5 for a,b in cell.get((int(x)//40,int(y)//40),[]))
HW={'residential','unclassified','tertiary','secondary','primary','trunk','motorway','living_street'}
miss={}
for e in json.load(open('wide/osm.json'))['elements']:
    t=e.get('tags',{}); h=t.get('highway')
    if e['type']!='way' or h not in HW or 'name' not in t: continue
    p=[ll(q['lat'],q['lon']) for q in e['geometry']]
    S=samples(p)
    if not S or not any(-300<x<1640 and -960<y<2212 for x,y,_,_ in S): continue
    far=sum(not near(x,y) for x,y,_,_ in S)/len(S)
    if far>.6: miss.setdefault(t['name'],[]).append((p,S,h))
tot=sorted(((len([s for _,S,_ in L for s in S]),n,L[0][2]) for n,L in miss.items()),reverse=True)
print(len(tot),'names missing somewhere'); print([(n,c,h) for c,n,h in tot[:45]])
json.dump({n:[[p,S,h] for p,S,h in L] for n,L in miss.items()},open('wide/miss.json','w'))
