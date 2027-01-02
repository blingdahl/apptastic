# The 1899 sheet sits about (-26,+32) map units from today's coordinates (matched on its roads in all four
# quarters; the 1943 and later sheets need no shift). Move everything traced from it back into place.
import json,re
DX,DY=26,-32
h=open('site/index.html').read();a=h.index('const GEO=')+10;G,b=json.JSONDecoder().raw_decode(h[a:])
def mv(g): return [mv(x) for x in g] if isinstance(g[0],list) else [round(g[0]+DX,1),round(g[1]+DY,1)]
for k in ('stevens99','perm99a','perm99b'): G['lines'][k]=mv(G['lines'][k])
def mvd(d): return re.sub(r'(-?\d+(?:\.\d+)?) (-?\d+(?:\.\d+)?)',lambda m:'%g %g'%(float(m[1])+DX,float(m[2])+DY),d)
for j in (0,1,2):
    for c in ('marsh','bay'):
        if c in G['land'][j]: G['land'][j][c]=mvd(G['land'][j][c])
open('site/index.html','w').write(h[:a]+json.dumps(G,separators=(',',':'),ensure_ascii=False)+h[a+b:])
print('shiftfix 1899 applied')
