# McKelvey and Schaefer parks (with the flood basin ballfields) and Mercy-Bush Park. Run by click.py last.
import json,math
def m(la): return math.log(math.tan(math.pi/4+math.radians(la)/2))
def ring(e): return [v for q in e['geometry'] for v in (round((q['lon']+122.125)/.09*1521-76,1),round((m(37.445)-m(q['lat']))/(m(37.445)-m(37.352))*1979-63,1))]
E={e['id']:ring(e) for e in json.load(open('wide/mk2.json'))['elements']}
P=json.load(open('site/places.json'))
def park(n): return next(p for p in P if p[1]==n)
mk=park('McKelvey Ball Park')
mk[5]='In 1955 the city Recreation Commission decided to name this park for John Addison McKelvey of the Mountain View Berry Farm. It is first printed on the 1961 survey. It has long been a Little League home, with a 60-foot diamond and a 90-foot one known as Big McKelvey. The council approved a flood basin design for the site in 2013 with one vote against, and in 2011 had voted to keep the big diamond. The ballfields were rebuilt about 18 feet below street level so they can hold Permanente Creek’s water in a very large storm. The basin was completed in February 2020, with new bleachers, restrooms and a community room.'
mk[7]=['mvwiki','u1961','patchmk','mvv2015','mvv2020','vwpc']
pg=E[1086342630];xs,ys=pg[::2],pg[1::2];cx,cy=round(sum(xs)/len(xs)),round(sum(ys)/len(ys))
P.append(['park','Schaefer Park',17,[cx,cy],[pg],'A small city park beside McKelvey, with a playground, walking path and warm-season water and sand play. It opened along with the rebuilt McKelvey Park in 2020. A reader’s comment in the Mountain View Voice says it honours Don Schaeffer, a longtime St. Francis Acres resident and former head of the city’s parks and recreation; no official source for that was found. The shading marks the play area only.','A',['schaefer','mvv2020']])
mb=park('Mercy-Bush Park')
mb[2]=15;mb[6]='D';mb[7]=['omvna','evendo']
mb[5]='Neighbours helped design it: in April 2000 the Parks and Recreation Commission approved a plan developed from a drawing by 14-year-old Amy Davis, who lived nearby. The $400,000 budget came from fees paid by new housing, and completion was then expected in early 2001. The park’s plaque is reported to give a dedication date of March 26, 2007; why the dates differ was not found.'
json.dump(P,open('site/places.json','w'),separators=(',',':'),ensure_ascii=False)
s=open('site/index.html').read()
def rep(a,b):
    global s
    assert s.count(a)==1,a[:60]
    s=s.replace(a,b)
SRC={'patchmk':('Home Run for Big McKelvey (Patch, 2011)','https://patch.com/california/mountainview/homerun-for-big-mckelvey','The two diamonds.'),
'mvv2015':('McKelvey Park flood basin on the horizon (Mountain View Voice, 2015)','https://www.mv-voice.com/news/2015/08/18/mckelvey-park-flood-basin-on-the-horizon/','Approval and purpose.'),
'mvv2020':('Completed McKelvey Park project (Mountain View Voice, 2020)','https://www.mv-voice.com/news/2020/02/26/guest-opinion-completed-mckelvey-park-project-combines-flood-protection-with-recreation/','Opinion piece by a Valley Water director; reader comments below it.'),
'vwpc':('Permanente Creek Flood Protection (Valley Water)','https://www.valleywater.org/project-updates/permanente-creek-flood-protection','Completion.'),
'schaefer':('Schaefer Park (City of Mountain View)','https://www.mountainview.gov/Home/Components/FacilityDirectory/FacilityDirectory/72/671','Address and amenities.'),
'omvna':('OMVNA newsletter, April 2000','https://omvna.org/newsletter12-3.html','Mercy-Bush Park plan.'),
'evendo':('Mercy-Bush Park listing (Evendo)','https://evendo.com/locations/california/mountain-view/attraction/mercy-bush-park','Dedication date.')}
rep('const SRC=[\n','const SRC=[\n'+''.join(json.dumps([k,*v],ensure_ascii=False)+',\n' for k,v in SRC.items()))
rep('const MARKS=[',"const MARKS=[\n{id:'mkbasin',n:'McKelvey flood basin',at:[541,1193],f:17,t:17,c:'green',b:'D',w:"+json.dumps('These two ballfields sit in a basin about 18 feet deep and roughly 4.5 acres across. In a very large storm it takes water from Permanente Creek, which had flooded at least 11 times, most recently in 1998. Completed in February 2020. The diamonds are traced from OpenStreetMap.',ensure_ascii=False)+",r:['mvv2015','mvv2020','vwpc'],ph:[]},")
poly=lambda i,fill,op,extra:'<polygon data-mark="mkbasin" class="area" points="'+' '.join(f'{x},{y}' for x,y in zip(E[i][::2],E[i][1::2]))+f'" fill="{fill}" fill-opacity="{op}" {extra}/>'
fields=''.join(poly(i,'#c9a36a','.9','stroke="#1f5f99" stroke-width="1.6" stroke-dasharray="3 2"') for i in (30858022,31009217))
rep('  if(on.marks&&i>=3&&i<=10)wa=','  if(on.marks&&i>=17)wa+='+json.dumps(fields)+';\n  if(on.marks&&i>=3&&i<=10)wa=')
a=s.index('const STEPS=');starts=[];j=a
while len(starts)<18:
    j=s.index("{d:'",j+1);starts.append(j)
q=s.index('p:[',starts[17])+3;e=s.index("']",q)+1
s=s[:e]+",\n 'McKelvey Park reopened in 2020 with its ballfields sunk into a flood basin.[mvv2020][vwpc]'"+s[e:]
open('site/index.html','w').write(s)
print('parks2 done',cx,cy)
