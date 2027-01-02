# Longer histories for school cards, and school events in the decade story. Run by click.py.
import json
V='https://www.mv-voice.com/news/'
SOURCES={
 'cmvcritt':('Mr. and Mrs. Orrin Crittenden, about 1870 (Mountain View Public Library)','https://archive.org/details/cmv_000443','The Crittendens.'),
 'cmvtheu':('Richardson Farrell Theuerkauf House (Mountain View Public Library)','https://archive.org/details/cmv_000326','Fred Theuerkauf’s farmhouse.'),
 'cmvslater':('Kenneth Slater (Mountain View Public Library)','https://archive.org/details/cmv_000499','Slater’s life.'),
 'bubbbio':('Benjamin T. Bubb, from Pen Pictures from the Garden of the World (1888)','https://valleyofheartsdelight.sfgenealogy.org/SCBIOS/btbubb.html','The Bubb family.'),
 'reg58':('Settlers’ Son Rites Tomorrow (Mountain View Register-Leader, July 30, 1958, p. 2)','https://www.findagrave.com/memorial/214550495/benjamin_clarence-bubb','Obituary of Benjamin C. Bubb.'),
 'mvha20':('Huff School Renaming (Mountain View Historical Association, 2020)','https://www.mountainviewhistorical.org/wp-content/uploads/2023/10/Mtn.-Review-Special-Edition-Late-Summer-2020.pdf','How schools were named; Frank Huff.'),
 'eganw':('Egan Junior High School (Wikipedia)','https://en.wikipedia.org/wiki/Egan_Junior_High_School','Ardis Egan.'),
 'blachlao':('Blach remembers growing up in Los Altos (Los Altos Town Crier)','https://www.losaltosonline.com/archives/blach-remembers-growing-up-in-los-altos/article_90148ed6-83fd-5521-be7a-07b38c3ccb98.html','Georgina Blach.'),
 'imai1':('New school name honors Amy Imai (Mountain View Voice, 2021)',V+'2021/09/14/a-powerful-legacy-new-school-name-honors-community-activist-amy-imai-who-spent-wwii-in-internment-camp/','Amy Imai’s life.'),
 'imai2':('Huff no more (Mountain View Voice, 2021)',V+'2021/06/21/huff-no-more-mountain-view-whisman-board-renames-school-after-amy-imai/','The renaming vote.'),
 'huff':('Parents urge board to rename Huff (Mountain View Voice, 2020)',V+'2020/07/01/parents-urge-school-board-to-rename-huff-elementary-school/','Who Frank Huff was.'),
 'oracle':('Renaming of local school (MVHS Oracle)','https://mvhsoracle.com/20258/features/renaming-of-local-school-prompts-reckoning-with-problematic-past','How the renaming began.'),
 'mistral':('Class in session at new Mistral Elementary (Mountain View Voice, 2015)',V+'2015/08/20/class-in-session-at-new-mistral-elementary/','Opening of Mistral.'),
 'dana':('Dana Street School (Old Mountain View Neighborhood Association)','https://www.omvna.org/history-corner-dana-street-school/','Edith Landels and Victorine Klein.'),
 'pact15':('New school could close Stevenson PACT (Mountain View Voice, 2015)',V+'2015/02/27/new-school-could-close-down-stevenson-pact/','Whisman, Slater and PACT.'),
 'vname':('New school to be named after Jose Antonio Vargas (Mountain View Voice, 2018)',V+'2018/06/08/new-school-to-be-named-after-jose-antonio-vargas/','The name.'),
 'vground':('New Whisman school needs a name (Mountain View Voice, 2018)',V+'2018/04/26/new-whisman-school-needs-a-name/','Groundbreaking.'),
 'lah':('A History of Public Education in Los Altos Hills (Town of Los Altos Hills)','https://www.losaltoshills.ca.gov/Archive/ViewFile/Item/55','Loyola, Covington and Bullis.'),
 'midpen':('Alta Vista and Awalt (Midpeninsula Post, 2021)','https://midpenpost.org/2021/11/11/los-altos-alta-vista-and-awalt-meet-the-man-who-wants-to-restore-mountain-view-highs-name/','The 1980 closure vote.'),
 'greene':('Board renames two schools (Palo Alto Daily Post, 2018)','https://padailypost.com/2018/03/28/board-renames-2-schools-terman-become-fletcher-jordans-new-name-greene/','Greene and Fletcher.'),
 'terman':('Terman Middle School (Wikipedia)','https://en.wikipedia.org/wiki/Terman_Middle_School','Jordan and Terman.'),
 'jls':('Jane Lathrop Stanford Middle School (Wikipedia)','https://en.wikipedia.org/wiki/Jane_Lathrop_Stanford_Middle_School','Wilbur and JLS.'),
}
NONAME=' Who it is named for was not found.'
T={ # name prefix: (story, sources, period or None)
'Amy Imai':('Built in 1958 as Frank L. Huff School. Huff was born in 1867 on the family ranch on Charleston Road, attended Whisman school, taught, was principal of the Mountain View grammar schools and became postmaster in 1922. The school was closed and partly leased out for some years, and reopened in 1998. In June 2020 a fifth-grader found a 1920s biography saying Huff believed in “America for Americans” and opposed immigration by people he saw as incompatible. Parents asked for a new name. On June 17, 2021, the board voted unanimously for Amy Imai (1930–2013), and the name was unveiled that August. Born in Mountain View, Imai was sent with the family to the Heart Mountain camp during the Second World War, later married carnation grower Robert Imai, ran for the high school board in 1981 and taught Buddhist Temple Dharma school for 45 years.',['sfip','mvha20','huff','oracle','imai2','imai1'],None),
'Mariano Castro':('The campus that Mistral and Castro now share was built in 1947 and opened in 1948 as Escuela Avenue School. In 1957 Spanish-speaking residents petitioned for a change, because the name amounted to “School Avenue School”. It was renamed in 1959 for Mariano Castro, who held the rancho here after the Estradas, ranched on it and died in 1856. The present buildings date from 2018. In 2015 the Dual Immersion program split off as Gabriela Mistral Elementary, on the same campus.',['mfp','cpark','mistral'],None),
'Edith Landels':('Edith Landels began teaching kindergarten in 1916 in a storefront at 275 Castro Street, and the Dana Street School opened in 1917. It was condemned in 1955 but used until 1959. In 1957 trustees named its 18-room replacement for Landels, who taught a last kindergarten class there and retired after 43 years. The campus was built in 1959, with additions and modernization from 1966 to 2002.',['dana','sfip'],None),
'Jose Antonio Vargas':('The district’s Slater campus was built here in 1952 (a library caption dates the naming to 1956). It honored Kenneth Slater (1893–1971), born in Alturas, a 1912 Mountain View High graduate who worked 40 years for the school district. Slater closed in 2006, leaving the north-east of the city without a neighbourhood school, and part of the site was leased to Google for child care. Ground was broken for a new school in April 2018. The old name could not be reused because the state still had it on file. The board chose Jose Antonio Vargas, a Pulitzer Prize-winning journalist and Mountain View High graduate who made public in 2011 that Vargas was undocumented. The school opened in August 2019.',['cmvslater','sfip','pact15','mfp','vground','vname','vargas'],None),
'Stevenson PACT':('A school campus was built here in 1964, named for Adlai Stevenson, and was later rented to the YMCA as a preschool. The PACT program, a parent-participation choice program, had started at Slater and then moved to Castro. It moved here on August 25, 2009, when Stevenson reopened. New buildings followed in 2018 and 2019.',['sfip','pact15','pact','mfp'],None),
'German International':('These are the buildings of Whisman School, built in 1960. The Whisman district dates from 1869 and its first school stood on what is now Shoreline Boulevard. This Whisman school closed in 2000, and the German International School moved in that July.',['mfp','mvtl','pact15','gissv'],None),
'Benjamin Bubb':('Named for Benjamin T. Bubb (1838–1888). Born in Missouri, Bubb crossed the plains by ox team with the family at twelve, and in October 1851 they settled here, where father William bought 80 acres. From 1864 Benjamin farmed a 168-acre ranch, married Sarah Smith in 1871 and raised seven children, and was an elder of the Cumberland Presbyterian Church. The school stands on part of the ranch that was sold to the school district; son Benjamin C. Bubb, a commercial artist born there, died in 1958. The district’s plans say the school was built in 1953.',['bubbbio','reg58','sfip','mfp'],None),
'Theuerkauf':('Named for Fred Theuerkauf, according to a local history post. In 1912 Theuerkauf bought a two-story, ten-room farmhouse on Stevens Road, which burned in 1976. Built in 1952, according to the district’s plans, and modernized with new classrooms in 1998. It shares its site with Stevenson. The school board rejected a proposal to close it in 2015.',['cmvtheu','sfip','mfp','pact15'],None),
'Monta Loma Elementary':('Built in 1955 as the Monta Loma neighbourhood of new tract houses was filling in, with additions until 1962. It was refurbished after a fire in 1980.'+NONAME,['sfip'],None),
'Isaac Newton Graham':('The campus was built in 1957 for the old Mountain View school district, before it merged with the Whisman district in 2001. It was modernized with a new innovation center and auditorium from 2014.'+NONAME,['sfip','mfp'],None),
'Crittenden Middle':('Named for Orrin Crittenden, according to a local history post; an 1876 county map shows an O. Crittenden holding 100 acres beside Henry Rengstorff’s land. Built in 1948 beside Permanente Creek, for what was then the Whisman district. It was modernized with a new library, innovation center and auditorium from 2014.',['cmvcritt','sfip','mfp'],None),
'Loyola Elementary':('One of the first new Los Altos schools of the post-war boom: construction began in 1949 and children were attending that September. It took in Eastbrook’s pupils when that school closed in 1978.',['lasd','lah'],None),
'Covington':('Built in 1950 as the Los Altos district’s first true junior high, for grades seven and eight. In February 2003 the district decided to reopen the site as an elementary school.',['lasd','lah'],None),
'Gardner Bullis':('The site was donated in 1956 and a school was built on it by 1962, named through a student contest for Gardner Bullis, Los Altos city attorney and a leader in making Los Altos Hills a town. The district announced its closure in 2003, which led parents to found Bullis Charter School. The campus later reopened as Gardner Bullis Elementary; sources give 2008 or 2009.',['lah','lasdw'],11),
'Springer':('Opened in 1955 as the Los Altos district kept adding neighbourhood schools.'+NONAME,['lasd'],None),
'Almond':('Opened in 1957, one of five Los Altos district schools that year.'+NONAME,['lasd'],None),
'Santa Rita':('Opened in 1957, one of five Los Altos district schools that year.'+NONAME,['lasd'],None),
'Egan':('Opened in 1957, the same year as Blach, and named for Ardis G. Egan, the Los Altos district superintendent the board hired during its post-war building boom. Egan retired in 1964, and a 1996 article says the old San Antonio School was renamed in Egan’s honor then, so exactly when the junior high took the name is not clear.',['lasd','eganw','blachlao'],None),
'Georgina P. Blach':('Georgina Blach moved with the family from San Francisco to a five-acre apricot orchard in Los Altos in 1936, raised twelve children and served 17 years on the school board from 1941, chairing it when it hired superintendent Ardis Egan. Blach died in May 1958, and that December the newly built school was named in Blach’s honor. The district dates the school’s opening to 1957.',['blachlao','lasd'],None),
'Oak Avenue':('Opened in 1958, near the end of the district’s building boom. Its enrollment peaked in 1966, and several other sites were sold in the following two decades.'+NONAME,['lasd'],None),
'Mountain View High School':('This campus opened as Awalt High School (1959 in the district’s plan, 1961 according to the Historical Association), named for longtime school trustee Chester F. Awalt. In November 1980 trustees voted to close the old Mountain View High on Castro Street, and in 1981 Awalt took its name, keeping the Spartan mascot.',['mvlamp','mvtl','midpen'],None),
'Los Altos High':('Opened on Almond Avenue in the mid-1950s (sources give 1954, 1955 and 1956). When the old Mountain View High closed in 1981, Los Altos swapped its Knights for that school’s Eagle and blue and gray. A tornado hit the campus on May 4, 1998.',['mvtl','mvlamp','lahs'],None),
'Alta Vista':('Mountain View and Los Altos’s continuation high school. The district’s 2018 plan gives 2005 as the opening of this campus. The program itself is older: one unconfirmed account says it began in 1968 as Shoreline School, in a church room.',['mvlamp'],None),
'Saint Francis':('The Brothers of Holy Cross opened St Francis in September 1955 as a boys’ school, in a renovated grammar school building. Holy Cross Hall followed in 1956 and a gym in 1959. In 1972 it merged with Holy Cross High, a girls’ school, and became co-educational.',['stfr'],None),
'Frank S. Greene':('Opened in 1937 as Jordan Junior High, named for Stanford’s first president, David Starr Jordan. It closed in 1985 and reopened in 1991. In March 2018 the board dropped the name because Jordan had promoted eugenics, and chose Frank S. Greene Jr., a Black Silicon Valley engineer and venture capital founder.',['terman','greene'],None),
'Ellen Fletcher':('Opened as Terman Junior High, named for Lewis and Frederick Terman. It closed in 1978 and reopened as Terman Middle in 2001. In 2018 it was renamed for Ellen Fletcher, a Holocaust survivor who served on the city council from 1977 to 1989 and championed bicycling. No first opening year was found, so it is shown only in the 2020s.',['terman','greene'],None),
'Jane Lathrop Stanford':('Opened in 1953 as Ray Lyman Wilbur Junior High. In 1985 Jordan Junior High merged into it and the school was renamed for Jane Lathrop Stanford, co-founder of Stanford University.',['jls'],None),
}
EVENTS={6:['The Dana Street School opened in June 1917, a year after Edith Landels began a kindergarten in a Castro Street storefront.[dana]'],
 9:['Escuela Avenue School, now the Castro and Mistral campus, opened in 1948.[cpark]'],
 10:['New schools went up across the new neighbourhoods, among them Theuerkauf, Bubb, Monta Loma, Graham and Huff.[sfip]','Escuela Avenue School was renamed for Mariano Castro in 1959.[cpark]'],
 11:['Awalt High School opened on Truman Avenue.[mvtl]'],
 13:['The old Mountain View High School on Castro Street closed in 1981, and Awalt took its name.[mvtl][midpen]'],
 16:['Gabriela Mistral Elementary opened in 2015 and Jose Antonio Vargas Elementary in 2019.[mistral][vargas]'],
 17:['In 2021 Huff School was renamed for Amy Imai, who was born in Mountain View and held at Heart Mountain during the Second World War, after a pupil turned up Frank Huff’s views on immigration.[imai2][oracle]']}
places=json.load(open('site/places.json')); hit=set()
for p in places:
    if p[0]!='school': continue
    for k,(story,src,period) in T.items():
        if p[1].startswith(k):
            if period: p[2]=period
            p[5:]=[story,'D',src]; hit.add(k)
print('stories',len(hit),'unmatched',[k for k in T if k not in hit])
json.dump(places,open('site/places.json','w'),separators=(',',':'),ensure_ascii=False)
s=open('site/index.html').read()
add=''.join(json.dumps([k,*v],ensure_ascii=False)+',\n' for k,v in SOURCES.items())
s=s.replace('const SRC=[\n','const SRC=[\n'+add,1)
a=s.index('const STEPS=')
starts=[]; i=a
while len(starts)<18:
    i=s.index("{d:'",i+1); starts.append(i)
for n in sorted(EVENTS,reverse=True):
    q=s.index('p:[',starts[n])+3
    # end of the paragraph list: first "']" after it
    e=s.index("']",q)+1
    s=s[:e]+''.join(",\n '"+t+"'" for t in EVENTS[n])+s[e:]
ids={i for _,src,_ in T.values() for i in src}
print('missing sources',[i for i in ids if f"['{i}'," not in s and f'["{i}",' not in s])
open('site/index.html','w').write(s)
