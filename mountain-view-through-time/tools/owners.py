# Landowners printed on the 1876 Thompson & West atlas, placed on this map. Run by click.py last.
import json,math
h=open('site/index.html').read();G=json.JSONDecoder().raw_decode(h[h.index('const GEO=')+10:])[0]
def ls(g): return [g] if isinstance(g[0][0],(int,float)) else g
def X(a,b):
    for l in a:
        for m in b:
            for p,q in zip(l,l[1:]):
                for r,s in zip(m,m[1:]):
                    d1=(q[0]-p[0],q[1]-p[1]);d2=(s[0]-r[0],s[1]-r[1]);den=d1[0]*d2[1]-d1[1]*d2[0]
                    if not den: continue
                    t=((r[0]-p[0])*d2[1]-(r[1]-p[1])*d2[0])/den;u=((r[0]-p[0])*d1[1]-(r[1]-p[1])*d1[0])/den
                    if 0<=t<=1 and 0<=u<=1: return (p[0]+d1[0]*t,p[1]+d1[1]*t)
R=G['roads'];L=G['lines']
def img(u,v,sx,sy,w): return (sx+u*w/967,sy+v*w/967)   # screenshot pixel -> scan pixel
S1,S2,S3=(880,440,300),(1120,420,300),(940,590,270)
creekS=ls(L['stevens99']);creekP=ls(L['perm99a'])+ls(L['perm99b'])
stier=ls(R['stierlin_s'])+ls(R['shoreline_s'])
CAND=[('stevens-ecr',img(795,650,*S3),X(creekS,ls(R['ecr']))),('stevens-rail',img(800,355,*S3),X(creekS,ls(R['rail']))),
 ('perm-ecr',img(340,390,*S3),X(creekP,ls(R['ecr']))),('perm-rail',img(540,615,*S1),X(creekP,ls(R['rail']))),
 ('perm-rail-c',img(540,615,*S1),X(creekP,ls(R['central']))),('stierlin-rail',img(750,722,*S1),X(stier,ls(R['central'])))]
CP=[(a,q) for n,a,q in CAND if q and not (n=='perm-rail-c' and any(x[0]=='perm-rail' and x[2] for x in CAND))]
print('used',[n for n,a,q in CAND if q])
def solve(A,b):
    N=[[sum(r[i]*r[j] for r in A) for j in range(3)]+[sum(r[i]*y for r,y in zip(A,b))] for i in range(3)]
    for i in range(3):
        for k in range(3):
            if k!=i:
                f=N[k][i]/N[i][i];N[k]=[a-f*c for a,c in zip(N[k],N[i])]
    return [N[i][3]/N[i][i] for i in range(3)]
A=[[p[0],p[1],1] for p,_ in CP];CX=solve(A,[q[0] for _,q in CP]);CY=solve(A,[q[1] for _,q in CP])
def T(p): return (round(CX[0]*p[0]+CX[1]*p[1]+CX[2]),round(CY[0]*p[0]+CY[1]*p[1]+CY[2]))
print('control',len(CP),'errors',[int(math.dist(T(p),q)) for p,q in CP])
O=[ # name as printed, acres where clearly legible, screenshot pixel, view
('J. Huff','',210,115,S1),('H. Rengstorff','224.91',505,265,S1),('J. A. Huff','97.5',660,250,S1),('R. McCleary','160',655,360,S1),('C. C. Stierlin','160',815,330,S1),('John Snyder','',870,450,S1),
('Castro & Calderon','948.75',520,500,S1),('S. O. Houghton','121.94',860,610,S1),('Mrs. B. C. De Soto','123',845,735,S1),('J. Hastings','217',305,835,S1),('C. McLaughlin','210',270,985,S1),
('I. N. Graham','',520,950,S1),('D. B. Bailey','100',590,830,S1),('O. Crittenden','',195,225,S2),('J. Richardson','',195,385,S2),('D. Frink','300',320,325,S2),('J. Bailey','300',465,255,S2),('E. Jenkins','135',415,505,S2),
('R. Walkinshaw','',700,380,S2),('Martin Murphy','',620,905,S2),('B. T. Bubb','',545,725,S3),('T. Steely','',590,505,S3),('E. Dale','',880,745,S3),('W. S. Hollenbeck','639',300,850,(1170,590,270)),('Miller & Lux','',190,495,S1)]
PARCEL={'H. Rengstorff':'470,180 592,188 590,405 465,318','J. A. Huff':'595,190 740,190 742,292 592,290','R. McCleary':'590,292 742,292 745,505 590,405',
 'C. C. Stierlin':'745,250 900,250 902,420 745,415','John Snyder':'745,420 905,425 910,492 747,490','Castro & Calderon':'465,320 745,505 750,718 320,505','S. O. Houghton':'757,508 905,600 905,775 755,698',
 'J. Hastings':'200,665 450,790 450,888 180,890','C. McLaughlin':'140,895 448,890 445,1130 140,1130','I. N. Graham':'283,450 440,455 445,615 285,615@3','B. T. Bubb':'465,650 625,650 625,790 465,790@3',
 'D. Frink':'300,130 420,135 370,398 245,392@2','J. Bailey':'420,135 580,95 522,402 372,398@2','E. Jenkins':'368,402 520,405 475,598 335,560@2','R. Walkinshaw':'642,105 815,132 710,648 575,620@2',
 'O. Crittenden':'132,150 270,150 242,300 132,300@2','J. Richardson':'135,305 240,305 215,530 135,538@2','E. Dale':'780,650 967,722 967,888 840,888 800,780@3','W. S. Hollenbeck':'175,750 610,890 110,890@H'}
VIEW={'1':S1,'2':S2,'3':S3,'H':(1170,590,270)}
def parcel(n,s):
    if n not in PARCEL: return []
    o,_,v=PARCEL[n].partition('@');view=VIEW[v] if v else S1
    return [list(T(img(*map(float,q.split(',')),*view))) for q in o.split()]
D=[]
for n,a,u,v,s_ in O:
    P=parcel(n,s_);c=list(T(img(u,v,*s_)))
    if P: c=[round(sum(q[0] for q in P)/len(P)),round(sum(q[1] for q in P)/len(P))]
    D.append([n,a,c,P])
for d in D: print(d)
s=h
def rep(a,b):
    global s
    assert s.count(a)==1,a[:60]
    s=s.replace(a,b)
rep('const SRC=[\n','const SRC=[\n'+json.dumps(['atlas1876','Historical Atlas Map of Santa Clara County, sheet 1 (Thompson & West, 1876)','https://archive.org/details/dr_farm-map-number-one-santa-clara-co-california-with-plat-of-alviso-00664013','Names of landowners. David Rumsey Map Collection.'])+',\n')
rep('let STREETS=[];','let STREETS=[];\nconst OWNERS='+json.dumps(D,separators=(',',':'))+''';
function ownersDraw(){let g=document.getElementById('owners');if(!g){g=document.createElementNS('http://www.w3.org/2000/svg','g');g.id='owners';const c=$('city');c.parentNode.insertBefore(g,c.nextSibling)}
  g.innerHTML=(i===3||i===4)&&on.marks?OWNERS.map(([n,a,[x,y],p],j)=>(p.length?`<polygon data-owner="${j}" class="area" points="${p.join(' ')}" fill="#c9932e" fill-opacity="${sel&&sel.owner===j?.45:.16}" stroke="#8a5a0a" stroke-width="1.4" stroke-dasharray="7 4"/>`:'')+`<text data-owner="${j}" class="area" x="${x}" y="${y}" text-anchor="middle" font-size="12" font-style="italic" font-weight="600" fill="#5a3d10" stroke="#fff" stroke-width="3" paint-order="stroke">${esc(n)}</text>`).join(''):''}''')
rep("  hoodsDraw();\n","  hoodsDraw();\n  ownersDraw();\n")
rep("  else if(sel.hood!==undefined){","  else if(sel.owner!==undefined){const q=OWNERS[sel.owner];t=q[0];wn='Landowner in 1876';why='Printed on the 1876 county atlas as owner of land here'+(q[1]?', '+q[1]+' acres':'')+'. The atlas does not say what was grown, and it gives no orchard name. The dashed outline, where there is one, was traced by eye from a small scan and lined up with this map, so treat it as approximate by a few hundred metres.';b='A';r=['atlas1876']}\n  else if(sel.hood!==undefined){")
rep("const hd=e.target.closest('[data-hood]');","const ow=e.target.closest('[data-owner]');if(ow)return pick({owner:+ow.dataset.owner});const hd=e.target.closest('[data-hood]');")
open('site/index.html','w').write(s)
# A lead for the Graham school namesake, and the two wind tunnel cards
P=json.load(open('site/places.json'))
g=next(p for p in P if p[1].startswith('Isaac Newton Graham'))
if '1876' not in g[5]: g[5]+=' A lead on the name: the 1876 county atlas shows an I. N. Graham owning land near Permanente Creek, not far from here. A link to the school name is not confirmed.';g[7].append('atlas1876')
json.dump(P,open('site/places.json','w'),separators=(',',':'),ensure_ascii=False)
import re
def mark(i,fn):
    global s
    m=re.search(r"\{id:['\"]%s['\"],[^\n]*?w:(['\"])((?:\\.|(?!\1).)*)\1"%i,s);assert m,i
    old=m.group(2) if m.group(1)=="'" else json.loads('"'+m.group(2)+'"')
    s=s[:m.start(1)]+json.dumps(fn(old.replace("\\'","'")),ensure_ascii=False)+s[m.end():]
mark('windtunnel',lambda t:t+' The Unitary Plan Wind Tunnel, which has its own pin, is one of these Ames tunnel complexes, not a separate facility from Ames.')
mark('unitary',lambda t:'One of the main wind tunnel complexes within NASA Ames, part of the Ames wind tunnels marked nearby. '+t)
open('site/index.html','w').write(s)
print('owners',len(D))
