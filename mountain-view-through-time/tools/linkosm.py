# Join street pieces that never reach the network, following the real route on OpenStreetMap.
import json,math,collections,heapq
src=open('wide/floating.py').read().split("moved=collections.Counter()")[0]
exec(src)
def m(la): return math.log(math.tan(math.pi/4+math.radians(la)/2))
O=json.load(open('wide/osm_big.json'))['elements']
N={e['id']:((e['lon']+122.125)/.09*1521-76,(m(37.445)-m(e['lat']))/(m(37.445)-m(37.352))*1979-63) for e in O if e['type']=='node'}
E=collections.defaultdict(list)
for e in O:
    if e['type']!='way':continue
    nm=e.get('tags',{}).get('name','')
    for a,b in zip(e['nodes'],e['nodes'][1:]):
        d=math.dist(N[a],N[b]);E[a].append((b,d,nm));E[b].append((a,d,nm))
ng=collections.defaultdict(list)
for n in E: ng[int(N[n][0]//C),int(N[n][1]//C)].append(n)
def around(p,r):
    for gx in range(int((p[0]-r)//C),int((p[0]+r)//C)+1):
        for gy in range(int((p[1]-r)//C),int((p[1]+r)//C)+1):
            for n in ng[gx,gy]:
                if math.dist(N[n],p)<=r: yield n
def proj(p,a,b):
    dx,dy=b[0]-a[0],b[1]-a[1];t=max(0,min(1,((p[0]-a[0])*dx+(p[1]-a[1])*dy)/(dx*dx+dy*dy or 1)))
    return (a[0]+t*dx,a[1]+t*dy)
main={i for i in alld if join.get(i) is not None}
def onmain(p):
    best=None
    for j,a,b in grid[int(p[0]//C),int(p[1]//C)]:
        if j in main:
            q=proj(p,a,b);d=math.dist(p,q)
            if d<=3 and (best is None or d<best[0]): best=(d,q)
    return best
left=[i for i in road if i not in main and len(S[i])<6]
seen=set();added=[];report=collections.defaultdict(list)
for i in left:
    if i in seen:continue
    st=[i];seen.add(i);isl=[i]
    while st:
        for b in adj[st.pop()]:
            if b in left and b not in seen:seen.add(b);st.append(b);isl.append(b)
    names=sorted({S[k][0] for k in isl});period=min(S[k][1] for k in isl);size=int(sum(length[k] for k in isl)*5)
    srcs={n for k in isl for p in pts[k] for n in around(p,4) if any(w==S[k][0] for _,_,w in E[n])}
    if not srcs: report['not on OSM under that name'].append((names,size));continue
    dist={n:0 for n in srcs};prev={};q=[(0,n) for n in srcs];heapq.heapify(q);hit=None
    while q:
        d,a=heapq.heappop(q)
        if d>dist[a]:continue
        t=onmain(N[a])
        if t: hit=(a,t[1],d);break
        for b,l,w in E[a]:
            if d+l<dist.get(b,1e9) and d+l<=240: dist[b]=d+l;prev[b]=(a,w);heapq.heappush(q,(d+l,b))
    if not hit: report['no route on OSM within 1.2 km'].append((names,size));continue
    a,end,d=hit;path=[end,N[a]];segs=[]
    while a in prev:
        a2,w=prev[a];path.append(N[a2]);segs.append(w);a=a2
    o=N[a]
    near=min((proj(o,x,y) for k in isl for x,y in zip(pts[k],pts[k][1:])),key=lambda c:math.dist(c,o))
    path.append(near)
    nm=segs[0] if segs else S[isl[0]][0]
    flat=[]
    for p in path:
        v=[round(p[0],1),round(p[1],1)]
        if flat[-2:]!=v: flat+=v
    if len(flat)>=4: added.append([nm or names[0],period,2,flat])
    report['joined'].append((names,size,int(d*5)))
S.extend(added)
json.dump(S,open('site/streets.json','w'),separators=(',',':'),ensure_ascii=False)
for k,v in report.items(): print(k,len(v),sorted(v,key=lambda x:-x[-1]))
print('connectors added',len(added))
