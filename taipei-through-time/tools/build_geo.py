from geo import *
import heapq
L=json.load(open('out/land.json'));R=json.load(open('out/routes.json'));U=np.load('out/U.npz');G=R['G']
# ---- metro: one line per stretch, walked along the real track from station to station
net=json.load(open('../../taiwan-mrt-3d/data/network.json'))
def route(lid,a,b):
    tr=R['mrt'][lid];key={};pts=[];adj={}
    def nid(p):
        q=(round(p[0]/1.6),round(p[1]/1.6))
        for dx in(-1,0,1):
            for dy in(-1,0,1):
                j=key.get((q[0]+dx,q[1]+dy))
                if j is not None and math.hypot(pts[j][0]-p[0],pts[j][1]-p[1])<1.7:return j
        key[q]=len(pts);pts.append(p);return len(pts)-1
    for t in tr:
        ids=[nid(p) for p in t]
        for m,n in zip(ids,ids[1:]):
            d=math.hypot(pts[m][0]-pts[n][0],pts[m][1]-pts[n][1]);adj.setdefault(m,[]).append((n,d));adj.setdefault(n,[]).append((m,d))
    near=lambda p:min(range(len(pts)),key=lambda j:math.hypot(pts[j][0]-p[0],pts[j][1]-p[1]))
    s,e=near(a),near(b);D={s:0};prev={};h=[(0,s)]
    while h:
        d,x=heapq.heappop(h)
        if x==e:break
        if d>D[x]:continue
        for y,c in adj.get(x,[]):
            if d+c<D.get(y,1e9):D[y]=d+c;prev[y]=x;heapq.heappush(h,(d+c,y))
    if e not in D:return None
    o=[e]
    while o[-1]!=s:o.append(prev[o[-1]])
    return [pts[j] for j in o[::-1]]
def st(lid,name):
    for n,zh,x,y,c in R['st'][lid]:
        if n==name or c==name:return [x,y]
    raise KeyError((lid,name))
def line(k,lid,*names):
    P=[st(lid,n) for n in names];o=[]
    for a,b in zip(P,P[1:]):
        q=route(lid,a,b)
        if q is None:print('no track',k,a,b);q=[a,b]
        o+=q if not o else q[1:]
    a=cv2.approxPolyDP(np.float32(o).reshape(-1,1,2),.8,False)[:,0];a=[[round(float(x),1),round(float(y),1)] for x,y in a]
    # clip to the frame
    runs=[[]]
    for p in a:
        if -40<p[0]<W+40 and -40<p[1]<H+40:runs[-1].append(p)
        elif runs[-1]:runs.append([])
    G[k]=max(runs,key=len);print(k,len(G[k]),round(sum(map(math.dist,G[k],G[k][1:]))))
line('br1','br','BR12','BR09','BR05','BR01');line('br2','br','BR12','BR13','BR15','BR19','BR24')
line('r1','r','R25','R22','R16','R11','R10','R08');line('r1b','r','R22','R22A');line('r2','r','R08','R05','Taipei 101/World Trade Center','R03')
try:line('r3','r','R03','Guangci/Fengtian Temple')
except KeyError as e:print(e)
line('g0','g','G12','G11','G10');line('g1','g','G10','G09','G05','Dapinglin');line('g2','g','G12','G14','G16','G19')
line('o1','o','O05','O04','Jingan','O01');line('o2','o','O05','O07','O09','O11','O12');line('o2a','o','O12','O50','O54');line('o2b','o','O12','O13','O17','O18')
line('bl1','bl','BL10','BL12','BL16','BL18');line('bl2','bl','BL18','BL21');line('bl3','bl','BL21','BL22','BL23');line('bl4','bl','BL10','Banqiao')
line('y1','y','Dapinglin','Jingan','Banqiao','New Taipei Industrial Park');line('a1','a','Taipei Main Station','New Taipei Industrial Park')
# ---- rail under ground today
G['rail_under']=[G['rail_kl'][j] for j in range(len(G['rail_kl']))]
G['runway']=[[780,744.5],[1018,754.5]]
# ---- city limit today, traced from the boundary line on OpenStreetMap; closed outside the sheet
city=[[178,-60],[178,13],[157,35],[122,72],[107,97],[90,122],[82,150],[84,187],[72,192],[60,196],[35,201],[40,225],[55,260],[45,278],[33,300],[27,330],[25,365],[40,385],[65,402],[100,417],[150,418],[205,413],[228,424],[282,446],[320,476],[338,497],[380,535],[410,556],[430,597],[448,640],[468,700],[475,750],[476,800],[462,850],[440,890],[400,930],[340,975],[300,1025],[276,1060],[264,1091],[272,1164],[300,1254],[309,1327],[364,1360],[427,1318],[482,1254],[545,1236],[609,1273],[664,1345],[692,1358],[712,1380],[717,1400],[728,1427],[712,1445],[715,1475],[735,1510],[750,1520],[757,1545],[762,1575],[802,1580],[815,1602],[830,1626],[865,1623],[884,1600],[894,1592],[900,1640],[905,1664],[918,1692],[928,1712],[937,1740],[940,1820],[1400,1820],[1350,1640],[1330,1600],[1328,1530],[1335,1485],[1318,1410],[1320,1305],[1365,1297],[1430,1240],[1462,1262],[1490,1257],[1509,1262],[1570,1200],[1570,1060],[1509,1000],[1490,965],[1488,942],[1509,922],[1540,860],[1509,775],[1505,600],[1480,388],[1455,388],[1430,380],[1420,372],[1372,300],[1372,172],[1390,157],[1415,95],[1430,20],[1430,-60]]
air=[[740+x/3.5,690+y/3.5] for x,y in [(105,135),(520,125),(620,165),(1060,195),(1060,240),(950,290),(930,385),(690,410),(600,420),(480,420),(460,360),(380,345),(290,290),(240,255),(105,210)]]
air=[[round(x),round(y)] for x,y in air]
# ---- land by period
U2={k:U[k] for k in U.files};wat={k:cv2.imread(f'out/w{k}.png',0) for k in 'ABC'}
steps=[('A','a',0,0),('A','b',0,0),('A','c',0,0),('A','d',0,0),('A','e',0,0),('A','f',1,0),('A','g',1,0),('B','g',1,0),('B','h',1,0),('C','i',1,1)]
#       1700s  1800-50s 60-70s | 1880s 1890s | 00s 10s | 20s 30s | 40s | 50s | 60s | 70s 80s | 90s+
landOf=[0,1,1,2,2,3,3,4,4,5,6,7,8,8,9,9,9,9]
hl=U2['hills'];cm=cv2.fillPoly(np.zeros((H,W),np.uint8),[np.int32(city)],255)>0
am=cv2.fillPoly(np.zeros((H,W),np.uint8),[np.int32(air)],255)>0;pk=cv2.imread('out/park.png',0)
land=[];share=[]
for a,b,c,d in steps:
    q={'hills':L['hills'],'urban':L['urban'][b],'river':L['river'][a]}
    if c:q['airport']='M'+'L'.join(f'{x} {y}' for x,y in air)+'Z'
    if d:q['park']=L['park']
    land.append(q)
    lab=np.zeros((H,W),np.uint8);lab[hl>0]=1;lab[U2[b]>0]=2
    if d:lab[pk>0]=5
    if c:lab[am]=4
    lab[wat[a]>0]=3;n=cm.sum();share.append({k:round(100*float((lab[cm]==i).sum())/n,1) for i,k in enumerate(['farm','hills','urban','river','airport','park'])})
for s in share:print(s)
json.dump(dict(roads=G,land=land,landOf=landOf,share=[share[i] for i in landOf],city=[city],stations=R['st']),open('out/geo.json','w'),separators=(',',':'))
print(os.path.getsize('out/geo.json') if 'os' in globals() else '')
# ---- survey sheets: paper colour in the gaps
for y in(1904,1921,1945,1966,1974):
    a=cv2.imread(f'out/{y}.png');c=np.load(f'out/cov{y}.npy')>0;c=cv2.erode(c.astype(np.uint8),np.ones((5,5)))>0
    if y==1945:
        m=np.zeros((H,W),bool);m[500:1192,332:1214]=True;c&=m
    a[~c]=(222,236,240) if y!=1974 else (225,225,225)
    cv2.imwrite(f'out/s{y}.png',a)
cv2.imwrite('c13.jpg',cv2.resize(np.hstack([cv2.imread(f'out/s{y}.png') for y in(1904,1921,1945,1966,1974)]),None,fx=.22,fy=.22,interpolation=cv2.INTER_AREA))
json.dump([{k:float(v) for k,v in s.items()} for s in share],open('out/share.json','w'))
