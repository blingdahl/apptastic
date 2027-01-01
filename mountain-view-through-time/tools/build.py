import json,math,re
html=open('wide/index.before.html').read()
def ll(la,lo):
    R=180/math.pi; m=lambda p:math.log(math.tan(math.pi/4+p/R/2))
    return ((lo+122.125)/.09*1521-76,(m(37.445)-m(la))/(m(37.445)-m(37.352))*1979-63)
inframe=lambda p:-300<p[0]<1640 and -960<p[1]<2212
inold=lambda p:0<=p[0]<=1340 and -660<=p[1]<=1912
def pts(g): return [ll(q['lat'],q['lon']) for q in g]
def flat(p):
    f=[]
    for q in p:
        r=[round(q[0]),round(q[1])]
        if f[-2:]!=r: f+=r
    return f
def outside(p):
    run=[]
    for a in p:
        if not inold(a): run.append(a)
        else:
            if run: yield run+[a]
            run=[]
    if len(run)>1: yield run
osm=json.load(open('wide/osm.json'))['elements']
streets=json.load(open('wide/streets.json'))
for e in osm:
    t=e.get('tags',{})
    if e['type']!='way': continue
    n=t.get('name','')
    kind=4 if t.get('waterway') else 3 if t.get('railway')=='light_rail' else 2 if t.get('railway')=='rail' and 'Caltrain' in n else None
    branch=t.get('highway') and n=='Foothill Expressway'
    for run in outside(pts(e['geometry'])):
        if len(flat(run))<4: continue
        if kind: streets.append([n if kind==4 else '',{2:3,3:14,4:0}[kind],1,flat(run),kind])
        if branch: streets.append(['',5,1,flat(run),2,11])
streets=[r for r in streets if len(r[3])>=4]
def samp(f):
    q=list(zip(f[::2],f[1::2]))
    for (x,y),(u,v) in zip(q,q[1:]):
        n=max(1,int(math.dist((x,y),(u,v))//4))
        for j in range(n+1): yield x+(u-x)*j/n,y+(v-y)*j/n
done={}; keep=[]
for r in sorted(streets,key=lambda r:-len(r[3])):
    if len(r)>4 and r[4] in(2,3):
        cells=done.setdefault((r[4],r[1]),set()); S=list(samp(r[3]))
        if sum((int(x//8),int(y//8)) in cells for x,y in S)>len(S)*.7: continue
        cells.update((int(x//8)+a,int(y//8)+b) for x,y in S for a in(-1,0,1) for b in(-1,0,1))
    keep.append(r)
streets=sorted(keep,key=lambda r:r[0])
json.dump(streets,open('site/streets.json','w'),separators=(',',':'))
# parks and schools
DATED={'Rengstorff Park':10,'Los Altos High School':10,'Eagle Park':13}
places=[]; seen=[]
for e in osm:
    t=e.get('tags',{})
    kind='park' if t.get('leisure')=='park' else 'school' if t.get('amenity') in('school','college') else None
    if not kind or 'name' not in t: continue
    if re.search(r'Bench|Bar$|Kite|Preschool|martial|Driving|Music|Steamoji|Robotics|Green Street|Young Builders',t['name']): continue
    if e['type']=='node': rings=[]; allp=[ll(e['lat'],e['lon'])]
    elif e['type']=='way': rings=[pts(e['geometry'])]; allp=rings[0]
    else:
        rings=[pts(m['geometry']) for m in e.get('members',[]) if m.get('geometry') and m.get('role')!='inner']; allp=[q for r in rings for q in r]
    if not allp: continue
    xs=[q[0] for q in allp]; ys=[q[1] for q in allp]
    c=[round((min(xs)+max(xs))/2),round((min(ys)+max(ys))/2)]
    if not inframe(c): continue
    if any(n==t['name'] and math.dist(c,d)<40 for n,d in seen): continue
    seen.append((t['name'],c))
    places.append([kind,t['name'],DATED.get(t['name'],17),c,[f for f in map(flat,rings) if len(f)>=6] if kind=='park' else []])
places.sort(key=lambda p:(p[0],p[1]))
json.dump(places,open('site/places.json','w'),separators=(',',':'))
# page
s=html
def rep(old,new,n=1):
    global s
    assert s.count(old)==n,(s.count(old),old); s=s.replace(old,new)
i=s.index('GEO=')+4
geo,end=json.JSONDecoder().raw_decode(s[i:])
for land,add in zip(geo['land'],json.load(open('wide/land.json'))):
    for c,d in add.items(): land[c]=land.get(c,'')+d
s=s[:i]+json.dumps(geo,separators=(',',':'))+s[i+end:]
rep('<rect y="-660" width="1340" height="2572"/></clipPath>','<rect x="-300" y="-960" width="1940" height="3172"/></clipPath>')
rep('<rect id="base" y="-660" width="1340" height="2572"','<rect id="base" x="-300" y="-960" width="1940" height="3172"')
rep('<image id="survey" x="0" y="-660" width="1340" height="2572"','<image id="survey" x="-300" y="-960" width="1940" height="3172"')
rep('<rect class="area" data-land="farm" y="-660" width="1340" height="2572"','<rect class="area" data-land="farm" x="-300" y="-960" width="1940" height="3172"')
rep('M0 -660H1340V1912H0Z','M-300 -960H1640V2212H-300Z')
rep('TOP=-660,BOT=1912,','TOP=-960,BOT=2212,LEFT=-300,RIGHT=1640,')
rep('Math.min(w/1340,h/(BOT-TOP))','Math.min(w/(RIGHT-LEFT),h/(BOT-TOP))')
rep('tx=Math.min(px,Math.max(w-1340*k-px,tx))','tx=Math.min(px-LEFT*k,Math.max(w-RIGHT*k-px,tx))')
# side layer: streets, major roads, rail and creeks beyond the old edges, parks and schools
a=s.index('const sideSvg='); b=s.index('function sideNames(')
s=s[:a]+'''let SPOTS=[];
const live2=s=>i>=s[1]&&(s[5]===undefined||i<=s[5]);
const dOf=p=>'M'+p[0]+' '+p[1]+'L'+p.slice(2).join(' ');
const spotSvg=()=>{if(!on.spots)return'';let g='',c='';for(const[t,,f,q,r]of SPOTS){if(i<f)continue;
    if(t==='park')g+=r.length?r.map(p=>dOf(p)+'Z').join(''):`M${q[0]-5} ${q[1]}a5 5 0 1 0 10 0a5 5 0 1 0 -10 0Z`;
    else c+=`<path d="M${q[0]} ${q[1]-6}l6 6l-6 6l-6-6Z"/>`}
  return(g?`<path d="${g}" fill="#5fa845" fill-opacity=".6" stroke="#2f6b1f" stroke-width="1" pointer-events="none"/>`:'')+(c?`<g fill="#6a3fb5" stroke="#fff" stroke-width="1.2" pointer-events="none">${c}</g>`:'')};
const sideSvg=()=>{let h='';if(sideOn()){const d=['','','','',''];for(const s of STREETS)if(live2(s))d[s[4]||0]+=dOf(s[3]);
    const path=(x,c,w,o='')=>x?`<path d="${x}" fill="none" stroke="${c}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round" pointer-events="none" ${o}/>`:'';
    h=path(d[4],'#2b7fb8',2)+(d[0]?`<path id="side" d="${d[0]}" fill="none" stroke="#6f6a5e" stroke-linecap="round" stroke-linejoin="round" pointer-events="none"/>`:'')+path(d[1],'#45423b',3)+path(d[2],'#111',2)+path(d[2],'#111',7,'stroke-dasharray="1.6 8"')+path(d[3],'#0a7f8a',3)}
  return h+spotSvg()};
'''+s[b:]
rep('function sideNames(w,h,hitb,box,txt){const e=$(\'side\');if(!e)return;','''function spotNames(w,h,hitb,box,txt){if(!on.spots||k<1.1)return;for(const[t,n,f,q]of SPOTS){if(i<f)continue;const X=tx+q[0]*k,Y=ty+q[1]*k+14,l=n.length*6;
    if(X<l/2||X>w-l/2||Y<20||Y>h-10||hitb(X,Y,l,13))continue;box.push([X,Y,l,13]);txt(n,X,Y,11,t==='park'?'#235e17':'#4b2a85')}}
function sideNames(w,h,hitb,box,txt){spotNames(w,h,hitb,box,txt);const e=$('side');if(!e)return;''')
rep('for(const[n,f,,p]of STREETS){if(i<f)continue;','for(const s of STREETS){const[n,,,p]=s;if(!n||!live2(s))continue;')
rep("fetch('streets.json')","fetch('places.json').then(r=>{if(!r.ok)throw 0;return r.json()}).then(d=>{SPOTS=d;draw()}).catch(()=>oops('parks and schools did not load'));\nfetch('streets.json')")
rep('marks:true,agri:false,city:true}','marks:true,agri:false,city:true,spots:true}')
rep("['land','ways','marks','agri','city']","['land','ways','marks','agri','city','spots']",2)
rep('>Fade outside city</button>','>Fade outside city</button><button class="chip" id="l-spots" aria-pressed="true">Parks and schools</button>')
rep("Side street (date approximate)</li>':'')","Side street (date approximate)</li>':'')+(on.spots&&SPOTS.some(p=>i>=p[2])?'<li><svg viewBox=\"0 0 26 14\"><rect x=\"6\" y=\"1\" width=\"14\" height=\"12\" fill=\"#5fa845\"/></svg>Park</li><li><svg viewBox=\"0 0 26 14\"><path d=\"M13 1l6 6l-6 6l-6-6Z\" fill=\"#6a3fb5\"/></svg>School</li>':'')")
rep("stroke-linecap=\"round\" stroke-linejoin=\"round\" pointer-events=\"none\" ${o}/>`:'';","stroke-linecap=\"${o?'butt':'round'}\" stroke-linejoin=\"round\" pointer-events=\"none\" ${o}/>`:'';")
rep('Side streets follow today’s OpenStreetMap lines.','Beyond the original frame, land colours were classified by computer from the survey sheets to match the rest, so edges there are rougher; in the north-west corner the 1980s use the 1973 revision. Parks and schools are today’s OpenStreetMap places: they appear in the 2020s, or earlier only where an opening date was found (Rengstorff Park, Eagle Park, Los Altos High). Side streets follow today’s OpenStreetMap lines.')
open('site/index.html','w').write(s)
print(len(streets),len(places),len(s))
