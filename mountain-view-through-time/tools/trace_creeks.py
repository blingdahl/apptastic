# Trace creek lines off the survey sheets by following the blue ink. Sheet pixel = map (x+300, y+960).
import json
from PIL import Image,ImageDraw
def blue(p): r,g,b=p; return b-r>22 and g-r>8
def track(year,seeds,name):
    im=Image.open('wide/%s.png'%year).convert('RGB');px=im.load()
    out=[]
    for (x0,y0),(x1,y1) in zip(seeds,seeds[1:]):
        prev=x0
        for y in range(y0,y1,5):
            guess=x0+(x1-x0)*(y-y0)/(y1-y0)
            xs=[x for x in range(int(guess)-22,int(guess)+23) if any(blue(px[x,yy]) for yy in (y-1,y,y+1))]
            if xs:
                runs=[[xs[0]]]
                for x in xs[1:]:
                    (runs[-1].append(x) if x-runs[-1][-1]<=2 else runs.append([x]))
                best=min(runs,key=lambda r:abs(sum(r)/len(r)-(prev*0.6+guess*0.4)))
                cx=sum(best)/len(best)
                if abs(cx-prev)<=16: prev=cx
                else: prev=prev+(guess-prev)*0.3
            else: prev=prev+(guess-prev)*0.5
            out.append((prev,y))
    out.append(seeds[-1])
    return out
