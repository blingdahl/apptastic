# Cuesta Park Annex as its own space. Run by click.py last.
import json
P=json.load(open('site/places.json'))
def xy(px,py): return (round(px/9+560,1),round(py/9+1435,1))
east=[xy(*p) for p in [(625,200),(700,232),(700,475),(675,515),(638,548),(620,590),(635,682)]]
annex=east+[xy(*p) for p in [(465,673),(378,670),(376,420),(376,200)]]
flat=lambda L:[v for p in L for v in p]
cp=next(p for p in P if p[1]=='Cuesta Park')
r=cp[4][0];pts=list(zip(r[::2],r[1::2]))
a=pts.index((630,1511));b=pts.index((638,1459))
cp[4]=[flat(east+pts[a:b+1])]
cp[2]=12;cp[6]='D';cp[7]=['ccannex','u1991']
cp[5]='The city’s second community park. Construction began in 1970, with orchards still to the south and west. The 1981 survey sheet does not print it as a park; the 1991 one does.'
P.append(['park','Cuesta Park Annex',12,[618,1484],[flat(annex)],'About 12 acres of old orchard beside Cuesta Park. William H. Bubb’s prune orchard here was planted between 1898 and 1915. The city bought the front 3 acres in 1973, and after a developer had cleared trees and poured foundations, neighbors pushed the city to buy them back in 1974. The school district held the back 9 acres until a later sale for about $5 million. Neighbors fought off a skateboard park in 1997 and police and fire housing in 2001. In 2006 the council chose to keep it mostly natural. Plans then added a flood basin and a history museum; the council voted 4–2 for the basin in January 2012, but the water district later dropped it. This history comes mainly from a blog by neighbors who opposed the basin. The outline is approximate.','D',['ccannex','mvv2017']])
mk=next(p for p in P if p[1]=='McKelvey Ball Park')
if 'protested' not in mk[5]:
    mk[5]+=' Many neighbors protested: according to opponents of the companion Cuesta Annex basin, more than 100 turned out in June 2010, and the water district board approved the project anyway.';mk[7].append('ccannex')
json.dump(P,open('site/places.json','w'),separators=(',',':'),ensure_ascii=False)
s=open('site/index.html').read()
def rep(a,b):
    global s
    assert s.count(a)==1,a[:60]
    s=s.replace(a,b)
rep('const SRC=[\n','const SRC=[\n'+''.join(json.dumps(v,ensure_ascii=False)+',\n' for v in [
['ccannex','Time line: a history of the Cuesta Park Annex (Save The Cuesta Annex blog)','https://savethecuestaannex.blogspot.com/2009/12/time-line-history-of-cuesta-park-annex.html','Written by neighbors who opposed the flood basin.'],
['mvv2017','Water district begins work on McKelvey flood basin (Mountain View Voice, 2017)','https://www.mv-voice.com/news/2017/01/25/water-district-begins-work-on-mckelvey-flood-basin/','The annex basin was dropped.']]))
d='M'+'L'.join(f'{x} {y}' for x,y in annex)+'Z'
rep("if(t==='park')g+=","if(t==='park'&&q[0]===618&&q[1]===1484)ga+='<path d=\""+d+"\" fill=\"#b9a23f\" fill-opacity=\".75\" stroke=\"#6d5c12\" stroke-width=\"1.2\" pointer-events=\"none\"/>';else if(t==='park')g+=")
E={e['id']:e['geometry'] for e in json.load(open('wide/mk2.json'))['elements']}
import math
def m(la): return math.log(math.tan(math.pi/4+math.radians(la)/2))
fields=''.join('M'+'L'.join('%.1f %.1f'%((q['lon']+122.125)/.09*1521-76,(m(37.445)-m(q['lat']))/(m(37.445)-m(37.352))*1979-63) for q in E[i])+'Z' for i in (30858022,31009217))
rep("let g='',c='',g0='';","let g='',c='',g0='',ga=i>=17?'<path d=\""+fields+"\" fill=\"#c9a36a\" stroke=\"#1f5f99\" stroke-width=\"1.6\" stroke-dasharray=\"3 2\" pointer-events=\"none\"/>':'';")
rep("+(c?`<g fill=","+ga+(c?`<g fill=")
open('site/index.html','w').write(s)
print('annex done')
