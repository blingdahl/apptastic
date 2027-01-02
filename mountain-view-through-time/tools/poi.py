# Longer histories for parks and landmarks. Run by click.py after stories.py.
import json,re
V='https://www.mv-voice.com/news/'
SOURCES={
 'mvtimeline':('Mountain View History Timeline (Mountain View Historical Association)','https://www.mountainviewhistorical.org/mountain-view-history-timeline/','Parks and landmarks.'),
 'cpark2':('Castro City and Rengstorff Park (Mountain View Historical Association)','https://www.mountainviewhistorical.org/castro-city-rengstorff-park/','Rengstorff Park.'),
 'shore25':('Shoreline celebrates 25 years (Mountain View Voice, 2008)',V+'2008/09/25/shoreline-celebrates-25-years/','Shoreline before the park.'),
 'heritage':('Heritage Park opens (Mountain View Voice, 2016)',V+'2016/12/15/heritage-park-opens-up-to-gardening-bounty/','Heritage Park.'),
 'wyan':('City unveils new Wyandotte Park (Mountain View Voice, 2020)',V+'2020/11/03/city-unveils-new-wyandotte-park-in-a-neighborhood-starved-for-green-space/','Wyandotte Park.'),
 'marip':('Mariposa Park set to open (Mountain View Voice, 2012)',V+'2012/05/30/mariposa-park-set-to-open/','Mariposa Park.'),
 'mora':('City unveils Mora Park (Mountain View Voice, 2022)',V+'2022/06/24/city-of-mountain-view-unveils-mora-park/','Mora Park.'),
 'mvwiki':('Timeline of Mountain View (Wikipedia)','https://en.wikipedia.org/wiki/Timeline_of_Mountain_View,_California','McKelvey Park.'),
 'papark':('Palo Alto Parks and Recreation Master Plan report (City of Palo Alto, 2015)','https://www.cityofpaloalto.org/files/assets/public/v/1/agendas-minutes-reports/agendas-minutes/parks-and-recreation-commission/agendas-minutes/2015-agendas-and-minutes/prc-staff-report-3-24-15-parks-and-recreation-master-plan-complete-3-17-15-by-d.a.pdf','Palo Alto park names.'),
 'lapark':('Do you know where your town has been? (Los Altos Town Crier, 2016)','https://www.losaltosonline.com/magazine/it-s-2016-do-you-know-where-your-town-has-been/article_4a1d118f-38b5-5065-a663-2857a960a574.html','Shoup Park.'),
 'nasah1':('Hangar One Restoration Project (NASA)','https://www.nasa.gov/history/hangar-one-restoration-project','Hangar One.'),
 'adobew':('Mountain View Adobe (Wikipedia)','https://en.wikipedia.org/wiki/Mountain_View_Adobe','The Adobe Building.'),
 'sacw':('San Antonio Shopping Center (Wikipedia)','https://en.wikipedia.org/wiki/San_Antonio_Shopping_Center','The shopping center.'),
}
PARKS={ # exact name: (text, sources, period or None)
'Rengstorff Park':('The land was the site of Villa Francisca, the Castro family home built in 1911. Mercedes Castro sold the house and about 23 acres to the city in 1958, and the Recreation Center Park opened in 1959. The house was damaged by fire in 1961 and demolished. The park was renamed in 1970 after the avenue it faces (Pastoria Avenue until 1929). Henry Rengstorff, whom the avenue honors, never owned the park land.',['cpark2','mvtimeline','u1961'],None),
'Shoreline Park':('Before the park, this bayfront held a pig farm, two auto wrecking yards and a city dump, and San Francisco garbage was trucked in to fill it. Plans were approved in 1966, the park opened on July 17, 1983, and the sailing lake followed in 1985.',['shore25','mvtimeline','shore'],None),
'Heritage Park':('Dedicated in December 2016 on the Stieper family’s house and orchard lot on North Rengstorff Avenue. Apricot, apple, fig and olive trees were kept. Its centerpiece is the Immigrant House, a cottage from the 1880s that once rented to farm workers, for $11 a month in the 1930s.',['heritage','mvtimeline','jlee'],None),
'Wyandotte Park':('Opened on October 31, 2020, on the former Robalee Kennel, which the city bought in 2015, in a neighbourhood with very little open space. It takes its name from the street, named for Wyandotte chickens, and its art follows the theme.',['wyan'],None),
'Mariposa Park':('A small park dedicated on June 9, 2012. Mariposa is Spanish for butterfly, which gives the park its theme.',['marip'],16),
'Mora Park':('Unveiled on June 22, 2022, with a playground, lawn, fitness equipment and seating.',['mora'],None),
'Pioneer Park':('This was the Mountain View Cemetery. It became Pioneer Memorial Park in 1966.',['mvtimeline','mvtl'],None),
'Eagle Park':('Laid out on the campus of the old Mountain View High School, which closed in 1981 and was demolished in 1987. The school’s teams were the Eagles.',['mvha','mvtl','u1991'],None),
'McKelvey Ball Park':('In 1955 the city Recreation Commission decided to name this park for John Addison McKelvey of the Mountain View Berry Farm. It is first printed on the 1961 survey.',['mvwiki','u1961'],None),
'Bubb Park':('Next to Bubb school, on land of the pioneer Bubb family, whose ranch was here from the 1860s. First printed on the 1961 survey.',['bubbbio','reg58','u1961'],None),
'Klein Park':('First printed on the 1991 survey. A Victorine Klein School, named in 1958, was torn down in 1987; the park’s name probably comes from it, though no source found says so.',['dana','u1991'],None),
'Mitchell Park':('Opened in 1957 as Meadow Park, to a design by landscape architect Robert Royston that drew national attention. It was renamed for J. Pearce Mitchell, a Palo Alto councilmember and twice mayor.',['papark'],10),
'Henry W. Seale Park':('Formerly Stockton Park, renamed in 1968 for Henry W. Seale, whose land was later sold to Timothy Hopkins, founder of the town that became Palo Alto. No opening date was found.',['papark'],None),
'Greer Park':('Once a small neighbourhood park called Amarillo Park, renamed Greer in 1967 and later enlarged. No opening date was found.',['papark'],None),
'Shoup Park':('Los Altos’s first city park, dedicated on June 18, 1955, on land supplied by the Altos Land Company at the direction of Paul Shoup.',['lapark'],10),
}
MARKS={ # id: (extra or replacement text, sources, replace?)
'hangar':('Built in 1933 as the West Coast base of the Navy airship USS Macon. The Macon was lost in a storm off Big Sur in 1935, and the hangar went on to house other aircraft. It passed to NASA in 1994. PCBs, lead and asbestos were found in its skin in 2003, and the panels were stripped in 2011. Google’s Planetary Ventures finished the restoration on December 1, 2025.',['nasah1'],True),
'adobe':('Built in 1934 as a community centre by Depression-era jobs-program workers, who made the bricks on the site. It served servicemen in the Second World War and held youth dances in the 1940s and 1950s, when it was nicknamed the Eagle Shack. Saved from demolition in the 1990s, it was restored in 2001 and listed on the National Register in 2002.',['adobew'],True),
'sac':('Began in 1957 with a Sears store standing among bean fields, and grew into a pedestrian mall by the 1970s. After Sears closed, the site was rebuilt from about 2011 as The Village at San Antonio Center.',['sacw'],True),
'amp':(' Promoter Bill Graham made the deal with the city in 1985, and the first show, by Julio Iglesias, was on June 29, 1986. That August, methane from the landfill caught fire at a Santana concert.',['shore25'],False),
'lake':(' The site had held a pig farm, wrecking yards and a dump. The sailing lake opened in 1985.',['shore25'],False),
'hosp':(' An account of the Bubb family says the site was part of the land William Bubb homesteaded.',['bubbbio'],False),
'bubb':(' Benjamin T. Bubb (1838–1888) had crossed the plains from Missouri with the family at twelve.',['bubbbio'],False),
}
EVENTS={8:['The Adobe Building went up on Moffett Boulevard as a community centre, dedicated in December 1934.[adobew]'],
 10:['The Recreation Center park, now Rengstorff Park, opened in 1959.[mvtimeline]'],
 11:['The old cemetery became Pioneer Memorial Park in 1966.[mvtimeline]'],
 16:['Heritage Park opened in 2016 around an old farm workers’ cottage.[heritage]']}
places=json.load(open('site/places.json')); hit=set()
for p in places:
    if p[0]=='park' and p[1] in PARKS:
        text,src,period=PARKS[p[1]]; hit.add(p[1])
        if period: p[2]=period
        p[5:]=[text,'D',src]
print('parks',len(hit),'unmatched',[k for k in PARKS if k not in hit])
json.dump(places,open('site/places.json','w'),separators=(',',':'),ensure_ascii=False)
s=open('site/index.html').read()
s=s.replace('const SRC=[\n','const SRC=[\n'+''.join(json.dumps([k,*v],ensure_ascii=False)+',\n' for k,v in SOURCES.items()),1)
a=s.index('const MARKS='); b=s.index('\n];',a); M=s[a:b]
for i,(text,src,rep) in MARKS.items():
    m=re.search(r"\{id:['\"]%s['\"],[^\n]*?w:(['\"])((?:\\.|(?!\1).)*)\1,r:\[([^\]]*)\]"%i,M,re.S)
    if not m: print('mark missing',i); continue
    old=m.group(2).replace("\\'","'")
    new=text if rep else old+text
    r=m.group(3)+''.join(",'%s'"%x for x in src)
    whole=m.group(0)
    whole=whole[:m.start(1)-m.start(0)]+json.dumps(new,ensure_ascii=False)+',r:['+r+']'
    M=M[:m.start(0)]+whole+M[m.end(0):]
s=s[:a]+M+s[b:]
a=s.index('const STEPS='); starts=[]; i=a
while len(starts)<18:
    i=s.index("{d:'",i+1); starts.append(i)
for n in sorted(EVENTS,reverse=True):
    q=s.index('p:[',starts[n])+3
    e=s.index("']",q)+1
    s=s[:e]+''.join(",\n '"+t+"'" for t in EVENTS[n])+s[e:]
ids={x for t in list(PARKS.values())+list(MARKS.values()) for x in t[1]}
print('missing sources',[i for i in ids if f"['{i}'," not in s and f'["{i}",' not in s])
open('site/index.html','w').write(s)
