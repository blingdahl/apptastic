// Writes the readable lists in ../data/ from ../taipei.js and ../shapes.js. Run: node tools/export_data.js
const fs=require('fs'),path=require('path'),vm=require('vm'),dir=path.join(__dirname,'..');
global.window={};global.document={addEventListener(){}};
vm.runInThisContext(fs.readFileSync(path.join(dir,'../shared/history-map/history-map.js'),'utf8'));
const HistoryMap=window.HistoryMap;let app;HistoryMap.start=c=>{app=c};global.HistoryMap=HistoryMap;
vm.runInThisContext(['shapes.js','newtaipei.js','migration.js','photos.js','maps.js'].map(f=>fs.readFileSync(path.join(dir,f),'utf8')).join('\n')+'\n'+fs.readFileSync(path.join(dir,'taipei.js'),'utf8'));
const {STEPS,MARKS,ROUTES,SRC}=app,q=v=>{v=String(v??'');return/[",\n]/.test(v)?'"'+v.replace(/"/g,'""')+'"':v},csv=(f,h,rows)=>fs.writeFileSync(path.join(dir,'data',f),[h,...rows].map(r=>r.map(q).join(',')).join('\n')+'\n');
const basis={S:'surveyed',D:'documented',A:'approximate'},d=n=>STEPS[n].d,ids=new Set(SRC.map(s=>s[0])),used=new Set(),bad=[];
const need=(r,w)=>r.forEach(x=>{used.add(x);if(!ids.has(x))bad.push(w+': '+x)});
for(const s of STEPS)for(const t of s.p)need([...t.matchAll(/\[(\w+)\]/g)].map(m=>m[1]),s.d);
for(const m of MARKS)need(m.r,m.n);for(const r of ROUTES){need(r.r,r.n);for(const g of r.seg)if(!app.GEO.roads[g[0]])bad.push(r.n+': no shape '+g[0])}need(app.pop.refs(),'population');for(let n=0;n<10;n++)need(app.cards.wave(n).r,'movement '+n);need(vm.runInThisContext('MIG').EARLY.flatMap(e=>e[4]),'early movements');need(vm.runInThisContext('MIG').RULE.flatMap(e=>e[5]),'rule');need(app.cards.now(0).r,'flows');need(['yb','ris'],'panel');
for(const c of Object.keys(app.land))for(let i=0;i<STEPS.length;i++)need(app.landWhy(c,i)[2],c);
for(const[id,m]of Object.entries(app.maps.list))need(m.r,'map '+id);app.maps.by.forEach((l,n)=>l.forEach(id=>{if(!app.maps.list[id])bad.push('period '+n+': no map '+id)}));if(app.maps.by.length!==STEPS.length)bad.push('maps.by needs one list per period');
if(new Set(MARKS.map(m=>m.id)).size!==MARKS.length)bad.push('two places share an id');
if(bad.length){console.error(bad.join('\n'));process.exit(1)}
csv('places.csv',['name','chinese','layer','from','to','basis','map_x','map_y','note','sources'],MARKS.map(m=>[m.n,m.zh,m.g||'landmark',d(m.f),d(m.t),basis[m.b],Math.round(m.at[0]),Math.round(m.at[1]),m.w,m.r.join(' ')]));
csv('roads_rail_metro.csv',['name','chinese','kind','from','to','basis','note','sources'],ROUTES.map(r=>[r.n,r.zh,r.k,d(Math.min(...r.seg.map(s=>s[1]))),d(Math.max(...r.seg.map(s=>s[2]))),basis[r.b],r.w,r.r.join(' ')]));
csv('population.csv',['period','year','people'],STEPS.filter(s=>s.pop).map(s=>[s.d,...s.pop]));
const M=vm.runInThisContext('MIG');
csv('migration_by_year.csv',['year','arrived_from_elsewhere_in_taiwan','left_for_elsewhere_in_taiwan'],M.D.years);
csv('migration_by_place.csv',['city','place','came_from','went_to'],Object.entries(M.D.flows).flatMap(([c,o])=>Object.entries(o).map(([n,v])=>[c==='tp'?'Taipei':'New Taipei',n,...v])));
csv('migration_movements.csv',['when','what','story','sources'],[...M.EARLY.map(e=>[e[0],e[1],e[2],e[4].join(' ')]),...M.W.map(w=>[w[7],w[6],w[8],w[9].join(' ')])]);
csv('colonisation.csv',['when','who','what','sources'],M.RULE.map(r=>[r[2],r[3],r[4],r[5].join(' ')]));
csv('pictures.csv',['place','caption','file','credit','commons_page'],MARKS.flatMap(m=>(m.ph||[]).map(p=>{const f='photos/'+p[3]+'.jpg';if(!fs.existsSync(path.join(dir,f))){console.error('missing '+f);process.exit(1)}return[m.n,p[0],f,p[2],p[1]]})));
csv('sources.csv',['id','title','url','note'],SRC);
csv('old_maps.csv',['period','choice','year','name','chinese','holder','licence','shown','sources'],app.maps.by.flatMap((l,n)=>l.map((id,j)=>{const m=app.maps.list[id];return[d(n),j+1,m.y,m.n,m.zh||'',m.by,m.lic,m.url?'live from '+m.host:'saved copy '+m.img,m.r.join(' ')]})));
console.log(MARKS.length+' places, '+ROUTES.length+' lines, '+SRC.length+' sources; not cited anywhere: '+([...ids].filter(x=>!used.has(x)).join(' ')||'none'));
