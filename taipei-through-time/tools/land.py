from geo import *
wA,wB,wC=[cv2.imread(f'out/w{k}.png',0) for k in'ABC']
o=cv2.imread('out/osm.png').astype(int);b,g,r=o[...,0],o[...,1],o[...,2];cov=np.load('out/covosm.npy')>0
near=lambda R,G,B,t:(abs(r-R)<t)&(abs(g-G)<t)&(abs(b-B)<t)
forest=(near(173,209,158,13)|near(157,202,138,10)).astype(np.float32)
D=cv2.GaussianBlur(forest,(0,0),7);hills=((D>.42)*255).astype(np.uint8)
def keepbig(m,a):
    n,l,s,_=cv2.connectedComponentsWithStats(m);k=np.zeros_like(m)
    for i in range(1,n):
        if s[i,4]>=a:k[l==i]=255
    return k
def fillholes(m,a):return 255-keepbig(255-m,a)
hills=fillholes(keepbig(hills,2500),2500)
hills[(~cov)&(np.indices(cov.shape)[1]>1300)]=255
hills=cv2.GaussianBlur(hills,(0,0),4);hills=((hills>127)*255).astype(np.uint8)
def dens(y,s,lim,hill=True):
    a=cv2.imread(f'out/{y}.png',0).astype(np.float32);bg=cv2.GaussianBlur(cv2.dilate(a,np.ones((9,9))),(0,0),25)
    d=np.clip((bg-a)/np.maximum(bg,1),0,1);return cv2.GaussianBlur(d,(0,0),s)
def fin(m,a=350,h=700,s=3,water=wA):
    m=m.astype(np.uint8)*255;m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((7,7),np.uint8));m=fillholes(keepbig(m,a),h)
    m=cv2.GaussianBlur(m,(0,0),s);m=((m>127)*255).astype(np.uint8);m[(hills>0)|(water>0)]=0;return keepbig(m,a*.6)
d21=dens('1921',4,0);d66=dens('1966',4,0)
print('pct21',np.percentile(d21,[50,80,90,95]),'pct66',np.percentile(d66,[50,80,90,95]))
L=cv2.imread('out/1945.png');hsv=cv2.cvtColor(L,cv2.COLOR_BGR2HSV)
for n,(x,y) in dict(city=(560,830),field=(900,1000),river=(470,850),east=(640,900),w=(430,1010)).items():print(n,L[y-3:y+3,x-3:x+3].mean((0,1)))
t=cv2.imread('out/1974.png',0).astype(np.float32);hp=abs(t-cv2.GaussianBlur(t,(0,0),2));tx=cv2.GaussianBlur(hp,(0,0),6)
print('tx',np.percentile(tx,[30,50,70,85,95]))
np.savez('out/d.npz',d21=d21,d66=d66,tx=tx);cv2.imwrite('out/hills.png',hills)
v=lambda m,k:np.clip(m*k,0,255).astype(np.uint8)
cv2.imwrite('c6.jpg',cv2.resize(np.hstack([hills,v(d21,700),v(d66,500),v(tx,12)]),None,fx=.3,fy=.3,interpolation=cv2.INTER_AREA))
