/* history-map.js: the engine behind the "through time" maps.
   One page calls HistoryMap.start({...}) with its own periods, lines, places, land shapes and sources.
   What each field means is in README.md, next to this file. Nothing here is about one particular city. */
window.HistoryMap=(()=>{
const ICON={"faith": "M7 0h2v2h2.2v2H9v2l3.500 3.300v1.2l3 2V16H9.800v-3a1.800 1.800 0 00-3.600 0v3H.5v-5.500l3-2V9.300L7 6V4H4.800V2H7z", "library": "M2 3c2-1 4-1 6 1c2-2 4-2 6-1v10c-2-1-4-1-6 1c-2-2-4-2-6-1z", "market": "M2 6h12l-1.5 8h-9zM5 6l3-5l3 5H9.5L8 3.500L6.5 6z", "photo": "M2 5h3l1.5-2h3L11 5h3v8H2zM8 6.5a2.5 2.5 0 100 5a2.5 2.5 0 000-5z", "people": "M5 2a2.4 2.4 0 100 4.8a2.4 2.4 0 000-4.8zM11.500 3.500a2 2 0 100 4a2 2 0 000-4zM1 14c0-7.500 8.500-7.500 8.500 0zM10 14c0-2-.4-3.500-1.300-4.700c3-2.200 6.300 0 6.300 4.700z", "tech": "M4 4h8v8H4zM5 1h2v3H5zM9 1h2v3H9zM5 12h2v3H5zM9 12h2v3H9zM1 5h3v2H1zM1 9h3v2H1zM12 5h3v2h-3zM12 9h3v2h-3z", "town": "M2 15V7l6-5l6 5v8H9.500v-4h-3v4z", "air": "M7 1h2v5l6 4v2l-6-2v3l2 1.500V16l-3-1l-3 1v-1.500L7 13v-3l-6 2v-2l6-4z", "water": "M8 1c3 5 5 7 5 9.500a5 5 0 01-10 0C3 8 5 6 8 1z", "rail": "M4 2h8v9l2 4h-2l-1-2H5l-1 2H2l2-4zM5 4v3h6V4z", "green": "M8 1l5 7h-2l3 4H9v3H7v-3H2l3-4H3z", "farm": "M14 2C5 2 2 7 3 12l-2 3h2l2-2c6 2 10-3 9-11z", "work": "M1 15V7l4 2V7l4 2V7l2 1V2h3v13z", "fun": "M8 1l2 5h5l-4 3.500l1.500 5.500L8 11.800L3.500 15L5 9.500L1 6h5z", "dharma": "M8 0a8 8 0 100 16a8 8 0 000-16zm0 2a6 6 0 110 12a6 6 0 010-12zM7.200 2h1.600v12H7.200zM2 7.200h12v1.600H2zM3.200 4.300l1.1-1.100l8.5 8.500l-1.100 1.100zM11.700 3.200l1.100 1.100l-8.500 8.500l-1.100-1.100zM8 5.800a2.200 2.200 0 100 4.400a2.200 2.200 0 000-4.400z", "crescent": "M9.500 1.200a7 7 0 100 13.600a5.800 5.800 0 110-13.600zM12 5l.8 1.900l2 .2l-1.500 1.300l.5 2L12 9.300l-1.800 1.100l.5-2L9.200 7.100l2-.2z", "magen": "M8 0l6.900 12H1.1zM8 16L1.1 4h13.8z", "om": "M8 1c2 3 4 4 4 7a4 4 0 01-8 0c0-3 2-4 4-7zM2 12c3 4 9 4 12 0v2c-3 3-9 3-12 0z", "school": "M8 2l8 3.800l-8 3.800l-8-3.800zM3.500 8.500l4.500 2.100l4.500-2.100v3.500c-2 2.500-7 2.500-9 0zM13.800 7l1.200-.5v5.500h-1.200z"};
Object.assign(ICON,{"gov": "M8 0l8 4v1.500H0V4zM2 6.500h2v6H2zM7 6.500h2v6H7zM12 6.500h2v6h-2zM0 13.500h16V16H0z", "medical": "M5.500 1h5v4.500H15v5h-4.500V15h-5v-4.500H1v-5h4.500z", "shop": "M3.500 5h9l1 11h-11zM5.500 5V3.500a2.500 2.500 0 015 0V5H9V3.700a1 1 0 00-2 0V5z", "food": "M2 0h1.200v4.500h.8V0h1.200v4.500H6V0h1v6c0 1-.5 1.6-1.400 1.900V16H3.800V7.900C2.800 7.600 2 7 2 6zM10 5c0-6 4-6 4-4v15h-1.800v-6H10z", "stage": "M8 0a8 8 0 100 16a8 8 0 000-16zm0 2a6 6 0 110 12a6 6 0 010-12zM7.200 2h1.600v12H7.200zM2 7.200h12v1.600H2z", "farm": "M8 0a5.500 5.500 0 015 7.800A4 4 0 0111 13H9v3H7v-3H5a4 4 0 01-2-5.200A5.500 5.500 0 018 0zM6 3.500a1.400 1.400 0 100 2.800a1.400 1.400 0 000-2.800zM10 7a1.400 1.400 0 100 2.800a1.400 1.400 0 000-2.800zM5.200 8.500a1.200 1.200 0 100 2.400a1.200 1.200 0 000-2.400z"});
const PLACENAMES={gov:'City and government building',medical:'Hospital',shop:'Shops',food:'Food and lodging',stage:'Stage stop',school:'School',faith:'Church',dharma:'Buddhist temple or Zen centre',crescent:'Muslim place of worship',magen:'Synagogue',om:'Hindu temple',library:'Library',market:'Market',photo:'Photos',people:'People and community',tech:'Technology company',town:'Town landmark',air:'Aviation and research',water:'Water and landings',rail:'Railway',green:'Park or open space',farm:'Farming',work:'Industry',fun:'Entertainment'};
// Longitude and latitude to map units, for a frame given as the west edge, the north edge and units per degree of longitude.
const projector=(west,north,perDegree)=>{const R=180/Math.PI,m=p=>R*Math.log(Math.tan(Math.PI/4+p/R/2)),N=m(north);return(la,lo)=>[(lo-west)*perDegree,(N-m(la))*perDegree]};
function start(C){
const {STEPS,ROUTES,MARKS,SRC,GEO}=C,G=GEO.roads,T=C.text,N=STEPS.length,E=N-1,BASE=C.base||'farm',LOUD=C.alwaysNamed,[X0,Y0,X1,Y1]=C.frame,LAYERS=C.layers,LAYIDS=LAYERS.flatMap(g=>g[1].map(l=>l[0]));
Object.assign(ICON,C.icons);const icon=m=>ICON[m.ic||m.c]||ICON.town;
const $=i=>document.getElementById(i),esc=s=>String(s).replace(/[&<>"']/g,c=>'&#'+c.charCodeAt(0)+';');
document.documentElement.style.setProperty('--step',100/N+'%');
const app=document.createElement('div');app.id='app';document.body.prepend(app);
app.innerHTML=`<main id="stage">
  <div id="map" tabindex="0" role="application" aria-label="Map of ${C.place}. Drag to move, pinch or use plus and minus to zoom, arrow keys to pan.">
    <svg id="svg"><defs>
      ${C.defs||''}<clipPath id="frame"><rect x="${X0}" y="${Y0}" width="${X1-X0}" height="${Y1-Y0}"/></clipPath></defs><g id="world"><rect id="base" x="${X0}" y="${Y0}" width="${X1-X0}" height="${Y1-Y0}" fill="#f8f2da" stroke="#1b1a17" stroke-width="3"/><image id="survey" x="${(C.sheetBox||C.frame)[0]}" y="${(C.sheetBox||C.frame)[1]}" width="${(C.sheetBox||C.frame)[2]-(C.sheetBox||C.frame)[0]}" height="${(C.sheetBox||C.frame)[3]-(C.sheetBox||C.frame)[1]}" preserveAspectRatio="none" hidden/>${C.maps?'<g id="tiles"></g>':''}<g clip-path="url(#frame)"><g id="land"></g><image id="elevimg" x="${X0}" y="${Y0}" width="${X1-X0}" height="${Y1-Y0}" preserveAspectRatio="none"${C.elev?` href="${C.elev}"`:''} style="display:none;pointer-events:none"/><g id="cityhit"></g><g id="water"></g><g id="ways"></g><g id="city"></g></g></g><g id="names"></g></svg>
    <div id="pins"></div>
  </div>
  <div id="title"><h1>${esc(C.title)}</h1><p id="sheet"></p></div>
  <div id="zoom"><button id="zin" aria-label="Zoom in"><svg width="18" height="18" viewBox="0 0 18 18"><path d="M9 2v14M2 9h14" stroke="currentColor" stroke-width="2.4"/></svg></button><button id="zout" aria-label="Zoom out"><svg width="18" height="18" viewBox="0 0 18 18"><path d="M2 9h14" stroke="currentColor" stroke-width="2.4"/></svg></button><button id="zfit" aria-label="Show whole city"><svg width="18" height="18" viewBox="0 0 18 18"><path d="M2 6V2h4M12 2h4v4M16 12v4h-4M6 16H2v-4" fill="none" stroke="currentColor" stroke-width="2.2"/></svg></button></div>
  <details id="key"><summary>Map key</summary><ul id="keylist"></ul></details>
  <section id="card" hidden aria-live="polite"></section>
  <div id="toast" role="alert" hidden></div>
  ${C.maps?'<p id="credit" hidden></p>':''}
</main>
<aside id="panel" aria-label="History and sources">
  <div id="tabs" role="tablist"><button role="tab" data-t="story" aria-selected="true">Story</button><button role="tab" data-t="when" aria-selected="false">What’s drawn when</button><button role="tab" data-t="src" aria-selected="false">Sources</button><button id="shut" aria-label="Close"><svg width="16" height="16" viewBox="0 0 16 16"><path d="M2 2l12 12M14 2L2 14" stroke="currentColor" stroke-width="2.2"/></svg></button></div>
  <div class="pane" id="t-story" role="tabpanel"><p class="dec" id="sd"></p><h2 id="st"></h2><ul class="story" id="sp"></ul><p class="note" id="sn"></p>
    <h3>People</h3><p class="big" id="pn"></p><svg id="pop" role="group" aria-label="${C.pop.name||'Population'} ${C.pop.years.join(' to ')}"></svg><p class="note">${T.popNote}<span id="popref"></span></p><div id="pext"></div>
    <h3>${T.landHead||'Land inside today’s city limits'}</h3><ul class="use" id="use"></ul><p class="note" id="un"></p></div>
  <div class="pane" id="t-when" role="tabpanel" hidden><p>${T.whenNote}</p><div class="axis">${T.axis.map(a=>`<span>${a}</span>`).join('')}</div><div id="gantt"></div></div>
  <div class="pane" id="t-src" role="tabpanel" hidden><h2>Where this comes from</h2><p style="margin-top:8px">Every line and area has one of three labels when you tap it.</p><ul class="story"><li><span class="basis">Surveyed</span> ${T.surveyed}</li><li><span class="basis">Documented</span> A written source gives the date.</li><li><span class="basis">Approximate</span> The date or the exact position is an estimate.</li></ul>
    <h3>How the shapes were made</h3><p>${T.method}</p>
    ${C.maps?`<h3>Old maps</h3><p>${C.maps.intro||''}</p><ul class="maplist" id="maplist"></ul>`:''}<h3>Sources</h3><ol class="src" id="srcs"></ol><h3>Something not working?</h3><p class="note" style="margin:0">This copies a short technical report you can paste into a chat.</p><button class="btn" id="diag">Copy problem report</button></div>
</aside>
<footer id="dock">
  <button id="vbtn" aria-expanded="false" aria-controls="vpanel">Voice</button><div id="vpanel" role="group" aria-label="Narration voice and speed" hidden><div class="seg" id="voices"${C.recordings?'':' hidden'} role="group" aria-label="Narration voice"><button id="v-builtin" aria-pressed="true">Built-in</button><button id="v-kokoro" aria-pressed="false">Kokoro</button></div><select id="vname" aria-label="Voice and accent"></select><div class="seg" id="speeds" role="group" aria-label="Narration speed"><button data-v="0.8" aria-pressed="false">0.8×</button><button data-v="1" aria-pressed="true">1×</button><button data-v="1.25" aria-pressed="false">1.25×</button><button data-v="1.5" aria-pressed="false">1.5×</button></div></div>
  <div class="r1"><button id="play" aria-label="Play through time"><svg width="20" height="20" viewBox="0 0 20 20"><path id="pi" d="M5 2l13 8-13 8z" fill="currentColor"/></svg></button><div id="now"><b id="nd"></b><span id="nt"></span></div><button id="narrate" aria-pressed="false" aria-label="Narration: read each period aloud during play" title="Narration: read each period aloud during play"><svg width="22" height="22" viewBox="0 0 22 22" aria-hidden="true"><path d="M3 8h3l5-4v14l-5-4H3z" fill="currentColor"/><path d="M14 8a4 4 0 010 6M16.5 5a8 8 0 010 12" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg></button><button id="more" aria-expanded="false">Story</button></div>
  <div class="r2"><div id="ticks"></div><div id="yt" hidden></div><input type="range" id="year" min="0" max="${E}" step="1" value="0" aria-label="Period"></div>
  <div class="r3"><div class="seg" role="group" aria-label="Map style"><button id="m-drawn" aria-pressed="true">Drawn map</button><button id="m-survey" aria-pressed="false">Survey map</button></div>${C.maps?'<label class="mapsel" id="mapwrap" hidden><span>Old map</span><select id="mapsel"></select></label>':''}<button class="laybtn" id="laybtn" aria-expanded="false" aria-controls="layers"><svg width="18" height="18" viewBox="0 0 18 18" aria-hidden="true"><path d="M9 2l7 4-7 4-7-4zM2 10l7 4 7-4" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"/></svg>Layers</button></div>
  <div id="layers" role="group" aria-label="Map layers" hidden>${LAYERS.map(([h,ids])=>`<h3>${h}</h3>`+ids.map(([id,n,v])=>`<button class="chip" id="l-${id}" aria-pressed="${v}">${n}</button>`).join('')).join('')}<label class="op">Colour strength <input type="range" id="op" min="15" max="100" step="5" value="85"></label></div>
</footer>`;
const probs=[];
const oops=m=>{probs.push(new Date().toISOString().slice(11,19)+' '+m);if(probs.length>40)probs.shift();$('toast').textContent='Something went wrong: '+m;$('toast').hidden=false;setTimeout(()=>$('toast').hidden=true,7000)};
addEventListener('error',e=>{if(e.message)oops(e.message)});addEventListener('unhandledrejection',e=>oops(String(e.reason&&e.reason.message||e.reason)));
// ---------- side streets ----------
let STREETS=[];
function thenDraw(){let g=document.getElementById('then');if(!g){g=document.createElementNS('http://www.w3.org/2000/svg','g');g.id='then';const c=$('city');c.parentNode.insertBefore(g,c.nextSibling)}
  const R=C.then&&C.then.shapes[i];if(!on.then||!R){g.innerHTML='';return}
  const d=R.map(r=>'M'+r.map(p=>p.join(' ')).join('L')+'Z').join(''),m=R[0].reduce((a,p)=>p[1]<a[1]?p:a);
  g.innerHTML='<g pointer-events="none"><path d="'+d+'" fill="#d6197a" fill-opacity=".07" stroke="#fff" stroke-width="6" stroke-linejoin="round"/><path d="'+d+'" fill="none" stroke="#c0116a" stroke-width="3" stroke-dasharray="11 5" stroke-linejoin="round"/>'+(i<C.then.until?'<text x="'+m[0]+'" y="'+(m[1]-9)+'" text-anchor="middle" font-size="18" font-weight="700" fill="#9c0d55" stroke="#fff" stroke-width="3.5" paint-order="stroke">City limits: '+C.then.notes[i]+'</text>':'')+'</g>'}
const HC=['#2b6cb0','#b7791f','#2f855a','#9b2c6f','#6b46c1','#c05621','#276e77'];
function hoodsDraw(){let g=document.getElementById('hoods');if(!g){g=document.createElementNS('http://www.w3.org/2000/svg','g');g.id='hoods';const c=$('city');c.parentNode.insertBefore(g,c.nextSibling)}
  g.innerHTML=!on.hoods||!C.hoods?'':C.hoods.map(([n,p,,,hole],j)=>{const c=HC[j%HC.length],x=p.reduce((a,q)=>a+q[0],0)/p.length,y=p.reduce((a,q)=>a+q[1],0)/p.length,hot=sel&&sel.hood===j;
    return `<path data-hood="${j}" class="area" d="M${p.join('L')}Z${hole.length?'M'+hole.join('L')+'Z':''}" fill-rule="evenodd" fill="${c}" fill-opacity="${hot?.38:.17}" stroke="${c}" stroke-width="${hot?3:1.4}" stroke-linejoin="round"/><text data-hood="${j}" x="${x}" y="${y}" text-anchor="middle" font-size="${n.length>14?9:10.5}" font-weight="700" fill="#1b1a17" stroke="#fff" stroke-width="2.6" paint-order="stroke">${esc(n)}</text>`}).join('')}
const sideOn=()=>on.ways&&mode!=='survey';
let SPOTS=[];
const live2=s=>i>=s[1]&&(s[5]===undefined||i<=s[5]);
const dOf=p=>'M'+p[0]+' '+p[1]+'L'+p.slice(2).join(' ');
const spotSvg=()=>{if(!on.spots)return'';let g='',c='',g0='',ga=C.spotsExtra?C.spotsExtra(api):'';for(const[t,,f,q,r,,,,e=E]of SPOTS){if(i<f||i>e)continue;if(t!=='park'&&r.length)g0+=r.map(p=>dOf(p)+'Z').join('');
    const own=t==='park'&&C.spotShape&&C.spotShape(q);if(own)ga+=own;else if(t==='park')g+=r.length?r.map(p=>dOf(p)+'Z').join(''):`M${q[0]-5} ${q[1]}a5 5 0 1 0 10 0a5 5 0 1 0 -10 0Z`;}
  if(g0)g0='<path d="'+g0+'" fill="#8b5fd0" fill-opacity=".38" stroke="#4b2a85" stroke-width="1.3" stroke-linejoin="round" pointer-events="none"/>';return g0+(g?`<path d="${g}" fill="#5fa845" fill-opacity=".6" stroke="#2f6b1f" stroke-width="1" pointer-events="none"/>`:'')+ga+(c?`<g pointer-events="none">${c}</g>`:'')};
const sideSvg=()=>{let h='';if(sideOn()){const d=['','','','',''];for(const s of STREETS)if(live2(s))d[s[4]||0]+=dOf(s[3]);
    const path=(x,c,w,o='')=>x?`<path d="${x}" fill="none" stroke="${c}" stroke-width="${w}" stroke-linecap="${o?'butt':'round'}" stroke-linejoin="round" pointer-events="none" ${o}/>`:'';
    h=path(d[4],'#2b7fb8',2)+(d[0]?`<path id="side" d="${d[0]}" fill="none" stroke="#6f6a5e" stroke-linecap="round" stroke-linejoin="round" pointer-events="none"/>`:'')+path(d[1],'#45423b',3.2)+path(d[1],'#fff',1.6)+path(d[2],'#111',2)+path(d[2],'#111',7,'stroke-dasharray="1.6 8"')+path(d[3],'#0a7f8a',3)}
  let hl='';if(sel&&sel.st!==undefined&&STREETS[sel.st]){const q=STREETS[sel.st];for(const s of STREETS)if(live2(s)&&s[0]===q[0]&&(s[4]||0)===(q[4]||0)&&(q[0]||s===q))hl+=dOf(s[3])}
  if(sel&&sel.spot!==undefined&&SPOTS[sel.spot]){const[x,y]=SPOTS[sel.spot][3];hl+=`M${x-11} ${y}a11 11 0 1 0 22 0a11 11 0 1 0 -22 0`}
  return h+spotSvg()+(hl?`<path d="${hl}" fill="none" stroke="#ffd400" stroke-opacity=".85" stroke-width="5" stroke-linecap="round" stroke-linejoin="round" vector-effect="non-scaling-stroke" pointer-events="none"/>`:'')};
let tags=[];
function spotNames(w,h,hitb,box,txt){tags=[];if(!on.spots||k<1.1)return;for(const[t,n,f,q,,,,,e=E]of SPOTS){if(i<f||i>e||t!=='park')continue;const X=tx+q[0]*k,Y=ty+q[1]*k+14,l=n.length*6;
    if(X<l/2||X>w-l/2||Y<20||Y>h-10||hitb(X,Y,l,13))continue;box.push([X,Y,l,13]);tags.push([X,Y,l,SPOTS.findIndex(s=>s[1]===n&&s[3]===q)]);txt(n,X,Y,11,t==='park'?'#235e17':'#4b2a85')}}
function sideNames(w,h,hitb,box,txt){spotNames(w,h,hitb,box,txt);const e=$('side');if(!e)return;e.setAttribute('stroke-width',k<.6?.8:k<1.4?1.4:2.4);e.setAttribute('stroke-opacity',k<.6?.6:.9);
  if(!on.names||k<1.4)return;const all=new Map();
  for(const s of STREETS){const[n,,,p]=s;if(!n||!live2(s))continue;for(let j=0;j+3<p.length;j+=2){const x=tx+p[j]*k,y=ty+p[j+1]*k,dx=(p[j+2]-p[j])*k,dy=(p[j+3]-p[j+1])*k,X=x+dx/2,Y=y+dy/2,d=Math.hypot(dx,dy);
    if(X<30||X>w-30||Y<20||Y>h-20)continue;(all.get(n)||all.set(n,[]).get(n)).push([d,X,Y,Math.atan2(dy,dx)*57.2958])}}
  const names=[...all].map(([n,c])=>[n,c.sort((a,b)=>b[0]-a[0])]).sort((a,b)=>b[1][0][0]-a[1][0][0]);
  for(const[n,c]of names){const l=n.length*6.4,done=[];for(const[d,X0,Y0,a]of c){if(done.length>=3)break;if(done.some(q=>Math.hypot(q[0]-X0,q[1]-Y0)<220)||done.length&&d<l*.5)continue;
    const an=a>90?a-180:a<-90?a+180:a,ca=Math.abs(Math.cos(an/57.3)),sa=Math.abs(Math.sin(an/57.3)),bw=l*ca+11*sa,bh=l*sa+11*ca;
    for(const side of[1,-1]){const X=X0+Math.sin(an/57.3)*9*side,Y=Y0-Math.cos(an/57.3)*9*side;if(hitb(X,Y,bw*.8,bh*.8))continue;box.push([X,Y,bw*.9,bh*.9]);txt(n,X,Y,11,'#3a3732',an);done.push([X0,Y0]);break}}}}
// ---------- derived lines ----------
const pl=p=>p.map(q=>q.join(',')).join(' ');
const at=m=>typeof m.at==='string'?GEO.pts[m.at]:m.at;
// ---------- state ----------
let i=C.startAt??0,mode='drawn',sel=null,timer=0,playing=false,tab='story',op=.85;const on={agri:false,land:true,ways:true,marks:true,names:true,city:true,elev:false,faith:true,photo:true,then:true,spots:true,hoods:false};for(const g of LAYERS)for(const[id,,v]of g[1])on[id]=v
let k=1,tx=0,ty=0;
// Old maps a page can offer per period (C.maps): live map tiles from the holder's server, or a saved sheet in the page's folder.
const MAPS=C.maps,pickMap={};
const mapsFor=n=>MAPS?(MAPS.by[n]||[]).map(id=>Object.assign({id},MAPS.list[id])):[];
const mapNow=()=>{const l=mapsFor(i);return l.find(m=>m.id===pickMap[i])||l[0]||null};
const SN=Object.fromEntries(SRC.map((s,n)=>[s[0],n+1]));
const cite=r=>`<button class="cite" data-src="${r}" aria-label="Source ${SN[r]}">${SN[r]}</button>`;
const withCites=t=>esc(t).replace(/\[(\w+)\]/g,(m,r)=>SN[r]?cite(r):m);
const BAS={S:'Surveyed',D:'Documented',A:'Approximate'};
// What the page's own drawing functions get: the current state, read live.
const api={$,esc,G,GEO,ICON,STEPS,get i(){return i},get on(){return on},get sel(){return sel},get mode(){return mode},get k(){return k},get tx(){return tx},get ty(){return ty},pl,at};
// Extra drawings a page adds above the land and below the pins. data-mark="id" opens a landmark, data-x="kind:n" opens C.cards[kind].
function extrasDraw(){let g=$('extras');if(!g){g=document.createElementNS('http://www.w3.org/2000/svg','g');g.id='extras';$('city').after(g)}g.innerHTML=C.extras?C.extras(api):''}
// ---------- land classes ----------
const LAND=C.land,FILL=C.fill||{};
const landWhy=c=>C.landWhy(c,i);
const CLS={fwy:['#8f1d22','#e8343c',7,4],exp:['#8f1d22','#f2777a',6,3.4],art:['#3a3732','#ffffff',4.6,2.6],loc:['#6f6b62','#ffffff',3.4,1.9]};
const KC={fwy:'#c8202f',exp:'#e2686b',art:'#45423b',loc:'#8a867b',rail:'#111',lrt:'#0a7f8a',wall:'#7a4a21',water:'#2b7fb8',grant:'#a65a12',city:'#1b1a17'};
const MC={...{gov:'#33568c',medical:'#b0232a',shop:'#8a4b9c',food:'#b5611a',stage:'#6b5a3a',school:'#6a3fb5',faith:'#3d4f9e',photo:'#33383a',people:'#a65a12',town:'#c8202f',water:'#2b7fb8',rail:'#1b1a17',air:'#5b6470',tech:'#7a4fa3',green:'#2e8b3d',farm:'#6b7f1f',work:'#8a4b2a',fun:'#b8336f'},...C.markColours};
const colourOf=r=>r.colour||KC[r.k];
const live=r=>r.seg.filter(s=>i>=s[1]&&i<=s[2]);
function way(r,thin){let a='',b='';for(const s of live(r)){const p=pl(G[s[0]]);
  if(thin){b+=`<polyline points="${p}" fill="none" stroke="#fff" stroke-opacity=".7" stroke-width="4"/><polyline points="${p}" fill="none" stroke="${r.k==='art'||r.k==='loc'?'#b3006b':colourOf(r)}" stroke-width="2"/>`;continue}
  if(s[3]==='trail')b+=`<polyline points="${p}" fill="none" stroke="#a65a12" stroke-width="3" stroke-dasharray="9 7"/>`;
  else if(s[3]==='under')b+=`<polyline points="${p}" fill="none" stroke="#111" stroke-opacity=".7" stroke-width="2.4" stroke-dasharray="2 5" stroke-linecap="round"/>`;
  else if(r.k==='rail')b+=`<polyline points="${p}" fill="none" stroke="#111" stroke-width="2"/><polyline points="${p}" fill="none" stroke="#111" stroke-width="8" stroke-dasharray="1.6 8"/>`;
  else if(r.k==='metro')b+=`<polyline points="${p}" fill="none" stroke="#fff" stroke-width="5.4" stroke-linejoin="round" stroke-linecap="round"/><polyline points="${p}" fill="none" stroke="${r.colour}" stroke-width="3.4" stroke-linejoin="round" stroke-linecap="round"/>`;
  else if(r.k==='wall')b+=`<polyline points="${p}" fill="none" stroke="#fff" stroke-width="7" stroke-linejoin="miter"/><polyline points="${p}" fill="none" stroke="#7a4a21" stroke-width="4.4" stroke-linejoin="miter"/>`;
  else if(r.k==='lrt')b+=`<polyline points="${p}" fill="none" stroke="#fff" stroke-width="5"/><polyline points="${p}" fill="none" stroke="#0a7f8a" stroke-width="3"/>`;
  else if(r.k==='water')b+=`<polyline points="${p}" fill="none" stroke="#2b7fb8" stroke-width="2.4" stroke-linejoin="round"/>`;
  else if(r.k==='grant')b+=`<polyline points="${p}" fill="none" stroke="#a65a12" stroke-width="2.2" stroke-dasharray="14 5 2 5"/>`;
  else{const c=CLS[r.k];a+=`<polyline points="${p}" fill="none" stroke="${c[0]}" stroke-width="${c[2]}" stroke-linecap="round" stroke-linejoin="round"/>`;b+=`<polyline points="${p}" fill="none" stroke="${c[1]}" stroke-width="${c[3]}" stroke-linecap="round" stroke-linejoin="round"/>`}}
  return[a,b,live(r).map(s=>`<polyline class="hit" data-way="${r.id}" points="${pl(G[s[0]])}"/>`).join('')]}
const reduce=matchMedia('(prefers-reduced-motion:reduce)').matches;
function draw(fade){
  const st=STEPS[i],L=GEO.land[GEO.landOf[i]],sv=mode==='survey';
  // survey map
  const im=$('survey');im.toggleAttribute('hidden',!sv);im.style.display=sv?'':'none';
  const mp=sv&&MAPS?mapNow():null,sk=mp?mp.s:st.s,useImg=sv&&(!mp||!mp.url);if(sv&&!useImg){im.toggleAttribute('hidden',true);im.style.display='none'}
  const[sx,sy]=C.sheetShift&&C.sheetShift[sk]||[0,0],sb=C.sheetBox||C.frame;im.setAttribute('x',sb[0]+sx);im.setAttribute('y',sb[1]+sy);
  if(useImg){const u=(window.SHEETS&&SHEETS[sk])||(mp&&mp.img)||`survey-${sk}.webp`;if(im.getAttribute('href')!==u)im.setAttribute('href',u)}
  if(MAPS)mapUi(mp);
  $('elevimg').style.display=on.elev?'':'none';
  // land
  let h='';if(on.land||on.agri){for(const c of Object.keys(LAND)){if(c===BASE){if(!sv)h+=`<rect class="area" data-land="${BASE}" x="${X0}" y="${Y0}" width="${X1-X0}" height="${Y1-Y0}" fill="${LAND[BASE].c}" fill-opacity="${op*.55}"/>`;continue}
    if(!L[c])continue;if(on.agri&&!C.agri.includes(c))continue;
    h+=`<path class="area" data-land="${c}" d="${L[c]}" fill-rule="evenodd" fill="${FILL[c]||LAND[c].c}" fill-opacity="${sv?op*.55:op}" stroke="${LAND[c].c}" stroke-opacity="${op}" stroke-width="1.2"/>`}}
  const g=$('land');if(fade&&!reduce&&g.firstChild){const o=g.cloneNode(true);o.removeAttribute('id');g.parentNode.querySelectorAll('.old').forEach(n=>n.remove());o.setAttribute('class','');g.after(o);requestAnimationFrame(()=>requestAnimationFrame(()=>o.setAttribute('class','old')));setTimeout(()=>o.remove(),620)}
  g.innerHTML=h;
  const cp=GEO.city.map(c=>'M'+c.map(q=>q.join(' ')).join('L')+'Z').join('');
  $('cityhit').innerHTML=`<path class="hit" data-way="city" d="${cp}"/>`;
  hoodsDraw();
  thenDraw();
  extrasDraw();
  $('city').innerHTML=!on.city?'':`<path d="M${X0} ${Y0}H${X1}V${Y1}H${X0}Z${cp}" fill="#fff" fill-opacity=".62" fill-rule="evenodd" pointer-events="none"/><path d="${cp}" fill="none" stroke="${sel&&sel.way==='city'?'#ffd400':'#1b1a17'}" stroke-opacity="${sel&&sel.way==='city'?.9:.35}" stroke-width="${sel&&sel.way==='city'?6:1}" stroke-linejoin="round" pointer-events="none"/>`;
  if(!on.city)$('cityhit').innerHTML='';
  // lines
  let wa='',lo='',hi='',ht='';for(const r of ROUTES){if(r.k==='city'||!live(r).length)continue;const[a,b,t]=way(r,sv);
    if(r.k==='water'){if(!sv||on.ways)wa+=b;wa+=t;continue}if(!on.ways)continue;
    lo+=a;hi+=b;ht+=t}
  if(C.waysExtra)hi=C.waysExtra(api)+hi;
  let sl='';if(sel&&sel.way&&sel.way!=='city'){const r=ROUTES.find(r=>r.id===sel.way);sl=live(r).map(s=>`<polyline points="${pl(G[s[0]])}" fill="none" stroke="#ffd400" stroke-width="15" stroke-opacity=".85" stroke-linecap="round" stroke-linejoin="round"/>`).join('')}
  if(C.waterExtra)wa+=C.waterExtra(api);
$('water').innerHTML=wa;$('ways').innerHTML=sideSvg()+sl+lo+hi+ht;
  // pins
  $('pins').innerHTML=MARKS.filter(m=>on[m.g||'marks']&&i>=m.f&&i<=m.t).map(m=>`<button class="pin ${m.g||''}${sel&&(sel.mark===m.id||m.sp!==undefined&&sel.spot===m.sp)?' sel':''}${keyHi?((m.ic||m.c)===keyHi?' lit':' dim'):''}" data-mark="${m.id}" style="--c:${MC[m.c]}" aria-label="${esc(m.n)}" title="${esc(m.n)}"><i><svg viewBox="0 0 16 16" aria-hidden="true"><path d="${icon(m)}" fill="#fff" fill-rule="evenodd"/></svg></i><span aria-hidden="true">${esc(m.n)}${m.ph&&m.ph.length&&m.g!=="photo"?`<svg class="cam" viewBox="0 0 16 16"><path d="${ICON.photo}" fill-rule="evenodd"/></svg>`:""}</span></button>`).join('');
  place();
  $('sheet').textContent=sv&&mp?mp.y+': '+mp.n:C.sheet(i,sv);
  $('nd').textContent=st.d;$('nt').textContent=st.t;$('year').value=i;$('year').setAttribute('aria-valuetext',st.d+', '+st.t);
  $('keylist').innerHTML=keyRows(L);panelStory();panelWhen();if(sel)card();
}
let keyHi=null;
function keyRows(L){const H=t=>`<li class="kh">${t}</li>`;let h=H('Places');const seen=new Map();for(const m of MARKS)if(on[m.g||'marks']&&i>=m.f&&i<=m.t&&!seen.has(m.ic||m.c))seen.set(m.ic||m.c,MC[m.c]);const PN={...PLACENAMES,...C.keyPlaces};for(const[c,col]of seen)h+=`<li class="kt" data-type="${c}" tabindex="0" role="button" aria-pressed="${keyHi===c}"><svg viewBox="0 0 26 14"><circle cx="13" cy="7" r="7" fill="${col}"/><path d="${ICON[c]}" transform="translate(8.2 2.2) scale(.6)" fill="#fff"/></svg>${PN[c]}</li>`;if(on.spots&&SPOTS.some(p=>i>=p[2]))h+='<li><svg viewBox="0 0 26 14"><rect x="6" y="1" width="14" height="12" fill="#5fa845"/></svg>Park grounds</li>';if(C.keyExtra)h+=C.keyExtra(api,H);if(on.land||on.agri)h+=H('Land');if(on.land||on.agri)for(const c in LAND)if((c===BASE||L[c])&&(!on.agri||c===BASE||C.agri.includes(c)))h+=`<li><svg viewBox="0 0 26 14"><rect width="26" height="14" fill="${FILL[c]||LAND[c].c}" stroke="#0004"/></svg>${esc(LAND[c].n(i))}</li>`;
  const ln=(k,n,s)=>ROUTES.some(r=>r.k===k&&live(r).length)?`<li><svg viewBox="0 0 26 14">${s}</svg>${n}</li>`:'',q=(c)=>`<path d="M1 7H25" stroke="${CLS[c][0]}" stroke-width="${CLS[c][2]}"/><path d="M1 7H25" stroke="${CLS[c][1]}" stroke-width="${CLS[c][3]}"/>`;
  if(on.ways)h+=H('Roads and rail')+ln('fwy','Highway',q('fwy'))+ln('exp','Expressway',q('exp'))+ln('art','Main road',q('art'))+ln('loc','Smaller road',q('loc'))+($('side')?'<li><svg viewBox="0 0 26 14"><path d="M1 7H25" stroke="#6f6a5e" stroke-width="1.6"/></svg>Side street (date approximate)</li>':'')+ln('rail','Railroad','<path d="M1 7H25" stroke="#111" stroke-width="2"/><path d="M1 7H25" stroke="#111" stroke-width="8" stroke-dasharray="1.6 6"/>')+ln('lrt','Light rail','<path d="M1 7H25" stroke="#0a7f8a" stroke-width="3.5"/>')+ln('grant',C.text.grant||'Grant line','<path d="M1 7H25" stroke="#a65a12" stroke-width="2.2" stroke-dasharray="9 3 2 3"/>')+(ROUTES.some(r=>live(r).some(s=>s[3]==='trail'))?'<li><svg viewBox="0 0 26 14"><path d="M1 7H25" stroke="#a65a12" stroke-width="3" stroke-dasharray="6 4"/></svg>Early trail, approximate</li>':'')+(ROUTES.some(r=>live(r).some(s=>s[3]==='under'))?'<li><svg viewBox="0 0 26 14"><path d="M2 7H25" stroke="#111" stroke-opacity=".7" stroke-width="2.4" stroke-dasharray="2 5" stroke-linecap="round"/></svg>Railway in a tunnel</li>':'')+ln('wall','City wall','<path d="M1 7H25" stroke="#7a4a21" stroke-width="4.4"/>')+ROUTES.filter(r=>r.k==='metro'&&live(r).length).map(r=>`<li><svg viewBox="0 0 26 14"><path d="M1 7H25" stroke="${r.colour}" stroke-width="3.6"/></svg>${esc(r.key||r.n)}</li>`).join('');
  return h+H(C.text.edgeHead||'Water and boundaries')+ln('water',C.text.waterKey||'Creek','<path d="M1 7H25" stroke="#2b7fb8" stroke-width="2.4"/>')+'<li><svg viewBox="0 0 26 14"><rect width="26" height="14" fill="#fff" stroke="#1b1a17" stroke-opacity=".35"/><rect width="13" height="14" fill="'+LAND[BASE].c+'"/></svg>Faded: outside today’s city limits</li>'}
// ---------- names on the map ----------
const PLACES=C.places||[];
const PRI={fwy:0,exp:1,rail:2,lrt:2,art:3,water:4,loc:5,metro:1.5,wall:4};
const nameOf=r=>C.roadName&&C.roadName(r,i)||r.short||r.n;
function size(){const b=$('map').getBoundingClientRect();return[b.width,b.height]}
function place(){
  const[w,h]=size();$('world').setAttribute('transform',`translate(${tx} ${ty}) scale(${k})`);if(MAPS)tilesSoon();
  const box=[],hitb=(x,y,a,b)=>box.some(q=>Math.abs(q[0]-x)<(q[2]+a)/2&&Math.abs(q[1]-y)<(q[3]+b)/2);
  const tl=$('title').getBoundingClientRect(),mb=$('map').getBoundingClientRect();box.push([tl.left-mb.left+tl.width/2,tl.top-mb.top+tl.height/2,tl.width,tl.height],[w-34,80,48,140],[60,h-34,110,48]);
  const pins=[...$('pins').children],ps=pins.map(e=>{const m=MARKS.find(m=>m.id===e.dataset.mark),q=at(m);return[e,tx+q[0]*k,ty+q[1]*k,m]});
  for(const[e,x,y]of ps){e.style.transform=`translate(${x}px,${y}px)`;box.push([x,y,20,20])}
  let t='';const txt=(s,x,y,z,c,r,st)=>t+=`<text x="${x.toFixed(1)}" y="${y.toFixed(1)}" font-size="${z}" fill="${c}"${r?` transform="rotate(${r.toFixed(1)} ${x.toFixed(1)} ${y.toFixed(1)})"`:''}${st||''}>${esc(s)}</text>`;
  if(mode==='drawn'||k>1.6)for(const[s,x,y,a,b,z,c]of PLACES){if(i<a||i>b||mode!=='drawn')continue;if(!on.land&&C.landNames&&C.landNames.test(s))continue;const X=tx+x*k,Y=ty+y*k,l=s.length*z*.58;if(X<l/2+4||X>w-l/2-4||Y<10||Y>h-10||hitb(X,Y,l,z*1.3))continue;box.push([X,Y,l,z*1.4]);txt(s,X,Y,z,c,0,' font-weight="700"')}
  // pin names
  const order=ps.slice().sort((a,b)=>(sel&&b[3].id===sel.mark)-(sel&&a[3].id===sel.mark)||(b[3].c===LOUD)-(a[3].c===LOUD)||b[3].f-a[3].f);
  const lines=[];{const add=(p)=>{for(let j=0;j+1<p.length;j++){const a=tx+p[j][0]*k,b=ty+p[j][1]*k,c=tx+p[j+1][0]*k,d=ty+p[j+1][1]*k;if(Math.max(a,c)<0||Math.min(a,c)>w||Math.max(b,d)<0||Math.min(b,d)>h)continue;lines.push([a,b,c,d])}};
    if(on.ways&&mode!=='survey'){for(const r of ROUTES)for(const sg of live(r))add(G[sg[0]]);if(k>=1.4)for(const st of STREETS){if(!live2(st))continue;const p=st[3],q=[];for(let j=0;j+1<p.length;j+=2)q.push([p[j],p[j+1]]);add(q)}}}
  const covers=(X,Y,bw,bh)=>{const x0=X-bw/2,x1=X+bw/2,y0=Y-bh/2,y1=Y+bh/2;let n=0;for(const[a,b,c,d]of lines){if(Math.max(a,c)<x0||Math.min(a,c)>x1||Math.max(b,d)<y0||Math.min(b,d)>y1)continue;let t0=0,t1=1,ok=true;for(const[p,q]of[[-(c-a),a-x0],[c-a,x1-a],[-(d-b),b-y0],[d-b,y1-b]]){if(p===0){if(q<0){ok=false;break}}else{const t=q/p;if(p<0)t0=Math.max(t0,t);else t1=Math.min(t1,t)}}if(ok&&t0<=t1&&++n>3)break}return n};
  const z=Math.max(1,Math.min(1.9,1+(k-1.6)/3.5)),g=(z-1)*9;$('pins').style.setProperty('--z',z);$('world').style.setProperty('--iz',z/k);$('world').style.setProperty('--inv',1/k);
  for(const[e,x,y,m]of order){const s=e.lastChild,l=m.n.length*7.1+6+(m.ph&&m.ph.length&&m.g!=="photo"?15:0),picked=sel&&sel.mark===m.id,faith=m.g==='faith';
    const want=m.g!=='photo'&&(picked||(faith?k>1.8:k>(C.pinNamesFrom??.33)||m.c===LOUD));let best=null;
    if(want)for(const[side,X,Y]of[['r',x+14+g+l/2,y],['l',x-14-g-l/2,y],['u',x,y-17-g],['d',x,y+17+g]]){if(X-l/2<4||X+l/2>w-4||Y<10||Y>h-10||hitb(X,Y,l,15))continue;const n=covers(X,Y,l-6,13);if(!best||n<best[0])best=[n,side,X,Y];if(!n)break}
    const show=best&&(!best[0]||picked||k>.8);s.style.display=show?'':'none';for(const c of['l','u','d'])e.classList.toggle(c,!!show&&best[1]===c);if(show)box.push([best[2],best[3],l,17])}
  // road names
  if(on.ways&&on.names)for(const r of ROUTES.filter(r=>PRI[r.k]!=null&&live(r).length).sort((a,b)=>(a.id===C.mainRoad?.5:PRI[a.k])-(b.id===C.mainRoad?.5:PRI[b.k]))){
    if(mode==='survey')break;if(PRI[r.k]>=5&&k<.95||r.quiet&&k<r.quiet||PRI[r.k]===3&&k<.5&&r.id!==C.mainRoad||PRI[r.k]===4&&k<.3)continue;const s=nameOf(r),z=PRI[r.k]<2?13:12,l=s.length*z*.57;let best=null;
    for(const sg of live(r)){const p=G[sg[0]].map(q=>[tx+q[0]*k,ty+q[1]*k]);for(let j=0;j<p.length-1;j++){const dx=p[j+1][0]-p[j][0],dy=p[j+1][1]-p[j][1],d=Math.hypot(dx,dy);if(d<l*.55)continue;for(const u of[.5,.3,.7]){const X=p[j][0]+dx*u,Y=p[j][1]+dy*u;if(X<30||X>w-30||Y<20||Y>h-20)continue;let an=Math.atan2(dy,dx)*57.2958;if(an>90)an-=180;if(an<-90)an+=180;const ca=Math.abs(Math.cos(an/57.3)),sa=Math.abs(Math.sin(an/57.3)),bw=l*ca+z*sa,bh=l*sa+z*ca;if(hitb(X,Y,bw*.8,bh*.8))continue;const sc=Math.min(d,l*3)-Math.hypot(X-w/2,Y-h/2)*.25;if(!best||sc>best[0])best=[sc,X,Y,an,bw,bh]}}}
    if(best){const[,X,Y,an,bw,bh]=best;box.push([X,Y,bw*.9,bh*.9]);const nx=Math.sin(an/57.3)*9,ny=-Math.cos(an/57.3)*9;txt(s,X+nx,Y+ny,z,r.k==='water'?'#14609c':r.k==='lrt'?'#07626b':r.k==='metro'?'#33383a':PRI[r.k]<2?'#8f1d22':'#1b1a17',an)}}
  sideNames(w,h,hitb,box,txt);
  $('names').innerHTML=t;
}
// ---------- card ----------
const span=(a,b)=>{const A=STEPS[a].d,B=C.until&&C.until(b)||STEPS[b].d;return b===E?A+' to present':a===b?A:A+' to '+B};
const HOW=C.how;
const refList=r=>'<ul class="refs">'+r.map(x=>{const s=SRC[SN[x]-1];return`<li><b>${SN[x]}.</b> <a href="${esc(s[2])}" target="_blank" rel="noopener">${esc(s[1])}</a></li>`}).join('')+'</ul>';
const streetInfo=q=>C.streetInfo(q,card,api);
function landAt(x,y,n){const L=GEO.land[GEO.landOf[n]],cx=landAt.c||(landAt.c=document.createElement('canvas').getContext('2d'));let hit=BASE;
  for(const c of Object.keys(LAND))if(c!==BASE&&L[c]&&cx.isPointInPath(new Path2D(L[c]),x,y,'evenodd'))hit=c;return hit}
function spotHistory(x,y){const now=i,runs=[];for(let n=0;n<STEPS.length;n++){i=n;const name=LAND[landAt(x,y,n)].n(i),last=runs[runs.length-1];if(last&&last[0]===name)last[2]=n;else runs.push([name,n,n])}i=now;
  return'<h3>This spot over time</h3><ul class="refs">'+runs.map(([name,a,b])=>`<li><b>${a===b?STEPS[a].d:STEPS[a].d+' to '+STEPS[b].d}</b> ${esc(name)}</li>`).join('')+'</ul>'}
function card(){card.note='';const c=$('card');let t,wn,why,b,r,zh,ph=[];
  if(sel.way){const q=ROUTES.find(x=>x.id===sel.way);t=q.n;zh=q.zh;wn=span(Math.min(...q.seg.map(s=>s[1])),Math.max(...q.seg.map(s=>s[2])));why=q.w;b=q.b;r=q.r}
  else if(sel.mark){const q=MARKS.find(x=>x.id===sel.mark);t=q.n;zh=q.zh;wn=span(q.f,q.t);why=q.w;b=q.b;r=q.r;ph=q.ph||[]}
  else if(sel.x)({t,wn,why,b,r}=C.cards[sel.x](sel.n,api));
  else if(sel.hood!==undefined){const q=C.hoods[sel.hood];t=q[0];wn='Neighborhood, as drawn today';why=q[2]+(C.text.hoodNote||'');b='D';r=q[3]}
  else if(sel.st!==undefined){({t,wn,why,b,r}=streetInfo(STREETS[sel.st]))}
  else if(sel.spot!==undefined){const p=SPOTS[sel.spot];t=p[1];wn=p[8]!==undefined?STEPS[p[2]].d+' to '+STEPS[p[8]].d:p[2]===E?STEPS[E].d:STEPS[p[2]].d+' to present';why=p[5];b=p[6];r=p[7]}
  else{const L=GEO.land[GEO.landOf[i]];if(sel.at)sel.land=landAt(...sel.at,i);else if(sel.land!==BASE&&!L[sel.land]){sel=null;c.hidden=true;return}t=LAND[sel.land].n(i);wn='As drawn in the '+STEPS[i].d;[why,b,r]=landWhy(sel.land)}
  c.innerHTML=`<button class="x" aria-label="Close"><svg width="15" height="15" viewBox="0 0 16 16"><path d="M2 2l12 12M14 2L2 14" stroke="currentColor" stroke-width="2.2"/></svg></button><h2>${esc(t)}${zh?` <span lang="${C.altLang||'zh-Hant'}">${esc(zh)}</span>`:''}</h2><p class="when">${esc(wn)} <button type="button" class="how" aria-label="How this date was worked out" aria-expanded="false" onclick="const n=this.parentNode.nextElementSibling;n.hidden=!n.hidden;this.setAttribute('aria-expanded',!n.hidden)">?</button></p><div class="howt" hidden><p><b>${BAS[b]}.</b> ${HOW[b]||HOW.D}${card.note||''}</p>${r&&r.length?'<p><b>Sources for this item</b></p>'+refList(r):''}</div><p class="w">${esc(why)}</p>${sel.land&&sel.at?spotHistory(...sel.at):''}${ph.length?'<h3>Pictures</h3><ul class="photos">'+ph.map(x=>{const a=`<a href="${esc(x[1])}" target="_blank" rel="noopener">`,z=x[3]&&PICDIM[x[3]];return`<li>${z?a+`<img src="${(window.PICS||{})[x[3]]||'photos/'+x[3]+(x[3].startsWith('cmv')?'.jpg':'.webp')}" width="${z[0]}" height="${z[1]}" alt="${esc(x[0])}"></a>`:''}${a}${esc(x[0])}</a><span>${esc(x[2])}</span></li>`}).join('')+'</ul>':''}`;c.hidden=false;$('key').style.display='none'}
const pick=s=>{sel=s;if(!s){$('card').hidden=true;$('key').style.display=''}draw();if(s&&s.mark)reveal();else{lim();place()}};
// keep the chosen pin out from under the card
function reveal(){const[w,h]=size(),q=at(MARKS.find(m=>m.id===sel.mark)),c=$('card'),x=tx+q[0]*k,y=ty+q[1]*k,top=h-12-c.offsetHeight,right=12+c.offsetWidth;
  if(w>700){if(x<right+30&&y>top-20)tx+=right+(w-right)*.4-x}else if(y>top-20||y<90)ty+=Math.max(92,(84+top)/2)-y;lim();place()}
$('card').addEventListener('click',e=>{if(e.target.closest('.x'))pick(null)});
// ---------- panel ----------
function panelStory(){const s=STEPS[i];$('sd').textContent=s.d;$('st').textContent=s.t;$('sp').innerHTML=s.p.map(t=>`<li>${withCites(t)}</li>`).join('');$('sn').textContent=s.n||'';
  const po=C.pop;$('pn').innerHTML=s.pop?`${s.pop[1].toLocaleString('en-US')}<small>${po.label(s.pop[0],i)}</small>`:`No count<small>${po.none}</small>`;$('popref').innerHTML=po.refs(i).map(cite).join('');popChart();if(C.peopleExtra)$('pext').innerHTML=C.peopleExtra(api,cite);
  const sh=GEO.share[i],mx=100;$('use').innerHTML=Object.keys(LAND).filter(c=>sh[c]>=.5).sort((a,b)=>sh[b]-sh[a]).map(c=>`<li><span>${esc(LAND[c].n(i))}</span><b>${Math.round(sh[c])}%</b><div><i style="width:${sh[c]}%;background:${LAND[c].c}"></i></div></li>`).join('');
  $('un').textContent=C.text.landNote}
function popChart(){const v=$('pop'),w=v.clientWidth||340,h=130,po=C.pop,skip=po.skip||[],[ya,yb]=po.years,d=STEPS.filter((s,n)=>s.pop&&!skip.includes(n)).map(s=>s.pop),X=y=>8+(y-ya)/(yb-ya)*(w-52),Y=n=>h-22-n/po.max*(h-40),cur=STEPS[i].pop;
  v.setAttribute('viewBox',`0 0 ${w} ${h}`);const P=d.map(q=>X(q[0]).toFixed(1)+','+Y(q[1]).toFixed(1)).join(' ');
  const O=po.other,od=O?STEPS.filter(s=>s.pop2).map(s=>s.pop2):[];
  v.innerHTML=(od.length?`<polyline points="${od.map(q=>X(q[0])+','+Y(q[1])).join(' ')}" fill="none" stroke="var(--mut)" stroke-width="2" stroke-dasharray="5 4" stroke-linejoin="round"/>`+od.map(q=>`<circle cx="${X(q[0])}" cy="${Y(q[1])}" r="2" fill="var(--mut)"><title>${esc(O.name)}, ${q[0]}: ${q[1].toLocaleString('en-US')} people</title></circle>`).join('')+`<text x="${X(od.at(-1)[0])}" y="${Y(od.at(-1)[1])-8}" font-size="13" fill="var(--mut)" text-anchor="end">${esc(O.name)}</text>`:'')+`<path d="M0 ${h-22}H${w}" stroke="var(--line)"/><polyline points="${P}" fill="none" stroke="var(--ink)" stroke-width="2.5" stroke-linejoin="round"/>`+d.map(q=>`<circle cx="${X(q[0])}" cy="${Y(q[1])}" r="2.6" fill="var(--ink)"/>`).join('')+(cur?`<circle cx="${X(cur[0])}" cy="${Y(cur[1])}" r="7" fill="var(--red)" stroke="var(--bg)" stroke-width="2"/>`:'')+po.ticks.map(y=>`<text x="${X(y)}" y="${h-5}" font-size="13" fill="var(--mut)" text-anchor="${y==ya?'start':'middle'}">${y}</text>`).join('')+`<text x="${X(d.at(-1)[0])+6}" y="${Y(d.at(-1)[1])+5}" font-size="13" fill="var(--ink)">${po.last}</text>`;for(const q of d){const c=document.createElementNS('http://www.w3.org/2000/svg','circle'),t=`${q[0]}${po.count||''}: ${q[1].toLocaleString('en-US')} people`,pick=()=>{stop();go(STEPS.findIndex((p,n)=>!skip.includes(n)&&p.pop&&p.pop[0]===q[0]))};for(const[a,b]of[['class','hit'],['cx',X(q[0])],['cy',Y(q[1])],['r',9],['tabindex',0],['role','button'],['aria-label',t]])c.setAttribute(a,b);c.innerHTML=`<title>${t}</title>`;c.onclick=pick;c.onkeydown=ev=>{if(ev.key==='Enter'||ev.key===' '){ev.preventDefault();pick()}};v.appendChild(c)}}
const GR=C.groups||[['Roads',r=>['fwy','exp','art','loc'].includes(r.k)],['Rail',r=>['rail','lrt','metro'].includes(r.k)],[C.text.edgeGroup||'City limits and water',r=>['city','water','grant','wall'].includes(r.k)]];
function panelWhen(){if(tab!=='when')return;const row=(a,id,n,bars,c,lv,b)=>`<button ${a}="${id}" class="${lv?'':'off'}"><b>${esc(n)}</b><div class="bar" style="--c:${c}">${bars.map(([f,t])=>`<i style="left:${f/N*100}%;width:${(t-f+1)/N*100}%"></i>`).join('')}<u style="left:${i/N*100}%"></u></div></button>`;
  $('gantt').innerHTML=GR.map(([h,f])=>`<h3>${h}</h3><div class="gt">`+ROUTES.filter(f).map(r=>row('data-gw',r.id,r.n,r.seg.map(s=>[s[1],s[2]]),colourOf(r),live(r).length)).join('')+'</div>').join('')+'<h3>Landmarks</h3><div class="gt">'+MARKS.map(m=>row('data-gm',m.id,m.n,[[m.f,m.t]],MC[m.c],i>=m.f&&i<=m.t)).join('')+'</div>'}
$('gantt').addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;stop();const w=b.dataset.gw,m=b.dataset.gm;let pts;
  if(w){const r=ROUTES.find(r=>r.id===w),f=Math.min(...r.seg.map(s=>s[1])),t=Math.max(...r.seg.map(s=>s[2]));i=Math.min(Math.max(i,f),t);on.ways=true;pts=live(r).flatMap(s=>G[s[0]]);sel={way:w}}
  else{const q=MARKS.find(x=>x.id===m);i=Math.min(Math.max(i,q.f),q.t);on.marks=true;pts=[at(q)];sel={mark:m}}
  openPanel(false);chips();focus(pts);draw();if(sel.mark)reveal()});
function setTab(t){tab=t;document.querySelectorAll('#tabs [role=tab]').forEach(b=>b.setAttribute('aria-selected',b.dataset.t===t));for(const q of['story','when','src'])$('t-'+q).hidden=q!==t;panelWhen();if(t==='story')popChart()}
$('tabs').addEventListener('click',e=>{const b=e.target.closest('[data-t]');if(b)setTab(b.dataset.t)});
$('srcs').innerHTML=SRC.map((s,n)=>`<li id="s-${s[0]}"><b>${n+1}</b><div><a href="${esc(s[2])}" target="_blank" rel="noopener">${esc(s[1])}</a><p>${esc(s[3])}</p></div></li>`).join('');
document.addEventListener('click',e=>{const b=e.target.closest('.cite');if(!b)return;setTab('src');document.querySelectorAll('.src .hot').forEach(n=>n.classList.remove('hot'));const n=$('s-'+b.dataset.src);n.classList.add('hot');n.scrollIntoView({block:'center'})});
function openPanel(o){$('panel').classList.toggle('open',o);$('more').setAttribute('aria-expanded',o);$('more').textContent=o?'Map':'Story';if(o)popChart()}
$('more').onclick=()=>{openPanel(!$('panel').classList.contains('open'));if(sel)pick(null)};$('shut').onclick=()=>openPanel(false);
// ---------- view ----------
const lim=()=>{const[w,h]=size(),mn=Math.min(w/(X1-X0),h/(Y1-Y0))*.9;k=Math.min(24,Math.max(mn,k));const f=sel&&sel.mark?.9:.4,px=w*f,py=h*f;tx=Math.min(px-X0*k,Math.max(w-X1*k-px,tx));ty=Math.min(py-Y0*k,Math.max(h-Y1*k-py,ty))};
let raf=0;const upd=()=>{lim();if(!raf)raf=requestAnimationFrame(()=>{raf=0;place()})};
const zoomAt=(x,y,f)=>{const o=k;k=Math.min(24,Math.max(.15,k*f));lim();const g=k/o;tx=x-(x-tx)*g;ty=y-(y-ty)*g;upd()};
function fit(all){const[w,h]=size(),[x0,y0,x1,y1]=all===true?C.allBox:C.homeBox,tp=w<700?74:22,kw=w/(x1-x0+70);
  k=Math.min(kw,(h-tp)/(y1-y0+50));if(all!==true&&w<700)k=kw;tx=w/2-(x0+x1)/2*k;ty=tp-y0*k+Math.max(0,(h-tp-(y1-y0+50)*k)/2);lim();place()}
function focus(p){const[w,h]=size(),x0=Math.min(...p.map(q=>q[0])),x1=Math.max(...p.map(q=>q[0])),y0=Math.min(...p.map(q=>q[1])),y1=Math.max(...p.map(q=>q[1])),hh=h*.5;k=Math.min(1.5,w*.8/(x1-x0+1),hh*.8/(y1-y0+1));k=Math.max(k,.3);tx=w/2-(x0+x1)/2*k;ty=70+hh*.45-(y0+y1)/2*k;lim()}
const ptr=new Map();let moved=0,pinch=0,last=0;const mp=$('map');
const rel=e=>{const b=mp.getBoundingClientRect();return[e.clientX-b.left,e.clientY-b.top]};
mp.addEventListener('pointerdown',e=>{if(e.button)return;ptr.set(e.pointerId,rel(e));if(ptr.size===1)moved=0;if(ptr.size===2){const[a,b]=[...ptr.values()];pinch=Math.hypot(a[0]-b[0],a[1]-b[1]);moved=99}});
addEventListener('pointermove',e=>{const o=ptr.get(e.pointerId);if(!o)return;const n=rel(e);if(ptr.size===1){tx+=n[0]-o[0];ty+=n[1]-o[1];moved+=Math.hypot(n[0]-o[0],n[1]-o[1]);if(moved>6)mp.classList.add('drag')}
  ptr.set(e.pointerId,n);if(ptr.size===2){const[a,b]=[...ptr.values()],d=Math.hypot(a[0]-b[0],a[1]-b[1]);if(pinch)zoomAt((a[0]+b[0])/2,(a[1]+b[1])/2,d/pinch);tx+=(n[0]-o[0])/2;ty+=(n[1]-o[1])/2;pinch=d}if(moved>6)upd()});
const up=e=>{if(!ptr.delete(e.pointerId))return;if(!ptr.size)mp.classList.remove('drag')};addEventListener('pointerup',up);addEventListener('pointercancel',up);
function segd(px,py,ax,ay,bx,by){const dx=bx-ax,dy=by-ay,t=Math.max(0,Math.min(1,((px-ax)*dx+(py-ay)*dy)/(dx*dx+dy*dy||1)));return Math.hypot(px-ax-t*dx,py-ay-t*dy)}
function nearStreet(x,y,max){if(!on.ways)return;let best,d=max;STREETS.forEach((s,n)=>{if(!live2(s))return;const p=s[3];for(let j=0;j+3<p.length;j+=2){const q=segd(x,y,p[j],p[j+1],p[j+2],p[j+3]);if(q<d){d=q;best=n}}});return best===undefined?undefined:{n:best,d}}
function pickStreet(n){const way=C.streetWay&&C.streetWay(STREETS[n]);pick(way&&ROUTES.some(r=>r.id===way)?{way}:{st:n})}
function nearSpot(x,y,X,Y){if(!on.spots)return;for(const[tx_,ty_,l,n]of tags)if(Math.abs(X-tx_)<l/2&&Math.abs(Y-ty_)<9)return n;
  let best,d=Math.max(9,11/k);SPOTS.forEach((p,n)=>{if(i<p[2]||i>(p[8]??E))return;const q=Math.hypot(x-p[3][0],y-p[3][1]);if(q<d){d=q;best=n}});return best}
function inPark(x,y){if(!on.spots)return;const cx=landAt.c||(landAt.c=document.createElement('canvas').getContext('2d'));const n=SPOTS.findIndex(p=>i>=p[2]&&i<=(p[8]??E)&&p[4].some(r=>cx.isPointInPath(new Path2D('M'+r[0]+' '+r[1]+'L'+r.slice(2).join(' ')+'Z'),x,y)));return n<0?undefined:n}
mp.addEventListener('click',e=>{if(moved>6)return;const p=e.target.closest('[data-mark]'),q=e.target.closest('[data-way]'),l=e.target.closest('[data-land]'),t=Date.now();if(!p&&!q&&t-last<320){last=0;const[x,y]=rel(e);zoomAt(x,y,1.8);return}last=t;
  if($('panel').classList.contains('open'))openPanel(false);if(p)return pick(/^sp\d+$/.test(p.dataset.mark)?{spot:+p.dataset.mark.slice(2)}:{mark:p.dataset.mark});const ow=e.target.closest('[data-x]');if(ow){const[x,n]=ow.dataset.x.split(':');return pick({x,n:+n})}const hd=e.target.closest('[data-hood]');if(hd)return pick({hood:+hd.dataset.hood});const[X,Y]=rel(e),x=(X-tx)/k,y=(Y-ty)/k,sp=nearSpot(x,y,X,Y),st=nearStreet(x,y,8/k);
  if(sp!==undefined)pick({spot:sp});else if(st&&(!q||st.d<3/k))pickStreet(st.n);else if(q)pick({way:q.dataset.way});else{const park=inPark(x,y);if(park!==undefined)pick({spot:park});else if(x>=X0&&x<=X1&&y>=Y0&&y<=Y1)pick({land:l?l.dataset.land:landAt(x,y,i),at:[x,y]});else pick(null)}});
mp.addEventListener('wheel',e=>{e.preventDefault();const[x,y]=rel(e);zoomAt(x,y,Math.exp(-e.deltaY*(e.ctrlKey?.01:.0016)))},{passive:false});
mp.addEventListener('keydown',e=>{const d={ArrowLeft:[60,0],ArrowRight:[-60,0],ArrowUp:[0,60],ArrowDown:[0,-60]}[e.key];const[w,h]=size();if(d){tx+=d[0];ty+=d[1];upd()}else if(e.key==='+'||e.key==='=')zoomAt(w/2,h/2,1.4);else if(e.key==='-')zoomAt(w/2,h/2,1/1.4);else if(e.key==='Escape')pick(null);else return;e.preventDefault()});
$('zin').onclick=()=>{const[w,h]=size();zoomAt(w/2,h/2,1.5)};$('zout').onclick=()=>{const[w,h]=size();zoomAt(w/2,h/2,1/1.5)};$('zfit').onclick=()=>fit(true);
// ---------- controls ----------
function go(n){i=n;if(sel){const q=sel.way?live(ROUTES.find(r=>r.id===sel.way)).length:sel.mark?(m=>i>=m.f&&i<=m.t)(MARKS.find(m=>m.id===sel.mark)):sel.st!==undefined?live2(STREETS[sel.st]):sel.spot!==undefined?i>=SPOTS[sel.spot][2]&&i<=(SPOTS[sel.spot][8]??E):1;if(!q){sel=null;$('card').hidden=true;$('key').style.display=''}}draw(true)}
// Play moves on a fixed beat, or with narration on, once the period has been read aloud.
const tts=window.speechSynthesis&&window.SpeechSynthesisUtterance?speechSynthesis:null;
let narrate=false,run=0,utt=null;
function hush(){run++;clearTimeout(timer);player.pause();if(tts&&utt){utt=null;tts.cancel()}}
const showVoice=o=>{$('vpanel').hidden=!o;$('vbtn').setAttribute('aria-expanded',o)};
function stop(){if(playing)showVoice(false);hush();timer=0;playing=false;$('pi').setAttribute('d','M5 2l13 8-13 8z');$('play').setAttribute('aria-label','Play through time')}
const spoken=t=>t.replace(/\[\w+\]/g,'').replace(/–/g,' to ').replace(/—/g,', ');
// A recording's name carries a hash of its words, so an edited story never plays an out-of-date one.
const clip=(i,s)=>{let h=0;for(const c of [s.d,s.t,...s.p].map(spoken).join('\n'))h=(h*31+c.charCodeAt(0))>>>0;return i+'-'+h.toString(36)+'.m4a'};
// end of clip names
let voice='builtin';try{if(localStorage.getItem(C.id+'-voice')==='kokoro'&&C.recordings)voice='kokoro'}catch(e){}
const SPEEDS=[0.8,1,1.25,1.5];let speed=1;try{const v=+localStorage.getItem(C.id+'-speed');if(SPEEDS.includes(v))speed=v}catch(e){}
// Kokoro voices that have recordings (the page lists them in C.recordings).
const KOKORO=C.recordings||{};
let kvoice=Object.keys(Object.values(KOKORO)[0]||{})[0],dvoice='';try{const k=localStorage.getItem(C.id+'-kokoro');if(Object.values(KOKORO).some(g=>k in g))kvoice=k;dvoice=localStorage.getItem(C.id+'-device')||''}catch(e){}
const player=new Audio();
// Plays the Kokoro recording; if it will not load, the built-in voice reads the period instead.
function say(done){if(voice!=='kokoro')return sayBuiltIn(done);const n=run;let failed=false;
  const fail=()=>{if(n!==run||failed)return;failed=true;oops('the Kokoro recording did not load, so the built-in voice is reading');sayBuiltIn(done)};
  utt=null;player.onended=()=>{if(n===run&&!failed)done()};player.onerror=fail;player.src='narration/'+kvoice+'/'+clip(i,STEPS[i]);player.defaultPlaybackRate=player.playbackRate=speed;player.play().catch(fail)}
// Prefer the natural British voices; some devices also list novelty ones under en-GB.
const british=()=>{const v=tts.getVoices().filter(x=>/^en[-_]GB/i.test(x.lang));for(const n of['Serena','Kate','Google UK English Female','Microsoft Sonia','Microsoft Libby','Daniel','Arthur','Martha']){const m=v.find(x=>x.name.includes(n));if(m)return m}return v[0]};
// The picker lists Kokoro's voices, or the device's English ones (without the joke voices), grouped by accent.
const ACCENT={GB:'British',US:'American',AU:'Australian',IN:'Indian',IE:'Irish',ZA:'South African',NZ:'New Zealand',CA:'Canadian',SG:'Singaporean'};
const JOKE=/^(Albert|Bad News|Bahh|Bells|Boing|Bubbles|Cellos|Good News|Jester|Organ|Superstar|Trinoids|Whisper|Wobble|Zarvox|Fred|Junior|Kathy|Ralph|Eddy|Flo|Grandma|Grandpa|Reed|Rocko|Sandy|Shelley)\b/;
function voiceList(){const el=$('vname');let groups=KOKORO;
  if(voice!=='kokoro'){groups={};for(const v of tts?tts.getVoices():[]){if(!/^en/i.test(v.lang)||JOKE.test(v.name))continue;const c=v.lang.split(/[-_]/)[1]||'';(groups[ACCENT[c]||'Other English']??={})[v.name]=v.name.replace(/ \(English.*\)$/,'')}}
  el.replaceChildren(...(voice==='kokoro'?[]:[new Option('Automatic (British)','')]),...Object.keys(groups).sort().map(a=>{const g=document.createElement('optgroup');g.label=a;g.append(...Object.entries(groups[a]).map(([v,n])=>new Option(n,v)));return g}));
  el.value=voice==='kokoro'?kvoice:dvoice;if(el.selectedIndex<0)el.value=''}
if(tts){tts.getVoices();tts.addEventListener?.('voiceschanged',voiceList)} // the list loads late in some browsers
function sayBuiltIn(done){const n=run,s=STEPS[i],q=[s.d,s.t,...s.p].map(spoken);
  // One utterance per line: some browsers cut off long ones. The timeout covers a voice that never reports the end.
  const next=()=>{if(n!==run)return;if(!q.length)return done();const u=utt=new SpeechSynthesisUtterance(q.shift());const v=tts.getVoices().find(x=>x.name===dvoice)||british();u.lang=v?v.lang.replace('_','-'):'en-GB';if(v)u.voice=v;u.rate=speed;
    const end=()=>{if(n!==run||utt!==u)return;clearTimeout(timer);next()};
    u.onend=end;u.onerror=()=>{if(n!==run||utt!==u)return;hush();narrate=false;chips();oops('narration is not available in this browser');beat()};
    timer=setTimeout(()=>{tts.cancel();end()},4000+u.text.length*140/speed);tts.speak(u)};
  next()}
function beat(){hush();if(!playing)return;
  const on1=()=>{if(i===E)return stop();go(i+1);if(i===E&&!narrate)return stop();beat()};
  if(narrate)say(()=>{timer=setTimeout(on1,700)});else timer=setTimeout(on1,2200)}
$('play').onclick=()=>{if(playing)return stop();playing=true;$('pi').setAttribute('d','M4 2h4.5v16H4zM11.5 2H16v16h-4.5z');$('play').setAttribute('aria-label','Pause');
  // With narration, start by reading the period on screen instead of skipping past it.
  if(i===E)go(0);else if(!narrate)go(i+1);if(i===E&&!narrate)return stop();if(narrate)showVoice(true);beat()};
if(!tts)$('narrate').hidden=$('vbtn').hidden=true;
$('vbtn').onclick=()=>showVoice($('vpanel').hidden);
document.addEventListener('keydown',e=>{if(e.key==='Escape')showVoice(false)});
$('narrate').onclick=()=>{narrate=!narrate;chips();if(playing){showVoice(narrate);beat()}};
for(const v of['builtin','kokoro'])$('v-'+v).onclick=()=>{voice=v;try{localStorage.setItem(C.id+'-voice',v)}catch(e){}chips();if(playing&&narrate)beat()};
for(const b of $('speeds').children)b.onclick=()=>{speed=+b.dataset.v;try{localStorage.setItem(C.id+'-speed',speed)}catch(e){}chips();player.defaultPlaybackRate=player.playbackRate=speed;
  if(playing&&narrate&&utt)beat()};
$('vname').onchange=e=>{const v=e.target.value;if(voice==='kokoro')kvoice=v;else dvoice=v;try{localStorage.setItem(voice==='kokoro'?C.id+'-kokoro':C.id+'-device',v)}catch(x){}if(playing&&narrate)beat()};
addEventListener('pagehide',stop);
$('year').addEventListener('input',e=>{stop();go(+e.target.value)});
{const p=$('layers'),b=$('laybtn');const set=o=>{p.hidden=!o;b.setAttribute('aria-expanded',o)};b.onclick=()=>set(p.hidden);
document.addEventListener('pointerdown',e=>{if(!p.hidden&&!p.contains(e.target)&&!b.contains(e.target))set(false)});
document.addEventListener('keydown',e=>{if(e.key==='Escape'&&!p.hidden){set(false);b.focus()}})}
{const list=$('keylist'),flip=e=>{const li=e.target.closest('.kt');if(!li)return;e.preventDefault();keyHi=keyHi===li.dataset.type?null:li.dataset.type;for(const x of list.querySelectorAll('.kt'))x.setAttribute('aria-pressed',x.dataset.type===keyHi);draw()};
list.addEventListener('click',flip);list.addEventListener('keydown',e=>{if(e.key==='Enter'||e.key===' ')flip(e)})}
function chips(){voiceList();for(const b of $('speeds').children)b.setAttribute('aria-pressed',+b.dataset.v===speed);for(const v of['builtin','kokoro'])$('v-'+v).setAttribute('aria-pressed',voice===v);$('narrate').setAttribute('aria-pressed',narrate);for(const l of LAYIDS)$('l-'+l).setAttribute('aria-pressed',on[l]);$('m-drawn').setAttribute('aria-pressed',mode==='drawn');$('m-survey').setAttribute('aria-pressed',mode==='survey')}
for(const l of LAYIDS)$('l-'+l).onclick=()=>{on[l]=!on[l];chips();draw()};
for(const m of['drawn','survey'])$('m-'+m).onclick=()=>{mode=m;if(m==='survey'&&op>.5){op=.35;$('op').value=35}else if(m==='drawn'&&op<.6){op=.85;$('op').value=85}chips();draw()};
$('op').addEventListener('input',e=>{op=e.target.value/100;draw()});
$('survey').addEventListener('error',()=>{if(mode==='survey')oops('the '+(MAPS&&mapNow()?mapNow().y:STEPS[i].s)+' map did not load. Check your connection and try again.')});
$('ticks').innerHTML='<i></i>'.repeat(N);
$('diag').onclick=async()=>{const t=[C.title+', problem report',new Date().toISOString(),navigator.userAgent,`period ${STEPS[i].d}, ${mode}, zoom ${k.toFixed(2)}, window ${innerWidth}x${innerHeight}`,'layers '+JSON.stringify(on),probs.length?probs.join('\n'):'no errors recorded'].join('\n');try{await navigator.clipboard.writeText(t);$('diag').textContent='Copied'}catch(e){$('diag').textContent='Could not copy here'}setTimeout(()=>$('diag').textContent='Copy problem report',1800)};
const ro=new ResizeObserver(()=>{document.documentElement.style.setProperty('--dock',$('dock').offsetHeight+'px');if(!ro.d){ro.d=1;fit()}else{lim();place()}popChart()});ro.observe($('stage'));
// ---------- old maps ----------
// Credit line, picker and tiles for the old map chosen for this period.
function mapUi(mp){const l=mode==='survey'?mapsFor(i):[],w=$('mapwrap'),s=$('mapsel'),c=$('credit');
  w.hidden=l.length<2;const o=l.map(m=>`<option value="${m.id}"${mp&&m.id===mp.id?' selected':''}>${esc(m.y+': '+m.n)}</option>`).join('');if(s.dataset.o!==o){s.innerHTML=o;s.dataset.o=o}
  c.hidden=!mp;if(mp)c.innerHTML=`${esc(mp.y)} map: ${esc(mp.by)}. ${esc(mp.lic)}${mp.url?'. Shown live from '+esc(mp.host||'the holder’s server'):''} ${(mp.r||[]).map(cite).join('')}`;
  tilesDraw()}
let tq=0;const tilesSoon=()=>{if(!tq)tq=requestAnimationFrame(()=>{tq=0;tilesDraw()})};
const R2=180/Math.PI,merc=p=>R2*Math.log(Math.tan(Math.PI/4+p/R2/2));let tileKey='',tileFail=0,tileOk=0;
function tilesDraw(){const g=$('tiles');if(!g)return;const mp=mode==='survey'?mapNow():null;
  if(!mp||!mp.url){if(g.firstChild)g.innerHTML='';tileKey='';return}
  const[w,h]=size(),[W,NL,PD]=MAPS.frame,NM=merc(NL),dpr=Math.min(devicePixelRatio||1,2),[sx,sy]=mp.shift||[0,0];
  g.setAttribute('transform',sx||sy?`translate(${sx} ${sy})`:'');
  let x0=Math.max(-tx/k,X0)-sx,x1=Math.min((w-tx)/k,X1)-sx,y0=Math.max(-ty/k,Y0)-sy,y1=Math.min((h-ty)/k,Y1)-sy;
  if(mp.box){const[a,b,c,d]=mp.box;x0=Math.max(x0,(a-W)*PD);x1=Math.min(x1,(c-W)*PD);y0=Math.max(y0,(NM-merc(d))*PD);y1=Math.min(y1,(NM-merc(b))*PD)}
  if(x1<=x0||y1<=y0){g.innerHTML='';return}
  let z=Math.max(mp.min||0,Math.min(mp.max||18,Math.round(Math.log2(PD*360*k*dpr/256)))),n,c0,c1,r0,r1;
  for(;;){n=2**z;const col=u=>Math.floor((W+u/PD+180)/360*n),row=u=>Math.floor((180-NM+u/PD)/360*n);c0=col(x0);c1=col(x1);r0=row(y0);r1=row(y1);if((c1-c0+1)*(r1-r0+1)<=120||z<=(mp.min||0))break;z--}
  const key=mp.id+'/'+z,tu=PD*360/n,have=new Map();
  if(key!==tileKey){for(const e of g.querySelectorAll('image:not(.old)')){e.classList.add('old');setTimeout(()=>e.remove(),1500)}tileKey=key;tileFail=tileOk=0}
  for(const e of g.querySelectorAll('image:not(.old)'))have.set(e.dataset.t,e);
  const want=new Set(),ns='http://www.w3.org/2000/svg';
  for(let c=c0;c<=c1;c++)for(let r=r0;r<=r1;r++){const t=c+'/'+r;want.add(t);if(have.has(t))continue;const e=document.createElementNS(ns,'image');
    e.dataset.t=t;e.setAttribute('x',((c*360/n-180-W)*PD).toFixed(2));e.setAttribute('y',((NM-180+r*360/n)*PD).toFixed(2));e.setAttribute('width',(tu*1.004).toFixed(3));e.setAttribute('height',(tu*1.004).toFixed(3));e.setAttribute('preserveAspectRatio','none');
    e.addEventListener('load',()=>{tileOk++});e.addEventListener('error',()=>{e.remove();if(++tileFail===6&&!tileOk&&mode==='survey')oops('the '+mp.y+' map did not load from '+(mp.host||'its server')+'. Check your connection, or pick another old map.')});
    e.setAttribute('href',mp.url.replace('{z}',z).replace('{x}',c).replace('{y}',r).replace('{bbox}',()=>{const m=40075016.686/n,L=-20037508.343;return[L+c*m,-L-(r+1)*m,L+(c+1)*m,-L-r*m].map(v=>v.toFixed(1)).join(',')}));g.append(e)}
  for(const[t,e]of have)if(!want.has(t))e.remove()}
if(MAPS){$('mapsel').onchange=e=>{pickMap[i]=e.target.value;draw()};
  const seen=new Map();STEPS.forEach((s,n)=>(MAPS.by[n]||[]).forEach(id=>{if(!seen.has(id))seen.set(id,[]);seen.get(id).push(s.d)}));
  $('maplist').innerHTML=[...seen].map(([id,ds])=>{const m=MAPS.list[id];return`<li><b>${esc(m.y)}: ${esc(m.n)}</b>${m.zh?` <span lang="${C.altLang||'zh-Hant'}">${esc(m.zh)}</span>`:''}. ${esc(m.by)}. ${esc(m.lic)}. ${m.url?'Shown live from '+esc(m.host||'the holder’s server')+', not stored in this app.':'A copy is saved with this app.'} Offered for ${esc(ds.length>2?ds[0]+' to '+ds[ds.length-1]:ds.join(' and '))}. ${(m.r||[]).map(cite).join('')}</li>`}).join('')}
// ---------- keep place when the page updates ----------
const hot=window.claude&&window.claude.hot;if(hot&&hot.snapshot)hot.snapshot(()=>({i,mode,on,tab,op,narrate,pickMap}));
function start(d){d=d||{};if(Number.isInteger(d.i)&&STEPS[d.i])i=d.i;if(d.mode==='survey')mode='survey';if(d.on)Object.assign(on,d.on);if(d.op)op=d.op;if(d.narrate&&tts)narrate=true;if(d.pickMap)Object.assign(pickMap,d.pickMap);$('op').value=op*100;chips();draw();setTab(d.tab||'story')}
if(hot&&hot.ready)hot.ready(start);else start(hot&&hot.data);
if(C.placesUrl)fetch(C.placesUrl).then(r=>{if(!r.ok)throw 0;return r.json()}).then(d=>{SPOTS=d;SPOTS.forEach((p,n)=>{if(p[0]==='park')return;const t=p[8]??E;if(MARKS.some(m=>m.c==='school'&&m.sp===undefined&&m.f<=t&&m.t>=p[2]&&Math.hypot(m.at[0]-p[3][0],m.at[1]-p[3][1])<25))return;MARKS.push({id:'sp'+n,sp:n,n:p[1],at:p[3],f:p[2],t,c:'school',g:'spots',w:p[5],b:p[6],r:p[7]})});go(i)}).catch(()=>oops('parks and schools did not load'));
if(C.streetsUrl)fetch(C.streetsUrl).then(r=>{if(!r.ok)throw 0;return r.json()}).then(d=>{STREETS=d;draw()}).catch(()=>oops('the side streets did not load'));
return window.__map=Object.assign(api,{STEPS,ROUTES,MARKS,SN,go,pick,focus,size,mapsFor,mapNow,pickMap});
}
return{start,ICON,projector};
})();
