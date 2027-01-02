# Shade the ground the two main Ames wind tunnel complexes cover, from OpenStreetMap building outlines.
import json,math
def m(la): return math.log(math.tan(math.pi/4+math.radians(la)/2))
def XY(p): return ((p['lon']+122.125)/.09*1521-76,(m(37.445)-m(p['lat']))/(m(37.445)-m(37.352))*1979-63)
E={e['id']:e for e in json.load(open('wide/ames_osm.json'))['elements']}
def P(i): return [XY(p) for p in E[i]['geometry']]
def S(q): return ' '.join('%.1f,%.1f'%p for p in q)
def hull(pts):
    pts=sorted(set(pts))
    def half(seq):
        h=[]
        for p in seq:
            while len(h)>1 and (h[-1][0]-h[-2][0])*(p[1]-h[-2][1])-(h[-1][1]-h[-2][1])*(p[0]-h[-2][0])<=0: h.pop()
            h.append(p)
        return h[:-1]
    return half(pts)+half(pts[::-1])
full=[S(P(41841254))]; big=[S(P(461717887))]
uni=[P(i) for i in (41841231,1215767809,41841299,41841300,41841252)]
U={'area':S(hull([p for q in uni for p in q])),'b':[S(q) for q in uni]}
s=open('site/index.html').read()
k=s.index('const SGI=');k=s.index('\n',s.index("Intuit campus</text>",k))
assert s[k-1]=='}'
js='''
  const WT='''+json.dumps({'a':full,'b':big,'u':U})+''';
  if(on.marks){const poly=(p,f,o,c,w)=>'<polygon points="'+p+'" fill="'+f+'" fill-opacity="'+o+'" stroke="'+c+'" stroke-width="'+w+'" stroke-linejoin="round"/>';
    if(i>=9){let h=WT.a.map(p=>poly(p,'#d9731a','.65','#8a4300',.9)).join('');if(i>=13)h+=WT.b.map(p=>poly(p,'#d9731a','.65','#8a4300',.9)).join('');g.innerHTML+='<g data-mark="windtunnel" style="cursor:pointer">'+h+'</g>'}
    if(i>=10)g.innerHTML+='<g data-mark="unitary" style="cursor:pointer">'+poly(WT.u.area,'#0f8a7e','.22','#0a5f57',1)+WT.u.b.map(p=>poly(p,'#0f8a7e','.75','#06423c',.7)).join('')+'</g>'}'''
s=s[:k-1]+js+'}'+s[k:]
for key,add in (('windtunnel',' The orange shading is today’s building footprint; the 80-by-120 section appears from the 1980s.'),('unitary',' The darker teal shapes are its buildings; the pale teal area joining them is an approximation of the ground the complex covers.')):
    j=s.index("{id:'%s',"%key);e=s.index('r:[',j);q=s.rindex('",',j,e);s=s[:q]+add+s[q:]
open('site/index.html','w').write(s)
print('filled tunnels')
