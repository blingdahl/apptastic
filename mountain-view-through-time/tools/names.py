
# ---------- street names can be switched off ----------
sub('<button class="chip" id="l-faith"','<button class="chip" id="l-names" aria-pressed="true">Street names</button><button class="chip" id="l-faith"')
sub("['land','ways','marks','faith','photo',","['land','ways','names','marks','faith','photo',",2) if "['land','ways','marks','faith','photo'," in s else None
sub("faith:true,photo:true,","faith:true,photo:true,names:true,")
sub("  // road names\n  if(on.ways)for(","  // road names\n  if(on.ways&&on.names)for(")
sub("  if(k<1.4)return;const all=new Map();","  if(!on.names||k<1.4)return;const all=new Map();")

# ---------- captions say when ----------
def _dated(line):
    def f(m):
        cap,num=m.group(1),m.group(2)
        if re.search(r'(18|19|20)\d\d',cap): return m.group(0)
        try: d=str(json.load(open('streetpics/cmv_%s.json'%num)).get('date') or '')
        except FileNotFoundError: return m.group(0)
        y=re.match(r'(19|18|20)\d\d',d)
        if not y: return m.group(0)
        return m.group(0).replace(cap,cap+(', about ' if '~' in d or '/' in d else ', ')+y.group(0),1)
    return re.sub(r'\["((?:[^"\\]|\\.)*)",\s*"https://archive\.org/details/cmv_(\d+)"',f,line)
_b=s;s=_dated(s);print('captions dated',sum(1 for a,b in zip(_b.split('\n'),s.split('\n')) if a!=b),'lines')

# ---------- one Bubb outline per decade: the 1876 atlas parcel until 1900, the rough ranch area after ----------
sub('if(on.marks&&i>=3&&i<=10)wa=\'<polygon data-mark="bubb"','if(on.marks&&i>=5&&i<=10)wa=\'<polygon data-mark="bubb"')
sub("The dashed shape is only a","Up to the 1890s the map shows the parcel marked B. T. Bubb on the 1876 county atlas instead. From 1900, the dashed shape is only a")

# ---------- "survey map", not "survey sheet" ----------
for a,b in (('Survey sheets','Survey maps'),('Survey sheet','Survey map'),('survey sheets','survey maps'),('survey sheet','survey map'),('The sheets were read by computer','The maps were read by computer')):
    print('renamed',a,s.count(a));s=s.replace(a,b)

# no source gives the ranch's edges, so no outline is guessed
sub('if(on.marks&&i>=5&&i<=10)wa=\'<polygon data-mark="bubb"','if(false)wa=\'<polygon data-mark="bubb"')
j=s.index('From 1900, the dashed shape is only a');e=s.index('Benjamin T. Bubb (1838',j)
s=s[:j]+'No source found gives the ranch’s boundaries or size after that, so no outline is drawn. '+s[e:]
pj=open('site/places.json').read().replace('survey sheet','survey map').replace('Survey sheet','Survey map');open('site/places.json','w').write(pj)

# ---------- the 1930s is drawn from the 1943 map, so main roads and creeks must be too ----------
for n in ('sa_up','rengstorff_n','miramonte','miramonte_s','moffett','middlefield_w','oldmiddlefield','alma','central_w','spur'):
    s,c=re.subn(r"\['%s',9,"%n,"['%s',8,"%n,s);assert c,n
for a,b in (("['stevens99',0,8],['stevens43',9,10]","['stevens99',0,7],['stevens43',8,10]"),("['perm99a',0,8],['perm99b',0,8],['perm43',9,10]","['perm99a',0,7],['perm99b',0,7],['perm43',8,10]")):
    assert a in s,a;s=s.replace(a,b)

# ---------- elevation contours, traced from the 1943 survey map ----------
sub('<g id="land"></g>','<g id="land"></g><image id="elevimg" x="-300" y="-960" width="1940" height="3172" preserveAspectRatio="none" href="elev-1943.webp" style="display:none;pointer-events:none"/>')
sub("faith:true,photo:true,names:true,","faith:true,photo:true,names:true,elev:false,")
sub('<button class="chip" id="l-names"','<button class="chip" id="l-elev" aria-pressed="false">Elevation lines, feet (1943 survey)</button><button class="chip" id="l-names"')
assert s.count("'land','ways','names',")>=2
s=s.replace("'land','ways','names',","'land','ways','elev','names',")
sub("  // land\n","  $('elevimg').style.display=on.elev?'':'none';\n  // land\n")

# ---------- one Layers button instead of a row of toggles ----------
sub('</style>\n<footer id="dock">','''#dock{position:relative}
.laybtn{min-height:44px;padding:0 16px;border:1.5px solid var(--ink);border-radius:4px;font-weight:600;font-size:14px;display:flex;align-items:center;gap:8px}
.laybtn[aria-expanded=true]{background:var(--ink);color:var(--bg)}
#layers{position:absolute;left:12px;bottom:calc(100% + 8px);z-index:30;width:min(320px,calc(100vw - 24px));max-height:min(calc(100vh - 175px),640px);overflow:auto;background:var(--bg);border:1.5px solid var(--line);border-radius:10px;box-shadow:0 8px 30px rgba(0,0,0,.22);padding:6px 14px 12px}
#layers[hidden]{display:none}
#layers h3{margin:10px 0 2px;font-size:12px;letter-spacing:.06em;text-transform:uppercase;color:var(--mut)}
#layers .chip{display:flex;align-items:center;justify-content:space-between;gap:12px;width:100%;min-height:44px;padding:0;border:0;border-radius:0;background:none;color:var(--ink);font-weight:500;text-align:left}
#layers .chip::after{content:"";flex:none;width:36px;height:20px;border-radius:99px;background:radial-gradient(circle at 10px 10px,var(--bg) 7px,transparent 8px) var(--line)}
#layers .chip[aria-pressed=true]::after{background:radial-gradient(circle at 26px 10px,var(--bg) 7px,transparent 8px) var(--ink)}
#layers .op{padding:0;justify-content:space-between}
</style>
<footer id="dock">''')
sub("function chips(){","""(()=>{const bar=document.querySelector('.r3'),p=document.createElement('div'),b=document.createElement('button');
p.id='layers';p.hidden=true;p.setAttribute('role','group');p.setAttribute('aria-label','Map layers');
b.className='laybtn';b.id='laybtn';b.setAttribute('aria-expanded','false');b.setAttribute('aria-controls','layers');
b.innerHTML='<svg width="18" height="18" viewBox="0 0 18 18" aria-hidden="true"><path d="M9 2l7 4-7 4-7-4zM2 10l7 4 7-4" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"/></svg>Layers';
for(const[title,ids]of[['Map',['land','ways','elev','names']],['Places',['marks','spots','faith','photo']],['Boundaries',['then','city','hoods']]]){const h=document.createElement('h3');h.textContent=title;p.append(h,...ids.map(x=>document.getElementById('l-'+x)))}
p.append(document.getElementById('op').closest('label'));bar.append(b);document.getElementById('dock').append(p);
const set=o=>{p.hidden=!o;b.setAttribute('aria-expanded',o)};b.onclick=()=>set(p.hidden);
document.addEventListener('pointerdown',e=>{if(!p.hidden&&!p.contains(e.target)&&!b.contains(e.target))set(false)});
document.addEventListener('keydown',e=>{if(e.key==='Escape'&&!p.hidden){set(false);b.focus()}})})();
function chips(){""")

# ---------- every school gets the school icon, sized like the other places ----------
sub('else c+=`<path d="M${q[0]} ${q[1]-6}l6 6l-6 6l-6-6Z"/>`','else c+=`<g transform="translate(${q[0]} ${q[1]})"><g class="sicon"><circle r="8" fill="#6a3fb5" stroke="#fff" stroke-width="1.5"/><path d="${ICON.school||ICON.town}" transform="translate(-5 -5) scale(.625)" fill="#fff" fill-rule="evenodd"/></g></g>`')
sub('<g fill="#6a3fb5" stroke="#fff" stroke-width="1.2" pointer-events="none">${c}</g>','<g pointer-events="none">${c}</g>')
sub("$('pins').style.setProperty('--z',z);","$('pins').style.setProperty('--z',z);$('world').style.setProperty('--iz',z/k);")
sub('#layers h3{','#world .sicon{scale:var(--iz,1)}\n#layers h3{')
s,n=re.subn(r'<path d="M13 1l6 6l-6 6l-6-6Z" fill="#6a3fb5"/></svg>School',lambda m:'<circle cx="13" cy="7" r="7" fill="#6a3fb5"/><path d="${ICON.school||ICON.town}" transform="translate(8 2) scale(.625)" fill="#fff" fill-rule="evenodd"/></svg>School',s);assert n==1

# ---------- the close button stays in view while a card scrolls ----------
sub('#layers h3{','#card .x{position:sticky;float:right;top:-8px;right:auto;margin:-8px -10px 0 8px;background:var(--bg);border-radius:99px;box-shadow:0 0 0 1px var(--line);z-index:3}\n#card h2{padding-right:0}\n#layers h3{')

# ---------- school icons as big as church icons; names and camera marks are clickable ----------
sub('white-space:nowrap;font:600 13px/1.15 "Public Sans",system-ui,sans-serif;color:#1b1a17;text-shadow:0 0 3px #fff,0 0 3px #fff,0 0 3px #fff,0 0 5px #fff;pointer-events:none}','white-space:nowrap;font:600 13px/1.15 "Public Sans",system-ui,sans-serif;color:#1b1a17;text-shadow:0 0 3px #fff,0 0 3px #fff,0 0 3px #fff,0 0 5px #fff;pointer-events:auto;cursor:pointer}')
sub('#layers h3{','#pins .pin i[style*="#6a3fb5"],#pins .pin[style*="#6a3fb5"] i{width:16px;height:16px}\n#pins .pin[style*="#6a3fb5"] i svg{width:13px;height:13px}\n#layers h3{')
sub('<circle r="8" fill="#6a3fb5"','<circle r="8.75" fill="#6a3fb5"')
sub('transform="translate(-5 -5) scale(.625)" fill="#fff"','transform="translate(-6.5 -6.5) scale(.8125)" fill="#fff"')

# ---------- picking a type in the map key makes those places stand out ----------
sub('h+=`<li><svg viewBox="0 0 26 14"><circle cx="13" cy="7" r="7" fill="${col}"/>','h+=`<li class="kt" data-type="${c}" tabindex="0" role="button" aria-pressed="${hi===c}"><svg viewBox="0 0 26 14"><circle cx="13" cy="7" r="7" fill="${col}"/>')
sub('<li><svg viewBox="0 0 26 14"><circle cx="13" cy="7" r="7" fill="#6a3fb5"/>','<li class="kt" data-type="school" tabindex="0" role="button" aria-pressed="${hi===\\\'school\\\'}"><svg viewBox="0 0 26 14"><circle cx="13" cy="7" r="7" fill="#6a3fb5"/>')
sub("function keyRows(L){","let hi=null;\nfunction keyRows(L){")
sub("`<button class=\"pin ${m.g||''}${sel&&sel.mark===m.id?' sel':''}\"","`<button class=\"pin ${m.g||''}${sel&&sel.mark===m.id?' sel':''}${hi?((m.ic||m.c)===hi?' lit':' dim'):''}\"")
sub("function chips(){","""{const list=$('keylist'),flip=e=>{const li=e.target.closest('.kt');if(!li)return;e.preventDefault();hi=hi===li.dataset.type?null:li.dataset.type;for(const x of list.querySelectorAll('.kt'))x.setAttribute('aria-pressed',x.dataset.type===hi);$('world').classList.toggle('dimschools',!!hi&&hi!=='school');draw()};
list.addEventListener('click',flip);list.addEventListener('keydown',e=>{if(e.key==='Enter'||e.key===' ')flip(e)})}
function chips(){""")
sub('#layers h3{','#keylist .kt{cursor:pointer;border-radius:4px}\n#keylist .kt[aria-pressed=true]{background:#ffd40055;font-weight:700}\n#pins .pin.dim{opacity:.18}\n#pins .pin.lit{z-index:4}\n#pins .pin.lit i{box-shadow:0 0 0 3px #ffd400,0 0 0 4.5px #1b1a17}\n#world.dimschools .sicon{opacity:.18}\n#layers h3{')

# ---------- every place marker is the same kind of thing: same size, name, click and highlight ----------
sub("fetch('places.json').then(r=>{if(!r.ok)throw 0;return r.json()}).then(d=>{SPOTS=d;draw()})","fetch('places.json').then(r=>{if(!r.ok)throw 0;return r.json()}).then(d=>{SPOTS=d;SPOTS.forEach((p,n)=>{if(p[0]==='park')return;const t=p[8]??17;if(MARKS.some(m=>m.c==='school'&&m.sp===undefined&&m.f<=t&&m.t>=p[2]&&Math.hypot(m.at[0]-p[3][0],m.at[1]-p[3][1])<25))return;MARKS.push({id:'sp'+n,sp:n,n:p[1],at:p[3],f:p[2],t,c:'school',g:'spots',w:p[5],b:p[6],r:p[7]})});go(i)})")
sub("if(p)return pick({mark:p.dataset.mark});","if(p)return pick(p.dataset.mark.startsWith('sp')?{spot:+p.dataset.mark.slice(2)}:{mark:p.dataset.mark});")
sub("${sel&&sel.mark===m.id?' sel':''}","${sel&&(sel.mark===m.id||m.sp!==undefined&&sel.spot===m.sp)?' sel':''}")
sub('else c+=`<g transform="translate(${q[0]} ${q[1]})">','else if(0)c+=`<g transform="translate(${q[0]} ${q[1]})">')
sub("of SPOTS){if(i<f||i>e)continue;const X=tx+q[0]*k","of SPOTS){if(i<f||i>e||t!=='park')continue;const X=tx+q[0]*k")
a=s.index('<li class="kt" data-type="school"');b=s.index('School</li>',a)+len('School</li>');s=s[:a]+s[b:]
sub("school:'High or historic school'","school:'School'")
sub('#layers h3{','#pins .pin i,#pins .pin i:has(path){width:16px;height:16px}\n#pins .pin i svg,#pins .pin i:has(path) svg{width:13px;height:13px}\n#pins .pin.sel i{width:22px;height:22px}\n#pins .pin.sel i svg{width:16px;height:16px}\n#layers h3{')

# draw() already has a local called hi (a road layer), so the picked key type needs its own name
sub("let hi=null;\nfunction keyRows","let keyHi=null;\nfunction keyRows")
s=s.replace('aria-pressed="${hi===c}"','aria-pressed="${keyHi===c}"')
sub("${hi?((m.ic||m.c)===hi?' lit':' dim'):''}","${keyHi?((m.ic||m.c)===keyHi?' lit':' dim'):''}")
sub("hi=hi===li.dataset.type?null:li.dataset.type;","keyHi=keyHi===li.dataset.type?null:li.dataset.type;")
sub("x.dataset.type===hi);$('world').classList.toggle('dimschools',!!hi&&hi!=='school')","x.dataset.type===keyHi)")
assert "hi===c" not in s.replace('keyHi','')

# highlighted pins must not sit on top of the key or a card
sub('#layers h3{','#key,#card{z-index:8}\n#layers h3{')

# ---------- on the 1899 survey two creeks fan out and stop: draw that, and say so ----------
sub("$('water').innerHTML=wa;","""if(i<=7){const blue='#2b7fb8',fan=(x,y,ends)=>ends.map(([a,b])=>`<path d="M${x} ${y}Q${(x+a)/2} ${(y+b)/2+4} ${a} ${b}" fill="none" stroke="${blue}" stroke-width="1.5" stroke-dasharray="5 2.5" stroke-linecap="round" vector-effect="non-scaling-stroke"/>`).join(''),
lbl=(x,y)=>`<g transform="translate(${x} ${y})"><text class="fanlbl" x="-6" y="0" text-anchor="end" font-size="12" font-weight="600" font-style="italic" fill="#14567f" stroke="#fff" stroke-width="3" paint-order="stroke">creek fans out and ends</text></g>`;
wa+=`<g pointer-events="none">`+fan(443,1074,[[442,1042],[450,1036],[459,1035],[468,1039],[475,1047]])+lbl(440,1042)
+`<polyline points="338,1736 338,1700 326,1660 322,1620 330,1588 358,1560 374,1532 368,1496 370,1464 376,1440 366,1416 346,1392 344,1368 346,1356" fill="none" stroke="${blue}" stroke-width="2" stroke-dasharray="1.5 4" stroke-linecap="round" vector-effect="non-scaling-stroke"/>`
+fan(346,1356,[[332,1334],[340,1326],[350,1325],[359,1331]])+lbl(332,1336)+`</g>`}
$('water').innerHTML=wa;""")
sub("$('world').style.setProperty('--iz',z/k);","$('world').style.setProperty('--iz',z/k);$('world').style.setProperty('--inv',1/k);")
sub('#layers h3{','#world .fanlbl{scale:var(--inv,1)}\n#layers h3{')
sub("if(on.land||on.agri)h+=H('Land');","if(i<=7)h+=H('Creeks')+'<li><svg viewBox=\"0 0 26 14\"><path d=\"M2 12L9 9M9 9L22 2M9 9L24 7M9 9L18 12\" fill=\"none\" stroke=\"#2b7fb8\" stroke-width=\"1.5\" stroke-dasharray=\"4 2\"/></svg>Creek fans out and ends (1899 survey)</li><li><svg viewBox=\"0 0 26 14\"><path d=\"M1 7H25\" stroke=\"#2b7fb8\" stroke-width=\"2\" stroke-dasharray=\"1.5 4\" stroke-linecap=\"round\"/></svg>Seasonal creek, dotted on the survey</li>';if(on.land||on.agri)h+=H('Land');")

# ---------- the 1899 sheet is drawn where its roads line up (see shift99.py) ----------
sub("if(sv){const u=","im.setAttribute('x',st.s===1899?-274:-300);im.setAttribute('y',st.s===1899?-992:-960);\n  if(sv){const u=")
sub('wa+=`<g pointer-events="none">`+fan(','wa+=`<g pointer-events="none" transform="translate(26 -32)">`+fan(')

# ---------- schools the survey maps label that were missing ----------
_sch=[('sv_whis','Whisman School',725,478,9,10,['u1943','u1953'],'The 1943 and 1953 survey maps label a Whisman school here, on Stierlin Road.'),
('sv_dana','Dana Street School',657,1022,10,10,['u1953'],'Labelled on the 1953 survey map.'),
('sv_high','Highway School',750,1260,10,10,['u1953'],'Labelled on the 1953 survey map, beside El Camino Real.'),
('sv_carm','Carmel School',672,1725,11,12,['u1961'],'A Los Altos School District school, labelled on the 1961 and 1973 survey maps.'),
('sv_ramon','San Ramon School',501,691,11,13,['u1961'],'Labelled on the 1961, 1973 and 1981 survey maps.'),
('sv_holy','Holy Cross High School',537,1251,11,13,['u1961'],'Labelled on the 1961, 1973 and 1981 survey maps.')]
_js=','.join(json.dumps(dict(id=i,n=n,at=[x,y],f=f,t=t,c='school',r=r,b='A',w=w+' The position is read from the map, and opening and closing dates were not checked.'),ensure_ascii=False) for i,n,x,y,f,t,r,w in _sch)
sub("function chips(){","MARKS.push("+_js+");\nfunction chips(){")
