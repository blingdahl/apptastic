from geo import *
exec(open('land.py').read().split("d21=dens(")[0])
z=np.load('out/d.npz');d21,d66=z['d21'],z['d66']
forest=(near(173,209,158,16)|near(157,202,138,12)|near(200,215,171,10)).astype(np.float32)
D=cv2.GaussianBlur(forest,(0,0),11);hills=((D>.36)*255).astype(np.uint8)
hills=fillholes(keepbig(hills,5000),6000)
Y,X=np.indices((H,W))
P=lambda *q:cv2.fillPoly(np.zeros((H,W),np.uint8),[np.int32(k) for k in q],255)>0
hills[(~cov)&(X>1300)]=255
hills[P([(300,1000),(520,1000),(520,1120),(300,1120)])]=0    # Huajiang wetland is not a hill
hills[(wA>0)|(wC>0)]=0
hills=cv2.GaussianBlur(hills,(0,0),5);hills=((hills>127)*255).astype(np.uint8)
pw=lambda *l:[w(b_,a_) for a_,b_ in l]
NG,EG,SG,LS=w(121.5112,25.0477),w(121.51768,25.03902),w(121.51502,25.03513),w(121.50809,25.03691)
print('gates',NG,EG,SG,LS)
wall=[(504,964),(598,990),(568,1103),(478,1088)]
T04=dict(bangka=[(408,988),(440,976),(468,948),(482,978),(488,1002),(480,1045),(466,1092),(440,1085),(400,1078),(380,1070),(394,1046)],
dadao=[(496,765),(516,765),(522,800),(545,830),(563,850),(567,890),(552,905),(560,930),(546,946),(520,932),(498,922),(489,922),(487,880),(491,830)],
walled=wall,dalong=[(520,680),(560,684),(556,716),(540,732),(521,722),(514,700)],shilin=[(626,518),(662,528),(656,552),(630,546)],
xikou=[(1090,928),(1150,924),(1156,942),(1096,946)],jingmei=[(794,1538),(806,1538),(806,1578),(794,1576)],
beitou=[(412,58),(436,54),(442,92),(418,98)],guandu=[(64,234),(86,238),(82,270),(64,266)])
S=lambda *n:P(*[T04[k] for k in n])
south=P([(478,1088),(568,1103),(600,1074),(692,1112),(680,1152),(636,1142),(560,1118),(500,1135),(482,1118)])
u={}
u['a']=S('bangka','dalong','shilin','xikou')
u['b']=S('bangka','dalong','shilin','xikou','dadao','jingmei','beitou','guandu')
u['c']=u['b']|S('walled')
u['d']=u['c']|south
core=P([(440,620),(640,640),(700,800),(700,960),(760,1000),(740,1180),(560,1240),(380,1160),(360,1040)])
c21=cv2.erode(np.load('out/cov1921.npy'),np.ones((25,25)))>0
u['e']=(((d21>.34)&core)|(d21>.47))&c21|u['d']
u['f']=None
L=cv2.imread('out/1945.png').astype(int);c45=np.load('out/cov1945.npy')>0
lum=L.sum(2);sheet=P([(336,615),(1210,615),(1210,1188),(336,1188)])
tint=(abs(L[...,2]-194)<16)&(abs(L[...,1]-189)<15)&(abs(L[...,0]-175)<14)
tt=cv2.GaussianBlur((tint|(lum<330)).astype(np.float32),(0,0),4)>.5
u['f']=(tt&sheet&P([(332,560),(700,560),(1000,760),(1214,900),(1214,960),(1100,1100),(900,1192),(332,1192)]))|u['d']
a66=np.load('out/cov1966.npy')>0;notn=(Y>75)&(cv2.erode(np.load('out/cov1966.npy'),np.ones((15,15)))>0)
flat=~(hills>0)
u['g']=((d66>.235)&flat&notn&a66&~P([(960,1150),(1510,760),(1510,1760),(780,1760),(780,1400),(820,1290),(1040,1230)]))|u['d']|P([(780,1400),(830,1290),(850,1420),(820,1560),(780,1560)])
farm74=P([(90,40),(300,40),(405,100),(405,250),(395,310),(90,330)],[(60,300),(330,330),(390,470),(350,500),(60,400)],[(400,250),(520,250),(600,400),(600,455),(420,455)],[(985,560),(1510,560),(1510,930),(1100,930),(1090,800)],[(1130,1000),(1510,930),(1510,1100),(1200,1100)],[(0,420),(300,480),(420,680),(440,780),(250,900),(0,900)])
g9=cv2.morphologyEx((u['g']*255).astype(np.uint8),cv2.MORPH_CLOSE,cv2.getStructuringElement(2,(61,61)))>0
inner=P([(430,620),(660,690),(880,820),(1060,900),(1060,1000),(1000,1160),(820,1290),(560,1260),(330,1180),(330,1060)])
u['h']=((g9|inner)&~farm74)|u['g']|P([(640,300),(760,300),(780,480),(680,620),(650,560),(610,400)],[(860,1560),(1100,1540),(1180,1480),(1200,1560),(1100,1640),(900,1640)],[(1180,600),(1290,600),(1290,680),(1180,690)],[(440,20),(520,20),(480,120),(440,200),(410,120)])
sat=np.max(np.stack([r,g,b]),0)-np.min(np.stack([r,g,b]),0);green=(g>r+6)&(g>b+4);field=near(238,240,213,10)|near(242,239,233,5)
bt=(~green)&(~field)&(~(wC>0))&(hills==0)
u['i']=(cv2.GaussianBlur(bt.astype(np.float32),(0,0),9)>.6)&cov&~P([(90,100),(395,90),(395,300),(90,330)],[(70,310),(330,330),(360,430),(340,480),(70,390)])
U={}
for k,m in u.items():
    wat={'g':wA,'h':wB,'i':wC}.get(k,wA);U[k]=fin(m,500 if k in'ghi' else 250,2500 if k in'hi' else 500,2.2,wat)
def paths(m,eps=1.6,mn=60):
    c,_=cv2.findContours(m,cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE);s=''
    for q in c:
        if cv2.contourArea(q)<mn:continue
        p=cv2.approxPolyDP(q,eps,True)[:,0]
        if len(p)>2:s+='M'+'L'.join(f'{x} {y}' for x,y in p)+'Z'
    return s
gm=(green|near(200,250,204,16))&(hills==0)&(wC==0)
gm=cv2.morphologyEx((gm*255).astype(np.uint8),cv2.MORPH_CLOSE,np.ones((5,5),np.uint8));gm=cv2.morphologyEx(gm,cv2.MORPH_OPEN,cv2.getStructuringElement(2,(7,7)))
park=cv2.GaussianBlur(keepbig(gm,500),(0,0),2);park=((park>120)*255).astype(np.uint8);park[P([(0,0),(470,0),(470,330),(380,500),(0,420)])]=0
out=dict(hills=paths(hills,2.2,800),river={k:paths(m,1.2) for k,m in dict(A=wA,B=wB,C=wC).items()},urban={k:paths(m) for k,m in U.items()},park=paths(park))
json.dump(out,open('out/land.json','w'));print({k:len(v) if isinstance(v,str) else {a:len(b) for a,b in v.items()} for k,v in out.items()})
def show(wm,m):
    a=np.full((H,W,3),(214,240,246),np.uint8);a[hills>0]=(150,200,160);a[m>0]=(150,160,225);a[wm>0]=(225,190,120);return a
cv2.imwrite('c7.jpg',cv2.resize(np.vstack([np.hstack([show(wA,U[k]) for k in'bde']),np.hstack([show(wA,U['f']),show(wA,U['g']),show(wB,U['h'])]),np.hstack([show(wC,U['i']),show(wC,park),show(wC,park*0)])]),None,fx=.3,fy=.3,interpolation=cv2.INTER_AREA))
np.savez('out/U.npz',hills=hills,**U)
cv2.imwrite('out/park.png',park)
