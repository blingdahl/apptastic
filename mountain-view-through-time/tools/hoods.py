# Today's neighborhoods as a switchable overlay, traced from the Mountain View Voice resource guide map. Run by click.py last.
import json,re,math
H=[ # name, outline in the guide map's pixels, text, extra sources
('Blossom Valley','825,1060 905,1045 900,950 928,945 962,1098 985,1238 848,1258 828,1125','Mostly single-story ranch homes of the 1950s and 1960s on former orchards. Wikipedia counts five smaller neighborhoods within it: Springer Meadows, Varsity Park, Blossom Valley Estates, Springer Trees and Miramonte Oaks (the Gest Ranch subdivision), and dates that building to about 1963–65.',['mvwikic']),
('Castro City','638,558 683,568 668,648 622,630','A quiet enclave of about six blocks across from Rengstorff Park. Land speculators laid it out in 1908 as University Park, with Stanford-inspired street names, hoping professors would build country cottages. They never came, and by the 1950s it was an affordable, mostly Latino neighborhood known as Castro City.',['mvtimeline','cpark2']),
('Cuernavaca','1320,1035 1380,1030 1380,1075 1335,1070','170 Spanish-style homes on 30 acres.',[]),
('Cuesta Park','955,852 1068,892 1085,960 1118,1005 1075,1125 975,1145 945,1000 935,950','Tree-lined streets of mostly one-story ranch homes on similar lots.',[]),
('Dutch Haven','1118,1105 1160,1095 1160,1165 1130,1165','Near the YMCA, shops and the Stevens Creek Trail.',[]),
('Eastern Varsity Park','890,1048 935,1042 945,1085 898,1092','Modernist houses and remodels clustered around Varsity Park.',[]),
('Gemello','662,722 755,750 765,835 618,865','Mostly 1950s homes built on former winery land.',[]),
('Greater San Antonio','470,520 500,505 555,535 560,590 520,570 475,545','A varied neighborhood beside the San Antonio Caltrain station.',[]),
('Jackson Park','960,582 1030,596 1020,645 955,628','A mix of old and new homes surrounded by city parks.',[]),
('Martens-Carmelita','1148,920 1210,940 1235,1082 1165,1092 1110,1100 1105,1060','Original and remodeled homes, built between the 1930s and 1950s.',[]),
('Moffett Boulevard','975,445 1010,455 1030,480 1090,480 1060,545 1035,600 958,578 958,560 990,505','Condominiums and single-family homes with easy access to Caltrain, light rail and the freeways.',[]),
('Monta Loma','545,335 590,345 625,385 680,395 722,388 690,570 600,535 512,490 510,445 525,420','Bounded by San Antonio Road, Middlefield Road, Rengstorff Avenue and Central Expressway. Built in the post-war boom by Joseph Eichler, John Mackay and the Mardell Building Company, whose sections were called Oakwood, Fairview and Mardell Manor. It is one of the best preserved sets of Mackay homes. Steve Jobs lived on Diablo Avenue here from 1959 to 1967, and a neighborhood association formed in 1977. The great Ohlone mound stood in this area until 1947.',['montaw','mvtimeline']),
('North Whisman','1150,385 1218,388 1208,548 1135,548 1118,475','An area the guide places between the Google and Symantec campuses.',[]),
('Old Mountain View','958,630 1178,690 1183,730 1170,860 1148,918 890,825 925,730','The downtown neighborhood. It began as the new town around the railroad station of 1864, with Castro Street as its main street. The city incorporated in 1902.',['mvtimeline']),
('Rex Manor / Mountain Shadows','815,400 862,402 865,418 955,440 962,497 905,500 858,500 860,552 830,555 828,570 800,565','A varied area near downtown shops and entertainment.',[]),
('Shoreline West','782,590 955,628 920,730 888,822 860,812 742,745','Mostly small single-story homes built before 1960. Adventist families who came with the Pacific Press in 1904 settled south of its plant on Villa Street, in what is now Shoreline West.',['mvtimeline']),
('Slater','1130,550 1290,555 1275,712 1175,690 1160,675','Mostly 1950s duplexes, some with wagon wheels set into their brick fronts.',[]),
('St. Francis Acres','755,772 800,790 862,840 870,905 790,910','Original and remodeled ranch-style homes near the Los Altos border.',[]),
('Springer Meadows','795,965 880,955 905,1065 850,1072 845,1000 805,1000','Part of Blossom Valley, with ranch-style homes.',[]),
('Stierlin Estates','960,362 1000,345 1080,365 1100,420 1108,465 975,440','A tract of mostly one-story homes of the 1960s.',[]),
('Sylvan Park','1196,830 1270,785 1345,750 1382,742 1372,965 1232,935 1220,850','Houses, mobile-home parks, apartments and duplexes near downtown.',[]),
('Wagon Wheel','1218,388 1305,395 1292,555 1208,548','Named for the Wagon Wheel bar, where engineers from Fairchild, Intel and National Semiconductor drank.',[]),
('Waverly Park','1160,1095 1285,1080 1375,1265 1155,1300 1130,1170 1160,1165','Developed in the 1960s on former apricot and prune orchards.',[]),
('Whisman Station','1290,600 1355,615 1410,690 1375,740 1280,718','A planned community of houses, condominiums and townhomes that opened in 1997.',[]),
('Willowgate','1058,542 1135,555 1158,672 1020,645 1030,600','Close to downtown and the Stevens Creek Trail.',[]),
]
exec(open('wide/hoodfit.py').read())
SH=json.load(open('wide/hoodshapes.json'))
def ring(o): return [T([float(v) for v in p.split(',')]) for p in o.split()]
D=[[n,ring(SH[n]),t,['voiceinfo',*x],ring(SH['Eastern Varsity Park']) if n=='Blossom Valley' else []] for n,o,t,x in H]
SOURCES={
 'voiceinfo':('Info Mountain View 2024 (Mountain View Voice)','https://www.mv-voice.com/wp-content/uploads/2024/09/2024_09_13.info_.mv_.section1.pdf','Neighborhood map and descriptions.'),
 'montaw':('Monta Loma, Mountain View (Wikipedia)','https://en.wikipedia.org/wiki/Monta_Loma,_Mountain_View','Monta Loma.'),
 'mvwikic':('Mountain View, California (Wikipedia)','https://en.wikipedia.org/wiki/Mountain_View,_California','Blossom Valley.'),
}
s=open('site/index.html').read()
def rep(a,b):
    global s
    assert s.count(a)==1,a[:70]
    s=s.replace(a,b)
rep('const SRC=[\n','const SRC=[\n'+''.join(json.dumps([k,*v],ensure_ascii=False)+',\n' for k,v in SOURCES.items()))
rep('<button class="chip" id="l-agri" aria-pressed="false">Farms vs offices</button>','')
rep('>Fade outside city</button>','>Show modern city limits</button><button class="chip" id="l-hoods" aria-pressed="false">Neighborhoods</button>')
rep('agri:false,city:true,spots:true}','agri:false,city:true,spots:true,hoods:false}')
s=s.replace("['land','ways','marks','agri','city','spots']","['land','ways','marks','city','spots','hoods']")
rep("  $('city').innerHTML=","  hoodsDraw();\n  $('city').innerHTML=")
rep('let STREETS=[];','''let STREETS=[];
const HOODS='''+json.dumps(D,ensure_ascii=False,separators=(',',':'))+''';
const HC=['#2b6cb0','#b7791f','#2f855a','#9b2c6f','#6b46c1','#c05621','#276e77'];
function hoodsDraw(){let g=document.getElementById('hoods');if(!g){g=document.createElementNS('http://www.w3.org/2000/svg','g');g.id='hoods';const c=$('city');c.parentNode.insertBefore(g,c.nextSibling)}
  g.innerHTML=!on.hoods?'':HOODS.map(([n,p,,,hole],j)=>{const c=HC[j%HC.length],x=p.reduce((a,q)=>a+q[0],0)/p.length,y=p.reduce((a,q)=>a+q[1],0)/p.length,hot=sel&&sel.hood===j;
    return `<path data-hood="${j}" class="area" d="M${p.join('L')}Z${hole.length?'M'+hole.join('L')+'Z':''}" fill-rule="evenodd" fill="${c}" fill-opacity="${hot?.38:.17}" stroke="${c}" stroke-width="${hot?3:1.4}" stroke-linejoin="round"/><text data-hood="${j}" x="${x}" y="${y}" text-anchor="middle" font-size="${n.length>14?9:10.5}" font-weight="700" fill="#1b1a17" stroke="#fff" stroke-width="2.6" paint-order="stroke">${esc(n)}</text>`}).join('')}''')
rep("  else if(sel.st!==undefined){({t,wn,why,b,r}","  else if(sel.hood!==undefined){const q=HOODS[sel.hood];t=q[0];wn='Neighborhood, as drawn today';why=q[2]+' The outline is traced from the Mountain View Voice’s map, so edges are approximate.';b='D';r=q[3]}\n  else if(sel.st!==undefined){({t,wn,why,b,r}")
rep("if(p)return pick({mark:p.dataset.mark});","if(p)return pick({mark:p.dataset.mark});const hd=e.target.closest('[data-hood]');if(hd)return pick({hood:+hd.dataset.hood});")
open('site/index.html','w').write(s)
print('neighborhoods',len(D))
