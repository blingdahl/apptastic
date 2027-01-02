# Side streets dated to 1899 by matching the sheet before it was aligned: keep that date only where the
# street really lies on ink once aligned, else move it to the first later sheet that shows it.
import json,math
from PIL import Image,ImageFilter
S=json.load(open('site/streets.json'))
def ink(y):
    im=Image.open(f'wide/{y}.png').convert('RGB')
    m=Image.new('L',im.size);m.putdata([255 if (r+g+b<420 and b<r+25) else 0 for r,g,b in im.get_flattened_data()])
    return im.size,m.filter(ImageFilter.MaxFilter(7)).load()
I={y:ink(y) for y in (1899,1943,1953,1961,1991)}
def share(r,y):
    (W,H),px=I[y];ox,oy=(-26,32) if y==1899 else (0,0);p=r[3];h=a=0
    for k in range(0,len(p)-2,2):
        x0,y0,x1,y1=p[k:k+4];c=int(math.hypot(x1-x0,y1-y0)//3)+1
        for t in range(c):
            X=int(x0+(x1-x0)*t/c+300+ox);Y=int(y0+(y1-y0)*t/c+960+oy)
            if 0<=X<W and 0<=Y<H: a+=1;h+=px[X,Y]>0
    return h/max(1,a)
moved=[]
for r in S:
    if r[1]==4 and (len(r)<5 or r[4]==0) and share(r,1899)<.7:
        r[1]=next((i for y,i in ((1943,9),(1953,10),(1961,11)) if share(r,y)>=.7),12);moved.append((r[0],r[1]))
# the same for streets first dated to 1943, 1953 or 1961 that have little or no ink on that sheet
first={9:1943,10:1953,11:1961};late=[]
for r in S:
    y=first.get(r[1])
    if y and (len(r)<5 or r[4]==0) and share(r,y)<.4:
        r[1]=next((i for yy,i in ((1953,10),(1961,11)) if i>r[1] and share(r,yy)>=.6),12 if r[1]<12 else r[1]);late.append(r[0])
print('not on first sheet, moved later',len(late))
json.dump(S,open('site/streets.json','w'),separators=(',',':'),ensure_ascii=False)
print('redate99 moved',len(moved),sorted(set(moved)))
