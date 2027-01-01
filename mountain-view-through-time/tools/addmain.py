# Adds stretches of main roads the hand-drawn lines miss, then closes one-piece holes in a street.
import json,io,contextlib,sys
sys.argv=['x','site','12','.55','.2']
g={'io':io}
with contextlib.redirect_stdout(io.StringIO()): exec(open('wide/streets.py').read().replace("open('wide/streets.json','w')","io.StringIO().__class__()"),g)
samples,date,FIRST=g['samples'],g['date'],g['FIRST']
exec(open('wide/gaps.py').read().split("miss={}")[0].split("rows=json.load")[0].split("ll,samples")[0].split("import")[0]) if False else None
rows=json.load(open('site/streets.json'))
miss=json.load(open('wide/miss.json'))
main,segd=g['main'],g['segd']
side=[((r[3][j],r[3][j+1]),(r[3][j+2],r[3][j+3])) for r in rows if len(r)<5 or r[4] in (0,1) for j in range(0,len(r[3])-3,2)]
cell={}
for a,b in main+side:
    for cx in range(int(min(a[0],b[0])-6)//40,int(max(a[0],b[0])+6)//40+1):
        for cy in range(int(min(a[1],b[1])-6)//40,int(max(a[1],b[1])+6)//40+1): cell.setdefault((cx,cy),[]).append((a,b))
near=lambda x,y:any(segd((x,y),a,b)<5 for a,b in cell.get((int(x)//40,int(y)//40),[]))
added=0
for name,L in miss.items():
    namedate=date([s for _,S,_ in L for s in S])
    for p,S,h in L:
        if name in ('Bayshore Freeway','Southbay Freeway','Central Expressway'): continue
        if sum(not near(x,y) for x,y,_,_ in S)<=len(S)*.3: continue
        y=(date(S) if len(S)>=25 else None) or namedate
        flat=[]
        for q in p:
            r=[round(q[0]),round(q[1])]
            if flat[-2:]!=r: flat+=r
        if len(flat)>=4: rows.append([name,FIRST[y] if y else 14,1 if y else 0,flat,1]); added+=1
# close holes
byname={}
for r in rows:
    if r[0] and (len(r)<5 or r[4] in (0,1)): byname.setdefault(r[0],[]).append(r)
closed=0
for _ in range(6):
    for L in byname.values():
        ends={}
        for r in L:
            for e in ((r[3][0],r[3][1]),(r[3][-2],r[3][-1])): ends.setdefault(e,[]).append(r)
        for r in L:
            near_=[]
            for e in ((r[3][0],r[3][1]),(r[3][-2],r[3][-1])):
                o=[q[1] for k,v in ends.items() if abs(k[0]-e[0])<=2 and abs(k[1]-e[1])<=2 for q in v if q is not r]
                near_.append(min(o) if o else None)
            if None not in near_ and max(near_)<r[1]: r[1]=max(near_); r[2]=1; closed+=1
json.dump(rows,open('site/streets.json','w'),separators=(',',':'))
print('added',added,'closed',closed,'rows',len(rows))
