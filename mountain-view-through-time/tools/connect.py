# A street needs a way in: back-date short later pieces that join cut-off streets to the road network.
import json,math,heapq,collections
S=json.load(open('site/streets.json'))
REAL=len(S)
for key,f,t,line in json.load(open('wide/anchors.json')):
    S.append(['@'+key,f,1,[v for p in line for v in p],1]+([t] if t<17 else []))
road=[i for i,s in enumerate(S) if (len(s)<5 or s[4] in (0,1))]
anchor=set(range(REAL,len(S)))
pts={i:list(zip(S[i][3][::2],S[i][3][1::2])) for i in road}
length={i:sum(math.dist(a,b) for a,b in zip(pts[i],pts[i][1:])) for i in road}
G=12; grid=collections.defaultdict(set)
for i in road:
    for (x1,y1),(x2,y2) in zip(pts[i],pts[i][1:]):
        for gx in range(int((min(x1,x2)-2)//G),int((max(x1,x2)+2)//G)+1):
            for gy in range(int((min(y1,y2)-2)//G),int((max(y1,y2)+2)//G)+1): grid[gx,gy].add((i,x1,y1,x2,y2))
adj=collections.defaultdict(set)
for i in road:
    for px,py in (pts[i] if len(pts[i])<3 else [pts[i][0],pts[i][-1]]+pts[i][1:-1]):
        for j,x1,y1,x2,y2 in grid[int(px//G),int(py//G)]:
            if j==i: continue
            dx,dy=x2-x1,y2-y1; t=max(0,min(1,((px-x1)*dx+(py-y1)*dy)/(dx*dx+dy*dy or 1)))
            if math.hypot(px-x1-t*dx,py-y1-t*dy)<=1.8: adj[i].add(j); adj[j].add(i)
# A short street that was cut off when it supposedly appeared is a false map match: date it when it first joins.
def components(P):
    act={i for i in road if S[i][1]<=P and (len(S[i])<6 or S[i][5]>=P)}
    comp={}
    for i in act:
        if i in comp: continue
        comp[i]=i; st=[i]
        while st:
            a=st.pop()
            for b in adj[a]:
                if b in act and b not in comp: comp[b]=i; st.append(b)
    members=collections.defaultdict(list)
    for i,c in comp.items(): members[c].append(i)
    return comp,members
def ismain(ms): return any(i in anchor for i in ms) or sum(length[i] for i in ms)>600
joins={}
for P in range(0,18):
    comp,members=components(P)
    for ms in members.values():
        if ismain(ms):
            for i in ms: joins.setdefault(i,P)
orig={i:S[i][1] for i in road}
later={}
for P in range(0,17):
    comp,members=components(P)
    for ms in members.values():
        if ismain(ms) or sum(length[i] for i in ms)>=60: continue
        for i in ms:
            if i not in anchor and orig[i]==P and joins.get(i,P)>P and len(S[i])<6: later[i]=joins[i]
for i,P in later.items(): S[i][1]=P; S[i][2]=2
print(len(later),'short cut-off pieces dated later')
changed={}
def alive(i,P): return S[i][1]<=P and (len(S[i])<6 or S[i][5]>=P)
def lower(i,P):
    if S[i][1]>P: changed.setdefault(i,S[i][1]); S[i][1]=P; S[i][2]=2
for P in range(1,17):
    for rnd in range(2):
        act={i for i in road if alive(i,P)}
        comp={}
        for i in act:
            if i in comp: continue
            comp[i]=i; st=[i]
            while st:
                a=st.pop()
                for b in adj[a]:
                    if b in act and b not in comp: comp[b]=i; st.append(b)
        size=collections.Counter(); major=set()
        for i,c in comp.items():
            size[c]+=length[i]
            if i in anchor: major.add(c)
        main={c for c in size if c in major or size[c]>600}
        islands=collections.defaultdict(list)
        for i,c in comp.items():
            if c not in main: islands[c].append(i)
        for c,ms in islands.items():
            dist={i:0 for i in ms}; prev={}; q=[(0,i) for i in ms]; heapq.heapify(q)
            while q:
                d,a=heapq.heappop(q)
                if d>dist[a]: continue
                if a in comp and comp[a] in main:
                    while a in prev:
                        a=prev[a]
                        if a not in act: lower(a,P)
                    break
                for b in adj[a]:
                    if b not in act and (len(S[b])>5 or b in anchor): continue
                    nd=d+(0 if b in act else length[b])
                    if nd<=80 and nd<dist.get(b,1e9): dist[b]=nd; prev[b]=a; heapq.heappush(q,(nd,b))
        # short stubs of the same street that reach another road
        act={i for i in road if alive(i,P)}
        for i in road:
            if i in anchor or i in act or len(S[i])>5 or length[i]>25: continue
            n=[j for j in adj[i] if j in act]
            same=[j for j in n if S[j][0]==S[i][0]]
            other=[j for j in n if S[j][0]!=S[i][0] and j not in {k for s in same for k in adj[s]}]
            if same and other: lower(i,P)
json.dump(S[:REAL],open('site/streets.json','w'),separators=(',',':'),ensure_ascii=False)
print(len(changed),'pieces back-dated')
for i,s in enumerate(S):
    if s[0] in ('Martens Avenue','Petie Way','Camille Court','Barcelona Court','Alexander Court'): print(' ',s[0],s[1],s[3][:2],s[3][-2:])
# Side-street ends that stop just short of a major road are extended onto it.
def near(p,a,b):
    dx,dy=b[0]-a[0],b[1]-a[1]; t=max(0,min(1,((p[0]-a[0])*dx+(p[1]-a[1])*dy)/(dx*dx+dy*dy or 1)))
    q=(a[0]+t*dx,a[1]+t*dy); return math.dist(p,q),q
main_segs=[(a,b) for i in anchor for a,b in zip(pts[i],pts[i][1:])]
snapped=0
for i in road:
    if i in anchor or (len(S[i])>4 and S[i][4]==1): continue
    for end in (0,-1):
        p=pts[i][end]
        if any(j not in anchor and any(near(p,a,b)[0]<=1.8 for a,b in zip(pts[j],pts[j][1:])) for j in adj[i]): continue
        d,q=min((near(p,a,b) for a,b in main_segs),key=lambda x:x[0])
        if 0.8<d<=6:
            v=[round(q[0]),round(q[1])]
            S[i][3]=v+S[i][3] if end==0 else S[i][3]+v
            pts[i]=list(zip(S[i][3][::2],S[i][3][1::2])); snapped+=1
json.dump(S[:REAL],open('site/streets.json','w'),separators=(',',':'),ensure_ascii=False)
print(snapped,'ends joined to major roads')
for P in (10,13,17):
    for name,data in (('before',json.load(open('wide/streets.preconnect.json'))),('after',S[:REAL])):
        keep=S[:REAL]; S[:REAL]=data
        comp,members=components(P)
        print(P,name,'cut-off pieces:',sum(len(m) for m in members.values() if not ismain(m)))
        S[:REAL]=keep
