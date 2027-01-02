# Libraries, market, churches, Latino community places, street and aerial photos, traced creeks,
# place icons, sectioned key, clickable census dots, deeper zoom, and labels kept off streets.
import json,math,os,re
from PIL import Image
def m_(la): return math.log(math.tan(math.pi/4+math.radians(la)/2))
def XY(la,lo): return [round((lo+122.125)/.09*1521-76,1),round((m_(37.445)-m_(la))/(m_(37.445)-m_(37.352))*1979-63,1)]
s=open('site/index.html').read()
def sub(old,new,count=1):
    global s
    assert s.count(old)>=1,old[:60]
    s=s.replace(old,new,count)
J=lambda v:json.dumps(v,ensure_ascii=False)

# ---------- creeks ----------
tr=json.load(open('wide/creeks_traced.json'))
def chains(ways):
    segs=[[XY(g['lat'],g['lon']) for g in w['geometry']] for w in ways]
    out=[]
    while segs:
        c=segs.pop()
        while True:
            for n,q in enumerate(segs):
                if q[0]==c[-1]: c=c+q[1:]
                elif q[-1]==c[-1]: c=c+q[::-1][1:]
                elif q[-1]==c[0]: c=q[:-1]+c
                elif q[0]==c[0]: c=q[::-1][:-1]+c
                else: continue
                segs.pop(n);break
            else: break
        out.append(c)
    return out
osm=json.load(open('wide/creeks_osm.json'))['elements']
G=dict(tr);segs={}
# traced off the 1899 sheet, which sits (-26,+32) from today's coordinates (see shift99.py)
for k in [k for k in G if k.endswith(('99','99a','99b'))]: G[k]=[[x+26,y-32] for x,y in G[k]]
for key,names in (('stevens',('Stevens Creek',)),('perm',('Permanente Creek','Permanente Diversion Channel'))):
    segs[key]=[]
    for n,c in enumerate(chains([w for w in osm if w['tags']['name'] in names])):
        k='%sOsm%d'%(key,n);G[k]=c;segs[key].append([k,11,'E'])
sub("Object.assign(G,LN);","Object.assign(G,LN);Object.assign(G,"+json.dumps(G,separators=(',',':'))+");")
def segjs(a): return '['+','.join("['%s',%s,%s]"%tuple(x) for x in a)+']'
sub("seg:[['stevens99',0,8],['stevens43',9,10],['stevens61',11,E]],w:'Three courses, from the 1899, 1943 and 1961 surveys. The 1899 line stands in for everything earlier.',r:['u1899','u1943','u1961']",
 "seg:"+segjs([['stevens99',0,8],['stevens43',9,10]]+segs['stevens'])+",w:'The courses to the 1950s are traced from the 1899 and 1943 survey sheets. From the 1960s on, today’s channel from OpenStreetMap is drawn. The 1899 line stands in for everything earlier, although creeks shift.',r:['u1899','u1943','osm']")
sub("seg:[['perm99a',0,8],['perm99b',0,8],['perm43',9,E]],w:'In 1899 the creek faded out near El Camino Real, with a separate channel nearer the bay. The 1943 survey shows them joined by a straight canal.',r:['u1899','u1943']",
 "seg:"+segjs([['perm99a',0,8],['perm99b',0,8],['perm43',9,10]]+segs['perm'])+",w:'On the 1899 survey, the earliest drawn here, the creek winds north and fades out near El Camino Real, with a separate channel nearer the bay. By the 1943 survey a straight canal joins them. A diversion channel built in 1959 sends most high flows east to Stevens Creek. The 1899 line is not necessarily the natural course.',r:['u1899','u1943','permw','osm']")

# ---------- pins ----------
marks=[];SRC=[]
def mark(id,n,at,f,t,c,w,r,b='D',g=None,ic=None,ph=None):
    d=dict(id=id,n=n,at=at,f=f,t=t,c=c,b=b,w=w,r=r,ph=ph or [])
    if g: d['g']=g
    if ic: d['ic']=ic
    marks.append(d)
def src(i,t,u,n=''): SRC.append([i,t,u,n])
src('lawrev','Empty Corridors: the closure and sale of surplus public schools (Santa Clara Law Review, 1976)','https://digitalcommons.law.scu.edu/lawreview/vol16/iss3/5','Hillview and Portola. Read from the Internet Archive copy.')
src('mvlib','History of the Library (Mountain View Public Library)','https://library.mountainview.gov/learn/mountain-view-history/history-of-the-library')
src('cfma','Mountain View Farmers’ Market (California Farmers’ Markets Association)','https://cafarmersmkts.com/mountain-view-farmers-market')
src('talon','20 years at the market (The Talon, Los Altos High School, 2014)','https://lahstalon.org/20-years-at-the-market')
src('colonia','The Mountain View Colonia, WWII–1960 (SJSU digital exhibit)','https://exhibits.sjsu.edu/s/b4sv/item/3392')
src('mvv2002','The birth and breaking of a forgotten community (Mountain View Voice, 2002)','https://www.mv-voice.com/morgue/2002/2002_09_06.history1.html')
src('dayw','Day Worker Center of Mountain View','https://www.dayworkercentermv.org/')
src('osmw','Places of worship (OpenStreetMap)','https://www.openstreetmap.org/','Locations.')
src('fpc','First Presbyterian Church celebrates 175 years (Los Altos Town Crier)','https://www.losaltosonline.com/community/first-presbyterian-church-of-mountain-view-celebrates-175-years-of-service/article_0240197e-b41b-47ee-80ce-b1a668137d6f.html')
src('mvbt','Our history (Mountain View Buddhist Temple)','https://mvbuddhisttemple.org/about-mvbt/our-history/')
src('stjw','Saint Joseph Parish (Wikipedia)','https://en.wikipedia.org/wiki/Saint_Joseph_Parish_(Mountain_View,_California)')
src('jsda','Mountain View Japanese Seventh-day Adventist Church','https://www.mvjsda.com/')
src('kannon','History of Kannon Do','https://kannondo.org/about-kannon-do/history/')
src('sbcsda','South Bay Chinese Seventh-day Adventist Church','https://sbcsda.com/about/')
src('pma','Peninsula Muslim Association','https://pmawebsite.org/aboutus.html')
src('stt','History of St. Timothy’s Episcopal Church','https://www.sttims.org/')
src('permw','Permanente Creek (Wikipedia)','https://en.wikipedia.org/wiki/Permanente_Creek')
src('mvpl','Mountain View Public Library photographs (Internet Archive)','https://archive.org/search?query=identifier%3Acmv_*')

# libraries
LB=dict(g=None,ic='library')
mark('libch','Public Library, in City Hall',[679,1073],6,10,'town','From April 1910 the library was on the first floor of the new City Hall, next to the city jail. Before that it had rooms from 1890, above the Rogers & Rogers store from 1905, then on Hope and Castro streets after the 1906 earthquake; those spots are not pinned. It moved out in 1952.',['mvlib'],ic='library')
mark('lib939','Public Library, 939 Dana Street',XY(37.39309,-122.08134),10,10,'town','When City Hall offices needed the space in 1952, the library moved into a converted store at 939 Dana Street with 17,000 volumes. It stayed until 1958.',['mvlib'],ic='library')
mark('lib585','Mountain View Public Library',XY(37.39030,-122.08344),10,17,'town','The first building made for the library opened at 585 Franklin Street in the summer of 1958, paid for by a $160,000 bond, and was enlarged in 1968. It was demolished and replaced by the present building, opened October 25, 1997, and remodelled in 2017–18. Bookmobile service began in 1964.',['mvlib'],ic='library')
mark('libtmp','Temporary library, Moffett and Middlefield',XY(37.40290,-122.06950),14,14,'town','From May 1996 until October 1997, while the new building went up on Franklin Street, the library worked from a temporary building on federal land at Moffett Boulevard and Middlefield Road. The exact spot at the corner is approximate.',['mvlib'],b='A',ic='library')
mark('market','Farmers’ market',XY(37.39338,-122.07406),14,17,'town','The Sunday market in the downtown Caltrain lot. The California Farmers’ Markets Association, which runs it, says it has served since 1994. By 2014 it had about 160 vendors and 6,000 visitors a week. Earlier sites are not drawn.',['cfma','talon'],b='D',ic='market')
# Latino community
mark('colonia','Washington Street, the Colonia',XY(37.39720,-122.07990),7,11,'people','Spanish families settled the streets north of the tracks in the 1920s; residents nicknamed the muddy neighborhood La Charca de la Rana, the frog pond. Mexican families joined during and after the Second World War, and it became the Mountain View Mexican Colonia. Women here founded Club Estrella, a mutual aid group, in 1948; its parades ran down Castro Street to St. Joseph’s. The Guadalupe Federal Credit Union followed about 1950. Widening Alma Street into Central Expressway removed about 20 homes, and in 1969 the widening of Bailey Avenue into Shoreline Boulevard took homes by eminent domain and displaced over 100 families.',['colonia','mvv2002','mvtimeline'],ic='people')
mark('castrocity','Castro City',XY(37.40300,-122.09500),5,17,'people','The University Park subdivision was laid out near Castro station in 1908. By the 1950s it was an affordable, mostly Latino neighborhood known as Castro City. The pin marks the area, not a building.',['mvtimeline','mvv2002'],b='A',ic='people')
mark('dayworker','Day Worker Center',XY(37.40025,-122.09162),14,17,'people','A non-profit formed in 1996 that connects day workers with employers, with English classes, meals, training and health services. It is now at 113 Escuela Avenue; where it met before that address was not found.',['dayw','mvtimeline'],ic='people')
mark('heritage','Heritage Park and Immigrant House',XY(37.41389,-122.09248),16,17,'people','Opened in 2016 on Rengstorff Avenue with a restored house of about 1880, to commemorate immigrant farmworkers.',['mvtimeline'],ic='people')
# churches, temples and other places of worship
F=lambda i,n,at,f,t,w,r,b='D': mark(i,n,at,f,t,'faith',w,r,b,g='faith',ic='faith')
F('stj1867','St. Joseph’s first chapel',XY(37.38190,-122.06500),3,4,'Mountain View’s first Catholic church, a small chapel opened in 1867 as a mission of Santa Clara, stood at El Camino Real and the Alviso road near Stevens Creek until the parish moved downtown in 1905. The pin is approximate.',['stjw','mvtimeline'],'A')
F('pres1','First Presbyterian Church, first building',XY(37.39150,-122.08050),2,4,'Cumberland Presbyterians formed a congregation in April 1851. Edward Dale built their first church in the late 1850s at Castro and Mercy streets. It was the first of four buildings; how long it stood was not found.',['fpc'],'A')
F('bud1','Buddhist temple, Dana and View streets',XY(37.39270,-122.07600),8,9,'The congregation, which began a Sunday school in 1932, leased the Mockbee building at Dana and View streets from 1934 as its first regular place of worship. It closed in 1942, when Japanese Americans were removed from the coast.',['mvbt','mvtimeline'],'A')
osmw={}
for e in json.load(open('wide/worship.json'))['elements']:
    n=e['tags'].get('name');c=e.get('center') or e
    if n: osmw.setdefault(n,[]).append((c['lat'],c['lon'],e['tags']))
def W(name,f,w=None,r=None,id=None,pick=0,label=None,b='D'):
    la,lo,t=osmw[name][pick]
    if w is None:
        ad=' '.join(filter(None,[t.get('addr:housenumber'),t.get('addr:street')]))
        w=('At %s. '%ad if ad else '')+'Its founding date was not found, so it is shown only on the present-day map.'
        r=['osmw']
    F(id or 'w'+re.sub(r'\W','',name)[:20]+str(pick),label or name,XY(la,lo),f,17,w,r,b)
W('Saint Athanasius Catholic Church',10,'A Catholic parish at 160 North Rengstorff Avenue, established in 1959.',['stjw','osmw'])
W('Mountain View Buddhist Temple',10,'A Jodo Shinshu temple. The congregation bought land on Stierlin Road, now Shoreline Boulevard, in 1954 and dedicated its temple-hall on April 28, 1957.',['mvbt'])
W('First Presbyterian Church of Mountain View',10,'The congregation dates to 1851. Its present church on Miramonte Avenue was built in 1958.',['fpc'])
W('Saint Timothy Episcopal Church',10,'Founded in May 1952 by a chaplain from Moffett Field; a mission until 1963, when it became a parish. Now on Grant Road; when it moved there was not found.',['stt'],b='A')
W('Mountain View Japanese Seventh Day Adventist Church',7,'Founded by Japanese pioneers in Mountain View in 1926. Shown at today’s address, 195 North Rengstorff Avenue; when it moved there was not found.',['jsda'],b='A')
W('Kannon Do Zen Meditation Center',15,'A Zen community that moved from a Los Altos garage to College Avenue in Mountain View in 1978, and dedicated its present temple on Rock Street in 2006.',['kannon'])
W('South Bay Chinese Seventh-day Adventist Church',16,'A Chinese Adventist congregation that began in Los Altos in the mid-1980s and acquired this property after selling its Los Altos one in late 2012.',['sbcsda'])
W('Peninsula Muslim Association',15,'Has gathered for Friday prayers since 2008 in a rented hall at 361 Villa Street.',['pma'])
for nm in ['Mountain View Chinese Christian Church','Valley Bible Fellowship Church','First Baptist Church of Mountain View','First Church of Christ Scientist','New Community Baptist Church','The Highway Community Church - MV','Church of Christ','Kingdom Hall of Jehovah\'s Witnesses','Iglesia ni Cristo','Saint Paul Lutheran Church','Peninsula Church in Christ','The Rock United Pentecostal Church','Iglesia de Dios Maranatha','Mountain View Korean Seventh-Day Adventist Church','ISKCON of Silicon Valley','Chinese Church In Christ','Mountain View Spanish Seventh Day Adventist Church','New Life Pentecostal Church of God','Trinity United Methodist Church','Church of Scientology of Silicon Valley','Zen Meditation Center']:
    if nm in osmw: W(nm,17)
    else: print('worship missing',nm)


# ---------- non-Christian places: their own symbols ----------
for nm,why in [('Zen Meditation Center',None),('ISKCON of Silicon Valley',None),('Amitasha Buddhist Society of USA',None),('Congregation Etz Chayim',None)]:
    k=next((n for n in osmw if n.split(';')[0]==nm),None)
    la,lo=osmw[k][0][:2] if k else (0,0)
    if k and -300<XY(la,lo)[0]<1640 and -960<XY(la,lo)[1]<2200: W(k,17,label=nm)
s_ic={'dharma':'M8 0a8 8 0 100 16a8 8 0 000-16zm0 2a6 6 0 110 12a6 6 0 010-12zM7.200 2h1.600v12H7.200zM2 7.200h12v1.600H2zM3.200 4.300l1.1-1.100l8.5 8.500l-1.100 1.100zM11.700 3.200l1.100 1.100l-8.500 8.500l-1.100-1.100zM8 5.800a2.200 2.200 0 100 4.400a2.200 2.200 0 000-4.400z',
 'crescent':'M9.500 1.200a7 7 0 100 13.600a5.800 5.800 0 110-13.600zM12 5l.8 1.900l2 .2l-1.500 1.300l.5 2L12 9.300l-1.800 1.100l.5-2L9.200 7.100l2-.2z',
 'magen':'M8 0l6.900 12H1.1zM8 16L1.1 4h13.8z','om':'M8 1c2 3 4 4 4 7a4 4 0 01-8 0c0-3 2-4 4-7zM2 12c3 4 9 4 12 0v2c-3 3-9 3-12 0z'}
# ---------- street photos ----------
roads={}
for f in ('wide/osm_big.json','wide/osm.json','wide/osm_south.json'):
    E=json.load(open(f))['elements'];N={e['id']:(e['lat'],e['lon']) for e in E if e['type']=='node'}
    for e in E:
        t=e.get('tags',{})
        if e['type']=='way' and t.get('name') and t.get('highway'): roads.setdefault(t['name'],[]).extend(N[i] for i in e['nodes'] if i in N)
def cross(a,b):
    A=roads[a];B=roads[b]
    d,p,q=min(((x[0]-y[0])**2+((x[1]-y[1])*.8)**2,x,y) for x in A for y in B)
    assert d<6e-6,(a,b,d)
    return XY((p[0]+q[0])/2,(p[1]+q[1])/2)
def first(a,*bs):
    for b in bs:
        try: return cross(a,b)
        except (KeyError,AssertionError): pass
    raise KeyError((a,bs))
LOC={'evelyn':('Castro and Front (Evelyn)',('Castro Street','West Evelyn Avenue','East Evelyn Avenue','Evelyn Avenue')),
 'villa':('Castro and Villa',('Castro Street','Villa Street','West Villa Street')),
 'dana':('Castro and Dana',('Castro Street','West Dana Street','East Dana Street','Dana Street')),
 'calif':('Castro and California',('Castro Street','California Street','West California Street')),
 'ecr':('El Camino and Castro',('Castro Street','West El Camino Real','East El Camino Real','El Camino Real')),
 'miram':('El Camino and Miramonte',('Miramonte Avenue','West El Camino Real','East El Camino Real','El Camino Real')),
 'bayshore':('Moffett and Bayshore',('Moffett Boulevard','Bayshore Freeway')),
 'bailey':('El Camino and Bailey (Shoreline)',('South Shoreline Boulevard','South Shoreline Boulevard','Miramonte Avenue','West El Camino Real','El Camino Real')),
 'baileytr':('Bailey Street at the tracks',('North Shoreline Boulevard','Central Expressway','West Evelyn Avenue')),
 'calderon':('El Camino and Calderon',('Calderon Avenue','West El Camino Real','East El Camino Real','El Camino Real')),
 'showers':('El Camino and Showers',('Showers Drive','West El Camino Real','El Camino Real')),
 'showcal':('California and Showers',('Showers Drive','California Street')),
 'villacal':('Villa and Calderon',('Calderon Avenue','East Villa Street','Villa Street')),
 'danacal':('Dana and Calderon',('Calderon Avenue','East Dana Street','Dana Street')),
 'hope':('Hope and California',('Hope Street','California Street','West California Street')),
 'villav':('Villa and View',('View Street','Villa Street','West Villa Street'))}
PH={'evelyn':'1116:1900 0912:1937 0913:1937 0914:1937 0920:1937',
 'villa':'1117:1895 0929:1904 0908:1910 0903:1915 0909:1915 0910:1927 0906:1936 0902:1937 1132:1946 1111:1950 0921:1953 0927:1955 1107:1955 1108:1955 1139:1957 1110:1959 1136:1959 1135:1959 1209:1961 1113:1965 0925:1977 1114:1979 1115:1987',
 'dana':'1215:1950 1211:1979','calif':'1280:1950 1281:1950 1208:1961 0937:1964','ecr':'1137:1957 1142:1957','miram':'1210:1961',
 'bayshore':'0936:1957 0939:1965','bailey':'1221:1959','baileytr':'1118:1970','calderon':'1222:1984','showers':'1231:1960',
 'showcal':'0993:1955','villacal':'1266:1959','danacal':'1216:1956','hope':'1122:1955','villav':'1125:1900'}
os.makedirs('site/photos',exist_ok=True)
DIM={}
def pic(key,path,width=640,ext='.jpg'):
    im=Image.open(path).convert('RGB');im.thumbnail((width,width))
    im.save('site/photos/'+key+ext,quality=74);DIM[key]=list(im.size)
def lib(num,caption=None):
    i='cmv_00'+num;md=json.load(open('streetpics/%s.json'%i))
    pic(i,'streetpics/%s.jpg'%i)
    st='Public domain' if 'Public Domain' in str(md.get('rights')) else 'Copyright status unknown'
    return [caption or md['title'],'https://archive.org/details/'+i,st+'. Mountain View Public Library',i]
period=lambda y:4 if y<1900 else 5+(y-1900)//10
decade=lambda y:'%ds'%(y//10*10)
for loc,items in PH.items():
    name,(a,*bs)=LOC[loc]
    try: at=first(a,*bs)
    except KeyError:
        if loc!='danacal': print('no corner',loc);continue
        # Dana stops short of Calderon, so take its eastern end
        at=XY(*max(roads['East Dana Street' if 'East Dana Street' in roads else 'Dana Street'],key=lambda q:q[1]))
    groups={}
    for it in items.split():
        n,y=it.split(':');y=int(y);groups.setdefault(period(y),[]).append((y,n))
    for p,g in groups.items():
        mark('ph_%s_%d'%(loc,p),'Photos: %s, %s'%(name,decade(g[0][0])),at,p,p,'photo','Views from the %s in the Mountain View Public Library’s collection. The pin marks the corner named for the picture; exactly where the camera stood is not recorded.'%decade(g[0][0]),['mvpl'],b='A',g='photo',ic='photo',ph=[lib(n) for _,n in sorted(g)])

# ---------- Moffett Field from the air ----------
got=json.load(open('morepics/got.json'))
def com(k,caption):
    r=got[k];pic(k,'morepics/%s.img'%k,ext='.webp')
    return [caption,r['page'],('%s, %s, via Wikimedia Commons'%(r['by'][:50],r['lic'])) if r['lic']!='Public domain' else 'Public domain, via Wikimedia Commons',k]
aer={8:[lib('1154'),lib('1155')],11:[lib('0938')],13:[lib('1165'),lib('1161')],17:[]}
if 'moff1935' in got: aer[8].insert(1,com('moff1935','Hangar and aircraft at Moffett Field, 1935'))
if 'moff2024' in got: aer[17].append(com('moff2024','Hangars 2 and 3 from the air, 2024'))
if os.path.exists('morepics/naip.img'):
    pic('naip','morepics/naip.img',ext='.webp')
    aer[17].append(['Recent aerial imagery of Moffett Field (USGS The National Map)','https://basemap.nationalmap.gov/arcgis/rest/services/USGSImageryOnly/MapServer','Public domain. U.S. Geological Survey','naip'])
for p,ph in aer.items():
    if ph: mark('moffair%d'%p,'Moffett Field from the air, %s'%('%ds'%(1900+(p-5)*10)),XY(37.4153,-122.0490),p,p,'air','Aerial views of the airfield from this decade. No freely available views were found for the 1940s, 1950s, 1970s or the 1990s to 2010s; the survey sheets show the field for several of those years.',['mvpl'],g='photo',ic='photo',ph=ph)

# Commons photos of places already pinned
def addph(id,entry):
    global s
    j=re.search("\\{id:['\"]%s['\"],"%id,s).start();e=j+re.search("\\n\\{(id:|\"id\":)|\\n\\];",s[j+5:]).start()+5;seg=s[j:e];k=re.search("\"?ph\"?:\\s*\\[",seg).end()
    tail='' if seg[k]==']' else ','
    s=s[:j]+seg[:k]+J(entry)+tail+seg[k:]+s[e:]
if 'stjoseph' in got: addph('stj',com('stjoseph','St. Joseph’s Church today'))
if 'station25' in got: addph('depot',com('station25','The station platforms today'))
if 'lakepan' in got: addph('lake',com('lakepan','Shoreline Lake'))
j=re.search("\\{id:['\"]stj['\"],",s).start();k=j+re.search("[\"'],\\s*\"?r\"?:\\s*\\[",s[j:]).start()
s=s[:k]+' It was the heart of the Mexican and Spanish community on Washington Street, whose Club Estrella parades ended in a mass and fiesta here.'+s[k:]
for extra in (libpic for libpic in ['0332','0330']):
    if os.path.exists('streetpics/cmv_00%s.jpg'%extra):
        for d in marks:
            if d['id']=='lib585': d['ph'].append(lib(extra))

for d in marks:
    if d.get('g')=='faith':
        for pat,ic in (('Buddh|Zen|Kannon','dharma'),('Muslim','crescent'),('Etz Chayim','magen'),('ISKCON','om')):
            if re.search(pat,d['n']): d['ic']=ic
# schools get a cap, not the town-landmark house
def _cap(m): return m.group(0)
sub('const PICDIM={','const PICDIM={'+''.join('"%s":%s,'%(k,J(v)) for k,v in DIM.items()))
sub('const SRC=[\n','const SRC=[\n'+''.join(J(x)+',\n' for x in SRC))
sub('const MARKS=[\n','const MARKS=[\n'+''.join(J(d)+',\n' for d in marks))
# the photo path rule assumed .jpg only for library pictures, .webp otherwise: still true for these

# ---------- icons, layers, key ----------
sub("const MC={","const MC={school:'#6a3fb5',faith:'#3d4f9e',photo:'#33383a',")
ICON={'faith':'M8 1l5 5v9H3V6zM7 6h2v2h2v2H9v4H7v-4H5V8h2z','library':'M2 3c2-1 4-1 6 1c2-2 4-2 6-1v10c-2-1-4-1-6 1c-2-2-4-2-6-1z','market':'M2 6h12l-1.5 8h-9zM5 6l3-5l3 5H9.5L8 3.500L6.5 6z','photo':'M2 5h3l1.5-2h3L11 5h3v8H2zM8 6.5a2.5 2.5 0 100 5a2.5 2.5 0 000-5z','people':'M5.5 3a2.2 2.2 0 11-.1 0zM11 4a1.8 1.8 0 11-.1 0zM1.500 14c0-6 8-6 8 0zM9.500 14c.5-3-.3-4-1-5c3-2 6 0 6 5z','tech':'M4 4h8v8H4zM5 1h2v3H5zM9 1h2v3H9zM5 12h2v3H5zM9 12h2v3H9zM1 5h3v2H1zM1 9h3v2H1zM12 5h3v2h-3zM12 9h3v2h-3z','town':'M2 15V7l6-5l6 5v8H9.500v-4h-3v4z','air':'M7 1h2v5l6 4v2l-6-2v3l2 1.500V16l-3-1l-3 1v-1.500L7 13v-3l-6 2v-2l6-4z','water':'M8 1c3 5 5 7 5 9.500a5 5 0 01-10 0C3 8 5 6 8 1z','rail':'M4 2h8v9l2 4h-2l-1-2H5l-1 2H2l2-4zM5 4v3h6V4z','green':'M8 1l5 7h-2l3 4H9v3H7v-3H2l3-4H3z','farm':'M14 2C5 2 2 7 3 12l-2 3h2l2-2c6 2 10-3 9-11z','work':'M1 15V7l4 2V7l4 2V7l2 1V2h3v13z','fun':'M8 1l2 5h5l-4 3.500l1.500 5.500L8 11.800L3.500 15L5 9.500L1 6h5z'}
ICON['people']='M5 2a2.4 2.4 0 100 4.8a2.4 2.4 0 000-4.8zM11.500 3.500a2 2 0 100 4a2 2 0 000-4zM1 14c0-7.500 8.500-7.500 8.500 0zM10 14c0-2-.4-3.500-1.300-4.700c3-2.200 6.300 0 6.300 4.700z'
ICON['faith']='M7 0h2v2h2.2v2H9v2l3.500 3.300v1.2l3 2V16H9.800v-3a1.800 1.800 0 00-3.600 0v3H.5v-5.500l3-2V9.300L7 6V4H4.800V2H7z'
s_ic['school']='M8 2l8 3.800l-8 3.800l-8-3.800zM3.500 8.500l4.500 2.100l4.500-2.100v3.500c-2 2.500-7 2.500-9 0zM13.800 7l1.200-.5v5.500h-1.200z'
ICON.update(s_ic)
sub("// ---------- landmarks ----------","// ---------- landmarks ----------\nconst ICON="+J(ICON)+";\nconst icon=m=>ICON[m.ic||m.c]||ICON.town;")
sub("$('pins').innerHTML=on.marks?MARKS.filter(m=>i>=m.f&&i<=m.t).map(m=>`<button class=\"pin${sel&&sel.mark===m.id?' sel':''}\" data-mark=\"${m.id}\" style=\"--c:${MC[m.c]}\" aria-label=\"${esc(m.n)}\"><i></i>",
    "$('pins').innerHTML=MARKS.filter(m=>on[m.g||'marks']&&i>=m.f&&i<=m.t).map(m=>`<button class=\"pin ${m.g||''}${sel&&sel.mark===m.id?' sel':''}\" data-mark=\"${m.id}\" style=\"--c:${MC[m.c]}\" aria-label=\"${esc(m.n)}\" title=\"${esc(m.n)}\"><i><svg viewBox=\"0 0 16 16\" aria-hidden=\"true\"><path d=\"${icon(m)}\" fill=\"#fff\" fill-rule=\"evenodd\"/></svg></i>")
sub("<span aria-hidden=\"true\">${esc(m.n)}</span></button>`).join(''):'';","<span aria-hidden=\"true\">${esc(m.n)}</span></button>`).join('');")
sub(".pin.sel i{width:22px;height:22px}",".pin.sel i{width:22px;height:22px}\n.pin i{display:grid;place-items:center;border-width:1.5px;box-sizing:content-box;width:13px;height:13px}\n#pins .pin i svg{position:static;display:block;width:10px;height:10px;overflow:visible}\n#pins .pin.sel i svg{width:15px;height:15px}\n.pin.photo i{border-radius:3px}\n#pins .pin i:has(path[d^=\'M7 0\']){width:16px;height:16px}\n#pins .pin i:has(path[d^=\'M7 0\']) svg{width:13px;height:13px}\n.pin.u span{left:50%;right:auto;top:6px;translate:-50% -50%}\n.pin.d span{left:50%;right:auto;top:38px;translate:-50% -50%}\n#keylist li.kh{font-weight:700;margin-top:9px;border-top:1px solid #0002;padding-top:6px;display:block}\n#keylist li.kh:first-child{margin-top:0;border-top:0}\n#pop circle.hit{cursor:pointer;fill:transparent}\n#pop circle.hit:hover,#pop circle.hit:focus{stroke:var(--red);stroke-width:2;outline:none}")
sub('<button class="chip" id="l-hoods"','<button class="chip" id="l-faith" aria-pressed="true">Places of worship</button><button class="chip" id="l-photo" aria-pressed="true">Photos</button><button class="chip" id="l-hoods"')
sub("['land','ways','marks','city','then','spots','hoods']","['land','ways','marks','faith','photo','city','then','spots','hoods']",2)
s,n=re.subn(r"(const on=\{)",r"\1faith:true,photo:true,",s);assert n==1
# key in sections
a=s.index('function keyRows(L){');b=s.index('\n// ---------- names on the map',a)
k=s[a:b]
k=k.replace("function keyRows(L){let h='';","function keyRows(L){const H=t=>`<li class=\"kh\">${t}</li>`;let h=H('Places');const seen=new Map();for(const m of MARKS)if(on[m.g||'marks']&&i>=m.f&&i<=m.t&&!seen.has(m.ic||m.c))seen.set(m.ic||m.c,MC[m.c]);const PN={school:'High school or landmark school',faith:'Church',dharma:'Buddhist temple or Zen centre',crescent:'Muslim place of worship',magen:'Synagogue',om:'Hindu temple',library:'Library',market:'Market',photo:'Photos',people:'People and community',tech:'Technology company',town:'Town landmark',air:'Aviation and research',water:'Water and landings',rail:'Railway',green:'Park or open space',farm:'Farming',work:'Industry',fun:'Entertainment'};for(const[c,col]of seen)h+=`<li><svg viewBox=\"0 0 26 14\"><circle cx=\"13\" cy=\"7\" r=\"7\" fill=\"${col}\"/><path d=\"${ICON[c]}\" transform=\"translate(8.2 2.2) scale(.6)\" fill=\"#fff\"/></svg>${PN[c]}</li>`;if(on.spots&&SPOTS.some(p=>i>=p[2]))h+='<li><svg viewBox=\"0 0 26 14\"><rect x=\"6\" y=\"1\" width=\"14\" height=\"12\" fill=\"#5fa845\"/></svg>Park grounds</li><li><svg viewBox=\"0 0 26 14\"><path d=\"M13 1l6 6l-6 6l-6-6Z\" fill=\"#6a3fb5\"/></svg>School</li>';if(on.land||on.agri)h+=H('Land');",1)
old="(on.spots&&SPOTS.some(p=>i>=p[2])?'<li><svg viewBox=\"0 0 26 14\"><rect x=\"6\" y=\"1\" width=\"14\" height=\"12\" fill=\"#5fa845\"/></svg>Park</li><li><svg viewBox=\"0 0 26 14\"><path d=\"M13 1l6 6l-6 6l-6-6Z\" fill=\"#6a3fb5\"/></svg>School</li>':'')+"
assert old in k;k=k.replace(old,'')
assert "if(on.ways)h+=ln('fwy'" in k;k=k.replace("if(on.ways)h+=ln('fwy'","if(on.ways)h+=H('Roads and rail')+ln('fwy'")
assert "return h+`<li>" in k;k=k.replace("return h+`<li>","return h+H('Water and boundaries')+`<li>")
s=s[:a]+k+s[b:]

# ---------- census dots ----------
sub("d.map(q=>`<circle cx=\"${X(q[0])}\" cy=\"${Y(q[1])}\" r=\"2.6\" fill=\"var(--ink)\"/>`).join('')","d.map(q=>`<circle cx=\"${X(q[0])}\" cy=\"${Y(q[1])}\" r=\"2.6\" fill=\"var(--ink)\"/>`).join('')")
j=s.index('function popChart');e=s.index('\nconst GR=',j);fn=s[j:e].rstrip()
assert fn.endswith('}')
fn=fn[:-1]+";for(const q of d){const c=document.createElementNS('http://www.w3.org/2000/svg','circle'),t=`${q[0]} census: ${q[1].toLocaleString('en-US')} people`,pick=()=>{stop();go(STEPS.findIndex((p,n)=>n!=5&&p.pop&&p.pop[0]===q[0]))};for(const[a,b]of[['class','hit'],['cx',X(q[0])],['cy',Y(q[1])],['r',9],['tabindex',0],['role','button'],['aria-label',t]])c.setAttribute(a,b);c.innerHTML=`<title>${t}</title>`;c.onclick=pick;c.onkeydown=ev=>{if(ev.key==='Enter'||ev.key===' '){ev.preventDefault();pick()}};v.appendChild(c)}}"
s=s[:j]+fn+s[e:]
sub('id="pop" role="img"','id="pop" role="group"')

# ---------- zoom and labels ----------
s,n=re.subn(r"Math\.min\(6,",'Math.min(24,',s);assert n>=2
# pin names: try right, left, above, below, and prefer a spot that covers no street
a=s.index('  for(const[e,x,y,m]of order){const s=e.lastChild');b=s.index('  // road names',a)
s=s[:a]+'''  const lines=[];{const add=(p)=>{for(let j=0;j+1<p.length;j++){const a=tx+p[j][0]*k,b=ty+p[j][1]*k,c=tx+p[j+1][0]*k,d=ty+p[j+1][1]*k;if(Math.max(a,c)<0||Math.min(a,c)>w||Math.max(b,d)<0||Math.min(b,d)>h)continue;lines.push([a,b,c,d])}};
    if(on.ways&&mode!=='survey'){for(const r of ROUTES)for(const sg of live(r))add(G[sg[0]]);if(k>=1.4)for(const st of STREETS){if(!live2(st))continue;const p=st[3],q=[];for(let j=0;j+1<p.length;j+=2)q.push([p[j],p[j+1]]);add(q)}}}
  const covers=(X,Y,bw,bh)=>{const x0=X-bw/2,x1=X+bw/2,y0=Y-bh/2,y1=Y+bh/2;let n=0;for(const[a,b,c,d]of lines){if(Math.max(a,c)<x0||Math.min(a,c)>x1||Math.max(b,d)<y0||Math.min(b,d)>y1)continue;let t0=0,t1=1,ok=true;for(const[p,q]of[[-(c-a),a-x0],[c-a,x1-a],[-(d-b),b-y0],[d-b,y1-b]]){if(p===0){if(q<0){ok=false;break}}else{const t=q/p;if(p<0)t0=Math.max(t0,t);else t1=Math.min(t1,t)}}if(ok&&t0<=t1&&++n>3)break}return n};
  for(const[e,x,y,m]of order){const s=e.lastChild,l=m.n.length*7.1+6,picked=sel&&sel.mark===m.id,faith=m.g==='faith';
    const want=m.g!=='photo'&&(picked||(faith?k>1.8:k>.33||m.c==='tech'));let best=null;
    if(want)for(const[side,X,Y]of[['r',x+14+l/2,y],['l',x-14-l/2,y],['u',x,y-17],['d',x,y+17]]){if(X-l/2<4||X+l/2>w-4||Y<10||Y>h-10||hitb(X,Y,l,15))continue;const n=covers(X,Y,l-6,13);if(!best||n<best[0])best=[n,side,X,Y];if(!n)break}
    const show=best&&(!best[0]||picked||k>.8);s.style.display=show?'':'none';for(const c of['l','u','d'])e.classList.toggle(c,!!show&&best[1]===c);if(show)box.push([best[2],best[3],l,17])}
'''+s[b:]
# side street names sit just above their line, and a long name can repeat far along it
a=s.index('  if(k<1.4)return;const best=new Map();');b=s.index('// ---------- derived lines',a)
s=s[:a]+'''  if(k<1.4)return;const all=new Map();
  for(const s of STREETS){const[n,,,p]=s;if(!n||!live2(s))continue;for(let j=0;j+3<p.length;j+=2){const x=tx+p[j]*k,y=ty+p[j+1]*k,dx=(p[j+2]-p[j])*k,dy=(p[j+3]-p[j+1])*k,X=x+dx/2,Y=y+dy/2,d=Math.hypot(dx,dy);
    if(X<30||X>w-30||Y<20||Y>h-20)continue;(all.get(n)||all.set(n,[]).get(n)).push([d,X,Y,Math.atan2(dy,dx)*57.2958])}}
  const names=[...all].map(([n,c])=>[n,c.sort((a,b)=>b[0]-a[0])]).sort((a,b)=>b[1][0][0]-a[1][0][0]);
  for(const[n,c]of names){const l=n.length*6.4,done=[];for(const[d,X0,Y0,a]of c){if(done.length>=3)break;if(done.some(q=>Math.hypot(q[0]-X0,q[1]-Y0)<220)||done.length&&d<l*.5)continue;
    const an=a>90?a-180:a<-90?a+180:a,ca=Math.abs(Math.cos(an/57.3)),sa=Math.abs(Math.sin(an/57.3)),bw=l*ca+11*sa,bh=l*sa+11*ca;
    for(const side of[1,-1]){const X=X0+Math.sin(an/57.3)*9*side,Y=Y0-Math.cos(an/57.3)*9*side;if(hitb(X,Y,bw*.8,bh*.8))continue;box.push([X,Y,bw*.9,bh*.9]);txt(n,X,Y,11,'#3a3732',an);done.push([X0,Y0]);break}}}}
'''+s[b:]
sub('>Neighborhoods</button>','>Today’s Neighborhoods</button>')
# dates read as "1950s to present", with a note on how each was worked out
j=s.index('const span=');e=s.index('\n',j)
s=s[:j]+"const span=(a,b)=>{const A=STEPS[a].d,B=b===4?'1890s':STEPS[b].d;return b===17?A+' to present':a===b?A:A+' to '+B};\nconst HOW={S:'Read from USGS survey sheets (1899, 1943, 1953, 1961, 1973, 1981 and 1991) and today’s map. The first date is the earliest one that shows it, so it may be older. “To present” means the later ones or today’s map still have it.',D:'Taken from the written sources listed on this card. The first date is when they say it opened or first appears.',A:'An estimate, or only partly documented. The text and sources on this card say what is uncertain.'};"+s[e:]
old='<span class="basis">${BAS[b]}</span></p>'
assert old in s
s=s.replace(old,'<button type="button" class="how" aria-label="How this date was worked out" aria-expanded="false" onclick="const n=this.parentNode.nextElementSibling;n.hidden=!n.hidden;this.setAttribute(\'aria-expanded\',!n.hidden)">i</button></p><div class="howt" hidden><p><b>${BAS[b]}.</b> ${HOW[b]||HOW.D}</p>${r&&r.length?\'<p><b>Sources for this item</b></p>\'+refList(r):\'\'}</div>')
sub("#keylist li.kh{","#card .how{display:inline-grid;place-items:center;width:18px;height:18px;border-radius:50%;border:1.5px solid currentColor;font:italic 700 12px/1 Georgia,serif;padding:0;margin-left:4px;vertical-align:middle;cursor:pointer;background:transparent;color:inherit}\n#card .howt{font-size:13px;line-height:1.4;opacity:.8;margin:4px 0 8px}\n#keylist li.kh{")

# Centre Street does not cross Highway 237: the link ends once 237 appears on the 1973 sheet
S=json.load(open('site/streets.json'));cut=0
for r in list(S):
    if r[0]=='Centre Street' and r[3][-4:]==[821,1288,813,1284]:
        r[3]=r[3][:-2];S.append(['Centre Street',r[1],r[2],[821,1288,813,1284],0,11]);cut+=1
assert cut==1
for r in S:
    if r[0]=='Centre Street' and len(r)==4 and r[3][-4:]==[813,1284,821,1288]: r[3]=r[3][:-2];cut+=1
assert cut==2
json.dump(S,open('site/streets.json','w'),separators=(',',':'),ensure_ascii=False)
# computer-reading caveat goes behind the how-do-we-know button
sub("why+=' The sheets were read by computer, so this can be wrong. No exact construction date was found.';","card.note=' The sheets were read by computer, so this can be wrong. No exact construction date was found.';")
sub("function card(){","function card(){card.note='';")
sub("${HOW[b]||HOW.D}","${HOW[b]||HOW.D}${card.note||''}")
sub("wn:q[4]===4?'Drawn in every period':'Drawn from the '+STEPS[f].d","wn:q[4]===4?'Every period':q[5]===undefined?STEPS[f].d+' to present':STEPS[f].d+' to '+STEPS[q[5]].d")
sub('aria-expanded\\\',!n.hidden)">i</button>','aria-expanded\\\',!n.hidden)">?</button>') if False else None
assert '>i</button></p><div class="howt"' in s
s=s.replace('>i</button></p><div class="howt"','>?</button></p><div class="howt"')
s=s.replace('font:italic 700 12px/1 Georgia,serif','font:700 12px/1 "Public Sans",system-ui,sans-serif')
# sources now live behind the button, so drop the second list under each card
sub("</ul><h3>Sources</h3>':''}${refList(r)}","</ul>':''}")
if "'</ul><h3>Sources</h3>'}" in s: sub("'</ul><h3>Sources</h3>'}","'</ul>'}")
_n=0;_out=[]
for line in s.split('\n'):
    if line.startswith(('{"id"',"{id:")):
        nm=re.search(r"""(?:"n"|\bn):\s*(['"])(.*?)(?<!\\)\1""",line)
        if nm and re.search(r'School\b',nm.group(2)) and not re.search(r"""["']?g["']?:\s*["'](faith|photo)""",line):
            line,c=re.subn(r"""((?:"c"|\bc):\s*)(['"])town\2""",r"\1\2school\2",line);_n+=c
    _out.append(line)
s='\n'.join(_out);print('school pins',_n)
exec(open('wide/more.py').read())
exec(open('wide/icons2.py').read())
exec(open('wide/names.py').read())
open('site/index.html','w').write(s)
print('filled extra: %d pins, %d pictures, creeks %s'%(len(marks),len(DIM),{k:len(v) for k,v in segs.items()}))
