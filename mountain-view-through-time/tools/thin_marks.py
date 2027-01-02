# Longer stories for landmark cards that were a line or two.
import json,re
s=open('site/index.html').read()
def W(u): return 'https://en.wikipedia.org/wiki/'+u
SOURCES={
'posw':('Rancho Posolmi (Wikipedia)',W('Rancho_Posolmi')),
'muwek':('Ethnohistory of Santa Clara Valley (Muwekma Ohlone Tribe, 2014)','http://www.muwekma.org/assets/pdf/Ethnohistory_Section_from_Muwekma_Ohlone_Burial_Site_CA-SCL-894_San_Jose_Chapter_9_April_15,_2014.pdf'),
'mintmv':('Minton’s going, going, gone (Mountain View Voice, 2010)','https://www.mv-voice.com/news/2010/11/18/mintons-going-going-gone/'),
'shorew':('Shoreline Park, Mountain View (Wikipedia)',W('Shoreline_Park_(Mountain_View,_California)')),
'edlw':('Electronic Defense Laboratories (Wikipedia)',W('Electronic_Defense_Laboratories')),
'blank':('The most important company you never heard of (Steve Blank, 2009)','https://steveblank.com/2009/04/06/story-behind-%E2%80%9Cthe-secret-history%E2%80%9D-part-iii-the-most-important-company-you-never-heard-of/'),
'chmw':('Computer History Museum (Wikipedia)',W('Computer_History_Museum')),
'gplexw':('Googleplex (Wikipedia)',W('Googleplex')),
'amesw':('Ames Research Center (Wikipedia)',W('Ames_Research_Center')),
'depotw':('Mountain View station (Wikipedia)',W('Mountain_View_station_(California)')),
'stjw':('Saint Joseph Parish, Mountain View (Wikipedia)',W('Saint_Joseph_Parish_(Mountain_View,_California)')),
'pressw':('Pacific Press Publishing Association (Wikipedia)',W('Pacific_Press_Publishing_Association')),
'shockw':('Shockley Semiconductor Laboratory (Wikipedia)',W('Shockley_Semiconductor_Laboratory')),
'echw':('El Camino Health (Wikipedia)',W('El_Camino_Health')),
'netsw2':('Netscape (Wikipedia)',W('Netscape')),
'liw':('LinkedIn (Wikipedia)',W('LinkedIn')),
'msbay':('Microsoft’s deep roots in the Bay Area (Microsoft, 2025)','https://blogs.microsoft.com/bayarea/2025/04/03/decades-of-innovating-in-the-heart-of-silicon-valley-microsofts-deep-roots-in-the-bay-area/'),
'bayvmv':('Google opens its Bay View campus (Mountain View Voice, 2022)','https://www.mv-voice.com/news/2022/05/17/google-opens-the-doors-on-its-massive-bay-view-campus-next-door-to-nasa-ames'),
'diw':('Monte Vista Drive-In history (Drive-ins.com)','https://drive-ins.com/history/catmont/monte-vista-drive-in'),
'ctmv':('Monte Vista Drive-In (Cinema Treasures)','https://cinematreasures.org/theaters/6638/comments'),
'ctmf':('Moffett Drive-In (Cinema Treasures)','https://www.cinematreasures.org/theaters/8265'),
}
# id: (replace whole text?, text, refs to add)
T={
'ynigo':(0,'The grant, about 1,700 acres, was called Rancho Posolmi after an Ohlone village. He had been baptized at Mission Santa Clara and later served there as an alcalde, or overseer. After his death the land was patented to the family of Robert Walkinshaw, not to his heirs.',['posw','muwek']),
'minton':(0,'Earl Minton bought the earlier Parkinson Brothers lumber business, according to a 1965 trade magazine, and his son Owen carried it on. After 99 years the yard gave way to housing, and its stock was auctioned in November 2010.',['mintmv']),
'lake':(0,'Rubbish from San Francisco was buried here for about 13 years from 1968, which raised the low ground and helped against flooding. Shoreline Amphitheatre was built on part of the landfill in 1985–86.',['shorew']),
'sylv':(0,'Its Electronic Defense Laboratories did largely classified work on electronic warfare and intelligence, and had some 1,300 staff within ten years. William Perry, later US Secretary of Defense, headed the lab before leaving in 1964 to found ESL with colleagues. Some accounts date the lab’s start to 1954.',['edlw','blank']),
'chmus':(1,'The collection began with The Computer Museum in Boston. A history centre was set up at Moffett Field in the late 1990s, in a former Navy furniture store, and took the name Computer History Museum in 2000. It opened in Mountain View on Shoreline Boulevard in 2002. Its main exhibit, “Revolution: The First 2000 Years of Computing”, opened in January 2011.',['chmw']),
'gplex':(1,'This was Silicon Graphics’ campus, developed with the city around Charleston Park. Google began leasing it in 2003, and in June 2006 bought the Googleplex and other Silicon Graphics property for $319 million.',['gplexw']),
'bayview':(1,'Google’s first campus designed from the ground up, by Bjarke Ingels Group and Heatherwick Studio, on 42 acres leased from NASA beside Ames. It opened on May 17, 2022, with about 1.1 million square feet: two office buildings, an events centre for 1,000 and 220 lodging rooms, under scaled solar roofs.',['bayvmv']),
'ames':(1,'Founded in 1939 as the second laboratory of the National Advisory Committee for Aeronautics, to do wind-tunnel research on propeller aircraft. It is named for the physicist Joseph Sweetman Ames, a founding member of that committee. Its work later spread to spaceflight and computing, under NASA. It is named on the 1961 survey.',['amesw']),
'reng2':(1,'Henry Rengstorff, who ran a ferry to San Francisco, built the house about 1867. After he died in 1906, his daughter Elise Haag and grandson Perry Askam moved in. It went on the National Register of Historic Places in 1978. With an industrial park planned for its land, the city bought the house and moved it to Shoreline Park in January 1980, then moved it again in 1986 to this spot. It opened to visitors in 1991.',[]),
'depot':(1,'The railroad reached town in 1864, about a mile from the old settlement. Southern Pacific built a depot here in 1888; it was demolished in 1959 (one source says 1960). Light rail arrived in December 1999. A replica depot, built for the city’s centennial, stands in Centennial Plaza; a marker records its dedication on November 7, 2002.',['depotw']),
'stj':(1,'Rev. John J. Cullen was appointed the first pastor in 1901. A wooden church was built in 1905, on property given by the Castro family. It burned down in 1928, in a fire set by a pyromaniac according to one account, and was rebuilt in 1928–29. The parish church is on Hope Street.',['stjw']),
'hs2':(1,'In 1924 the high school moved to this larger Castro Street campus from El Camino Real and Calderon Avenue. Its teams were the Eagles. It closed in 1981 as enrollment fell, and the buildings came down in 1987; apartments, offices and Eagle Park replaced them. The campus is labelled “High Sch” on the 1961 survey.',['mvtimeline']),
'msft':(1,'Microsoft opened its first Mountain View office in 1981, with five people. In 1998 it announced a 32-acre campus here between US 101 and La Avenida, which opened in late 1999 (company releases give October and November). Plans to rebuild it came out in 2017, and the new campus opened in 2022. In 2024 Microsoft bought 1045 La Avenida for $330 million.',['msbay']),
'press':(0,'The publisher was founded by James White in Oakland in 1874 and came to Mountain View in 1904, accepting an offer of five acres. The 1906 earthquake hit it in April and a fire followed that July, after which it gave up commercial printing. The plant moved to Nampa, Idaho, in 1984–85.',['pressw']),
'shock':(0,'William Shockley founded the laboratory with money from Arnold Beckman’s instrument company. In 1957 eight of its leading scientists left and formed Fairchild Semiconductor. The building later became a shop, and by 2015 demolition was planned for redevelopment.',['shockw']),
'hosp':(0,'Voters approved a hospital district and $7.3 million in bonds in 1956. It is now the main campus of El Camino Health, with 420 beds on 41 acres.',['echw']),
'netscape':(0,'Jim Clark and Marc Andreessen started it as Mosaic Communications. It released its first browser in October 1994 and took the name Netscape that November. AOL bought it in 1999 in a deal worth about $10 billion.',['netsw2']),
'intuit':(0,'Scott Cook and Tom Proulx founded it.',[]),
'linkedin':(0,'Reid Hoffman and a founding team drawn from PayPal and SocialNet started it in December 2002.',['liw']),
'guth':(0,'In the 1860s Henry Rengstorff, John G. Jagels and Charles Guth built docks and warehouses to ship out the area’s produce.',['mvtimeline']),
'jagel':(0,'In the 1860s Henry Rengstorff, John G. Jagels and Charles Guth built docks and warehouses to ship out the area’s produce. A ferry and freight service to San Francisco began in 1923.',['mvtimeline']),
'mvldg':(0,'Commerce grew in the 1860s, when Henry Rengstorff, John G. Jagels and Charles Guth built docks and warehouses on the sloughs to ship out the area’s produce.',['mvtimeline']),
'monte':(0,'It stood at 1101 Grant Road. Accounts differ: one site gives a 1950 opening and a 1978 closing, while readers of another recall early 1951 and May 1976.',['diw','ctmv']),
'mdrive':(0,'It was at 1500 North Shoreline Boulevard and was run by Century Theatres, which later moved to multiplexes, according to Cinema Treasures.',['ctmf']),
}
done=[]
for i,(whole,text,refs) in T.items():
    m=re.search(r"\{id:(['\"])%s\1"%i,s);assert m,i
    w=re.compile(r"""w:\s*(?:'((?:\\.|[^'\\])*)'|"((?:\\.|[^"\\])*)")""").search(s,m.end())
    old=w.group(1) if w.group(1) is not None else json.loads('"'+w.group(2)+'"')
    old=old.replace("\\'","'")
    new=text if whole else old.rstrip()+' '+text
    s=s[:w.start()]+'w:'+json.dumps(new,ensure_ascii=False)+s[w.end():]
    r=re.compile(r"r:\s*\[([^\]]*)\]").search(s,m.end())
    have=re.findall(r"['\"]([\w]+)['\"]",r.group(1))
    s=s[:r.start()]+'r:'+json.dumps(have+[x for x in refs if x not in have])+s[r.end():]
    done.append(i)
used={x for v in T.values() for x in v[2]}
new=''.join(json.dumps([k,t,u,''],ensure_ascii=False)+',\n' for k,(t,u) in SOURCES.items() if k in used)
for x in used-set(SOURCES): assert re.search(r"\[\s*['\"]%s['\"],"%x,s),x
s=s.replace('const SRC=[\n','const SRC=[\n'+new,1)
open('site/index.html','w').write(s)
print('filled marks',len(done))
