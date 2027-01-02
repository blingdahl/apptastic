# Built-up land for the 1950s and the 1980s, picked out from the 1955 and 1989 topographic maps
# (Academia Sinica tiles TM25K_1955 and TM25K_1989, CC BY-NC), and added to shapes.js as two new land sets.
#
# The maps were not downloaded. They were seen in this app's own Survey map view, in a browser window
# 1920x992 CSS px (screenshots 0.795x), with every layer but the old map switched off, and saved as screenshots.
# Each view was lined up with the drawn map by matching the drawn rivers (view v1, IoU 0.95) and by the
# engine's own zoom step (1.5x about the map centre) for v2. Screen pixel = s*unit + (ox, oy):
#   v1: s=0.66 ox=204 oy=-309   (two zoom-ins from the opening view)
#   v2: s=0.44 ox=335 oy=-96    (one zoom-out from v1)
# Usage: python3 land_live.py WORKDIR   (WORKDIR holds cap/v1_tm1955.jpg, cap/v2_tm1955.jpg, cap/v1_tm1989.jpg, cap/v2_tm1989.jpg)
import sys,os,re,json,subprocess,numpy as np,cv2
WD=sys.argv[1];HERE=os.path.dirname(os.path.abspath(__file__));SH=os.path.join(HERE,'..','shapes.js')
V={'v1':(0.66,204,-309),'v2':(0.44,335,-96)};W,H=1509,1760
src=open(SH,encoding='utf8').read();head,body=src.split('const GEO=',1);G=json.loads(body.rstrip().rstrip(';'))
def polys(d):return [np.array(list(map(float,re.findall(r'-?[\d.]+',s)))).reshape(-1,2) for s in re.findall(r'M([^MZ]*)Z?',d) if len(re.findall(r'-?[\d.]+',s))>=6]
def raster(d):
    m=np.zeros((H,W),np.uint8)
    for p in polys(d):
        t=np.zeros_like(m);cv2.fillPoly(t,[np.int32(np.round(p*4))],1,shift=2);m^=t
    return m
def shot(name,v,pick):
    im=cv2.imread(os.path.join(WD,'cap',name+'.jpg')).astype(int);b,g,r=im[...,0],im[...,1],im[...,2]
    m=pick(r,g,b).astype(np.float32);m[660:]=-1;m[:,1195:]=-1;m[570:612,900:1195]=-1;m[5:55,5:195]=-1  # map edge, credit line, title box
    s,ox,oy=V[v];return cv2.warpAffine(m,np.float32([[s,0,ox],[0,s,oy]]),(W,H),flags=cv2.WARP_INVERSE_MAP|cv2.INTER_LINEAR,borderValue=-1)
def both(y,pick):
    a=shot(f'v1_tm{y}','v1',pick);b=shot(f'v2_tm{y}','v2',pick);m=np.where(a>=0,a,b);return np.clip(m,0,1),m>=0
def blobs(u,minarea,hole=0):
    n,l,st,_=cv2.connectedComponentsWithStats(u);k=np.zeros_like(u)
    for i in range(1,n):
        if st[i,4]>=minarea:k[l==i]=1
    if hole:
        n,l,st,_=cv2.connectedComponentsWithStats((1-k).astype(np.uint8))
        for i in range(1,n):
            if st[i,4]<hole:k[l==i]=1
    return k
# 1955: building blocks are printed solid red. Thin red lines are roads, so they are opened away.
m,_=both(1955,lambda r,g,b:(r>170)&(r-g>90)&(r-b>70))
op=cv2.morphologyEx((m>.5).astype(np.uint8),cv2.MORPH_OPEN,np.ones((4,4),np.uint8))
u55=blobs((cv2.GaussianBlur(op.astype(np.float32),(0,0),6)>.22).astype(np.uint8),120)
# 1989: built-up land is tinted pink; red roads are opened away.
m,_=both(1989,lambda r,g,b:(r>175)&(r-g>35)&(r-b>45))
op=cv2.morphologyEx((m>.5).astype(np.uint8),cv2.MORPH_OPEN,np.ones((9,9),np.uint8))
u=(cv2.GaussianBlur(op.astype(np.float32),(0,0),5)>.45).astype(np.uint8)
u89=blobs(cv2.morphologyEx(u,cv2.MORPH_CLOSE,np.ones((7,7),np.uint8)),150,400)
def path(mask):
    cs,_=cv2.findContours(mask.astype(np.uint8),cv2.RETR_CCOMP,cv2.CHAIN_APPROX_SIMPLE);out=[]
    for c in cs:
        if cv2.contourArea(c)<20:continue
        a=cv2.approxPolyDP(c,1.2,True)[:,0]
        if len(a)>=3:out.append('M'+'L'.join(f'{x} {y}' for x,y in a)+'Z')
    return ''.join(out)
def newset(base,add):
    L=dict(G['land'][base]);old=raster(L['urban']);keep=np.ones((H,W),bool)
    for k in('hills','river','airport','park'):
        if L.get(k):keep&=raster(L[k])==0
    urb=((old>0)|((add>0)&keep)).astype(np.uint8)
    urb=cv2.morphologyEx(urb,cv2.MORPH_CLOSE,np.ones((3,3),np.uint8))
    L['urban']=path(urb);return L,urb
# share of each land type inside today's city, as tools/build_geo.py measures it
city=np.array(G['city'][0]);cm=cv2.fillPoly(np.zeros((H,W),np.uint8),[np.int32(city)],255)>0
def share(L,urb):
    lab=np.zeros((H,W),np.uint8);lab[raster(L['hills'])>0]=1;lab[urb>0]=2
    if L.get('park'):lab[raster(L['park'])>0]=5
    if L.get('airport'):lab[raster(L['airport'])>0]=4
    lab[raster(L['river'])>0]=3;n=cm.sum()
    return {k:round(100*float((lab[cm]==i).sum())/n,1) for i,k in enumerate(['farm','hills','urban','river','airport','park'])}
if len(G['land'])!=10:sys.exit('shapes.js already has the new land sets')
for period,base,add in((10,5,u55),(13,8,u89)):
    L,urb=newset(base,add);G['land'].append(L);G['landOf'][period]=len(G['land'])-1;G['share'][period]=share(L,urb)
    print(period,G['share'][period])
open(SH,'w',encoding='utf8').write(head+'const GEO='+json.dumps(G,ensure_ascii=False,separators=(',',':'))+';\n')
