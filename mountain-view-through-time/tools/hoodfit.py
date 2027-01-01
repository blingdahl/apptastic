import json,math
h=open('site/index.html').read();G=json.JSONDecoder().raw_decode(h[h.index('const GEO=')+10:])[0]
def lines(k):
    g=G['roads'][k]; return [g] if isinstance(g[0][0],(int,float)) else g
def cross(a,b):
    best=(1e9,None)
    for A in a:
        for B in b:
            for l in lines(A):
                for m in lines(B):
                    for p,q in zip(l,l[1:]):
                        for r,s in zip(m,m[1:]):
                            d1=(q[0]-p[0],q[1]-p[1]);d2=(s[0]-r[0],s[1]-r[1]);den=d1[0]*d2[1]-d1[1]*d2[0]
                            if not den: continue
                            t=((r[0]-p[0])*d2[1]-(r[1]-p[1])*d2[0])/den;u=((r[0]-p[0])*d1[1]-(r[1]-p[1])*d1[0])/den
                            if -.05<=t<=1.05 and -.05<=u<=1.05: return (p[0]+d1[0]*t,p[1]+d1[1]*t)
CTRL=[((445,648),['ecr'],['sanantonio_s']),((645,716),['ecr'],['rengstorff_s']),((887,820),['ecr'],['shoreline_s']),((961,848),['ecr'],['castro']),((686,559),['central'],['rengstorff_s','rengstorff_n']),((949,622),['central'],['shoreline_s','stierlin_s','moffett']),((1021,642),['central'],['castro']),((960,1096),['cuesta'],['miramonte']),((1104,1069),['cuesta'],['grant'])]
src=[];dst=[]
for px,a,b in CTRL:
    q=cross(a,[x for x in b if x in G['roads']])
    if q: src.append([px[0],px[1],1]);dst.append(q)
def solve(A,b):
    n=3;N=[[sum(r[i]*r[j] for r in A) for j in range(n)]+[sum(r[i]*y for r,y in zip(A,b))] for i in range(n)]
    for i in range(n):
        for k in range(n):
            if k!=i:
                f=N[k][i]/N[i][i];N[k]=[a-f*c for a,c in zip(N[k],N[i])]
    return [N[i][3]/N[i][i] for i in range(n)]
CX=solve(src,[d[0] for d in dst]);CY=solve(src,[d[1] for d in dst])
def T(p): return [round(CX[0]*p[0]+CX[1]*p[1]+CX[2],1),round(CY[0]*p[0]+CY[1]*p[1]+CY[2],1)]
print(len(src),'points, errors',[int(math.dist(T(s[:2]),d)) for s,d in zip(src,dst)])
