import json,math,sys,statistics as st
from PIL import Image,ImageChops,ImageFilter
D=sys.argv[1]
K,T,M=map(float,sys.argv[2:5])
html=open(D+'/index.html').read()
geo=html[html.index('const GEO='):]
geo=json.JSONDecoder().raw_decode(geo[len('const GEO='):])[0]
def ll(la,lo):
    R=180/math.pi; m=lambda p:math.log(math.tan(math.pi/4+p/R/2))
    return ((lo+122.125)/.09*1521-76,(m(37.445)-m(la))/(m(37.445)-m(37.352))*1979-63)
def inside(x,y):
    c=False
    for ring in geo['city']:
        for (a,b),(d,e) in zip(ring,ring[1:]+ring[:1]):
            if (b>y)!=(e>y) and x<a+(y-b)*(d-a)/(e-b): c=not c
    return c
def segd(p,a,b):
    dx,dy=b[0]-a[0],b[1]-a[1]
    t=max(0,min(1,((p[0]-a[0])*dx+(p[1]-a[1])*dy)/(dx*dx+dy*dy or 1)))
    return math.hypot(p[0]-a[0]-t*dx,p[1]-a[1]-t*dy)
main=[s for k,v in geo['roads'].items() if k not in('rail','vta') for s in zip(v,v[1:])]
def samples(p,step=2):
    out=[]
    for a,b in zip(p,p[1:]):
        d=math.dist(a,b)
        if d==0: continue
        n=max(1,int(d/step)); nx,ny=-(b[1]-a[1])/d,(b[0]-a[0])/d
        for j in range(n):
            t=(j+.5)/n; out.append((a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t,nx,ny))
    return out
def load(y):
    L=Image.open(f'wide/{y}.png').convert('L')
    m=ImageChops.subtract(L.filter(ImageFilter.BoxBlur(5)),L).point(lambda v:255 if v>K else 0).tobytes()
    def ink(x,Y):
        X=int(x)+300; Y=int(Y)+960
        return 0<=X<1940 and 0<=Y<3172 and m[Y*1940+X]>0
    ink.year=y
    return ink
def score(ink,S,d):
    return sum(ink(x+nx*d,y+ny*d) for x,y,nx,ny in S)/len(S)
def seen(ink,S):
    best=max(score(ink,S,d) for d in (-4,-3,-2,-1,0,1,2,3,4))
    bg=st.median(score(ink,S,d) for d in (-16,-13,-10,-7,7,10,13,16))
    return best>=(max(T,.75) if ink.year==1899 else T) and best-bg>=M, best, bg
YEARS=[1899,1943,1953,1961,1973,1981,1991]
inks={y:load(y) for y in YEARS}
FIRST={1899:4,1943:8,1953:10,1961:11,1973:12,1981:13,1991:14}
ways=[]
MAJ={'secondary','primary','trunk','motorway'}
for e in json.load(open('wide/osm.json'))['elements']:
    t=e.get('tags',{}); h=t.get('highway')
    if e['type']!='way' or not h or 'name' not in t: continue
    p=[ll(q['lat'],q['lon']) for q in e['geometry']]
    S=samples(p)
    if not S or not any(-300<x<1640 and -960<y<2212 for x,y,_,_ in S): continue
    old=sum(0<=x<=1340 and -660<=y<=1912 for x,y,_,_ in S)>len(S)*.5
    if old and (h in MAJ or sum(min(segd((x,y),*q) for q in main)<5 for x,y,_,_ in S)>len(S)*.7): continue
    ways.append((t['name'],p,S,1 if h in MAJ else 0))
byname={}
for n,p,S,_ in ways: byname.setdefault(n,[]).append(S)
def date(S):
    hit={y:seen(inks[y],S)[0] for y in YEARS}
    for k,y in enumerate(YEARS):
        later=YEARS[k+1:]
        if hit[y] and (not later or sum(hit[z] for z in later)*2>=len(later)): return y
    return None
out=[];
namedate={n:date([s for S in L for s in S]) for n,L in byname.items()}
for n,p,S,maj in ways:
    y=date(S) if len(S)>=25 else namedate[n]
    y=y or namedate[n]
    flat=[]
    for q in p:
        r=[round(q[0]),round(q[1])]
        if flat[-2:]!=r: flat+=r
    out.append([n,FIRST[y] if y else 14,1 if y else 0,flat]+([1] if maj else []))
out.sort()
open('wide/streets.json','w').write('[\n'+',\n'.join(json.dumps(r,separators=(',',':')) for r in out)+'\n]\n')
from collections import Counter
print(len(out),'pieces',len(byname),'names')
print(sorted(Counter((r[1],r[2]) for r in out).items()))
for n in sys.argv[5:]:
    for nm,L in byname.items():
        if nm.startswith(n):
            S=[s for S in L for s in S]
            print(nm,namedate[nm],{y:tuple(round(v,2) for v in seen(inks[y],S)[1:]) for y in YEARS})
