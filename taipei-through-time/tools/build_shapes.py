# Last step: joins the lines, land and stations into ../shapes.js.
import json,math,sys
g=json.load(open('out/geo.json'));R=json.load(open('out/routes.json'));r=dict(g['roads']);r.update({k:v for k,v in R['G'].items()})
kl=r.pop('rail_kl');m=r.pop('rail_main')
def split(p,x):
    a=[q for q in p if q[0]>=x];b=[q for q in p if q[0]<x]
    u,v=a[-1],b[0];t=(u[0]-x)/(u[0]-v[0]);c=[x,round(u[1]+t*(v[1]-u[1]),1)];return a+[c],[c]+b
r['rail_kla'],rest=split(kl,1040);r['rail_klb'],r['rail_klc']=split(rest,700);r['rail_mc'],r['rail_mw']=split(m,413)
r['city']=g['city'][0]
for k in('rail_under','runway','jingmei'):r.pop(k,None)
# only what the routes use
src=open('../taipei.js').read()
r={k:v for k,v in r.items() if f"'{k}'" in src};missing=[x for x in __import__('re').findall(r"\['([a-z_0-9]+)',(?:\d+|E),",src) if x not in r];print('missing',missing)
# stations: first period from the stretches that pass through them
segs={'br':[('br1',14),('br2',15)],'r':[('r1',14),('r1b',14),('r2',16),('r3',17)],'g':[('g1',14),('g0',15),('g2',16)],'o':[('o1',14),('o2',16),('o2a',16),('o2b',16)],'bl':[('bl1',14),('bl2',15),('bl4',15),('bl3',15)],'y':[('y1',17)]}
nm={'br':'Brown line','r':'Red line','g':'Green line','o':'Orange line','bl':'Blue line','y':'Yellow line'}
def sd(p,a,b):
    dx,dy=b[0]-a[0],b[1]-a[1];t=max(0,min(1,((p[0]-a[0])*dx+(p[1]-a[1])*dy)/(dx*dx+dy*dy or 1)));return math.hypot(p[0]-a[0]-t*dx,p[1]-a[1]-t*dy)
S={}
for l,ss in segs.items():
    for n,zh,x,y,c in g['stations'][l]:
        if not(0<x<1509 and 0<y<1760):continue
        f=[st for k,st in ss if min(sd((x,y),a,b) for a,b in zip(r[k],r[k][1:]))<5]
        if not f:print('no line near',l,n,round(x),round(y));continue
        S.setdefault(n,[n,zh,round(x),round(y),99,[]]);S[n][4]=min(S[n][4],min(f));S[n][5].append(nm[l])
st=[[a,b,x,y,f,' and '.join(c) if len(c)<3 else ', '.join(c)] for a,b,x,y,f,c in S.values()];print(len(st),'stations')
json.dump(dict(roads=r,land=g['land'],landOf=[0,1,1,2,2,3,3,4,5,5,5,7,8,8,9,9,9,9],share=None,city=g['city'],stations=st),open('out/g.json','w'))
per=[]
d=json.load(open('out/share.json'));o=json.load(open('out/g.json'));o['share']=[d[i] for i in o['landOf']]
open('../shapes.js','w').write('// Shapes for Taipei through time: lines, land by period, metro stations. Made by tools/build_shapes.py.\nconst GEO='+json.dumps(o,separators=(',',':'),ensure_ascii=False)+';\n')
