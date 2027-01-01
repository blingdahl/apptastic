# City limits as they stood in each period, traced by hand from the survey sheets (approximate, outer edge only).
import json
s=open('site/index.html').read()
city,_=json.JSONDecoder().raw_decode(s[s.index('"city":')+7:])
main=max(city,key=len)
# 1902: Washington St, El Camino, Pettis Ave, Calderon Ave, as the historical association describes it
L1902=[[[596,908],[846,1033],[726,1258],[497,1110]]]
# 1943 sheet: the grey town area
L1943=[[[568,886],[641,875],[641,836],[714,836],[714,936],[850,1005],[859,1073],[864,1209],[866,1336],[668,1223],[477,1118],[461,1073],[495,990]]]
# 1953 sheet: the pink-edged tint
L1953=[[[555,696],[608,700],[584,792],[573,861],[550,869],[568,877],[595,889],[736,939],[780,961],[807,998],[784,1034],[825,1064],[789,1145],[775,1177],[818,1202],[800,1230],[759,1209],[700,1273],[698,1332],[686,1332],[686,1273],[664,1266],[645,1223],[600,1189],[527,1159],[536,1200],[514,1191],[516,1223],[414,1227],[414,1114],[436,1091],[391,1027],[418,1009],[436,959],[477,891],[495,868],[514,827],[508,800],[554,700]],
       [[623,638],[696,638],[696,769],[623,700]]]
# 1961 sheet onwards: south, east and west match today's outline; only the printed north edge differs
CUT=[(-400,420),(444,420),(466,216),(642,216),(720,368),(1046,368),(1800,368)]
def f(x):
    for (a,b),(c,d) in zip(CUT,CUT[1:]):
        if a<=x<=c: return b+(d-b)*(x-a)/(c-a) if c>a else max(b,d)
    return CUT[-1][1]
def cut(r):
    out=[]
    for (x0,y0),(x1,y1) in zip(r,r[1:]+r[:1]):
        n=max(1,int(max(abs(x1-x0),abs(y1-y0))//6))
        for k in range(n):
            x,y=x0+(x1-x0)*k/n,y0+(y1-y0)*k/n
            out.append([round(x,1),round(max(y,f(x)),1)])
    return out
L1961=[cut(main)]
BY={5:L1902,6:L1902,7:L1902,8:L1943,9:L1943,10:L1953,11:L1961,12:L1961,13:L1961}
for p in range(14,18): BY[p]=city
NOTE={5:'as incorporated, 1902',6:'as incorporated, 1902',7:'as incorporated, 1902',8:'built-up town, 1943 survey',9:'built-up town, 1943 survey',10:'1953 survey',11:'1961 survey',12:'1961 line, still printed in 1973',13:'1961 line, still printed in 1981'}
def sub(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
sub('>Show modern city limits</button>','>Show modern city limits</button><button class="chip" id="l-then" aria-pressed="true">City limits then</button>')
sub("city:true,spots:true,hoods:false};","city:true,then:true,spots:true,hoods:false};")
sub("'marks','city','spots','hoods'])$('l-'+l).setAttribute","'marks','city','then','spots','hoods'])$('l-'+l).setAttribute")
sub("'marks','city','spots','hoods'])$('l-'+l).onclick","'marks','city','then','spots','hoods'])$('l-'+l).onclick")
sub("  hoodsDraw();\n","""  hoodsDraw();
  thenDraw();
""")
js='''const THEN='''+json.dumps(BY,separators=(',',':'))+''',THENNOTE='''+json.dumps(NOTE)+''';
function thenDraw(){let g=document.getElementById('then');if(!g){g=document.createElementNS('http://www.w3.org/2000/svg','g');g.id='then';const c=$('city');c.parentNode.insertBefore(g,c.nextSibling)}
  const R=THEN[i];if(!on.then||!R){g.innerHTML='';return}
  const d=R.map(r=>'M'+r.map(p=>p.join(' ')).join('L')+'Z').join(''),m=R[0].reduce((a,p)=>p[1]<a[1]?p:a);
  g.innerHTML='<g pointer-events="none"><path d="'+d+'" fill="#d6197a" fill-opacity=".07" stroke="#fff" stroke-width="6" stroke-linejoin="round"/><path d="'+d+'" fill="none" stroke="#c0116a" stroke-width="3" stroke-dasharray="11 5" stroke-linejoin="round"/>'+(i<14?'<text x="'+m[0]+'" y="'+(m[1]-9)+'" text-anchor="middle" font-size="18" font-weight="700" fill="#9c0d55" stroke="#fff" stroke-width="3.5" paint-order="stroke">City limits: '+THENNOTE[i]+'</text>':'')+'</g>'}
'''
sub('function ownersDraw(){',js+'function ownersDraw(){')
sub("w:'Today’s boundary, drawn in every period for comparison.","w:'Today’s boundary, drawn in every period for comparison. The pink dashed line shows the limits of the time: the 1902 description for the 1900s to 1920s, the town shaded on the 1943 survey, the outline printed on the 1953 survey, and the boundary printed on the 1961 survey, whose north edge is repeated for the 1970s and 1980s and may be out of date by then. From 1991 the survey matches today. These are traced by hand, approximate, and leave out unincorporated pockets inside the city.")
open('site/index.html','w').write(s)
print('filled limits',{k:len(v[0]) for k,v in BY.items()})
