# School grounds (today's outlines from OpenStreetMap) and the olive oil company correction. Run by click.py last.
import json,math
def m(la): return math.log(math.tan(math.pi/4+math.radians(la)/2))
def ll(g): return [v for q in g for v in (round((q['lon']+122.125)/.09*1521-76,1),round((m(37.445)-m(q['lat']))/(m(37.445)-m(37.352))*1979-63,1))]
def inside(p,r):
    x,y=p;c=False;P=list(zip(r[::2],r[1::2]))
    for (ax,ay),(bx,by) in zip(P,P[1:]+P[:1]):
        if (ay>y)!=(by>y) and x<(bx-ax)*(y-ay)/(by-ay)+ax: c=not c
    return c
def join(ws):
    "chain a relation's outer ways into closed rings"
    ws=[list(w) for w in ws];rings=[]
    while ws:
        r=ws.pop(0)
        while r[0]!=r[-1]:
            for i,w in enumerate(ws):
                if w[0]==r[-1]: r+=w[1:];ws.pop(i);break
                if w[-1]==r[-1]: r+=w[::-1][1:];ws.pop(i);break
            else: break
        rings.append(r)
    return rings
areas=[]
for e in json.load(open('wide/schools_osm.json'))['elements']:
    rs=[e['geometry']] if e['type']=='way' else join([x['geometry'] for x in e['members'] if x.get('role')=='outer' and 'geometry' in x])
    areas.append((e.get('tags',{}).get('name'),[ll(r) for r in rs]))
P=json.load(open('site/places.json'));done=[]
NOTE=' The shaded grounds are today’s property outline from OpenStreetMap, which may differ from the grounds in earlier decades.'
for p in P:
    if p[0]=='park': continue
    hit=[a for a in areas if any(inside(p[3],r) for r in a[1])] or [a for a in areas if a[0]==p[1] and a[1] and math.dist(a[1][0][:2],p[3])<60]
    if not hit: continue
    # the smallest area holding the pin is the school's own
    p[4]=min(hit,key=lambda a:max(a[1][0][::2])-min(a[1][0][::2]))[1]
    p[5]+=NOTE;done.append(p[1])
json.dump(P,open('site/places.json','w'),separators=(',',':'),ensure_ascii=False)
s=open('site/index.html').read()
def rep(a,b):
    global s
    assert s.count(a)==1,a[:60]
    s=s.replace(a,b)
rep("for(const[t,,f,q,r]of SPOTS){if(i<f)continue;","for(const[t,,f,q,r]of SPOTS){if(i<f)continue;if(t!=='park'&&r.length)g0+=r.map(p=>dOf(p)+'Z').join('');")
rep("let g='',c='';for(const[t,,f,q,r]","let g='',c='',g0='';for(const[t,,f,q,r]")
a=s.index('const spotSvg=');b=s.index('return',s.index('for(const[t,,f,q,r]',a))
k=s.index('return',b)
s=s[:k]+"""if(g0)g0='<path d="'+g0+'" fill="#8b5fd0" fill-opacity=".38" stroke="#4b2a85" stroke-width="1.3" stroke-linejoin="round" pointer-events="none"/>';return g0+"""+s[k+len('return'):]
x=s.index('function inPark');y=s.index('\n',x)
seg=s[x:y];assert seg.count("p[0]==='park'&&")==1
s=s[:x]+seg.replace("p[0]==='park'&&","")+s[y:]
i=s.index('id:"ambra"');j=s.index('ph:[',i)
seg=s[i:j]
new=seg.replace('n:"Ambra Olive Oil Company"','n:"Ambra olive oil factory"').replace('t:17','t:15')
a0=new.index('w:"')+3;a1=new.index('",r:[',a0)
new=new[:a0]+"Ambra Olive Oil Company pressed oil at 987 North Rengstorff Avenue. The city’s register dates the building 1930; another timeline says the company opened in 1926. It no longer operates. In 2025 the Mountain View Voice called it a former olive oil factory, now a house, owned by the Ambra family for generations. The year it stopped is not known, so the pin is shown only through the 2000s."+new[a1:]
new=new.replace('r:["hreg", "tl"]','r:["hreg", "tl", "mvvambra"]')
s=s[:i]+new+s[j:]
rep('const SRC=[\n','const SRC=[\n["mvvambra","Mountain View approves 15-story project (Mountain View Voice, 2025)","https://www.mv-voice.com/housing/2025/11/19/mountain-view-approves-15-story-builders-remedy-project-near-highway-101/","The former olive oil factory."],\n')
i=s.index("id:'hosp'");j=s.index(',\n {',i) if False else s.index('"hosp"]',i)+len('"hosp"]')
s=s[:j]+',["The site sign during construction, in a Town Crier article","https://www.losaltosonline.com/community/hospital-s-60th-birthday-prompts-outpouring-from-public-officials/article_a64ec924-102e-11ec-a8af-df463d4cebd4.html","Photo courtesy of El Camino Hospital"],["The hospital’s sculpture, 1991","https://archive.org/details/cmv_000033","Mountain View Public Library"]'+s[j:]
open('site/index.html','w').write(s)
print('school grounds',len(done))
