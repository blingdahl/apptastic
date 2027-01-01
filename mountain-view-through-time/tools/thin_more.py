# Neighborhood cards gain facts read off this map; a few landowners, Rex Manor and Khan Lab gain researched detail.
import json,re,collections,math
s=open('site/index.html').read()
P=json.load(open('site/places.json'));S=json.load(open('site/streets.json'))
def inpoly(x,y,ring):
    c=False
    for (a,b),(d,e) in zip(ring,ring[1:]+ring[:1]):
        if (b>y)!=(e>y) and x<a+(y-b)*(d-a)/(e-b): c=not c
    return c
DEC={4:'the 1870s–1890s',8:'the 1930s',9:'the 1940s',10:'the 1950s',11:'the 1960s',12:'the 1970s',13:'the 1980s',14:'the 1990s or later'}
def and_(v): return v[0] if len(v)==1 else ', '.join(v[:-1])+' and '+v[-1]
m=re.search(r"const HOODS=(\[.*?\]);\n",s,re.S);H=json.loads(m.group(1))
for h in H:
    ring=h[1];km=collections.Counter()
    for r in S:
        if len(r)>4 and r[4]!=0: continue
        for i in range(0,len(r[3])-2,2):
            a=(r[3][i],r[3][i+1]);b=(r[3][i+2],r[3][i+3])
            if inpoly((a[0]+b[0])/2,(a[1]+b[1])/2,ring): km[r[1]]+=math.dist(a,b)
    t=''
    if km:
        p,v=km.most_common(1)[0]
        t=f' On this map, the largest share of its side streets ({round(100*v/sum(km.values()))}%) first appears in {DEC.get(p,"an early decade")}.'
    for kind,label in (('park','Parks'),('school','Schools')):
        n=sorted({p[1] for p in P if p[0]==kind and inpoly(*p[3],ring)})
        if n: t+=f' {label if len(n)>1 else label[:-1]} inside: {and_(n)}.'
    if h[0].startswith('Rex Manor'):
        t=' Developer William Blackfield built Rex Manor in 1950 on 74 acres off what is now Central Expressway, with two and three bedroom houses that first sold for about $7,000 to $7,600.'+t
        h[3]=h[3]+['rexpao']
    h[2]=h[2].rstrip()+t
s=s[:m.start(1)]+json.dumps(H,separators=(',',':'),ensure_ascii=False)+s[m.end(1):]
for p in P:
    if p[1]=='Rex-Manor Park' and '1952' not in p[5]:
        p[5]+=' A park strip along Farley Street was proposed in 1952, when some neighbours worried it would be noisy.';p[7]=p[7]+['rexpao']
    if p[1]=='Khan Lab School' and 'Villa Street' not in p[5]:
        p[5]+=' Its Mountain View campus, at 1200 Villa Street, houses the middle and upper school; the lower school is in Palo Alto. In 2021 the school proposed moving more pupils to Palo Alto.';p[7]=p[7]+['khanmv']
json.dump(P,open('site/places.json','w'),separators=(',',':'),ensure_ascii=False)
# landowners
BIO={
'H. Rengstorff':('Henry Rengstorff ran a ferry to San Francisco and built the house now standing in Shoreline Park about 1867. He died in 1906.','rengw'),
'S. O. Houghton':('Probably Sherman Otis Houghton (born 1828), a Gold Rush arrival who became mayor of San Jose in 1855 and served in Congress from 1871 to 1875. He married in turn two survivors of the Donner Party.','houghw'),
'Martin Murphy':('Probably Martin Murphy Jr. (1807–1884), the Irish-born rancher whose land later became Sunnyvale.','murphw'),
'Miller & Lux':('The partnership of Henry Miller and Charles Lux, two German-born butchers who joined forces in 1858 and became one of the largest cattle and land owners in the United States.','millw'),
}
names=[o[0] for o in json.loads(re.search(r"const OWNERS=(\[.*?\]);\n",s,re.S).group(1))]
old="r=['atlas1876']}\n  else if(sel.hood!==undefined){"
assert s.count(old)==1
s=s.replace(old,"r=['atlas1876'];const bio="+json.dumps(BIO,ensure_ascii=False)+"[q[0]];if(bio){why=bio[0]+' '+why;r=['atlas1876',bio[1]]}}\n  else if(sel.hood!==undefined){")
SRC=[['rexpao','Rex Manor (Palo Alto Online, 2009)','https://www.paloaltoonline.com/news/2009/01/26/rex-manor',''],
['khanmv','Khan Lab School sets sights on Palo Alto space (Mountain View Voice, 2021)','https://www.mv-voice.com/news/2021/06/14/khan-lab-school-sets-sights-on-palo-alto-space-for-k-8-students/',''],
['houghw','Sherman Otis Houghton (Wikipedia)','https://en.wikipedia.org/wiki/Sherman_Otis_Houghton',''],
['murphw','Martin Murphy Jr. (Wikipedia)','https://en.wikipedia.org/wiki/Martin_Murphy_Jr.',''],
['millw','Henry Miller, rancher (Wikipedia)','https://en.wikipedia.org/wiki/Henry_Miller_(rancher)','']]
s=s.replace('const SRC=[\n','const SRC=[\n'+''.join(json.dumps(x,ensure_ascii=False)+',\n' for x in SRC),1)
open('site/index.html','w').write(s)
print('filled hoods',len(H),'bios missing from map',[n for n in BIO if n not in names],names)
