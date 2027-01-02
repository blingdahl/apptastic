import os
from geo import *
paper={1904:(246,246,246),1921:(222,236,240),1945:(222,236,240),1966:(198,226,240),1974:(200,200,200)}
core={1904:('04c',(239.1,844.5,996.1,1202.0),1312),1921:('21c',(239.1,834.5,996.1,1192.0),1294),1945:('45c',(240.1,835.5,997.1,1193.0),1354)}
S={}
for y in paper:
    a=cv2.imread(f'out/{y}.png');c=cv2.erode((np.load(f'out/cov{y}.npy')>0).astype(np.uint8),np.ones((5,5)))>0
    if y==1974:
        c[1570:,:312]=False;c[:,:26]&=False
    wh=(a.min(2)>=252) if y in(1966,1974) else np.zeros((H,W),bool)
    if y in(1966,1974):
        m=cv2.morphologyEx(wh.astype(np.uint8),cv2.MORPH_OPEN,np.ones((21,21)));c&=~(cv2.dilate(m,np.ones((9,9)))>0)
    a[~c]=paper[y];S[y]=a
z=2
def up(a):return cv2.resize(a,(W*z,H*z),interpolation=cv2.INTER_CUBIC)
B={y:up(S[y]) for y in S}
for y,(f,(x0,y0,x1,y1),lx) in core.items():
    im=cv2.imread(f'raw/{f}.jpg');hh,ww=im.shape[:2];m=np.zeros((hh,ww),np.uint8);m[59:774,0:1514]=1
    m[55:125,0:44]=0;m[55:158,lx-6:]=0;m[(686 if y==1921 else 700):,1298:]=0
    M=np.float32([[(x1-x0)*z/1514,0,x0*z],[0,(y1-y0)*z/715,y0*z-59*(y1-y0)*z/715]])
    wi=cv2.warpAffine(im,M,(W*z,H*z),flags=cv2.INTER_AREA);wm=cv2.warpAffine(m,M,(W*z,H*z),flags=cv2.INTER_NEAREST)>0
    wm=cv2.erode(wm.astype(np.uint8),np.ones((5,5)))>0
    if y==1945:pass
    B[y][wm]=wi[wm]
# 1945: the sheet itself over a faded 1921 survey
f=cv2.addWeighted(B[1921],.42,np.full_like(B[1921],(236,242,244)),.58,0);m=np.zeros((H*z,W*z),bool);m[616*z:1186*z,344*z:1204*z]=True
f[m]=B[1945][m];B[1945]=f
for y in B:
    im=B[y] if y in core else cv2.resize(B[y],(int(W*1.5),int(H*1.5)),interpolation=cv2.INTER_AREA) if 0 else S[y]
    cv2.imwrite(f'pub/survey-{y}.webp',im,[cv2.IMWRITE_WEBP_QUALITY,{1904:42,1921:52,1945:55,1966:72,1974:70}[y]]);print(y,im.shape,os.path.getsize(f'pub/survey-{y}.webp')//1024,'KB')
cv2.imwrite('c13.jpg',np.hstack([cv2.resize(S[y],None,fx=.25,fy=.25,interpolation=3) for y in(1904,1966,1974)]+[cv2.resize(B[1945],None,fx=.125,fy=.125,interpolation=3)]))
cv2.imwrite('c14.jpg',B[1945][1600:2420,700:1900])
