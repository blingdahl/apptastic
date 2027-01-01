import json,urllib.request,urllib.parse
B='37.337,-122.140,37.488,-122.022'
Q=f'''[out:json][timeout:150];(
way["highway"~"^(residential|unclassified|tertiary|living_street|secondary|primary|trunk|motorway)$"]["name"]({B});
way["railway"~"^(rail|light_rail)$"]({B});
way["waterway"~"^(river|stream|canal)$"]["name"]({B});
nwr["leisure"="park"]["name"]({B});
nwr["amenity"~"^(school|college)$"]["name"]({B});
);out geom;'''
r=urllib.request.Request('https://overpass-api.de/api/interpreter',data=urllib.parse.urlencode({'data':Q}).encode(),headers={'User-Agent':'map-builder'})
d=json.load(urllib.request.urlopen(r,timeout=200))
json.dump(d,open('wide/osm.json','w'))
from collections import Counter
t=lambda e:e['tags']
print(len(d['elements']),Counter(t(e).get('highway') or t(e).get('railway') or t(e).get('waterway') or t(e).get('leisure') or t(e).get('amenity') for e in d['elements']))
for k in ('park','school','college'):
    print(k, sorted({t(e)['name'] for e in d['elements'] if t(e).get('leisure')==k or t(e).get('amenity')==k}))
