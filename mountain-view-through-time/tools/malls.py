# Old shopping centres: outlines traced from the 1961, 1973 and 1981 surveys, stories and photo links. Run by click.py last.
import json,re
def pts(x0,y0,col,row,P):  # pixel positions on the 500px survey crops (5px per map unit)
    return ' '.join('%.1f,%.1f'%(x0+(px*1.0108-col*500)/5,y0+(py*1.0108-row*500)/5) for px,py in P)
SAC=[[(185,332),(228,355),(175,430),(132,405)],[(213,190),(305,238),(258,335),(168,288)],[(335,37),(412,80),(388,128),(310,88)],[(428,113),(456,130),(437,155),(410,140)]]
SACNEW=[[(813,238),(925,300),(900,345),(788,283)],[(933,283),(988,312),(944,377),(896,348)],[(857,312),(938,355),(904,430),(822,383)]]
MAYF=[[(625,622),(720,692),(756,645),(855,718),(750,872),(655,808),(690,762),(598,695)]]
OMILL=[[(1190,1195),(1262,1212),(1298,1262),(1290,1292),(1250,1276),(1240,1294),(1200,1272),(1195,1250),(1170,1236)]]
def east(P): return P
SHAPES=[['sac',10,15,pts(109,782,0,0,p)] for p in SAC]+[['sac',12,15,pts(109,782,1,0,p)] for p in SACNEW]
SHAPES+=[['mayf',11,13,pts(212,651,1,1,p)] for p in MAYF]+[['omill',12,14,pts(184,724,2,2,p)] for p in OMILL]
SOURCES={
 'omillw':('Old Mill Shopping Center (Wikipedia)','https://en.wikipedia.org/wiki/Old_Mill_Shopping_Center','The Old Mill.'),
 'tsq':('A History of Mountain View (Town Square Publications)','https://townsquarepublications.com/history-of-mountain-view-ca/','Mayfield Mall and San Antonio Center.'),
 'bvp':('Aerial of Blossom Valley Plaza, 1957 (Mountain View Public Library)','https://archive.org/details/cmv_001057','Blossom Valley.'),
}
s=open('site/index.html').read()
def rep(a,b):
    global s
    assert s.count(a)==1,a[:60]
    s=s.replace(a,b)
rep('const SRC=[\n','const SRC=[\n'+''.join(json.dumps([k,*v],ensure_ascii=False)+',\n' for k,v in SOURCES.items()))
def mark(i,text,src,photos):
    global s
    m=re.search(r"\{id:['\"]%s['\"],[^\n]*?w:(['\"])((?:\\.|(?!\1).)*)\1,r:\[([^\]]*)\],?\s*ph:\["%i,s)
    assert m,i
    r=m.group(3)+''.join(",'%s'"%x for x in src)
    ph=''.join(json.dumps(p,ensure_ascii=False)+',' for p in photos)
    s=s[:m.start(1)]+json.dumps(text,ensure_ascii=False)+',r:['+r+'],\n ph:['+ph+s[m.end(0):]
def lib(title,n): return [title,'https://archive.org/details/cmv_%06d'%n,'Mountain View Public Library']
mark('sac','Began in 1957 with a Sears store, surrounded by farmland and orange orchards apart from a neighbouring Co-Op market. It grew as new stores reshaped it, and by the 1970s it was a pedestrian mall. After Sears closed, the site was rebuilt from about 2011 as The Village at San Antonio Center. The outlines are traced from the 1961 and 1973 surveys.',['tsq'],[lib('The pedestrian mall, 1983',1066)])
mark('mayf','Opened in 1966 at San Antonio Road and what is now Central Expressway, one of the first fully enclosed, carpeted malls in Northern California. It took its name from the old town of Mayfield. It closed in 1983 or 1984 as shoppers moved to nearer malls, and the building was converted to offices for Hewlett-Packard. The outline is traced from the 1973 survey.',['tsq'],[lib('The mall being built, 1966',1061),lib('Inside, about 1970',1060),lib('The interior being torn out, 1984',1064)])
mark('omill','Opened in 1975 or 1976 as a boutique centre in the style of San Francisco’s Ghirardelli Square, with cinemas, restaurants, an indoor waterfall and creek and a water wheel. It declined in the 1980s, was tried as a public market and closed in 1989. It was demolished in 1994 to make way for The Crossings, housing built around the new San Antonio train station. The outline is traced from the 1981 survey.',['omillw'],[lib('Old Mill, 1978',1063),lib('The indoor pond, 1978',186),lib('Demolition',188)])
NEW="{id:'blossom',n:'Blossom Valley Shopping Center',at:[578,1443],f:10,t:17,c:'town',b:'D',w:"+json.dumps('Opened in 1957 at Miramonte Avenue and Cuesta Drive as the shopping hub for the new housing going up around it. It was remodelled and enlarged in 1991. The pin marks the corner, not one building.')+",r:['bvp'],ph:["+json.dumps(lib('From the air, March 1957',1057))+"]},"
rep('const MARKS=[','const MARKS=[\n'+NEW)
rep('  if(on.marks&&i>=3&&i<=10)wa=','  if(on.marks)for(const[id,f,t,p] of '+json.dumps(SHAPES,separators=(',',':'))+")if(i>=f&&i<=t)wa+='<polygon data-mark=\"'+id+'\" class=\"area\" points=\"'+p+'\" fill=\"#b0306e\" fill-opacity=\".45\" stroke=\"#7d1d4c\" stroke-width=\".8\" stroke-linejoin=\"round\"/>';\n  if(on.marks&&i>=3&&i<=10)wa=")
a=s.index('const STEPS='); starts=[]; i=a
while len(starts)<18:
    i=s.index("{d:'",i+1); starts.append(i)
EVENTS={10:['Shopping centres arrived with the new houses: San Antonio and Blossom Valley, both in 1957.[tsq][bvp]'],11:['Mayfield Mall, fully enclosed and carpeted, opened in 1966.[tsq]'],12:['The Old Mill, with an indoor waterfall and water wheel, opened in the mid-1970s.[omillw]']}
for n in sorted(EVENTS,reverse=True):
    q=s.index('p:[',starts[n])+3; e=s.index("']",q)+1
    s=s[:e]+''.join(",\n '"+t+"'" for t in EVENTS[n])+s[e:]
open('site/index.html','w').write(s)
print('malls added',len(SHAPES))
