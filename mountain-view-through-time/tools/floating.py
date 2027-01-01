# A side street can't appear before it connects to something: date floating pieces to when they first reach the network.
import json,math,collections
S=json.load(open('site/streets.json'));REAL=len(S)
h=open('site/index.html').read();G=json.JSONDecoder().raw_decode(h[h.index('const GEO=')+10:])[0]['roads']
A=[]
for key,f,t,line in json.load(open('wide/anchors.json')):
    if key in ('castro','evelyn','evelyn_e'): line=G[key]
    A.append((f,t,[tuple(p) for p in line]))
road=[i for i,s in enumerate(S) if (len(s)<5 or s[4] in (0,1))]
pts={i:list(zip(S[i][3][::2],S[i][3][1::2])) for i in road}
for k,(f,t,l) in enumerate(A): pts[REAL+k]=l
alld=list(pts)
C=12;grid=collections.defaultdict(set)
for i in alld:
    for a,b in zip(pts[i],pts[i][1:]):
        for gx in range(int((min(a[0],b[0])-2)//C),int((max(a[0],b[0])+2)//C)+1):
            for gy in range(int((min(a[1],b[1])-2)//C),int((max(a[1],b[1])+2)//C)+1): grid[gx,gy].add((i,a,b))
def dist(p,a,b):
    dx,dy=b[0]-a[0],b[1]-a[1];t=max(0,min(1,((p[0]-a[0])*dx+(p[1]-a[1])*dy)/(dx*dx+dy*dy or 1)))
    return math.hypot(p[0]-a[0]-t*dx,p[1]-a[1]-t*dy)
adj=collections.defaultdict(set)
for i in alld:
    for p in pts[i]:
        for j,a,b in grid[int(p[0]//C),int(p[1]//C)]:
            if j!=i and dist(p,a,b)<=1.8: adj[i].add(j);adj[j].add(i)
length={i:sum(math.dist(a,b) for a,b in zip(pts[i],pts[i][1:])) for i in alld}
def alive(i,P):
    if i>=REAL: f,t,_=A[i-REAL];return f<=P<=t
    return S[i][1]<=P and (len(S[i])<6 or S[i][5]>=P)
join={}
for P in range(18):
    act={i for i in alld if alive(i,P)};seen=set()
    for i in act:
        if i in seen: continue
        st=[i];seen.add(i);ms=[i]
        while st:
            for b in adj[st.pop()]:
                if b in act and b not in seen: seen.add(b);st.append(b);ms.append(b)
        if any(m>=REAL for m in ms) or sum(length[m] for m in ms)>600:
            for m in ms: join.setdefault(m,P)
moved=collections.Counter();never=0;big=[]
for i in road:
    if len(S[i])>5: continue
    j=join.get(i)
    if j is None: never+=1
    elif j>S[i][1]:
        moved[S[i][1]]+=1;big.append((round(length[i]),S[i][0],S[i][1],j));S[i][1]=j;S[i][2]=2
json.dump(S,open('site/streets.json','w'),separators=(',',':'),ensure_ascii=False)
print('floating pieces re-dated',sum(moved.values()),'by old period',dict(sorted(moved.items())),'never connect',never)
print('longest',sorted(big,reverse=True)[:12])
print([(S[i][0],S[i][1]) for i in road if S[i][0] in ('Sonia Way','Yosemite Avenue')])
