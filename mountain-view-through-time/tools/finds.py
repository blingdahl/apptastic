# Later finds: Unitary Plan tunnel, the first Whisman school, the amphitheatre and the stage line. Run by click.py after poi.py.
import json,re
SOURCES={
 'upwtw':('Unitary Plan Wind Tunnel (Wikipedia)','https://en.wikipedia.org/wiki/Unitary_Plan_Wind_Tunnel_(Mountain_View,_California)','Test sections, aircraft tested, landmark listing.'),
 'upwtn':('History of the Unitary Plan Wind Tunnel (NASA Ames)','https://www.nasa.gov/nasa-ames-unitary-plan-wind-tunnel/nasa-ames-unitary-plan-wind-tunnel-history/','Construction dates.'),
 'ampw':('Shoreline Amphitheatre (Wikipedia, December 2026)','https://en.wikipedia.org/wiki/Shoreline_Amphitheatre','Construction, first season, repairs.'),
 'w1891':('Whisman School, 1891 (Mountain View Public Library)','https://archive.org/details/cmv_000720','Photo.'),
 'w1915':('Whisman School (Mountain View Public Library)','https://archive.org/details/cmv_000719','Built 1912, burned 1928.'),
}
s=open('site/index.html').read()
def rep(a,b):
    global s
    assert s.count(a)==1,a
    s=s.replace(a,b)
rep('const SRC=[\n','const SRC=[\n'+''.join(json.dumps([k,*v],ensure_ascii=False)+',\n' for k,v in SOURCES.items()))
rep(' Nearby, the Unitary Plan tunnels were built from 1951 to 1956.','')
NEW=[
 "{id:'unitary',n:'Unitary Plan Wind Tunnel',at:ll(37.416917,-122.060475),f:10,t:17,c:'air',b:'D',w:"+json.dumps('Paid for by the Unitary Plan Act of 1949 and built from about 1951 to 1956. Three test sections (11 by 11 feet for near the speed of sound, 9 by 7 and 8 by 7 feet for up to Mach 3.5) share four 65,000-horsepower motors, so only one runs at a time. Boeing airliners, the DC-8, DC-9 and DC-10, the C-5A, B-1 and F-111, and crewed spacecraft including the Space Shuttle were tested here. It became a National Historic Landmark in 1985. The 8 by 7 foot section is now inactive.',ensure_ascii=False)+",r:['upwtw','upwtn']},",
 "{id:'whis',n:'First Whisman School',at:[700,560],f:4,t:7,c:'town',b:'A',w:"+json.dumps('A one-room school for all eight grades, on land on Stierlin Road that Henry Rengstorff deeded to the Whisman School District in 1870, according to a local history post. It was named for John Whisman, the stagecoach operator. A later building went up in 1912 and burned in 1928. The position is estimated from an 1876 county map.',ensure_ascii=False)+",r:['w1891','w1915','mvtl'],ph:[['Whisman School, 1891','https://archive.org/details/cmv_000720','Public domain. Mountain View Public Library','cmv_000720'],['The 1912 school, about 1915. It burned in 1928','https://archive.org/details/cmv_000719','Public domain. Mountain View Public Library','cmv_000719']]},"]
rep('const MARKS=[','const MARKS=[\n'+'\n'.join(NEW))
rep('const PICDIM={','const PICDIM={"cmv_000720":[767,618],"cmv_000719":[767,540],')
def mark(i,text,extra,replace=False):
    global s
    m=re.search(r"\{id:['\"]%s['\"],[^\n]*?w:(['\"])((?:\\.|(?!\1).)*)\1,r:\[([^\]]*)\]"%i,s,re.S)
    assert m,i
    old=m.group(2).replace("\\'","'")
    new=text if replace else old+text
    r=m.group(3)+''.join(",'%s'"%x for x in extra)
    s=s[:m.start(1)]+json.dumps(new,ensure_ascii=False)+',r:['+r+']'+s[m.end(0):]
mark('amp','Built in 1985–86 by the city with promoter Bill Graham on part of a city landfill, under what was then the largest tent of its kind in the country. It opened on June 29, 1986, with Julio Iglesias, after Roseanne Barr; the planned Grateful Dead opening was cancelled. The first season brought garbage smells and small methane fires, and gas recovery systems were added in 1987. The tent tore to tatters in April 1987 and was repaired in time for the season. The Grateful Dead played here from 1987 to 1995. In February 1998 an El Niño storm stopped the pumps and filled the bowl more than 15 feet deep.',['ampw'],True)
rep("  else if(!found){why=","  else if(found===2){why='How this piece was read from the survey sheets did not fit the streets around it, so its date is inferred from when it connects to them.';b='A'}\n  else if(!found){why=")
mark('stage',' John W. Whisman ran the first stagecoach line between San Francisco and San Jose from early autumn 1849, and a historical marker marks the site of Whisman’s home and stopping place.',[])
open('site/index.html','w').write(s)
# Major roads whose drawn line stops just short of the road they meet.
s=open('site/index.html').read()
a=s.index('const GEO=')+len('const GEO=')
GEO,used=json.JSONDecoder().raw_decode(s[a:])
def lines(k):
    g=GEO['roads'][k]; return [g] if isinstance(g[0][0],(int,float)) else g
def hit(p,prev,target):
    # where the road, carried straight on, meets the target; else the nearest point on it
    dx,dy=p[0]-prev[0],p[1]-prev[1]; n=(dx*dx+dy*dy)**.5 or 1; dx,dy=dx/n,dy/n
    best=None; near=(1e9,None)
    for l in lines(target):
        for (x1,y1),(x2,y2) in zip(l,l[1:]):
            ex,ey=x2-x1,y2-y1; den=dx*ey-dy*ex
            if den:
                t=((x1-p[0])*ey-(y1-p[1])*ex)/den; u=((x1-p[0])*dy-(y1-p[1])*dx)/den
                if 0<=t<=24 and 0<=u<=1 and (best is None or t<best[0]): best=(t,[round(p[0]+dx*t,1),round(p[1]+dy*t,1)])
            v=max(0,min(1,((p[0]-x1)*ex+(p[1]-y1)*ey)/(ex*ex+ey*ey or 1))); q=[round(x1+v*ex,1),round(y1+v*ey,1)]
            d=((p[0]-q[0])**2+(p[1]-q[1])**2)**.5
            if d<near[0]: near=(d,q)
    return best[1] if best else (near[1] if near[0]<=17 else None)
JOIN=[('castro',-1,'ecr'),('castro',0,'central'),('stierlin_s',-1,'central'),('shoreline_s',-1,'ecr'),('grant',0,'ecr'),('rengstorff_s',-1,'ecr'),('springer',0,'ecr'),('whisman',-1,'evelyn'),('sanantonio_s',0,'alma'),('calderon',0,'evelyn'),('calderon',-1,[[729,1255.5],[727,1258],[726,1260],[724,1262],[722,1264]])]
done=0
for k,end,to in JOIN:
    l=lines(k)[0 if end==0 else -1]
    add=to if isinstance(to,list) else [hit(l[end],l[1 if end==0 else -2],to)]
    if add[0] is None: print('no join',k,to); continue
    if end==0: l[0:0]=add[::-1]
    else: l.extend(add)
    done+=1
s=s[:a]+json.dumps(GEO,separators=(',',':'))+s[a+used:]
open('site/index.html','w').write(s)
print(done,'major road ends joined')
