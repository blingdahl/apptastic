# Move the misdrawn Castro Street and Evelyn Avenue onto their real lines, and tell the Weilheimer story. Run by click.py last.
import json,math
def m(la): return math.log(math.tan(math.pi/4+math.radians(la)/2))
O=json.load(open('wide/osm.json'))['elements']
N={e['id']:((e['lon']+122.125)/.09*1521-76,(m(37.445)-m(e['lat']))/(m(37.445)-m(37.352))*1979-63) for e in O if e['type']=='node'}
def segs(*names): return [(N[a],N[b]) for e in O if e['type']=='way' and e.get('tags',{}).get('name') in names for a,b in zip(e['nodes'],e['nodes'][1:])]
def proj(p,a,b):
    dx,dy=b[0]-a[0],b[1]-a[1];L=dx*dx+dy*dy
    t=0 if not L else max(0,min(1,((p[0]-a[0])*dx+(p[1]-a[1])*dy)/L))
    return (a[0]+t*dx,a[1]+t*dy)
s=open('site/index.html').read()
a=s.index('const GEO=')+10;G,n=json.JSONDecoder().raw_decode(s[a:])
for key,names in (('castro',('Castro Street',)),('evelyn',('West Evelyn Avenue','East Evelyn Avenue','Evelyn Avenue')),('evelyn_e',('West Evelyn Avenue','East Evelyn Avenue','Evelyn Avenue'))):
    S=segs(*names);g=G['roads'][key];out=[]
    for p,q in zip(g,g[1:]):
        k=max(1,int(math.dist(p,q)//12))
        for t in range(k+(q is g[-1])):
            x=(p[0]+(q[0]-p[0])*t/k,p[1]+(q[1]-p[1])*t/k)
            c=min((proj(x,*sg) for sg in S),key=lambda c:math.dist(c,x))
            v=[round(c[0],1),round(c[1],1)] if math.dist(c,x)<30 else [round(x[0],1),round(x[1],1)]
            if not out or math.dist(out[-1],v)>2: out.append(v)
    G['roads'][key]=out
s=s[:a]+json.dumps(G,separators=(',',':'),ensure_ascii=False)+s[a+n:]
def near(key,p): return min((proj(p,x,y) for x,y in zip(G['roads'][key],G['roads'][key][1:])),key=lambda c:math.dist(c,p))
def rep(a,b):
    global s
    assert s.count(a)==1,a[:60]
    s=s.replace(a,b)
# pins that had been placed against the old lines
for i,key in (('townhall','castro'),('minton','evelyn'),('ferry','evelyn')):
    j=s.index("{id:'%s'"%i);k=s.index('at:[',j);e=s.index(']',k)
    x,y=map(float,s[k+4:e].split(','));c=near(key,(x,y));off=(-6,0) if i=='townhall' else (0,0)
    s=s[:k+4]+'%d,%d'%(round(c[0]+off[0]),round(c[1]+off[1]))+s[e:]
j=s.index('id:"weil"');k=s.index('w:"',j)+3;e=s.index('",r:[',k)
s=s[:k]+"The Weilheimer brothers ran a general store in Old Mountain View on El Camino Real in the stagecoach days of the 1850s. When the railroad opened in 1864 and the town shifted, the family set up on Castro Street. This building at 124 Castro Street dates from 1874 and still stands. It is the business that moved; no record was found of the building itself being relocated."+s[e:]
s=s[:j]+s[j:].replace('r:["hreg"]','r:["hreg","weilh"]',1)
rep('const MARKS=[',"const MARKS=[\n{id:'weil1',n:'Weilheimer store, first site',at:[790,1312],f:2,t:3,c:'town',b:'A',w:"+json.dumps('The Weilheimer brothers’ general store served Old Mountain View on El Camino Real in the 1850s. The business moved to Castro Street after the railroad opened in 1864. The exact spot here was not found, so the pin marks the old town.')+",r:['weilh'],ph:[]},")
rep('const SRC=[\n','const SRC=[\n'+json.dumps(['weilh','Historic Mountain View: Weilheimer History (Livable Mountain View, 2018)','https://www.livablemv.com/2018/08/12/historic-mountain-view-weilheimer-history/','The family’s stores.'],ensure_ascii=False)+',\n')
# two tunnels at one research centre: name both pins for what they are
rep("n:'Unitary Plan Wind Tunnel'","n:'Ames: Unitary Plan tunnel'")
rep("n:'Ames wind tunnels'","n:'Ames: 40×80 and 80×120 tunnel'")
rep("part of the Ames wind tunnels marked nearby.","separate from the 40×80 and 80×120 tunnel marked nearby.")
rep("The Unitary Plan Wind Tunnel, which has its own pin, is one of these Ames tunnel complexes, not a separate facility from Ames.","This is one tunnel complex at Ames. The Unitary Plan tunnel, pinned nearby, is another.")
# Civic Center story
j=s.index("{id:'civic'");k=s.index("w:'",j);e=s.index("',r:[",k)
s=s[:k]+"w:"+json.dumps("Opened on Castro Street in 1991: a four-storey complex holding a new City Hall and the 600-seat Mountain View Center for the Performing Arts, designed by the San Francisco firm of William Turnbull. The city decided in the late 1980s to give part of the new complex to the arts, and the centre was dedicated in January 1991. It has three stages, and the city reports over 170,000 visitors a year. TheatreWorks and Peninsula Youth Theatre are among the companies that perform there, and the musical Memphis, later a Tony winner, was first performed here. It shares a plaza with the public library. Pioneer Park behind it was the town’s first cemetery. The park’s rock garden was a gift from the sister city of Iwata to mark the new City Hall. The town hall of 1909, which has its own pin, served until 1959. Where the city offices sat between then and 1991 was not found. In 2026 the city asked firms to bid on remodelling City Hall and the arts centre, including accessibility and building systems, with construction aimed for late 2027. No contract award was found.",ensure_ascii=False)+s[e+1:]
s=s[:j]+s[j:].replace("r:['mvha','wmv']","r:['mvha','wmv','mvcpa','ccremodel']",1)
rep('const SRC=[\n','const SRC=[\n'+json.dumps(['ccremodel','Civic Center Remodels, Project 27-35 (CLEATUS bid listing)','https://www.cleat.ai/government/contracts/civic-center-remodels-project-27-35-5i96','A third-party copy of the city’s request for proposals.'],ensure_ascii=False)+',\n'+json.dumps(['mvcpa','MVCPA History (Mountain View Center for the Performing Arts)','https://www.mvcpa.com/visit/about-mvcpa/mvcpa-history','The centre’s own account.'],ensure_ascii=False)+',\n')
open('site/index.html','w').write(s)
print('roadfix done')
