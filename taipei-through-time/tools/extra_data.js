// The lists only this map has: migration, colonisation and pictures. shared/history-map/tools/export_data.js runs this.
const fs=require('fs'),path=require('path'),file=p=>'photos/'+p[3]+'.jpg';
exports.check=({city,read,need,bad,folder})=>{const M=read('MIG');
  for(let n=0;n<M.W.length;n++)need('movement '+n,city.cards.wave(n).r);
  for(const e of M.EARLY)need('early movement: '+e[1],e[4]);for(const e of M.RULE)need('rule: '+e[3],e[5]);
  need('flows',city.cards.now(0).r);need('migration panel',['yb','ris']);
  for(const m of city.MARKS)for(const p of m.ph||[])if(!fs.existsSync(path.join(folder,file(p))))bad.push(m.n+': no picture '+file(p))};
exports.write=({city,read,csv})=>{const M=read('MIG');
  csv('migration_by_year.csv',['year','arrived_from_elsewhere_in_taiwan','left_for_elsewhere_in_taiwan'],M.D.years);
  csv('migration_by_place.csv',['city','place','came_from','went_to'],Object.entries(M.D.flows).flatMap(([c,o])=>Object.entries(o).map(([n,v])=>[c==='tp'?'Taipei':'New Taipei',n,...v])));
  csv('migration_movements.csv',['when','what','story','sources'],[...M.EARLY.map(e=>[e[0],e[1],e[2],e[4].join(' ')]),...M.W.map(w=>[w[7],w[6],w[8],w[9].join(' ')])]);
  csv('colonisation.csv',['when','who','what','sources'],M.RULE.map(r=>[r[2],r[3],r[4],r[5].join(' ')]));
  csv('pictures.csv',['place','caption','file','credit','commons_page'],city.MARKS.flatMap(m=>(m.ph||[]).map(p=>[m.n,p[0],file(p),p[2],p[1]])))};
