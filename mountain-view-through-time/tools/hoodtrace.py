# Cut neighborhood outlines from the guide map's fill colours, so neighbours never overlap.
import json,collections,re
from PIL import Image,ImageDraw,ImageFilter,ImageChops
src=open('wide/hoods.py').read()
H=eval(src[src.index('H=[')+2:src.index('\n]\n',src.index('H=['))+2])
im=Image.open('wide/hoodmap.png').convert('RGB');W,Ht=im.size;px=im.load()
def poly(o):
    m=Image.new('1',(W,Ht));ImageDraw.Draw(m).polygon([tuple(map(float,p.split(','))) for p in o.split()],fill=1);return m
def comps(mask):
    a=mask.load();x0,y0,x1,y1=mask.getbbox() or (0,0,0,0);seen=set();out=[]
    for y in range(y0,y1):
        for x in range(x0,x1):
            if a[x,y] and (x,y) not in seen:
                st=[(x,y)];seen.add((x,y));c=[]
                while st:
                    u,v=st.pop();c.append((u,v))
                    for n in ((u+1,v),(u-1,v),(u,v+1),(u,v-1)):
                        if 0<=n[0]<W and 0<=n[1]<Ht and n not in seen and a[n]: seen.add(n);st.append(n)
                out.append(set(c))
    return out
def boundary(cells):
    start=min(cells,key=lambda p:(p[1],p[0]));D=[(1,0),(1,1),(0,1),(-1,1),(-1,0),(-1,-1),(0,-1),(1,-1)]
    p=start;d=6;out=[p]
    for _ in range(20000):
        for k in range(8):
            nd=(d+6+k)%8;q=(p[0]+D[nd][0],p[1]+D[nd][1])
            if q in cells: p=q;d=nd;break
        if p==start: break
        out.append(p)
    return out
def dp(P,e):
    if len(P)<3: return P
    (ax,ay),(bx,by)=P[0],P[-1];L=((bx-ax)**2+(by-ay)**2)**.5 or 1
    d=[abs((bx-ax)*(ay-y)-(ax-x)*(by-ay))/L if L>1 else ((x-ax)**2+(y-ay)**2)**.5 for x,y in P]
    i=max(range(len(P)),key=d.__getitem__)
    return dp(P[:i+1],e)[:-1]+dp(P[i:],e) if d[i]>e else [P[0],P[-1]]
claimed=set();OUT={}
subs={'Springer Meadows','Eastern Varsity Park'}
for name,o,*_ in sorted(H,key=lambda r:r[0] not in subs):
    inside=poly(o);cnt=collections.Counter()
    ip=inside.load();x0,y0,x1,y1=inside.getbbox()
    for y in range(y0,y1):
        for x in range(x0,x1):
            if ip[x,y]:
                r,g,b=px[x,y]
                if max(r,g,b)-min(r,g,b)>18 and max(r,g,b)>170 and not (abs(r-233)<6 and abs(g-221)<6 and abs(b-205)<8): cnt[r//6,g//6,b//6]+=1
    k=cnt.most_common(1)[0][0];col=tuple(v*6+3 for v in k)
    diff=ImageChops.difference(im,Image.new('RGB',im.size,col)).split()
    mx=ImageChops.lighter(ImageChops.lighter(diff[0],diff[1]),diff[2])
    mask=mx.point(lambda v:255 if v<=7 else 0)
    limit=poly(o).convert('L').point(lambda v:255 if v else 0).filter(ImageFilter.MaxFilter(25))
    mask=ImageChops.multiply(mask,limit).filter(ImageFilter.MaxFilter(13)).filter(ImageFilter.MinFilter(13))
    cs=comps(mask.convert('1'))
    big=max(map(len,cs));cells=set().union(*[c for c in cs if len(c)>=max(150,big*.12)])-claimed
    m=Image.new('1',(W,Ht));mp=m.load()
    for c in cells: mp[c]=1
    best=max(comps(m),key=len)
    b=boundary(best);half=len(b)//2
    s=dp(b[:half+1],2.5)[:-1]+dp(b[half:]+b[:1],2.5)[:-1]
    claimed|=best;OUT[name]=' '.join('%d,%d'%p for p in s)
    print(name,len(s),'pts',len(best))
json.dump(OUT,open('wide/hoodshapes.json','w'))
chk=im.convert('RGBA');ov=Image.new('RGBA',im.size,(0,0,0,0));d=ImageDraw.Draw(ov)
for n,o in OUT.items():
    P=[tuple(map(int,p.split(','))) for p in o.split()];d.line(P+P[:1],fill=(0,0,0,255),width=3)
Image.alpha_composite(chk,ov).crop((405,180,1465,1335)).save('wide/hoodtrace.png')
