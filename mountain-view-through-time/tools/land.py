import json,re
from collections import Counter,defaultdict
from PIL import Image,ImageChops,ImageFilter,ImageDraw
html=open('site/index.html').read()
i=html.index('GEO=')+4
geo,end=json.JSONDecoder().raw_decode(html[i:])
SHEET=[1899,1899,1899,1943,1953,1961,1973,1981,1991,1991,1991]
KEEP=['urban','orchard','marsh','ponds','bay']
GW,GH,C=485,793,4
def mask(d):
    m=Image.new('1',(1940,3172),0)
    for ring in d.split('Z'):
        n=[float(v) for v in re.findall(r'-?\d+(?:\.\d+)?',ring)]
        if len(n)<6: continue
        r=Image.new('1',(1940,3172),0)
        ImageDraw.Draw(r).polygon([(n[k]+300,n[k+1]+960) for k in range(0,len(n),2)],fill=1)
        m=ImageChops.logical_xor(m,r)
    return m.convert('L')
cache={}
def feats(y):
    if y not in cache:
        im=Image.open(f'wide/{y}.png').convert('RGB')
        b=im.filter(ImageFilter.BoxBlur(5))
        L=im.convert('L'); tex=ImageChops.difference(L,L.filter(ImageFilter.BoxBlur(5))).filter(ImageFilter.BoxBlur(5))
        bp,tp=b.load(),tex.load()
        F=[]
        for gy in range(GH):
            for gx in range(GW):
                x,yy=gx*C+2,gy*C+2
                r,g,bl=bp[x,yy]; F.append((r//10,g//10,bl//10,tp[x,yy]//8))
        cache[y]=F
    return cache[y]
def inold(gx,gy): return 75<=gx<410 and 75<=gy<718
def trace(grid):
    E=defaultdict(list)
    for (x,y) in grid:
        if (x,y-1) not in grid: E[(x,y)].append((x+1,y))
        if (x+1,y) not in grid: E[(x+1,y)].append((x+1,y+1))
        if (x,y+1) not in grid: E[(x+1,y+1)].append((x,y+1))
        if (x-1,y) not in grid: E[(x,y+1)].append((x,y))
    out=''
    while E:
        start=next(iter(E)); p=start; ring=[p]
        while True:
            q=E[p].pop()
            if not E[p]: del E[p]
            p=q
            if p==start: break
            ring.append(p)
        pts=[b for a,b,c in zip([ring[-1]]+ring[:-1],ring,ring[1:]+[ring[0]]) if (b[0]-a[0])*(c[1]-b[1])!=(b[1]-a[1])*(c[0]-b[0])]
        out+='M'+'L'.join(f'{x*C-300} {y*C-960}' for x,y in pts)+'Z'
    return out
res=[]
for n,land in enumerate(geo['land']):
    F=feats(SHEET[n])
    lab=[None]*(GW*GH)
    for cls,d in land.items():
        px=mask(d).load(); c='urban' if cls=='office' else cls if cls in KEEP else None
        for gy in range(75,718):
            for gx in range(75,410):
                if px[gx*C+2,gy*C+2]: lab[gy*GW+gx]=c or 'none'
    votes=defaultdict(Counter)
    for gy in range(75,718):
        for gx in range(75,410):
            k=gy*GW+gx; votes[F[k]][lab[k] or 'none']+=1
    table={f:v.most_common(1)[0][0] for f,v in votes.items()}
    pred={}
    for gy in range(GH):
        for gx in range(GW):
            if inold(gx,gy): continue
            f=F[gy*GW+gx]; c=table.get(f)
            if c is None:
                near=Counter()
                for dr in (-1,0,1):
                    for dg in (-1,0,1):
                        for db in (-1,0,1):
                            v=votes.get((f[0]+dr,f[1]+dg,f[2]+db,f[3]))
                            if v: near+=v
                c=near.most_common(1)[0][0] if near else 'none'
            pred[(gx,gy)]=c
    sm={}
    for (x,y),c in pred.items():
        v=Counter(pred.get((x+a,y+b)) for a in range(-2,3) for b in range(-2,3)); v.pop(None,None)
        sm[(x,y)]=v.most_common(1)[0][0]
    add={}
    for cls in KEEP:
        cells={p for p,c in sm.items() if c==cls}
        seen=set(); good=set()
        for p in cells:
            if p in seen: continue
            comp=[p]; seen.add(p)
            for q in comp:
                for r in ((q[0]+1,q[1]),(q[0]-1,q[1]),(q[0],q[1]+1),(q[0],q[1]-1)):
                    if r in cells and r not in seen: seen.add(r); comp.append(r)
            if len(comp)>=20: good.update(comp)
        if good and (cls in land or (cls=='urban' and 'office' in land)): add[cls]=trace(good)
    res.append(add)
    # preview
    col={'urban':(241,173,134),'orchard':(141,192,99),'marsh':(125,183,203),'ponds':(196,220,236),'bay':(168,210,232)}
    pv=Image.new('RGB',(1940,3172),(239,227,176)); dr=Image.new('RGB',(1,1))
    for src in (land,add):
        for cls,d in src.items():
            if cls in col or cls=='office': pv.paste(col.get(cls,(183,155,208)),(0,0),mask(d))
    ImageDraw.Draw(pv).rectangle((300,300,1640,2872),outline=(0,0,0),width=4)
    pv.resize((243,397)).save(f'wide/land{n}.png')
    print(n,SHEET[n],{k:len(v) for k,v in add.items()},flush=True)
json.dump(res,open('wide/land.json','w'),separators=(',',':'))
s=Image.new('RGB',(243*6,397*2),'white')
for n in range(11): s.paste(Image.open(f'wide/land{n}.png'),(243*(n%6),397*(n//6)))
s.save('wide/landsheet.png')
