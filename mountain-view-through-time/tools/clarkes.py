# Clarke's Charcoal Broiler, 615 W El Camino Real. Placed across the street from OpenStreetMap's 600, so approximate.
import json,math
def m(la): return math.log(math.tan(math.pi/4+math.radians(la)/2))
at=[round((-122.0822+122.125)/.09*1521-76),round((m(37.445)-m(37.3848))/(m(37.445)-m(37.352))*1979-63)]
s=open('site/index.html').read()
text="Bill Clarke opened this burger restaurant at 615 West El Camino Real in 1945. Jim Blach bought it (one account says in 1975) and his family ran it for about 45 years, with a second location in Los Altos from 1997 to 2004. By then believed to be the city’s oldest operating restaurant, it closed on March 31, 2020, during the COVID-19 shutdown. SFGate reports that it had won the Mountain View Voice’s best-burger vote 22 times since 1993."
mark="{id:'clarkes',n:'Clarke’s Charcoal Broiler',at:%s,f:9,t:16,c:'town',b:'A',w:%s,r:['clarkes_pa','clarkes_lao','clarkes_sfg'],ph:[]},\n"%(json.dumps(at),json.dumps(text,ensure_ascii=False))
j=s.index("{id:'sgi'");s=s[:j]+mark+s[j:]
S=[['clarkes_pa','The coronavirus claims Clarke’s Charcoal Broiler (Palo Alto Online, 2020)','https://www.paloaltoonline.com/peninsula-foodist/2020/03/31/a-devastating-impact-the-coronavirus-claims-clarkes-charcoal-broiler-mountain-views-oldest-operating-restaurant/',''],
['clarkes_lao','Clarke’s closes after 75 years in Mountain View (Los Altos Town Crier)','https://www.losaltosonline.com/business/clarke-s-closes-after-75-years-in-mountain-view/article_8866de4e-f6d4-51e9-9ff1-24ffd0943ce1.html',''],
['clarkes_sfg','Mountain View’s oldest restaurant has closed after 75 years (SFGate, 2020)','https://www.sfgate.com/food/article/Clarkes-Charcoal-Broiler-Mountain-View-closes-75-15184803.php','']]
s=s.replace('const SRC=[\n','const SRC=[\n'+''.join(json.dumps(x,ensure_ascii=False)+',\n' for x in S),1)
open('site/index.html','w').write(s)
print('filled clarkes',at)
