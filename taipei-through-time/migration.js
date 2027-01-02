// Moving to and from Taipei: the counts, the panel under "People", and the arrows on the map.
// years: [year, arrivals from elsewhere in Taiwan, departures to elsewhere in Taiwan] (Taipei City yearbook, table 19).
// abroad: [year, registered from abroad, removed to abroad]. flows: [to Taipei or New Taipei from there, from it to there],
// February 2025 to January 2026 (Ministry of the Interior, ODRP094). Check these against sources.csv before changing.
const MIG=(()=>{
const D={"flows":{"tp":{"Nantou":[378,425],"Chiayi City":[290,364],"Chiayi County":[347,461],"Keelung":[1601,2790],"Yilan":[1451,2753],"Pingtung":[514,538],"Changhua":[848,823],"New Taipei":[29506,56772],"Hsinchu City":[886,1169],"Hsinchu County":[917,1561],"Taoyuan":[4751,10688],"Penghu":[199,167],"Taichung":[2798,4701],"Tainan":[1582,2134],"Taitung":[327,366],"Hualien":[621,700],"Miaoli":[584,932],"Lienchiang (Matsu)":[94,69],"Kinmen":[493,287],"Yunlin":[693,641],"Kaohsiung":[2326,3021]},"nt":{"Nantou":[855,835],"Chiayi City":[539,546],"Chiayi County":[1108,1169],"Keelung":[3097,3790],"Yilan":[2569,3868],"Pingtung":[1174,1148],"Changhua":[2060,1526],"Hsinchu City":[1105,1256],"Hsinchu County":[1323,2158],"Taoyuan":[13670,23442],"Penghu":[505,402],"Taichung":[4521,6056],"Taipei":[56772,29506],"Tainan":[2345,2900],"Taitung":[803,805],"Hualien":[1437,1435],"Miaoli":[1279,1725],"Lienchiang (Matsu)":[352,194],"Kinmen":[2136,787],"Yunlin":[2315,1939],"Kaohsiung":[3684,3844]}},"years":[[1968,113418,null],[1971,130481,null],[1976,146997,null],[1981,156209,null],[1986,178918,null],[1991,116879,null],[1996,121665,null],[2001,82448,null],[2006,92911,null],[2011,95765,76606],[2015,66046,76258],[2016,60453,80211],[2017,58896,79324],[2018,60487,81008],[2019,56975,86325],[2020,54380,87701],[2021,49743,82161],[2022,51208,78247],[2023,52983,74000],[2024,54607,84753],[2025,50998,92113]],"abroad":[[2011,16151,16380],[2015,11781,14232],[2016,11772,14359],[2017,10874,13350],[2018,11197,13066],[2019,11677,12169],[2020,4936,18138],[2021,4982,50326],[2022,49623,62571],[2023,59829,6905],[2024,14575,6343],[2025,10322,16897]]};
// Documented movements, drawn as arrows. Points are [lat, lon]; the routes are schematic, not roads or sea lanes.
// [from period, to period, from, to, bend, label, title, dates, story, sources]
const W=[
 [0,2,[25.23,121.33],[25.045,121.485],-.2,'From Fujian','Settlers from Fujian','1700s to 1870s','Han Chinese settlers crossed from Fujian and came up the Tamsui River to Xinzhuang and Bangka. Most of those at Bangka came from Quanzhou. The arrow shows the direction, not a particular route.',['hist','xzhuang','dxj']],
 [1,2,[25.035,121.497],[25.060,121.508],.55,'Tong’an people, 1853','The flight to Dadaocheng','1853','After losing the fight at Bangka, people from Tong’an county moved a short way downriver to Dadaocheng and rebuilt their trade there.',['dxj','zhdada']],
 [4,4,[25.05,121.50],[25.20,121.34],.2,'Leaving for China','Leaving as Japan arrived','1895 to 1897','Between 200,000 and 300,000 people fled Taiwan in 1895, and an estimated 6,400 more, mostly gentry, sold up and left by 1897. These figures are for the whole island, not Taipei alone.',['jpn']],
 [4,8,[25.27,121.60],[25.045,121.515],.2,'From Japan','Japanese officials and families','1895 to 1945','The new capital drew officials, soldiers and merchants from Japan, who lived mainly inside and near the old walls. Of about 86,000 civilians in the three towns in the early 1900s, some 17% were Japanese.',['hist']],
 [9,10,[25.24,121.40],[25.047,121.517],.18,'From mainland China','The move from the mainland','1945 to about 1955','Soldiers, officials and their families arrived as the Nationalists lost the civil war. Estimates for the whole island run from under 1 million to 2 million; the 1956 census counted 1,024,233. Many settled in and around Taipei, in Japanese houses, military villages and hand-built shacks.',['wsh','hist','juan']],
 [9,11,[25.24,121.40],[25.006,121.512],-.12,'To Yonghe and Zhonghe','Across the Xindian River','1949 to the 1950s','Yonghe and Zhonghe were made an area for evacuating people out of Taipei in case of air raids, and newcomers from the mainland filled them. In 1955 evacuees from the Dachen Islands joined them.',['yh','zhg']],
 [10,13,[24.70,121.30],[24.998,121.502],.2,'From Myanmar','Chinese from Myanmar','1950s and 1960s onwards','Upheaval in Burma pushed many ethnic Chinese to Taiwan. Around Huaxin Street in Zhonghe they built what is now called Burma Street; the district counted about 40,000 Chinese from Burma in 2008.',['burma']],
 [11,13,[24.70,121.34],[25.062,121.486],-.15,'From central and southern Taiwan','North to find work','1960s to 1980s','Farm families and young workers from central and southern Taiwan came north for factory and city jobs. Many settled just across the rivers, in Sanchong, Zhonghe and Yonghe, and brought their home temples with them.',['sanchong','zhg','yh']],
 [12,17,[25.040,121.525],[25.010,121.455],.35,'Out to New Taipei','Out to the ring of towns','1970s to today','As homes in the city grew scarce and dear, the towns around it filled. By 1980 Taipei County, today’s New Taipei, had more people than Taipei City, and the gap has widened since.',['ntc','ntpop']],
 [12,17,[24.73,121.74],[24.945,121.365],-.22,'From the east coast','Amis from Hualien and Taitung','1970s onwards','Amis people came north for work, some of them to the coal mines, and built their own villages on riverbanks: Xizhou on the Xindian, and Sanying on the Dahan after a mine disaster in 1984. Officials ordered both cleared as flood land, and residents fought to stay.',['sanying','xizhou']],
];
// Movements before the map's first period. [when, title, story, how it is known, sources]
const EARLY=[
 ['At least 10,000 years ago','The first people','Old Stone Age hunters and gatherers lived on the slopes around the basin, when it was a plain and then, as the sea rose, a great lake. Who they were and where they went is not known.','Archaeology',['liu']],
 ['About 6,000 years ago','The first farmers','People of the Dapenkeng culture, named for a site at Bali on the Tamsui mouth, settled the edges of the lake. Most scholars think their ancestors crossed the strait from mainland Asia and spoke early Austronesian languages.','Archaeology',['dpk','liu']],
 ['About 4,500 to 2,500 years ago','Down onto the new land','As the lake filled with silt, people of the Xuntangpu, Zhishanyan and Yuanshan cultures spread into the basin. Archaeologists still debate how much of each change was newcomers and how much was older communities changing.','Archaeology',['liu']],
 ['About 1,800 years ago to the 1600s','Iron makers and traders','The Shisanhang culture smelted iron near the river mouth. Its people are thought to be among the ancestors of the Basay and their neighbours, who were trading along the rivers and coast when Europeans arrived.','Archaeology',['liu','basay']],
 ['1626 to 1642','Spaniards at Keelung and Tamsui','Spain brought soldiers and friars, many of them from the Philippines and Mexico, and settled Chinese and some Japanese traders beside its forts. In 1632 it sent soldiers up into the basin.','Documented',['spain','liu']],
 ['1642 to the 1660s','The Dutch take over','The Dutch drove out the Spanish. Their registers and a map of 1654 show dozens of Indigenous villages around the basin and the north coast.','Documented',['spain','liu']],
 ['1694 to 1697','Leaving flooded land','A traveller in 1697 was told that an earthquake in 1694 had flooded part of the basin and driven villagers away. Historians dispute whether the lake he described was made that way.','Disputed',['lake']],
 ['1709 onwards','The Chen Lai-zhang grant','A partnership of settlers from Quanzhou was licensed to open the basin to farming. Han settlement grew from here, and the Indigenous peoples of the plain lost land, moved away or were absorbed.','Documented',['chen']],
];
// Colonisation and rule. [from period, to period, when, who, what it meant here, sources]. -1 is before the map starts.
const RULE=[
 [-1,-1,'Before 1626','Indigenous villages','The basin and the north coast were home to Indigenous peoples living in their own villages, outside the rule of any state.',['liu']],
 [-1,-1,'1626 to 1642','Spain','A colony run from Manila, with forts at Keelung and Tamsui. Its friars reported converting about 5,000 Indigenous people, mostly Basay around the two ports and Kavalan in Yilan.',['spain']],
 [-1,-1,'1642 to 1668','The Dutch East India Company','The Dutch, who had held a colony in the south since 1624, drove the Spanish from the north, counted the villages and brought them under the company. They lost the south to Koxinga in 1662 and left Keelung in 1668.',['spain','dutch','tung']],
 [-1,-1,'1662 to 1683','The Zheng family’s kingdom of Tungning','Koxinga, a supporter of the fallen Ming dynasty, and his heirs ruled from the south. Soldiers farmed land in military colonies. The family took Keelung back after the Dutch left it in 1668.',['tung']],
 [0,4,'1683 to 1895','The Qing empire','The Qing limited migration from China for most of their rule and did not set out to colonise, but settlers still took over the western plains. Indigenous villages counted as assimilated paid taxes and did forced labour. A subprefecture set up at Tamsui in 1731 brought government north.',['qing']],
 [4,9,'1895 to 1945','The Empire of Japan','Taiwan was Japan’s first colony, and Taipei, renamed Taihoku, its capital. Armed resistance was crushed. Japan built roads, railways and public works, ran monopolies, and from 1937 pressed people to become Japanese in language and custom.',['jpn']],
 [9,17,'1945 to today','The Republic of China','Japanese forces surrendered in Taipei on 25 October 1945. The new government’s troops crushed the protests of 1947, and martial law lasted 38 years. Whether this amounted to another colonisation is argued over in Taiwan.',['zsh','i228']],
];
const fmt=n=>n.toLocaleString('en-US');
// Line widths on this map are screen pixels, so arrowheads are sized in pixels too (--iz undoes the zoom).
function arrow(a,b,bend,width,col,head,t=.5){
  const mx=(a[0]+b[0])/2-(b[1]-a[1])*bend,my=(a[1]+b[1])/2+(b[0]-a[0])*bend,h=7+width*1.7;
  const tip=p=>{const deg=Math.atan2(p[1]-my,p[0]-mx)*180/Math.PI;return`<g transform="translate(${p[0]} ${p[1]})"><g style="transform:scale(var(--iz,1))"><path transform="rotate(${deg})" d="M3 0L${-h} ${h*.55}V${-h*.55}Z" fill="${col}" stroke="#fff" stroke-width="1.5"/></g></g>`};
  const d=`M${a[0]} ${a[1]}Q${mx} ${my} ${b[0]} ${b[1]}`,on=(p,q,r)=>(1-t)**2*p+2*t*(1-t)*q+t*t*r;
  return{svg:`<path d="${d}" fill="none" stroke="#fff" stroke-width="${width+4}" stroke-opacity=".7"/><path d="${d}" fill="none" stroke="${col}" stroke-width="${width}" stroke-opacity=".88"/>`+tip(b)+(head===2?tip(a):''),mid:[on(a[0],mx,b[0]),on(a[1],my,b[1])]};
}
const label=(p,lines,col)=>`<g transform="translate(${p[0]} ${p[1]})"><g style="transform:scale(var(--iz,1))">${lines.map((t,n)=>`<text y="${(n-(lines.length-1)/2)*13}" text-anchor="middle" font-size="${n?11:12}" font-weight="700" fill="${col}" stroke="#fff" stroke-width="3.5" paint-order="stroke">${t}</text>`).join('')}</g></g>`;
// The latest year's moves between Taipei City and other places, for the 2020s.
const NOW={'New Taipei':[[25.052,121.535],[24.995,121.430],.28],'Taoyuan':[[25.04,121.505],[25.03,121.295],.16],'Keelung':[[25.065,121.575],[25.135,121.775],-.12],
  'Yilan':[[25.01,121.56],[24.72,121.80],.12],'Taichung':[[25.022,121.50],[24.72,121.33],-.1],'Kaohsiung':[[25.018,121.52],[24.70,121.47],-.06]};
function draw(api,P){
  if(!api.on.moves)return'';const i=api.i,E=api.STEPS.length-1;let s='';
  if(i===E)for(const[n,[a,b,bend]]of Object.entries(NOW)){const[to,from]=D.flows.tp[n],q=arrow(P(...a),P(...b),bend,2+Math.sqrt(to+from)/60,'#a6360f',2,n==='New Taipei'?.6:.4);
    s+=`<g data-x="now:${Object.keys(NOW).indexOf(n)}" style="cursor:pointer">${q.svg}${label(q.mid,[n,`${fmt(from)} out · ${fmt(to)} in`],'#7a2408')}</g>`}
  W.forEach((w,n)=>{const[f,t,a,b,bend,name]=w;if(i<f||i>t||i===E)return;const q=arrow(P(...a),P(...b),bend,4,'#a6360f',1,.72);
    s+=`<g data-x="wave:${n}" style="cursor:pointer">${q.svg}${label(q.mid,[name],'#7a2408')}</g>`});
  return s;
}
const cards={
  wave:n=>{const[,,,,,,t,wn,why,r]=W[n];return{t,wn,why,b:'D',r}},
  now:n=>{const name=Object.keys(NOW)[n],[to,from]=D.flows.tp[name],net=to-from;return{t:'Taipei and '+name,wn:'February 2025 to January 2026',why:`${fmt(from)} people moved their household registration from Taipei City to ${name}, and ${fmt(to)} moved the other way: a net ${net<0?'loss':'gain'} of ${fmt(Math.abs(net))} for the city. The arrow is wider where more people moved.`,b:'D',r:['ris']}},
};
// ---------- the panel ----------
let city='tp',all=false;
function chart(year){
  const w=320,h=132,ys=D.years,X=y=>30+(y-1968)/(2025-1968)*(w-38),Y=v=>h-18-v/200000*(h-30);
  const line=(c,k,dash)=>`<polyline points="${ys.filter(r=>r[k]).map(r=>X(r[0])+','+Y(r[k])).join(' ')}" fill="none" stroke="${c}" stroke-width="2.4"${dash?' stroke-dasharray="6 3"':''} stroke-linejoin="round"/>`+ys.filter(r=>r[k]).map(r=>`<circle cx="${X(r[0])}" cy="${Y(r[k])}" r="2.2" fill="${c}"><title>${r[0]}: ${fmt(r[k])} ${k===1?'arrived':'left'}</title></circle>`).join('');
  return`<svg viewBox="0 0 ${w} ${h}" style="width:100%;height:auto" role="img" aria-label="Arrivals in Taipei City from elsewhere in Taiwan since 1968, and departures since 2011">${[0,100000,200000].map(v=>`<path d="M30 ${Y(v)}H${w}" stroke="var(--line)"/><text x="26" y="${Y(v)+4}" font-size="11" fill="var(--mut)" text-anchor="end">${v/1000}k</text>`).join('')}${year?`<path d="M${X(year)} ${Y(200000)}V${Y(0)}" stroke="var(--red)" stroke-width="1.5"/>`:''}${line('var(--ink)',1)}${line('#c2480f',2,1)}${[1968,1980,1990,2000,2010,2025].map(y=>`<text x="${X(y)}" y="${h-3}" font-size="11" fill="var(--mut)" text-anchor="${y===2025?'end':'middle'}">${y}</text>`).join('')}</svg>`;
}
function panel(api,cite){
  const i=api.i,s=api.STEPS[i],year=s.pop&&s.pop[0]>=1968?s.pop[0]:0,waves=W.filter(w=>i>=w[0]&&i<=w[1]);
  const near=year&&D.years.reduce((a,r)=>Math.abs(r[0]-year)<Math.abs(a[0]-year)?r:a);
  const rows=Object.entries(D.flows[city]).sort((a,b)=>b[1][0]+b[1][1]-a[1][0]-a[1][1]),max=rows[0][1][0]+rows[0][1][1];
  const btn=(on,attr,text)=>`<button class="chip" ${attr} aria-pressed="${on}">${text}</button>`;
  return`<h3>Moving in and out</h3>${waves.length?'<ul class="story">'+waves.map(w=>`<li><b>${w[7]}.</b> ${w[8]} ${w[9].map(cite).join('')}</li>`).join('')+'</ul>':''}
  <details${ruleOpen?' open':''} data-rule><summary><b>Colonisation: who ruled</b></summary><ul class="story">${RULE.map(([f,t,wn,who,why,r])=>`<li><b>${wn}: ${who}.</b> ${i>=f&&i<=t?'<i>In the period shown.</i> ':''}${why} ${r.map(cite).join('')}</li>`).join('')}</ul></details>
  <details${longOpen?' open':''} data-long><summary><b>Every movement, from the Stone Age on</b></summary><ul class="story">${EARLY.map(([wn,t,why,how,r])=>`<li><b>${wn}: ${t}.</b> ${why} <i>${how}.</i> ${r.map(cite).join('')}</li>`).join('')}${W.map(w=>`<li><b>${w[7]}: ${w[6]}.</b> ${w[8]} ${w[9].map(cite).join('')}</li>`).join('')}</ul></details>
  <p class="note"><b style="color:var(--ink)">— Arrived</b> &nbsp; <b style="color:#c2480f">- - Left</b><br>People per year moving between Taipei City and the rest of Taiwan${near?`. In ${near[0]}, ${fmt(near[1])} arrived${near[2]?' and '+fmt(near[2])+' left':''}`:''}.</p>
  ${chart(year)}
  <p class="note">Arrivals from 1968, departures from 2011: the yearbook table used here has no usable departures before then. Points are about five years apart until 2015. Moves within the city and to or from other countries are left out. ${cite('yb')}</p>
  <h3>Where from, and where to</h3><p class="note">February 2025 to January 2026 ${cite('ris')}</p>
  <div>${btn(city==='tp','data-mc="tp"','Taipei City')}${btn(city==='nt','data-mc="nt"','New Taipei')}</div>
  <table style="width:100%;border-collapse:collapse;font-size:14px;margin-top:6px"><thead><tr><th style="text-align:left">Place</th><th style="text-align:right">Came from</th><th style="text-align:right">Went to</th><th style="text-align:right">Net</th></tr></thead><tbody>${rows.slice(0,all?99:7).map(([n,[a,b]])=>`<tr style="border-top:1px solid var(--line)"><td style="padding:3px 0">${n}<div style="height:4px;width:${(a+b)/max*100}%;background:#c2480f"></div></td><td style="text-align:right">${fmt(a)}</td><td style="text-align:right">${fmt(b)}</td><td style="text-align:right">${a>=b?'+':'−'}${fmt(Math.abs(a-b))}</td></tr>`).join('')}</tbody></table>
  <p>${btn(all,'data-mall="1"',all?'Show fewer':'Show all places')}</p>`;
}
let last,longOpen=false,ruleOpen=false;
document.addEventListener('toggle',e=>{if(e.target.matches&&e.target.matches('[data-rule]'))ruleOpen=e.target.open},true);
document.addEventListener('toggle',e=>{if(e.target.matches&&e.target.matches('[data-long]'))longOpen=e.target.open},true);
document.addEventListener('click',e=>{const a=e.target.closest('[data-mc]'),b=e.target.closest('[data-mall]');if(!a&&!b)return;if(a)city=a.dataset.mc;else all=!all;document.getElementById('pext').innerHTML=panel(...last)});
return{D,EARLY,RULE,W,draw,cards,panel:(api,cite)=>(last=[api,cite],panel(api,cite))};
})();
