# Places and events from the Historical Association's timeline that the map lacked. Run by click.py last.
import json
s=open('site/index.html').read()
def rep(a,b):
    global s
    assert s.count(a)==1,a[:60]
    s=s.replace(a,b)
EST=' The pin’s position is estimated from the address.'
M=[ # id,name,at,first,last,category,text
('junction','Junction Inn',[466,1108],5,9,'town','A popular roadhouse at El Camino Real and El Monte Avenue, a spot known as The Junction, from about 1906. It became a speakeasy during Prohibition and burned down in 1941.'),
('townhall','First Town Hall',[672,1080],5,10,'town','Its cornerstone was laid in 1909 on the southwest corner of California and Castro streets, after a parade down Castro. The Mission Revival building held the library, courtroom, police station and jail until the city outgrew it in 1959.'),
('chinatown','Chinatown, Villa and View streets',[743,1044],4,7,'town','Yuen Lung opened a store at this corner, by one account in 1879, and other Chinese and Japanese businesses gathered around it. The timeline does not say when the quarter faded.'),
('pickle','California Supply pickle plant',[664,1005],6,11,'town','A pickle packing plant that opened in 1915 at Franklin and Villa streets. It was demolished in 1963, and the police and fire building stands there now.'+EST),
('minton','Minton Lumber Company',[760,1038],6,16,'town','Established in 1911 on Front Street, now Evelyn Avenue. When it closed in 2010 it was the oldest business still operating in Mountain View.'+EST),
('spanish','Spanish Town',[702,948],7,11,'town','North of the tracks, by the 1920s many homes on Alma, Washington and Jackson streets belonged to immigrants from Spain. Residents called it La Charca de la Rana, the frog pond, for its muddy unpaved streets. It later became a Mexican American neighborhood, partly destroyed when Bailey Avenue was widened in 1969, displacing over 100 families.'),
('arrow','Arrow Development',[762,922],9,11,'town','Four engineers founded it in 1946 at 243 Moffett Boulevard. It built the original rides for Disneyland, including the Matterhorn, and pioneered the tubular steel roller coaster. The timeline does not say when it left this site.'+EST),
('ferry','Ferry-Morse Seed Company',[1038,1176],10,12,'town','One of the country’s largest seed packagers opened a plant here in 1951, at Evelyn Avenue and the Mountain View–Alviso Road. It moved to Modesto in 1985 and the land became a business park.'),
('lindas','Linda’s Drive-In',[408,1040],10,13,'town','Dean and Rebecca Riggs opened it in 1956 on El Camino Real at Escuela Avenue. Its Parisian Burger became a local favorite. It closed in 1985.'),
]
new=''.join("{id:'%s',n:%s,at:%s,f:%d,t:%d,c:'%s',b:'D',w:%s,r:['mvtimeline'],ph:[]},\n"%(i,json.dumps(n,ensure_ascii=False),json.dumps(a),f,t,c,json.dumps(w,ensure_ascii=False)) for i,n,a,f,t,c,w in M)
rep('const MARKS=[','const MARKS=[\n'+new)
EVENTS={5:['The Bank of Mountain View, the town’s first, opened in 1900.[mvtimeline]','A public library was established in 1905.[mvtimeline]'],
 7:['The Portuguese community held its first Holy Ghost festival here in 1926, on a dairy farm on Charleston Road.[mvtimeline]'],
 8:['A Japanese Buddhist place of worship opened on Castro Street in 1934. It closed in 1942 with the forced removal.[mvtimeline]'],
 9:['Mexican American women formed Club Estrella, a mutual aid society, in 1948.[mvtimeline]'],
 11:['Intel was founded in 1968.[mvtimeline]'],
 13:['Castro Street was rebuilt from 1988 to 1990, cut from four lanes to two with wide sidewalks and trees.[mvtimeline]'],
 14:['The new Civic Center and performing arts center opened in 1991.[mvtimeline]','Netscape was founded in 1994.[mvtimeline]']}
a=s.index('const STEPS=');starts=[];i=a
while len(starts)<18:
    i=s.index("{d:'",i+1);starts.append(i)
for n in sorted(EVENTS,reverse=True):
    q=s.index('p:[',starts[n])+3;e=s.index("']",q)+1
    s=s[:e]+''.join(",\n '"+t+"'" for t in EVENTS[n])+s[e:]
open('site/index.html','w').write(s)
print('timeline places',len(M))
