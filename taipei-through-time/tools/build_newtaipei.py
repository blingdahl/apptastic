# Makes ../newtaipei.js: New Taipei's coast, rivers, hills, built-up land, boundaries, railways, roads and metro,
# from OpenStreetMap. Run: python3 tools/build_newtaipei.py <folder>
# The folder holds the Overpass answers osm_{adm,dist,coast,rivers,roads,rail,built,wood}.json (all "out geom").
# Everything inside the old Taipei sheet (BOX) is left to shapes.js, which was traced from the old maps.
import json,math,sys,os,collections
D=sys.argv[1];HERE=os.path.dirname(os.path.abspath(__file__))
U=9269.236
my=lambda la:math.degrees(math.log(math.tan(math.pi/4+math.radians(la)/2)))
def w(lon,lat):return ((lon-121.4556)*U,(my(25.1425)-my(lat))*U)
FRAME=(-1720,-1820,5330,4920);BOX=(0,0,1509,1760)
load=lambda k:json.load(open(f'{D}/osm_{k}.json'))['elements']
pts=lambda g:[w(q['lon'],q['lat']) for q in g]
rnd=lambda p:[[round(x),round(y)] for x,y in p]
def simplify(p,tol):
    if len(p)<3:return p
    keep=[False]*len(p);keep[0]=keep[-1]=True;st=[(0,len(p)-1)]
    while st:
        a,b=st.pop();(ax,ay),(bx,by)=p[a],p[b];dx,dy=bx-ax,by-ay;L=dx*dx+dy*dy;best=0;bj=0
        for j in range(a+1,b):
            t=max(0,min(1,((p[j][0]-ax)*dx+(p[j][1]-ay)*dy)/L)) if L else 0
            d=math.hypot(p[j][0]-ax-t*dx,p[j][1]-ay-t*dy)
            if d>best:best,bj=d,j
        if best>tol:keep[bj]=True;st+=[(a,bj),(bj,b)]
    return [q for q,k in zip(p,keep) if k]
def ring_simplify(r,tol):
    if r[0]==r[-1]:r=r[:-1]
    if len(r)<4:return r
    j=max(range(len(r)),key=lambda i:math.dist(r[0],r[i]))
    return simplify(r[:j+1],tol)[:-1]+simplify(r[j:]+[r[0]],tol)[:-1]
def join(segs):
    segs=[list(s) for s in segs if len(s)>1];out=[]
    while segs:
        c=segs.pop()
        while True:
            for i,s in enumerate(segs):
                if s[0]==c[-1]:c+=s[1:]
                elif s[-1]==c[-1]:c+=s[::-1][1:]
                elif s[-1]==c[0]:c=s[:-1]+c
                elif s[0]==c[0]:c=s[::-1][:-1]+c
                else:continue
                segs.pop(i);break
            else:break
        out.append(c)
    return out
def rings(e):
    if e['type']=='way':return [pts(e['geometry'])],[]
    o=join([pts(m['geometry']) for m in e.get('members',[]) if m.get('geometry') and m.get('role')!='inner'])
    i=join([pts(m['geometry']) for m in e.get('members',[]) if m.get('geometry') and m.get('role')=='inner'])
    return o,i
def area(r):return abs(sum(r[i-1][0]*r[i][1]-r[i][0]*r[i-1][1] for i in range(len(r))))/2
def centre(r):return (sum(q[0] for q in r)/len(r),sum(q[1] for q in r)/len(r))
def clip(r,box):
    x0,y0,x1,y1=box
    for ax,v,sg in((0,x0,1),(0,x1,-1),(1,y0,1),(1,y1,-1)):
        o=[]
        for i in range(len(r)):
            a,b=r[i-1],r[i];ia=(a[ax]-v)*sg>=0;ib=(b[ax]-v)*sg>=0
            if ia!=ib:
                t=(v-a[ax])/(b[ax]-a[ax]);o.append((a[0]+t*(b[0]-a[0]),a[1]+t*(b[1]-a[1])))
            if ib:o.append(b)
        r=o
        if not r:break
    return r
F=FRAME;B=BOX
OUTSIDE=[(F[0],F[1],F[2],B[1]),(F[0],B[3],F[2],F[3]),(F[0],B[1],B[0],B[3]),(B[2],B[1],F[2],B[3])]
def outside(r):return [c for c in (clip(r,b) for b in OUTSIDE) if len(c)>2]
def path(rs):return ''.join('M'+'L'.join(f'{round(x)} {round(y)}' for x,y in r)+'Z' for r in rs if len(r)>2)
def polys(els,tol,minarea,keep=lambda c:True,inner=True):
    out=[]
    for e in els:
        o,i=rings(e)
        for r in o+(i if inner else []):
            if len(r)<4 or area(r)<minarea or not keep(centre(r)):continue
            for c in outside(ring_simplify(r,tol)):out.append(c)
    return out
inbox=lambda p,b=BOX:b[0]<=p[0]<=b[2] and b[1]<=p[1]<=b[3]
# ---- boundaries
adm={e['tags']['name']:e for e in load('adm')}
def outer(name):return [ring_simplify(r,2.5) for r in sorted(rings(adm[name])[0],key=area,reverse=True) if area(r)>400]
ntc=outer('新北市');tpc=outer('臺北市')
# ---- sea: the main coastline enters the frame on the west and leaves at the bottom; close it round the north-east
chains=join([pts(e['geometry']) for e in load('coast')])
main=max(chains,key=len)
inf=lambda p:F[0]<=p[0]<=F[2] and F[1]<=p[1]<=F[3]
runs=[[]]
for j,p in enumerate(main):
    if inf(p):
        if not runs[-1] and j:runs[-1].append(main[j-1])
        runs[-1].append(p)
    elif runs[-1]:runs[-1].append(p);runs.append([])
run=max(runs,key=len)
if run[0][0]>run[-1][0]:run=run[::-1]
def onframe(a,b):
    # where a-b crosses the frame (a outside, b inside)
    t=0
    for ax,v,sg in((0,F[0],1),(0,F[2],-1),(1,F[1],1),(1,F[3],-1)):
        if (a[ax]-v)*sg<0:t=max(t,(v-a[ax])/(b[ax]-a[ax]))
    return (a[0]+t*(b[0]-a[0]),a[1]+t*(b[1]-a[1]))
run[0]=onframe(run[0],run[1]);run[-1]=onframe(run[-1],run[-2])
run=simplify(run,2)
sea=run+([(F[2],F[3])] if abs(run[-1][1]-F[3])<2 else [])+[(F[2],F[1])]+([(F[0],F[1])] if abs(run[0][0]-F[0])<2 else [])
sea=[sea]+[r for r in (ring_simplify(c,2) for c in chains if c is not main and c[0]==c[-1] and area(c)>300 and inf(c[0])) ]
print('coast ends',[tuple(map(round,run[0])),tuple(map(round,run[-1]))])
# ---- rivers, hills
river=polys([e for e in load('rivers') if e.get('tags',{}).get('natural')=='water' or e['type']=='relation'],1.5,150)
hills=polys(load('wood'),5,2500,inner=False)
# ---- built-up land: today's from the map; earlier periods are the parts of it near each old town
TOWNS={ # lat, lon, radius in km: before 1900, 1900-1940s, 1950s, 1960s, 1970s, 1980s
 'Tamsui':(25.1700,121.4400,.5,.7,.8,1.1,1.8,2.5),'Xinzhuang':(25.0360,121.4500,.5,.6,.8,1.5,3,4),
 'Banqiao':(25.0110,121.4590,.35,.6,1,1.8,3,4),'Sanxia':(24.9345,121.3700,.3,.5,.6,.8,1.4,2),
 'Yingge':(24.9545,121.3520,0,.5,.7,1,1.6,2.2),'Xindian':(24.9580,121.5380,.2,.4,.7,1.3,2.5,3.5),
 'Xizhi':(25.0680,121.6600,.3,.5,.6,.9,1.8,3),'Sanchong':(25.0630,121.4900,0,.4,1.4,2.2,3,3.5),
 'Yonghe':(25.0080,121.5150,0,0,1,1.5,2,2.5),'Zhonghe':(24.9990,121.4950,0,.3,.7,1.4,2.5,3.5),
 'Shulin':(24.9910,121.4200,0,.4,.6,1,1.8,2.5),'Ruifang':(25.1085,121.8060,0,.5,.6,.7,.9,1),
 'Jiufen':(25.1095,121.8443,0,.4,.4,.4,.4,.4),'Jinguashi':(25.1070,121.8590,0,.5,.5,.5,.5,.5),
 'Shenkeng':(25.0025,121.6160,.25,.35,.4,.5,.8,1.2),'Wugu':(25.0830,121.4380,0,.3,.4,.7,1.5,2.5),
 'Luzhou':(25.0850,121.4650,.2,.4,.6,1,1.8,2.5),'Tucheng':(24.9730,121.4440,0,.2,.4,.8,2,3),
 'Linkou':(25.0770,121.3920,0,.3,.4,.6,1,2),'Sanzhi':(25.2580,121.5000,0,.3,.3,.4,.6,.8),
 'Jinshan':(25.2220,121.6360,0,.3,.4,.5,.7,.9),
}
built=[]
for e in load('built'):
    o,_=rings(e)
    for r in o:
        if len(r)>3 and area(r)>=120:built.append((centre(r),ring_simplify(r,3)))
km=U/(111.32*math.cos(math.radians(25)))  # map units in one kilometre
def town_rings(col):
    got=[]
    for n,(la,lo,*rad) in TOWNS.items():
        R=rad[col]*km
        if not R:continue
        c=w(lo,la)
        if col<2:  # too early for today's footprint: a small rough outline
            got.append([(c[0]+R*(1+.18*math.sin(3*a+len(n)))*math.cos(a),c[1]+R*(1+.18*math.cos(2*a+len(n)))*math.sin(a)) for a in (i*math.pi/6 for i in range(12))])
    if col>=2:
        cs=[(w(lo,la),rad[col]*km) for la,lo,*rad in TOWNS.values() if rad[col]]
        got=[r for c,r in built if any(math.dist(c,t)<=R for t,R in cs)]
    return got
URB=[path([c for r in town_rings(col) for c in outside(r)]) for col in range(6)]
URB.append(path([c for _,r in built for c in outside(r)]))
# which column each of the 18 periods uses
COL=[0,0,0,0,0, 1,1,1,1,1, 2,3,4,5,6,6,6,6]
# the 1700s have fewer towns
early=path([c for n in('Xinzhuang','Shenkeng','Luzhou') for la,lo,*rad in[TOWNS[n]] for c0 in[w(lo,la)] for c in outside([(c0[0]+rad[0]*km*math.cos(i*math.pi/6),c0[1]+rad[0]*km*math.sin(i*math.pi/6)) for i in range(12)])])
URB7=[early]+[URB[c] for c in COL[1:]]
# ---- railways, metro and main roads as named shapes
roads={};groups=collections.defaultdict(list)
def add(group,ways,tol=2):
    for c in join(ways):
        # keep the parts outside the old sheet
        cur=[]
        for p in c+[None]:
            if p and inf(p) and not inbox(p):cur.append(p);continue
            if len(cur)>1:
                s=rnd(simplify(cur,tol))
                if sum(map(math.dist,s,s[1:]))>25:
                    k=f'{group}_{len(groups[group])}';roads[k]=s;groups[group].append(k)
            cur=[]
rail=load('rail')
def named(*names,rw=None):
    return [pts(e['geometry']) for e in rail if any(e['tags'].get('name','').startswith(n) for n in names) and (rw is None or e['tags'].get('railway') in rw)]
# one of the two tracks is enough: drop a way that runs beside one already taken
def thin(ways,gap=9):
    got=[];cells=set();out=[]
    for s in sorted(ways,key=lambda s:-sum(map(math.dist,s,s[1:]))):
        dense=[(a[0]+(b[0]-a[0])*t/8,a[1]+(b[1]-a[1])*t/8) for a,b in zip(s,s[1:]) for t in range(9)]
        near=sum(any((int(p[0]//gap)+i,int(p[1]//gap)+j) in cells for i in(-1,0,1) for j in(-1,0,1)) for p in dense)
        if near<.7*len(dense):out.append(s);cells|={(int(p[0]//gap),int(p[1]//gap)) for p in dense}
    return out
for g,n in [('nt_west',('縱貫線',)),('nt_yilan',('宜蘭線','台鐵東部幹線')),('nt_pingxi',('平溪線',)),('nt_shenao',('深澳線',)),('nt_hsr',('台灣高速鐵路','高速鐵路')),
    ('nt_red',('捷運淡水信義線',)),('nt_blue',('捷運板南線','板南線')),('nt_orange',('捷運中和新蘆線',)),('nt_green',('捷運松山新店線',)),('nt_yellow',('捷運環狀線',)),
    ('nt_airport',('桃園機場捷運',)),('nt_danhai',('淡海輕軌',)),('nt_ankeng',('安坑輕軌',)),('nt_sanying',('捷運三鶯線',))]:
    add(g,thin(named(*n)))
rd=load('roads')
def ref(r,hw):return [pts(e['geometry']) for e in rd if r in e['tags'].get('ref','').split(';') and e['tags'].get('highway') in hw]
for g,r,hw in [('nt_f1','1',('motorway',)),('nt_f3','3',('motorway',)),('nt_f5','5',('motorway',)),('nt_p2','2',('trunk','primary')),('nt_p3','3',('trunk','primary')),('nt_p9','9',('trunk','primary')),('nt_p1','1',('trunk','primary'))]:
    add(g,thin(ref(r,hw),14),3)
# ---- districts
PY=dict(zip('淡水區 三芝區 石門區 金山區 萬里區 汐止區 深坑區 瑞芳區 平溪區 雙溪區 石碇區 貢寮區 新店區 中和區 板橋區 永和區 土城區 烏來區 樹林區 三峽區 三重區 蘆洲區 五股區 八里區 新莊區 林口區 泰山區 鶯歌區 坪林區'.split(),
 'Tamsui Sanzhi Shimen Jinshan Wanli Xizhi Shenkeng Ruifang Pingxi Shuangxi Shiding Gongliao Xindian Zhonghe Banqiao Yonghe Tucheng Wulai Shulin Sanxia Sanchong Luzhou Wugu Bali Xinzhuang Linkou Taishan Yingge Pinglin'.split()))
hoods=[]
def incent(r):
    # a point well inside the ring, for the name
    xs=[q[0] for q in r];ys=[q[1] for q in r];best=None
    def inside(p):
        c=False
        for i in range(len(r)):
            a,b=r[i-1],r[i]
            if (a[1]>p[1])!=(b[1]>p[1]) and p[0]<a[0]+(p[1]-a[1])*(b[0]-a[0])/(b[1]-a[1]):c=not c
        return c
    for i in range(1,24):
        for j in range(1,24):
            p=(min(xs)+(max(xs)-min(xs))*i/24,min(ys)+(max(ys)-min(ys))*j/24)
            if inside(p):
                d=min(math.dist(p,q) for q in r)
                if not best or d>best[0]:best=(d,p)
    return best[1]
for e in load('dist'):
    zh=e['tags']['name'];r=max(rings(e)[0],key=area);s=rnd(ring_simplify(r,6))
    hoods.append([PY[zh],zh,s,[round(v) for v in incent(s)]])
assert len(hoods)==29
out=dict(frame=list(FRAME),roads=roads,groups=groups,sea=path(sea),river=path(river),hills=path(hills),urban=URB7,ntc=[rnd(r) for r in ntc],tpc=[rnd(r) for r in tpc],districts=hoods)
js=('// New Taipei shapes, made by tools/build_newtaipei.py from OpenStreetMap (ODbL). They join the shapes in shapes.js.\n'
'const NT='+json.dumps(out,separators=(',',':'),ensure_ascii=False)+';\n'
"Object.assign(GEO.roads,NT.roads,{tp_city:GEO.city[0]});\n"
"GEO.land=GEO.landOf.map((l,i)=>{const a=GEO.land[l];return{...a,sea:NT.sea,river:a.river+NT.river,hills:a.hills+NT.hills,urban:a.urban+NT.urban[i]}});\n"
"GEO.landOf=GEO.land.map((a,i)=>i);GEO.share=GEO.landOf.map((a,i)=>GEO.share[i]);\n"
"GEO.city=NT.ntc;\n")
# shares were stored per period already
js=js.replace("GEO.share=GEO.landOf.map((a,i)=>GEO.share[i]);","")
open(os.path.join(HERE,'..','newtaipei.js'),'w').write(js)
print(len(js)//1024,'KB;',{g:len(v) for g,v in groups.items()})
print({k:len(out[k])//1024 for k in('sea','river','hills')},[len(u)//1024 for u in URB7])
