
# ---------- camera beside names that have pictures ----------
sub('<span aria-hidden="true">${esc(m.n)}</span></button>','<span aria-hidden="true">${esc(m.n)}${m.ph&&m.ph.length&&m.g!=="photo"?`<svg class="cam" viewBox="0 0 16 16"><path d="${ICON.photo}" fill-rule="evenodd"/></svg>`:""}</span></button>')
sub('l=m.n.length*7.1+6,','l=m.n.length*7.1+6+(m.ph&&m.ph.length&&m.g!=="photo"?15:0),')
sub('.pin.photo i{border-radius:3px}','.pin.photo i{border-radius:3px}\n#pins .pin span svg.cam{position:static;display:inline-block;width:13px;height:13px;margin-left:4px;vertical-align:-2px;fill:currentColor}')

# ---------- closed Los Altos district schools ----------
P=json.load(open('site/places.json'))
def sch(n,at,f,e,text,r): P.append(['school',n,f,at,[],text,'D',r,e])
sch('San Antonio School',XY(37.37975,-122.11385),6,10,'The district’s original school, built in 1910 and opened in 1911 on 4.5 acres at San Antonio Road and Hillview Avenue. It became district offices in 1956 and was demolished in the early 1970s. The marker is at that corner area, not the exact building.',['lasd'])
sch('Hillview School',XY(37.38038,-122.11134),9,12,'Begun in 1949 in the post-war boom, with young children attending that September. The district decided to close it and sell the site; no private bids came in, and in August 1975 the City of Los Altos bought it for $433,350 for recreation. It is now the Los Altos Community Center and Hillview fields.',['lasd','lawrev'])
sch('Portola School',XY(37.39587,-122.10998),9,12,'Begun in 1949 alongside Hillview and Loyola, at what is now 755 Jordan Avenue. The district planned to close and sell it in June 1976, and a developer offered $1,175,000. The city wanted the land kept open. How the sale ended was not found.',['lasd','lawrev'])
sch('Eastbrook School',XY(37.34316,-122.09546),11,12,'Built in 1960–61 for kindergarten to grade six at 11311 Mora Drive, and closed in 1978. Its pupils moved to Loyola. The district sold the playing fields in 1986, and Waldorf School of the Peninsula has leased the buildings since 1995.',['lah'])
sch('Purissima School (first)',XY(37.36546,-122.13542),5,10,'A one-room school dating from the early 1900s. The Los Altos district bought the site in 1948 and taught there until 1952, then sold it, and the building became St. Luke’s Chapel. The marker is at today’s chapel.',['lah'])
sch('Purissima Hills School',XY(37.35820,-122.13525),11,12,'Built in 1960–61 near Elena Road and closed in 1976 as enrolment fell. The buildings were later demolished and homes stand there now. The marker position is approximate.',['lah'])
json.dump(P,open('site/places.json','w'),separators=(',',':'),ensure_ascii=False)
sub("for(const[t,,f,q,r]of SPOTS){if(i<f)continue;","for(const[t,,f,q,r,,,,e=17]of SPOTS){if(i<f||i>e)continue;")
sub("for(const[t,n,f,q]of SPOTS){if(i<f)continue;","for(const[t,n,f,q,,,,,e=17]of SPOTS){if(i<f||i>e)continue;")
sub("SPOTS.forEach((p,n)=>{if(i<p[2])return;","SPOTS.forEach((p,n)=>{if(i<p[2]||i>(p[8]??17))return;")
sub("SPOTS.findIndex(p=>i>=p[2]&&","SPOTS.findIndex(p=>i>=p[2]&&i<=(p[8]??17)&&")
sub("i>=SPOTS[sel.spot][2]:1","i>=SPOTS[sel.spot][2]&&i<=(SPOTS[sel.spot][8]??17):1")
sub("wn=p[2]===17?'Shown in the 2020s':'Drawn from the '+STEPS[p[2]].d;","wn=p[8]!==undefined?STEPS[p[2]].d+' to '+STEPS[p[8]].d:p[2]===17?'2020s':STEPS[p[2]].d+' to present';")
