# The SGI campus: today's footprints of the buildings Silicon Graphics built (tagged as such on OpenStreetMap) and its former head office.
import json,math,re
def m(la): return math.log(math.tan(math.pi/4+math.radians(la)/2))
def P(g): return ' '.join('%.1f,%.1f'%((p['lon']+122.125)/.09*1521-76,(m(37.445)-m(p['lat']))/(m(37.445)-m(37.352))*1979-63) for p in g)
E={e['id']:e for e in json.load(open('wide/sgi_osm.json'))['elements']}
main=[P(E[i]['geometry']) for i in (23733659,23733661,23733663,23733664)];hq=P(E[31012132]['geometry'])
pts=[tuple(map(float,q.split(','))) for s in main for q in s.split()]
x0,y0,x1,y1=min(x for x,_ in pts),min(y for _,y in pts),max(x for x,_ in pts),max(y for _,y in pts)
s=open('site/index.html').read()
a=s.index('function ownersDraw(){');b=s.index('\n}',a) if s.index('\n}',a)<a+2500 else None
end=s.index("}\n",s.index("g.innerHTML=",a)+12) if b is None else b
line_end=s.index('\n',s.index("g.innerHTML=",a))
js='''
  const SGI='''+json.dumps(main+[hq])+''';
  if((i===14||i===15)&&on.marks)g.innerHTML+='<g data-mark="sgi" style="cursor:pointer"><rect x="'''+'%.1f'%(x0-6)+'''" y="'''+'%.1f'%(y0-6)+'''" width="'''+'%.1f'%(x1-x0+12)+'''" height="'''+'%.1f'%(y1-y0+12)+'''" rx="5" fill="#7a3fa0" fill-opacity=".12" stroke="#5b2a82" stroke-width="1.2" stroke-dasharray="5 3"/>'+SGI.map(p=>'<polygon points="'+p+'" fill="#7a3fa0" fill-opacity=".75" stroke="#3d1760" stroke-width=".8"/>').join('')+'<text x="'''+'%.1f'%((x0+x1)/2)+'''" y="'''+'%.1f'%(y0-10)+'''" text-anchor="middle" font-size="11" font-weight="700" fill="#3d1760" stroke="#fff" stroke-width="3" paint-order="stroke">SGI campus</text></g>';'''
assert s[line_end-1]=='}'
s=s[:line_end-1]+';'+js+'}'+s[line_end:]
old="'Founded in Mountain View in 1981"
j=s.index("{id:'sgi'");k=s.index("r:['sgiw','mvha'",j)
seg=s[j:k]
add=" The outline shows today’s footprints of the four buildings it built on Amphitheatre Parkway, designed by Studios Architecture and finished from 1997, now the core of the Googleplex, and of its earlier head office on North Shoreline. SGI sold the Amphitheatre buildings in 2000; Google moved in from 2003, and SGI had left them by mid-2004."
seg2=seg.replace("end of 2006.","end of 2006."+add,1);assert seg2!=seg
s=s[:j]+seg2+"r:['sgiw','mvha','studios'"+s[k+len("r:['sgiw','mvha'"):]
s=s.replace('const SRC=[\n','const SRC=[\n'+json.dumps(['studios','Googleplex project, for Silicon Graphics (Studios Architecture)','https://www.studios.com/googleplex.html','The architect’s account.'],ensure_ascii=False)+',\n',1)
open('site/index.html','w').write(s)
print('sgi filled',[round(v) for v in (x0,y0,x1,y1)])

# Intuit's campus as it grew. Floor area is from its annual reports; which buildings it held in a given decade is only partly known.
I={e['id']:e for e in json.load(open('wide/intuit_osm.json'))['elements']}
g=lambda *ids:[P(I[i]['geometry']) for i in ids]
early=g(39405500,39405499)
mid=early+g(39405503,39405504,39403768,39403777,39403778,39403779,30854534,39403788)
sets={14:(early,'about 270,000 sq ft by 1999'),15:(mid,'482,000 sq ft in 2001'),16:(mid+g(396054138),'2600 Marine Way added'),17:(mid+g(396054138,1300429006),'2601 Garcia Ave added, 2023')}
J={}
for k,(polys,label) in sets.items():
    q=[tuple(map(float,c.split(','))) for s_ in polys for c in s_.split()]
    J[k]=[polys,label,round(min(x for x,_ in q)-4,1),round(min(y for _,y in q)-4,1),round(max(x for x,_ in q)+4,1),round(max(y for _,y in q)+4,1)]
s=open('site/index.html').read()
k=s.index('const SGI=');k=s.index('\n',s.index("SGI campus</text></g>';",k))
assert s[k-1]=='}'
js='''
  const INTU='''+json.dumps(J,ensure_ascii=False)+''';
  if(INTU[i]&&on.marks){const[P,L,a,b,c,d]=INTU[i];g.innerHTML+='<g data-mark="intuit" style="cursor:pointer"><rect x="'+a+'" y="'+b+'" width="'+(c-a)+'" height="'+(d-b)+'" rx="4" fill="#1b6ec2" fill-opacity=".12" stroke="#124a85" stroke-width="1.1" stroke-dasharray="5 3"/>'+P.map(p=>'<polygon points="'+p+'" fill="#1b6ec2" fill-opacity=".75" stroke="#0b2f57" stroke-width=".7"/>').join('')+'<text x="'+(a+c)/2+'" y="'+(b-12)+'" text-anchor="middle" font-size="10" font-weight="700" fill="#0b2f57" stroke="#fff" stroke-width="3" paint-order="stroke">Intuit campus</text><text x="'+(a+c)/2+'" y="'+(b-2)+'" text-anchor="middle" font-size="8" fill="#0b2f57" stroke="#fff" stroke-width="2.5" paint-order="stroke">'+L+'</text></g>'}'''
s=s[:k-1]+js+'}'+s[k:]
def X(g_):
    c=g_[0].split();return [round(sum(float(p.split(',')[i]) for p in c)/len(c)) for i in (0,1)]
j=s.index("{id:'intuit'");e=s.index('\n',j);line=s[j:e]
text="The maker of TurboTax and QuickBooks was founded in Palo Alto in 1983. Its Mountain View leases date from November 1994, and by 1996 the head office was at 2535 Garcia Avenue. The campus grew from about 130,000 square feet in 1997 to 260,000 in 1998 and 482,000 in 2001. A campus center was made from an older building around 2012, ground was broken for 2600 Marine Way in 2014, and another building at 2601 Garcia Avenue opened in January 2023. The head office is now at 2700 Coast Avenue. Outlines use today’s building footprints; which buildings were occupied in each decade is only partly recorded, so treat them as approximate."
new=re.sub(r"w:(['\"])(?:\\.|(?!\1).)*\1",lambda m_:'w:'+json.dumps(text,ensure_ascii=False),line,count=1)
new=re.sub(r"f:17,t:17","f:14,t:17",new);new=re.sub(r"r:\[[^\]]*\]","r:['intuw','intu10k','intu10k01','intugen','intubg','intub22']",new)
first="{id:'intuit0',n:'Intuit, 2535 Garcia Avenue',at:"+json.dumps(X(g(39405500)))+",f:14,t:15,c:'tech',b:'D',w:"+json.dumps('Intuit’s head office address in its annual reports from 1996 to 2001. It later moved to 2700 Coast Avenue.')+",r:['intu10k','intu10k01'],ph:[]},\n"
s=s[:j]+first+new+s[e:]
SEC='https://www.sec.gov/Archives/edgar/data/896878/'
S=[['intu10k','Intuit annual report for fiscal 1998 (SEC)',SEC+'0000891618-98-004415.txt','Head office and floor area.'],
['intu10k01','Intuit annual report for fiscal 2001 (SEC)',SEC+'000109581101505435/f74291e10-k405.htm','482,000 square feet; leases from 1994.'],
['intugen','Intuit’s Mountain View Campus Center, Gensler (Office Snapshots, 2014)','https://officesnapshots.com/2014/05/28/intuits-mountain-view-campus-center-gensler/',''],
['intubg','Intuit breaks ground on new Mountain View building (Silicon Valley Business Journal, 2014)','https://www.bizjournals.com/sanjose/news/2014/10/06/intuit-breaks-ground-on-sleek-new-mountain-view.html',''],
['intub22','Intuit opens newest building at Mountain View campus (Silicon Valley Business Journal, 2024)','https://www.bizjournals.com/sanjose/news/2024/01/17/intuit-mountain-view-2601-garcia.html','']]
s=s.replace('const SRC=[\n','const SRC=[\n'+''.join(json.dumps(x,ensure_ascii=False)+',\n' for x in S),1)
open('site/index.html','w').write(s)
print('sgi filled intuit',{k:len(v[0]) for k,v in J.items()},J[17][2:])
