// Writes readable copies of the map's data into data/. Run from the repo root: node tools/export_data.js
const fs=require('fs'),vm=require('vm');
const html=fs.readFileSync('index.html','utf8');
const cut=(name,until)=>{const a=html.indexOf(name+'=['),b=html.indexOf(until,a);if(a<0||b<0)throw Error(name);return html.slice(a,b).trim().replace(/(const|;)\s*$/,'')};
// source links built by the page's topo() helper
const ctx={E:17};
vm.createContext(ctx);
const t=html.indexOf('topo=(ids');vm.runInContext('var '+html.slice(t,html.indexOf('&f=image`;',t)+10),ctx);{const a=html.indexOf('ll=(la,lo)');vm.runInContext('var '+html.slice(a,html.indexOf('MARKS=[',a)).trim().replace(/(const|;)\s*$/,''),ctx)}
for(const[n,u]of[['SRC','const STEPS='],['STEPS','const E=17'],['ROUTES','const ll='],['MARKS','const PICDIM=']])vm.runInContext('var '+cut(n,u),ctx);
vm.runInContext(fs.readFileSync('maps.js','utf8')+';this.MAPS=MAPS;this.MAP_SRC=MAP_SRC',ctx);
const{SRC,STEPS,ROUTES,MARKS,MAPS,MAP_SRC}=ctx;SRC.push(...MAP_SRC);
const geo=(()=>{const a=html.indexOf('GEO=')+4;let d=0,i=a,q=false;for(;i<html.length;i++){const c=html[i];if(q){if(c==='\\')i++;else if(c==='"')q=false}else if(c==='"')q=true;else if(c==='{')d++;else if(c==='}'&&!--d)break}return JSON.parse(html.slice(a,i+1))})();
const R=180/Math.PI,m=p=>Math.log(Math.tan(Math.PI/4+p/R/2)),N=m(37.445),S=m(37.352);
const latlon=([x,y])=>[+((2*Math.atan(Math.exp(N-(y+63)/1979*(N-S)))-Math.PI/2)*R).toFixed(5),+((x+76)/1521*.09-122.125).toFixed(5)];
const dec=i=>STEPS[i]?STEPS[i].d:'';
const csv=(file,head,rows)=>fs.writeFileSync('data/'+file,[head,...rows].map(r=>r.map(v=>/[",\n]/.test(String(v))?'"'+String(v).replace(/"/g,'""')+'"':v).join(',')).join('\n')+'\n');
const at=m=>typeof m.at==='string'?geo.pts[m.at]:m.at;
csv('landmarks.csv',['id','name','from','to','category','basis','lat','lon','description','sources'],MARKS.map(x=>[x.id,x.n,dec(x.f),dec(x.t),x.c,x.b,...latlon(at(x)),x.w,(x.r||[]).join(' ')]));
csv('sources.csv',['id','title','url','note'],SRC);
csv('roads_rail_water.csv',['id','name','kind','from','to','basis','notes','sources'],ROUTES.map(r=>[r.id,r.n,r.k,dec(Math.min(...r.seg.map(s=>s[1]))),dec(Math.max(...r.seg.map(s=>s[2]))),r.b,r.w||'',(r.r||[]).join(' ')]));
const first=new Map();for(const[n,f,found,,t]of JSON.parse(fs.readFileSync('streets.json'))){if(!n||t===4)continue;const o=first.get(n);if(!o||f<o[0])first.set(n,[f,found])}
csv('streets.csv',['name','first_drawn','seen_on_a_survey_sheet'],[...first].sort((a,b)=>a[0].localeCompare(b[0])).map(([n,[f,s]])=>[n,dec(f),s?'yes':'no']));
csv('parks_and_schools.csv',['kind','name','shown_from','lat','lon','basis','how_dated'],JSON.parse(fs.readFileSync('places.json')).map(([k,n,f,q,,w,b])=>[k,n,dec(f),...latlon(q),b,w]));
csv('old_maps.csv',['period','choice','year','name','holder','licence','shown','sources'],MAPS.by.flatMap((l,n)=>l.map((id,j)=>{const m=MAPS.list[id];return[dec(n),j+1,m.y,m.n,m.by,m.lic,m.url?'live from '+m.host:'saved copy '+m.img,m.r.join(' ')]})));
