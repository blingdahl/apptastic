
# ---------- street names can be switched off ----------
sub('<button class="chip" id="l-faith"','<button class="chip" id="l-names" aria-pressed="true">Street names</button><button class="chip" id="l-faith"')
sub("['land','ways','marks','faith','photo',","['land','ways','names','marks','faith','photo',",2) if "['land','ways','marks','faith','photo'," in s else None
sub("faith:true,photo:true,","faith:true,photo:true,names:true,")
sub("  // road names\n  if(on.ways)for(","  // road names\n  if(on.ways&&on.names)for(")
sub("  if(k<1.4)return;const all=new Map();","  if(!on.names||k<1.4)return;const all=new Map();")

# ---------- captions say when ----------
def _dated(line):
    def f(m):
        cap,num=m.group(1),m.group(2)
        if re.search(r'(18|19|20)\d\d',cap): return m.group(0)
        try: d=str(json.load(open('streetpics/cmv_%s.json'%num)).get('date') or '')
        except FileNotFoundError: return m.group(0)
        y=re.match(r'(19|18|20)\d\d',d)
        if not y: return m.group(0)
        return m.group(0).replace(cap,cap+(', about ' if '~' in d or '/' in d else ', ')+y.group(0),1)
    return re.sub(r'\["((?:[^"\\]|\\.)*)",\s*"https://archive\.org/details/cmv_(\d+)"',f,line)
_b=s;s=_dated(s);print('captions dated',sum(1 for a,b in zip(_b.split('\n'),s.split('\n')) if a!=b),'lines')

# ---------- one Bubb outline per decade: the 1876 atlas parcel until 1900, the rough ranch area after ----------
sub('if(on.marks&&i>=3&&i<=10)wa=\'<polygon data-mark="bubb"','if(on.marks&&i>=5&&i<=10)wa=\'<polygon data-mark="bubb"')
sub("The dashed shape is only a","Up to the 1890s the map shows the parcel marked B. T. Bubb on the 1876 county atlas instead. From 1900, the dashed shape is only a")

# ---------- "survey map", not "survey sheet" ----------
for a,b in (('Survey sheets','Survey maps'),('Survey sheet','Survey map'),('survey sheets','survey maps'),('survey sheet','survey map'),('The sheets were read by computer','The maps were read by computer')):
    print('renamed',a,s.count(a));s=s.replace(a,b)

# no source gives the ranch's edges, so no outline is guessed
sub('if(on.marks&&i>=5&&i<=10)wa=\'<polygon data-mark="bubb"','if(false)wa=\'<polygon data-mark="bubb"')
j=s.index('From 1900, the dashed shape is only a');e=s.index('Benjamin T. Bubb (1838',j)
s=s[:j]+'No source found gives the ranch’s boundaries or size after that, so no outline is drawn. '+s[e:]
pj=open('site/places.json').read().replace('survey sheet','survey map').replace('Survey sheet','Survey map');open('site/places.json','w').write(pj)

# ---------- the 1930s is drawn from the 1943 map, so main roads and creeks must be too ----------
for n in ('sa_up','rengstorff_n','miramonte','miramonte_s','moffett','middlefield_w','oldmiddlefield','alma','central_w','spur'):
    s,c=re.subn(r"\['%s',9,"%n,"['%s',8,"%n,s);assert c,n
for a,b in (("['stevens99',0,8],['stevens43',9,10]","['stevens99',0,7],['stevens43',8,10]"),("['perm99a',0,8],['perm99b',0,8],['perm43',9,10]","['perm99a',0,7],['perm99b',0,7],['perm43',8,10]")):
    assert a in s,a;s=s.replace(a,b)
