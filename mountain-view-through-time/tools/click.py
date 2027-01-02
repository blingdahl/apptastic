import json
# ---- places: dates read from the survey sheets, plus documented ones ----
SHEET={10:1953,11:1961,12:1973,14:1991}
def seen(p,thing,extra=''):
    prev={10:1943,11:1953,14:1981}[p]
    return [p,f'{thing} printed on the {SHEET[p]} survey and not on the {prev} one, so it dates from between those years.{extra}','S',['u%d'%SHEET[p]]]
S={}
for n in ['Benjamin Bubb','Edith Landels','Isaac Newton Graham','Monta Loma','Springer','Theuerkauf']:
    S[n]=seen(11,'A school is')
S["Saint Joseph's School"]=seen(11,'The school is')
S['Saint Francis']=seen(11,'St Francis High is',' The 1953 sheet shows St Joseph’s School on the same grounds.')
S['Amy Imai']=seen(11,'A school on this site, then called Huff School, is')
for n in ['Alta Vista','Freestyle','Mountain View High School']:
    S[n]=seen(11,'Awalt High School, on this campus, is')
S['German International']=seen(11,'A school on this site, then Whisman School, is')
S['Crittenden Middle']=seen(10,'A school is')
S['Jose Antonio Vargas']=seen(10,'A school on this site, then Slater School, is')
S['Mariano Castro']=seen(10,'A school on this site is')
S['Miramonte School']=seen(10,'A school here is')
for n in ['Mountain View Academy','Union Academy']:
    S[n]=seen(10,'A school building on this site is')
S['Los Altos High']=[10,'Opened in the mid-1950s (sources give 1954 to 1956). The school is printed on the 1961 survey and not on the 1953 one.','D',['lahs','u1961']]
P={}
for n in ['Bubb Park','Monta Loma School Park','McKelvey Ball Park','Rex-Manor Park']:
    P[n]=seen(11,'A park here is')
for n in ['Cooper Park','Crittenden School Park','Cuesta Park','Fairmont Park','Gemello Park','Klein Park','Pioneer Park','San Veron Park','Stevenson Park','Thaddeus Park','Varsity Park','Whisman School Park']:
    P[n]=seen(14,'A park here is')
P['Rengstorff Park']=[10,'Began as the city Recreation Center park; its pool opened in 1959. It was renamed Rengstorff Park in 1970. The 1961 survey prints “Recreation Center” here.','D',['mvha','u1961']]
P['Eagle Park']=[13,'Laid out on the old high school campus, which was demolished in 1987.','D',['mvha','u1991']]
P['Shoreline Park']=[13,'Opened in 1983, mostly over a closed landfill.','D',['shore']]
# ---- documented opening dates (research of January 1, 2027) ----
def D(period,text,src,b='D'): return [period,text,b,src]
PLAN='The district’s 2010 facilities plan says '
LASD='The Los Altos School District’s history '
HS='The high school district’s 2018 master plan '
DOC={
 'Mountain View Parent Nursery':D(16,'The co-op began in 1969 on El Monte Avenue and has moved several times. It built its Oak Avenue campus after losing its previous site in 2015.',['mvpns']),
 "The Girls' Middle":D(16,'The school moved to Palo Alto in 2011 from its first campus in Mountain View.',['gms']),
 'Waldorf School':D(17,'No opening year was found for this site.',['osm'],'A'),
 'Mountain View Los Altos Adult':D(14,HS+'gives 1991 as the year the adult education centre opened.',['mvlamp']),
 'Stevenson PACT':D(11,'A school campus was built here in 1964 and later rented to the YMCA as a preschool. The PACT program moved in from Castro on August 25, 2009, and new buildings followed in 2018.',['sfip','pact','mfp']),
 'Benjamin Bubb':D(10,PLAN+'Bubb was built in 1953. It is first printed on the 1961 survey.',['sfip','u1961']),
 'Mariano Castro':D(9,'The campus that Mistral and Castro now share was built in 1947. It opened in 1948 as Escuela Avenue School and was renamed for Mariano Castro in 1959. The present Castro buildings date from 2018.',['mfp','cpark']),
 'Crittenden Middle':D(9,PLAN+'the campus was built in 1948.',['sfip']),
 'Theuerkauf':D(10,PLAN+'the school was built in 1952.',['sfip']),
 'Monta Loma Elementary':D(10,PLAN+'the school was built in 1955, with additions to 1962. It was refurbished after a fire in 1980.',['sfip']),
 'Isaac Newton Graham':D(10,PLAN+'the campus was built in 1957.',['sfip']),
 'Amy Imai':D(10,'Built in 1958 as Frank L. Huff School. It was closed and partly leased out for some years, and reopened as an elementary school in 1998.',['sfip']),
 'Edith Landels':D(10,'The district’s 2010 facilities plan says the campus was built in 1959, with additions and modernization from 1966 to 2002.',['sfip']),
 'Jose Antonio Vargas':D(10,'The district’s Slater campus was built here in 1952. The school later closed, and from 2006 part of the site was leased to Google for child care. Vargas Elementary opened beside it in August 2019.',['sfip','mfp','vargas']),
 'German International':D(11,'These are the buildings of Whisman School, built in 1960. The German International School leases them and moved here in July 2000.',['mfp','gissv']),
 'Loyola Elementary':D(9,LASD+'says construction began in 1949 and children were attending by that September.',['lasd']),
 'Covington':D(10,LASD+'says Covington was built in 1950 as its first junior high.',['lasd']),
 'Springer':D(10,LASD+'gives 1955.',['lasd']),
 'Almond':D(10,LASD+'gives 1957.',['lasd']),
 'Santa Rita':D(10,LASD+'gives 1957.',['lasd']),
 'Egan':D(10,LASD+'gives 1957.',['lasd']),
 'Georgina P. Blach':D(10,LASD+'gives 1957.',['lasd']),
 'Oak Avenue':D(10,LASD+'gives 1958.',['lasd']),
 'Gardner Bullis':D(15,'Opened in 2009.',['lasdw']),
 'Los Altos High':D(10,'Sources disagree on the opening year: 1954 (Historical Association), 1955 (the district’s 2018 master plan) and 1956.',['mvtl','mvlamp','lahs']),
 'Mountain View High School':D(10,'This campus opened as Awalt High School and took the Mountain View High name in 1981. The district’s 2018 master plan gives 1959; the Historical Association gives 1961.',['mvlamp','mvtl']),
 'Alta Vista':D(15,HS+'says the school opened in 2005.',['mvlamp']),
 'Freestyle':D(15,HS+'says the academy opened in 2006.',['mvlamp']),
 'Saint Francis':D(10,'Opened in September 1955, run by the Brothers of Holy Cross.',['stfr']),
 "Saint Joseph's School":D(10,'A school listing gives 1952 as the founding year. Another timeline says construction on Miramonte Avenue was in 1948.',['stjo'],'A'),
 'Mountain View Academy':D(10,'The Adventist academy dates from 1906; its present buildings on Shoreline Boulevard were finished in 1967. A school building here is on the 1953 survey.',['mva','u1953']),
 'Khan Lab':D(16,'Khan Lab School was founded in 2014. The year it took this site was not found.',['khan'],'A'),
 'Henry M. Gunn':D(11,'Opened in August 1964.',['gunn']),
 'Jane Lathrop Stanford':D(10,'Founded in 1953 as Ray Lyman Wilbur Junior High.',['pausd']),
 'Frank S. Greene':D(8,'Opened as Jordan Junior High. Sources disagree on the year: 1937 or 1923. It closed in 1985, reopened in 1991 and was renamed in 2018.',['pausd'],'A'),
 'Ellen Fletcher':D(17,'This was Terman Junior High, which closed in 1978 and reopened as a middle school in 2001. No first opening year was found, so it is shown only in the 2020s.',['pausd'],'A'),
 'Hoover Elementary':D(12,'First classes began in May 1974, at an earlier site.',['hoover'],'A'),
 'Barron Park Elementary':D(14,'Added to the Palo Alto district in 1998.',['pausd']),
 'Ohlone':D(11,'It was called Ohlones until 1971. Sources give both 1969 and 1975 for its start.',['pausd'],'A'),
 'Bishop':D(10,'Opened in 1950, according to a search summary of the district’s history page.',['sesd'],'A'),
 'Ellis':D(10,'Opened in 1953, according to a search summary of the district’s history page.',['sesd'],'A'),
 'Fremont High':D(7,'Opened in 1923 as West Side Union High School.',['fremont']),
 'Homestead':D(11,'Opened in 1962, according to a search summary of the high school district’s history page.',['fuhsd'],'A'),
}
PDOC={'Pioneer Park':D(11,'The Mountain View Cemetery was turned into Pioneer Memorial Park in 1966.',['mvtl']),
 'Heritage Park':D(16,'Dedicated on December 10, 2016.',['jlee'])}
places=json.load(open('wide/places.preclick.json'))
for p in places:
    kind,name=p[0],p[1]
    d=None
    if kind=='park': d=P.get(name)
    else:
        for k,v in S.items():
            if name.startswith(k): d=v
    for k,v in (DOC if kind=='school' else PDOC).items():
        if name.startswith(k): d=v
    if name.startswith('Waldorf') and p[3][1]<1500: d=D(16,'The middle and high school moved here, to the St. Athanasius property on North Rengstorff Avenue, for the 2011 school year.',['waldorf'])
    if not d: d=[17,f'Today’s {kind}, from OpenStreetMap. No opening date was found, and no survey sheet used here labels it, so it is shown only in the 2020s.','A',['osm']]
    p[2]=d[0]; p[5:]=d[1:]
json.dump(places,open('site/places.json','w'),separators=(',',':'),ensure_ascii=False)
print('dated places',sum(p[2]!=17 for p in places))
# ---- page ----
s=open('wide/index.preclick.html').read()
assert '"grant237":[[793.3,1322.7]' in s
def rep(old,new):
    global s
    assert s.count(old)==1,(s.count(old),old); s=s.replace(old,new)
have=[i for i in ('lahs','mvha','shore','osm','cexp','sr85','sr237','mayfcut') if f"['{i}'," in s]
new={'lahs':['Los Altos High School (Wikipedia)','https://en.wikipedia.org/wiki/Los_Altos_High_School_(Los_Altos,_California)','Opening year.'],
 'cexp':['Central Expressway (Wikipedia)','https://en.wikipedia.org/wiki/Central_Expressway','When it became an expressway.'],
  'sr237':['California State Route 237 (Wikipedia)','https://en.wikipedia.org/wiki/California_State_Route_237','Freeway upgrade.']}
print('sources already there',have)
rep("const SRC=[\n","const SRC=[\n"+''.join(json.dumps([k]+v,ensure_ascii=False)+',\n' for k,v in new.items() if k not in have))
# highlight the chosen street or place
rep("return h+spotSvg()};","""let hl='';if(sel&&sel.st!==undefined&&STREETS[sel.st]){const q=STREETS[sel.st];for(const s of STREETS)if(live2(s)&&s[0]===q[0]&&(s[4]||0)===(q[4]||0)&&(q[0]||s===q))hl+=dOf(s[3])}
  if(sel&&sel.spot!==undefined&&SPOTS[sel.spot]){const[x,y]=SPOTS[sel.spot][3];hl+=`M${x-11} ${y}a11 11 0 1 0 22 0a11 11 0 1 0 -22 0`}
  return h+spotSvg()+(hl?`<path d="${hl}" fill="none" stroke="#ffd400" stroke-opacity=".85" stroke-width="5" stroke-linecap="round" stroke-linejoin="round" vector-effect="non-scaling-stroke" pointer-events="none"/>`:'')};""")
rep("function spotNames(w,h,hitb,box,txt){","let tags=[];\nfunction spotNames(w,h,hitb,box,txt){tags=[];")
rep("box.push([X,Y,l,13]);txt(n,X,Y,11,","box.push([X,Y,l,13]);tags.push([X,Y,l,SPOTS.findIndex(s=>s[1]===n&&s[3]===q)]);txt(n,X,Y,11,")
# cards
rep("function card(){","""const ROADFACT={'Central Expressway':['Made a county expressway around 1962 from older roads, including Alma Street.','cexp'],'Foothill Expressway':['Built largely where the Southern Pacific tracks ran; the tracks went in 1964 and construction was under way by 1966.','mayfcut'],'Southbay Freeway':['Highway 237. A four-lane expressway upgraded to a freeway in 1994–95.','sr237']};
const BEFORE={8:1899,10:1943,11:1953,12:1961,13:1973,14:1981},ONSHEET={4:1899,8:1943,10:1953,11:1961,12:1973,13:1981,14:1991};
function streetInfo(q){const[n,f,found]=q,y=ONSHEET[f];let why,b='S',r=['osm'];
  if(q[4]===4){why='A creek or slough, drawn from today’s line in every period. Creek courses here have been moved and straightened over time.';b='A'}
  else if(!found){why='Not clearly found on any survey sheet, so it is drawn from the 1990s. It may be newer than 1991, or too short or faint for the computer check.';b='A'}
  else{why=f===4?'Already printed on the 1899 survey, so it was there by 1899. When it was laid out is not known.':`First seen on the ${y} survey and not found on the ${BEFORE[f]} one, so it was most likely built between ${BEFORE[f]} and ${y}.`;
    why+=' The sheets were read by computer, so this can be wrong. No exact construction date was found.';r=['u'+y,'osm']}
  const x=ROADFACT[n];if(x){why=x[0]+' '+why;b='D';r=[x[1],...r]}
  return{t:n||'Road or track',wn:q[4]===4?'Drawn in every period':'Drawn from the '+STEPS[f].d,why,b,r}}
function landAt(x,y,n){const L=GEO.land[GEO.landOf[n]],cx=landAt.c||(landAt.c=document.createElement('canvas').getContext('2d'));let hit='farm';
  for(const c of Object.keys(LAND))if(c!=='farm'&&L[c]&&cx.isPointInPath(new Path2D(L[c]),x,y,'evenodd'))hit=c;return hit}
function spotHistory(x,y){const now=i,runs=[];for(let n=0;n<STEPS.length;n++){i=n;const name=LAND[landAt(x,y,n)].n(),last=runs[runs.length-1];if(last&&last[0]===name)last[2]=n;else runs.push([name,n,n])}i=now;
  return'<h3>This spot over time</h3><ul class="refs">'+runs.map(([name,a,b])=>`<li><b>${a===b?STEPS[a].d:STEPS[a].d+' to '+STEPS[b].d}</b> ${esc(name)}</li>`).join('')+'</ul><h3>Sources</h3>'}
function card(){""")
rep("else{const L=GEO.land[GEO.landOf[i]];","""else if(sel.st!==undefined){({t,wn,why,b,r}=streetInfo(STREETS[sel.st]))}
  else if(sel.spot!==undefined){const p=SPOTS[sel.spot];t=p[1];wn=p[2]===17?'Shown in the 2020s':'Drawn from the '+STEPS[p[2]].d;why=p[5];b=p[6];r=p[7]}
  else{const L=GEO.land[GEO.landOf[i]];""")
rep("${ph.length?'<h3>Pictures</h3>","${sel.land&&sel.at?spotHistory(...sel.at):''}${ph.length?'<h3>Pictures</h3>")
# clicks
rep("mp.addEventListener('click',e=>{if(moved>6)return;","""function segd(px,py,ax,ay,bx,by){const dx=bx-ax,dy=by-ay,t=Math.max(0,Math.min(1,((px-ax)*dx+(py-ay)*dy)/(dx*dx+dy*dy||1)));return Math.hypot(px-ax-t*dx,py-ay-t*dy)}
function nearStreet(x,y,max){if(!on.ways)return;let best,d=max;STREETS.forEach((s,n)=>{if(!live2(s))return;const p=s[3];for(let j=0;j+3<p.length;j+=2){const q=segd(x,y,p[j],p[j+1],p[j+2],p[j+3]);if(q<d){d=q;best=n}}});return best===undefined?undefined:{n:best,d}}
function pickStreet(n){const s=STREETS[n],way=s[4]===2?(s[5]?'losaltos':'rail'):s[4]===3?'vta':null;pick(way&&ROUTES.some(r=>r.id===way)?{way}:{st:n})}
function nearSpot(x,y,X,Y){if(!on.spots)return;for(const[tx_,ty_,l,n]of tags)if(Math.abs(X-tx_)<l/2&&Math.abs(Y-ty_)<9)return n;
  let best,d=Math.max(9,11/k);SPOTS.forEach((p,n)=>{if(i<p[2])return;const q=Math.hypot(x-p[3][0],y-p[3][1]);if(q<d){d=q;best=n}});return best}
function inPark(x,y){if(!on.spots)return;const cx=landAt.c||(landAt.c=document.createElement('canvas').getContext('2d'));const n=SPOTS.findIndex(p=>p[0]==='park'&&i>=p[2]&&p[4].some(r=>cx.isPointInPath(new Path2D('M'+r[0]+' '+r[1]+'L'+r.slice(2).join(' ')+'Z'),x,y)));return n<0?undefined:n}
mp.addEventListener('click',e=>{if(moved>6)return;""")
rep("if(p)pick({mark:p.dataset.mark});else if(q)pick({way:q.dataset.way});else if(l&&!(sel&&!l))pick({land:l.dataset.land});else pick(null)});",
"""if(p)return pick({mark:p.dataset.mark});const[X,Y]=rel(e),x=(X-tx)/k,y=(Y-ty)/k,sp=nearSpot(x,y,X,Y),st=nearStreet(x,y,8/k);
  if(sp!==undefined)pick({spot:sp});else if(st&&(!q||st.d<3/k))pickStreet(st.n);else if(q)pick({way:q.dataset.way});else{const park=inPark(x,y);if(park!==undefined)pick({spot:park});else if(x>=-300&&x<=1640&&y>=-960&&y<=2212)pick({land:l?l.dataset.land:landAt(x,y,i),at:[x,y]});else pick(null)}});""")
rep("(MARKS.find(m=>m.id===sel.mark)):1;","(MARKS.find(m=>m.id===sel.mark)):sel.st!==undefined?live2(STREETS[sel.st]):sel.spot!==undefined?i>=SPOTS[sel.spot][2]:1;")
rep("if(!sel.land!=='farm'" if False else "if(sel.land!=='farm'&&!L[sel.land]){sel=null;c.hidden=true;return}","if(sel.at)sel.land=landAt(...sel.at,i);else if(sel.land!=='farm'&&!L[sel.land]){sel=null;c.hidden=true;return}")
# timeline hover label
rep('<div id="ticks"></div>','<div id="ticks"></div><div id="yt" hidden></div>')
rep("$('year').addEventListener('input',","""{const y=$('year'),t=$('yt');y.addEventListener('pointermove',e=>{const b=y.getBoundingClientRect(),n=Math.max(0,Math.min(17,Math.round((e.clientX-b.left-14)/(b.width-28)*17)));t.textContent=STEPS[n].d+' · '+STEPS[n].t;t.hidden=false;
  const p=y.parentNode.getBoundingClientRect(),w=t.offsetWidth;t.style.left=Math.max(6,Math.min(p.width-w-6,b.left-p.left+14+n/17*(b.width-28)-w/2))+'px'});
  for(const ev of['pointerleave','pointerup','pointercancel'])y.addEventListener(ev,()=>t.hidden=true)}
$('year').addEventListener('input',""")
rep(".r2{position:relative;padding:0 14px;height:44px}",".r2{position:relative;padding:0 14px;height:44px}\n#yt{position:absolute;bottom:40px;white-space:nowrap;background:#fff;color:#1b1a17;font-size:13px;font-weight:600;padding:4px 9px;border-radius:4px;box-shadow:0 2px 8px #0006;pointer-events:none;z-index:5}\n#yt[hidden]{display:none}")
rep('Rengstorff Park, Eagle Park, Los Altos High).','a date was found or a survey sheet labels them). Tap any street, school, park or patch of land for when it first shows.') if False else None
s=s.replace('or earlier only where an opening date was found (Rengstorff Park, Eagle Park, Los Altos High).','or earlier where a survey sheet labels them or a date was found. Tap any street, school, park or patch of land to see when it first shows.')
for rid,txt,src in [('central','It became a county expressway around 1962.','cexp'),('ca237','It was a four-lane expressway until the freeway upgrade of 1994–95.','sr237')]:
    a=s.index("{id:'%s',"%rid); w=s.index(",w:'",a)+4; e=s.index("'",w); assert '\\' not in s[w:e]
    r=s.index("r:[",e)+3
    s=s[:w]+s[w:e]+' '+txt+s[e:r]+"'%s',"%src+s[r:]
a=s.index("{id:'losaltos',"); w=s.index(",w:'",a)+4; e=s.index("'",w); s=s[:w]+'Southern Pacific built this line, the Mayfield Cutoff, between 1906 and 1908. Los Altos was planned around it: the first station in 1907 was two boxcars, and a depot followed in 1913. Peninsular Railway trolleys shared the route, running hourly from 1910 until about 1934 (sources give 1933 to 1935). Steam-era commuter trains continued after them, and service through Los Altos ended in January 1964. Freight included traffic on a private spur to Kaiser Cement’s Permanente quarry, and the southern part still serves as a freight line. North of there the rails came up, and Foothill Expressway was being built on the route by 1966. It is on the 1943, 1953 and 1961 surveys.'+s[e:]
r=s.index("r:[",w); e=s.index("]",r); s=s[:r]+"r:['mayfcut','lastn','penin','u1943','u1961','u1973'"+s[e:]
NEW={'mfp':('Master Facilities Plan 2019–2029, Conditions Analysis (Mountain View Whisman School District)','https://www.mvwsd.org/district_business/facilities/master_facilities_plan_2019-2029','Campus construction years.'),'waldorf':('Waldorf School moving to Mountain View (Mountain View Voice, 2011)','https://www.mv-voice.com/news/2011/03/22/waldorf-school-moving-to-mountain-view/','Rengstorff Avenue campus.'),'mvlamp':('District Master Plan, 2018 (Mountain View Los Altos High School District)', 'https://d16k74nzx9emoe.cloudfront.net/6dfb85b6-c495-4768-a827-760c3eeaf164.pdf', 'High school opening years.'),'gms':('Girls’ Middle School leaves Mountain View (Mountain View Voice, 2011)', 'https://www.mv-voice.com/news/2011/08/23/girls-middle-school-leaves-mountain-view', 'Move to Palo Alto.'),'mvpns':('Co-op preschool celebrates 50 years (Mountain View Voice, 2019)', 'https://www.mv-voice.com/news/2019/03/29/co-op-preschool-celebrates-50-years-in-mountain-view/', 'Nursery school history.'),'pact':('PACT’s new campus readies for first day (Mountain View Voice, 2009)','https://www.mv-voice.com/news/2009/08/18/pacts-new-campus-readies-for-first-day/','Stevenson PACT opening.'),'sfip': ('Student Facilities Improvement Plan, 2010 (Mountain View Whisman School District)', 'https://cdnsm5-ss12.sharpschool.com/UserFiles/Servers/Server_418774/File/District%20Business/Facilities/School%20Facilities%20Master%20Plan/sfip_presented_to_board_6may2010.pdf', 'School construction years.'), 'lasd': ('Our History (Los Altos School District)', 'https://www.lasdschools.org/ourhistory', 'School opening years.'), 'lasdw': ('Los Altos School District (Wikipedia)', 'https://en.wikipedia.org/wiki/Los_Altos_School_District', 'Gardner Bullis opening.'), 'mvtl': ('Mountain View History Timeline (Mountain View Historical Association)', 'https://www.mountainviewhistorical.org/mountain-view-history-timeline/', 'High schools and parks.'), 'vargas': ('Vargas Elementary opens (Mountain View Voice, 2019)', 'https://www.mv-voice.com/news/2019/08/19/at-long-last-mountain-view-whismans-new-vargas-elementary-school-opens-its-doors/', 'Opening date.'), 'gissv': ('German International School of Silicon Valley (Wikipedia)', 'https://en.wikipedia.org/wiki/German_International_School_of_Silicon_Valley', 'Move to the Whisman site.'), 'stfr': ('Saint Francis High School (Wikipedia)', 'https://en.wikipedia.org/wiki/Saint_Francis_High_School_(Mountain_View,_California)', 'Opening date.'), 'stjo': ('St. Joseph School profile (Private School Review)', 'https://www.privateschoolreview.com/st-joseph-school-mountain-view-profile', 'Founding year.'), 'mva': ('Mountain View Academy (Wikipedia)', 'https://en.wikipedia.org/wiki/Mountain_View_Academy_(Mountain_View,_California)', 'School history.'), 'khan': ('Khan Lab School (NAIS directory)', 'https://www.nais.org/school-directory/school/41449', 'Founding year.'), 'gunn': ('Gunn High School (Wikipedia)', 'https://en.wikipedia.org/wiki/Gunn_High_School', 'Opening date.'), 'pausd': ('Palo Alto Unified School District (Wikipedia)', 'https://en.wikipedia.org/wiki/Palo_Alto_Unified_School_District', 'School histories.'), 'hoover': ('Our History (Hoover Elementary)', 'https://hoover.pausd.org/about-us/our-history', 'First classes.'), 'sesd': ('School History (Sunnyvale School District)', 'https://bishop.sesd.org/about-us/who-we-are/school-history', 'Opening years.'), 'fremont': ('Fremont High School (Wikipedia)', 'https://en.wikipedia.org/wiki/Fremont_High_School_(Sunnyvale,_California)', 'Opening year.'), 'fuhsd': ('District History (Fremont Union High School District)', 'https://www.fuhsd.org/about-us/who-we-are/district-history', 'Opening years.'), 'jlee': ('Mountain View Parks (Juliana Lee)', 'https://julianalee.com/mountain-view/mountain-view-parks.htm', 'Heritage Park dedication.'), 'lastn': ('Los Altos station (Wikipedia)', 'https://en.wikipedia.org/wiki/Los_Altos_station', 'Station and depot dates.'), 'penin': ('Peninsular Railway (Wikipedia)', 'https://en.wikipedia.org/wiki/Peninsular_Railway_(California)', 'Trolley service.')}
add=''.join(json.dumps([k,*v],ensure_ascii=False)+',\n' for k,v in NEW.items() if f"['{k}'," not in s and f'["{k}",' not in s)
s=s.replace("const SRC=[\n","const SRC=[\n"+add,1)
assert s.count("const MARKS=[\n")==1
s=s.replace("const MARKS=[\n","const MARKS=[\n{id:'windtunnel',n:'Ames wind tunnels',at:ll(37.41517,-122.06213),f:9,t:17,c:'air',b:'D',w:"+json.dumps('Ames Research Center was set up in 1939 and finished its first wind tunnel in 1941. The giant 40-by-80-foot tunnel here opened in June 1944 and was then the largest in the world. An 80-by-120-foot test section was added to it in 1987. Nearby, the Unitary Plan tunnels were built from 1951 to 1956.')+",r:['ameswt','nasawt']},\n")
s=s.replace("const SRC=[\n","const SRC=[\n"+json.dumps(['ameswt','Moffett Field history (NASA Ames Historic Preservation)','https://historicproperties.arc.nasa.gov/h3historysite/three','Wind tunnel dates.'])+',\n'+json.dumps(['nasawt','The world’s largest wind tunnel (NASA)','https://www.nasa.gov/image-article/behold-worlds-largest-wind-tunnel/','The 40-by-80-foot tunnel.'])+',\n',1)
assert s.count('register of historic buildings.')==1
s=s.replace('register of historic buildings.','register of historic buildings. It shows in the 2020s because the building still stands: a property listing from September 2025 offers 124–126 Castro Street, built 1874.')
old='ph:[["The hospital entrance in 2020"'
assert s.count(old)==1 and s.count("PICDIM={")==1
views=[["The hospital on the 1961 survey map, among orchards","https://ngmdb.usgs.gov/topoview/","U.S. Geological Survey, public domain. A map view, not a photograph","hosp1961"],
       ["By the 1981 survey, new wings (in purple) had been added","https://ngmdb.usgs.gov/topoview/","U.S. Geological Survey, public domain. A map view, not a photograph","hosp1981"]]
s=s.replace(old,'ph:['+''.join(json.dumps(v,ensure_ascii=False)+',' for v in views)+'["The hospital entrance in 2020"')
s=s.replace("PICDIM={","PICDIM={hosp1961:[600,440],hosp1981:[600,440],")
old="path(d[1],'#45423b',3)"
assert s.count(old)==1
s=s.replace(old,"path(d[1],'#45423b',3.2)+path(d[1],'#fff',1.6)")
open('site/index.html','w').write(s)
exec(open('wide/stories.py').read())
exec(open('wide/poi.py').read())
exec(open('wide/finds.py').read())
exec(open('wide/malls.py').read())
exec(open('wide/hoods.py').read())
exec(open('wide/timeline.py').read())
exec(open('wide/schools.py').read())
exec(open('wide/parks2.py').read())
exec(open('wide/annex.py').read())
exec(open('wide/shift99.py').read())
exec(open('wide/owners.py').read())
exec(open('wide/roadfix.py').read())
exec(open('wide/thin_parks.py').read())
exec(open('wide/thin_marks.py').read())
