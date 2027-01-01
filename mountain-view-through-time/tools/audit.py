# Audit street ends: join gaps that OpenStreetMap shows as real junctions. Run after connect.py (needs wide/osm.json).
import json,math,re,collections
S=json.load(open('site/streets.json'))
h=open('site/index.html').read();G=json.JSONDecoder().raw_decode(h[h.index('const GEO=')+10:])[0]['roads']
def m(la): return math.log(math.tan(math.pi/4+math.radians(la)/2))
def ll(la,lo): return ((lo+122.125)/.09*1521-76,(m(37.445)-m(la))/(m(37.445)-m(37.352))*1979-63)
def norm(n):
    n=re.sub(r'^(north|south|east|west) ','',n.lower().replace('’',"'").strip())
    return re.sub(r' (north|south|east|west)$','',n)
O=json.load(open('wide/osm.json'))['elements']
N={e['id']:ll(e['lat'],e['lon']) for e in O if e['type']=='node'}
W=[(norm(e.get('tags',{}).get('name','')),e['nodes']) for e in O if e['type']=='way']
byname=collections.defaultdict(list);at=collections.defaultdict(set)
for i,(n,nd) in enumerate(W):
    if n: byname[n].append(i)
    for x in nd: at[x].add(n)
def pts(r): return [(r[3][i],r[3][i+1]) for i in range(0,len(r[3]),2)]
def near(p,a,b):
    dx,dy=b[0]-a[0],b[1]-a[1];L=dx*dx+dy*dy
    t=0 if not L else max(0,min(1,((p[0]-a[0])*dx+(p[1]-a[1])*dy)/L))
    q=(a[0]+t*dx,a[1]+t*dy);return math.dist(p,q),q
CELL=40;grid=collections.defaultdict(list)
def add(a,b,tag):
    for gx in range(int(min(a[0],b[0])//CELL),int(max(a[0],b[0])//CELL)+1):
        for gy in range(int(min(a[1],b[1])//CELL),int(max(a[1],b[1])//CELL)+1): grid[gx,gy].append((a,b,tag))
MAJOR={'ecr':'el camino real','central':'central expressway','alma':'alma street','sanantonio_s':'san antonio road','sanantonio_n':'san antonio road','shoreline_n':'shoreline boulevard','shoreline_m':'shoreline boulevard','shoreline_s':'shoreline boulevard','stierlin_s':'shoreline boulevard','miramonte':'miramonte avenue','miramonte_s':'miramonte avenue','castro':'castro street','grant':'grant road','cuesta':'cuesta drive','springer':'springer road','elmonte':'el monte avenue','charleston_w':'charleston road','charleston_e':'charleston road','amphitheatre':'amphitheatre parkway','middlefield_w':'middlefield road','middlefield_m':'middlefield road','middlefield_e':'middlefield road','oldmiddlefield':'old middlefield way','moffett':'moffett boulevard','rengstorff_n':'rengstorff avenue','rengstorff_s':'rengstorff avenue','california_w':'california street','california_e':'california street','evelyn':'evelyn avenue','evelyn_e':'evelyn avenue','whisman':'whisman road','ellis':'ellis street','villa':'villa street','calderon':'calderon avenue','foothill':'foothill expressway'}
for k,name in MAJOR.items():
    g=G[k]
    for l in ([g] if isinstance(g[0][0],(int,float)) else g):
        for a,b in zip(l,l[1:]): add(tuple(a),tuple(b),(name,None))
road=[i for i,r in enumerate(S) if (r[4] if len(r)>4 else 0) in (0,1)]
for i in road:
    p=pts(S[i])
    for a,b in zip(p,p[1:]): add(a,b,(norm(S[i][0]),i))
def nearest(p,skip,name=None,R=1):
    best=(1e9,None,None);cx,cy=int(p[0]//CELL),int(p[1]//CELL);seen=set()
    for gx in range(cx-R,cx+R+1):
        for gy in range(cy-R,cy+R+1):
            for a,b,t in grid.get((gx,gy),()):
                if t[1]==skip or (name is not None and t[0]!=name): continue
                d,q=near(p,a,b)
                if d<best[0]: best=(d,q,t)
    return best
def osm_path(name,E,other_name):
    "path along OSM ways called name, from the point nearest E to a node shared with other_name"
    adj=collections.defaultdict(list)
    for i in byname.get(name,()):
        nd=W[i][1]
        for a,b in zip(nd,nd[1:]): adj[a].append(b);adj[b].append(a)
    if not adj: return None
    s=min(adj,key=lambda x:math.dist(N[x],E))
    # nodes of one street are sparse on straights, so allow the start to be some way off along a segment
    off=min(near(E,N[a],N[b])[0] for a in adj for b in adj[a])
    if off>7: return None
    import heapq
    Q=[(math.dist(E,N[s]),s,[s])];done=set()
    while Q:
        c,x,path=heapq.heappop(Q)
        if x in done: continue
        done.add(x)
        if other_name in at[x]: return [N[y] for y in path]
        if c>70: return None
        for y in adj[x]:
            if y not in done: heapq.heappush(Q,(c+math.dist(N[x],N[y]),y,path+[y]))
    return None
def ends():
    for i in road:
        p=pts(S[i])
        for e in (0,-1): yield i,e,p[e]
stats=collections.Counter();log=[]
dang=[(i,e,p) for i,e,p in ends() if nearest(p,i)[0]>1.2]
stats['ends']=2*len(road);stats['loose before']=len(dang)
for i,e,E in dang:
    name=norm(S[i][0])
    # candidate streets close by
    cand={};cx,cy=int(E[0]//CELL),int(E[1]//CELL)
    for gx in (cx-1,cx,cx+1):
        for gy in (cy-1,cy,cy+1):
            for a,b,t in grid.get((gx,gy),()):
                if t[1]==i: continue
                d,q=near(E,a,b)
                if d<=30 and d<cand.get(t[0],(1e9,))[0]: cand[t[0]]=(d,q)
    new=None
    for other,(d,q) in sorted(cand.items(),key=lambda x:x[1][0]):
        if other==name:
            # a second piece of the same street: join if OSM runs through both
            if byname.get(name) and min((near(E,N[a],N[b])[0] for k in byname[name] for a,b in zip(W[k][1],W[k][1][1:])),default=99)<=6 and min(near(q,N[a],N[b])[0] for k in byname[name] for a,b in zip(W[k][1],W[k][1][1:]))<=6:
                new=[q];stats['same street rejoined']+=1;break
            continue
        path=osm_path(name,E,other)
        if path:
            J=path[-1];dj,q2,_=nearest(J,i,other)
            if dj<=12 and math.dist(E,q2)<=45:
                mid=[p for p in path[:-1] if math.dist(p,E)>2 and math.dist(p,q2)>2 and math.dist(p,q2)<math.dist(E,q2)]
                new=mid+[q2];stats['joined, junction on OSM']+=1;break
    if new is None:
        d,q,t=nearest(E,i)
        if d<=2.5: new=[q];stats['joined, gap under 13 m']+=1
    if new is None:
        d=nearest(E,i)[0]
        k='left: near miss, OSM shows no junction' if d<=12 else 'left: dead end'
        stats[k]+=1
        if d<=12: log.append((S[i][0],[round(v) for v in E],round(d)))
        continue
    flat=[round(v,1) for p in new for v in p]
    if e==0: S[i][3]=[round(v,1) for p in reversed(new) for v in p]+S[i][3]
    else: S[i][3]=S[i][3]+flat
stats['loose after']=sum(nearest(p,i)[0]>1.2 for i,e,p in ends())
json.dump(S,open('site/streets.json','w'),separators=(',',':'),ensure_ascii=False)
json.dump(log,open('wide/audit_left.json','w'))
print(dict(stats))
