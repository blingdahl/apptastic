// Writes readable lists of a map's data into its data/ folder, and checks that every source and shape it names exists.
// Run from the repo root: node shared/history-map/tools/export_data.js mountain-view-through-time
const fs=require('fs'),path=require('path'),folder=process.argv[2];
if(!folder){console.error('Which map? For example: node '+path.relative('',__filename)+' taipei-through-time');process.exit(2)}
const{city,read}=require('./load.js')(folder),{STEPS,ROUTES,MARKS,SRC,GEO}=city,dec=i=>STEPS[i]?STEPS[i].d:'';
const json=f=>f?JSON.parse(fs.readFileSync(path.join(folder,f),'utf8')):null,streets=json(city.streetsUrl),spots=json(city.placesUrl);
// ---------- check ----------
const ids=new Set(SRC.map(s=>s[0])),used=new Set(),bad=[],need=(where,list)=>{for(const x of list||[]){used.add(x);if(!ids.has(x))bad.push(where+': no source called '+x)}};
STEPS.forEach((s,i)=>{for(const t of s.p)need(s.d,[...t.matchAll(/\[(\w+)\]/g)].map(m=>m[1]));need('population',city.pop.refs(i));for(const c in city.land)if(c===(city.base||'farm')||GEO.land[GEO.landOf[i]][c])need(c+', '+s.d,city.landWhy(c,i)[2])});
for(const m of MARKS){need(m.n,m.r);if(!Array.isArray(m.at)&&!GEO.pts[m.at])bad.push(m.n+': no position')}
for(const r of ROUTES){need(r.n,r.r);if(r.k!=='city')for(const g of r.seg)if(!GEO.roads[g[0]])bad.push(r.n+': no shape called '+g[0])}
for(const h of city.hoods||[])need(h[0],h[3]);for(const s of spots||[])need(s[1],s[7]);
const marks=new Set(MARKS.map(m=>m.id));for(const o of city.outlines||[])if(!marks.has(o.mark))bad.push('outline for a place that is not there: '+o.mark);
const twice=list=>list.filter((x,i)=>list.indexOf(x)!==i);for(const x of twice(MARKS.map(m=>m.id)))bad.push('two places share the id '+x);
// A map can add lists of its own in tools/extra_data.js: check() runs here, write() at the end.
const own=path.resolve(folder,'tools/extra_data.js'),extra=fs.existsSync(own)?require(own):null;if(extra)extra.check({city,read,need,bad,folder});
if(bad.length){console.error(bad.join('\n'));process.exit(1)}
// ---------- write ----------
fs.mkdirSync(path.join(folder,'data'),{recursive:true});
const csv=(file,head,rows)=>fs.writeFileSync(path.join(folder,'data',file),[head,...rows].map(r=>r.map(v=>/[",\n]/.test(String(v))?'"'+String(v).replace(/"/g,'""')+'"':v).join(',')).join('\n')+'\n');
const latlon=p=>city.toLatLon(p).map(v=>+v.toFixed(5)),at=m=>typeof m.at==='string'?GEO.pts[m.at]:m.at;
const local=[...MARKS,...ROUTES].some(x=>x.zh),name=x=>local?[x.n,x.zh||'']:[x.n],names=local?['name','local_name']:['name'];
csv('landmarks.csv',['id',...names,'from','to','category','basis','lat','lon','description','sources'],MARKS.map(x=>[x.id,...name(x),dec(x.f),dec(x.t),x.c,x.b,...latlon(at(x)),x.w,(x.r||[]).join(' ')]));
csv('roads_rail_water.csv',['id',...names,'kind','from','to','basis','notes','sources'],ROUTES.map(r=>[r.id,...name(r),r.k,dec(Math.min(...r.seg.map(s=>s[1]))),dec(Math.max(...r.seg.map(s=>s[2]))),r.b,r.w||'',(r.r||[]).join(' ')]));
csv('population.csv',['period','year','people'],STEPS.filter(s=>s.pop).map(s=>[s.d,...s.pop]));
csv('sources.csv',['id','title','url','note'],SRC);
if(streets){const first=new Map();for(const[n,f,found,,t]of streets){if(!n||t===4)continue;const o=first.get(n);if(!o||f<o[0])first.set(n,[f,found])}
  csv('streets.csv',['name','first_drawn','seen_on_a_survey_sheet'],[...first].sort((a,b)=>a[0].localeCompare(b[0])).map(([n,[f,s]])=>[n,dec(f),s?'yes':'no']))}
if(spots)csv('parks_and_schools.csv',['kind','name','shown_from','lat','lon','basis','how_dated'],spots.map(([k,n,f,q,,w,b])=>[k,n,dec(f),...latlon(q),b,w]));
if(extra)extra.write({city,read,csv});
console.log(`${MARKS.length} places, ${ROUTES.length} lines, ${SRC.length} sources`);
const same=twice([...SRC.map(s=>s[0])]),idle=[...ids].filter(x=>!used.has(x));if(same.length)console.log('sources listed twice:',same.join(' '));if(idle.length)console.log('sources not found in any story, place, line or area (the page may still use them in code):',idle.join(' '));
