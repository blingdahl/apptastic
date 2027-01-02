// The old maps offered in "Survey map" view, period by period, best first.
// USGS survey maps are shown live, tile by tile, from the Esri service that holds the USGS scans, at full detail.
// Aerial photos come from USDA (via the California Department of Fish and Wildlife's server) and from USGS.
// All are public domain. The seven saved sheets (survey-*.webp) stay as choices that work offline.
// Each map has its own entry in MAP_SRC, so its holder and licence show on the map and in the Sources tab.
const MAPS=(()=>{
const TOPO='https://historical1.arcgis.com/arcgis/rest/services/USA_Historical_Topographic_Maps/ImageServer/exportImage?bbox={bbox}&bboxSR=3857&imageSR=3857&size=256,256&format=png32&transparent=true&f=image&mosaicRule=',
  topo=ids=>TOPO+encodeURIComponent(JSON.stringify({mosaicMethod:'esriMosaicLockRaster',lockRasterIds:ids})),
  naip=y=>`https://gis.wildlife.ca.gov/images/rest/services/Base_Remote_Sensing/NAIP_${y}/ImageServer/exportImage?bbox={bbox}&bboxSR=3857&imageSR=3857&size=256,256&format=jpg&f=image`,
  TNM=s=>`https://basemap.nationalmap.gov/arcgis/rest/services/${s}/MapServer/tile/{z}/{y}/{x}`;
const US={by:'U.S. Geological Survey',lic:'Public domain',host:'Esri’s historical topographic map service',max:17},
  AE={by:'USDA Farm Service Agency, National Agriculture Imagery Program',lic:'Public domain',host:'California Department of Fish and Wildlife',max:18},
  TN={by:'U.S. Geological Survey, The National Map',lic:'Public domain',host:'USGS The National Map',max:16},
  SV={by:'U.S. Geological Survey',lic:'Public domain. Joined and resized for this app'};
const m=(base,o)=>Object.assign({},base,o);
const list={
  u1897:m(US,{y:'1897',n:'USGS survey map: Palo Alto, first edition',url:topo([40541]),max:16,shift:[26,-32],r:['u1897','usgspd']}),
  u1899:m(US,{y:'1899',n:'USGS survey map: Palo Alto, full detail',url:topo([40539]),max:16,shift:[26,-32],r:['u1899','usgspd']}),
  u1943:m(US,{y:'1943',n:'USGS survey map: Palo Alto, full detail',url:topo([40529]),max:16,r:['u1943','usgspd']}),
  u1948:m(US,{y:'1948',n:'USGS survey map: Palo Alto, 1:62,500',url:topo([40528]),max:16,r:['u1948','usgspd']}),
  u1953:m(US,{y:'1953',n:'USGS survey maps: Mountain View and Cupertino, full detail',url:topo([34052,30180,34596,33655]),r:['u1953','usgspd']}),
  u1959:m(US,{y:'1959',n:'USGS survey map: Mountain View, 1953 reprinted 1959',url:topo([34051,30180,34596,33655]),r:['u1959','usgspd']}),
  u1961:m(US,{y:'1961',n:'USGS survey maps: Mountain View and Cupertino, full detail',url:topo([34049,30179,34595,33653]),r:['u1961','usgspd']}),
  u1961b:m(US,{y:'1961',n:'USGS survey map: Palo Alto, 1:62,500, the whole area on one sheet',url:topo([40527]),max:16,r:['u1961b','usgspd']}),
  u1973:m(US,{y:'1973',n:'USGS survey maps: 1961 revised 1973, full detail',url:topo([34047,30175,34592,33651]),r:['u1973','usgspd']}),
  u1981:m(US,{y:'1981',n:'USGS survey maps: Mountain View and Cupertino, full detail',url:topo([34046,30173,34592,33649]),r:['u1981','usgspd']}),
  u1982:m(US,{y:'1982',n:'USGS map: Palo Alto, 1:100,000, the wider area',url:topo([41531]),max:15,r:['u1982','usgspd']}),
  u1991:m(US,{y:'1991',n:'USGS survey maps: Mountain View and Cupertino, full detail',url:topo([34044,30171,34590,33648]),r:['u1991','usgspd']}),
  u1997:m(US,{y:'1997',n:'USGS survey map: Mountain View, last printed edition',url:topo([34043,30171,34589,33648]),r:['u1997','usgspd']}),
  a2005:m(AE,{y:'2005',n:'Aerial photos (NAIP)',url:naip(2005),r:['naip2005','naippd']}),
  a2009:m(AE,{y:'2009',n:'Aerial photos (NAIP)',url:naip(2009),r:['naip2009','naippd']}),
  a2010:m(AE,{y:'2010',n:'Aerial photos (NAIP)',url:naip(2010),r:['naip2010','naippd']}),
  a2012:m(AE,{y:'2012',n:'Aerial photos (NAIP)',url:naip(2012),r:['naip2012','naippd']}),
  a2014:m(AE,{y:'2014',n:'Aerial photos (NAIP)',url:naip(2014),r:['naip2014','naippd']}),
  a2016:m(AE,{y:'2016',n:'Aerial photos (NAIP)',url:naip(2016),r:['naip2016','naippd']}),
  a2018:m(AE,{y:'2018',n:'Aerial photos (NAIP)',url:naip(2018),r:['naip2018','naippd']}),
  photo:m(TN,{y:'Today',n:'Aerial photos, The National Map',url:TNM('USGSImageryOnly'),r:['tnmphoto','tnmterms']}),
  topo:m(TN,{y:'Today',n:'USGS topographic map, The National Map',url:TNM('USGSTopo'),r:['tnmtopo','tnmterms']}),
};
for(const k in list)if(list[k].host===US.host)list[k].r.push('esrihist');
for(const y of[1899,1943,1953,1961,1973,1981,1991])list['s'+y]=m(SV,{y:String(y),n:'Saved copy of the survey map, works offline',img:`survey-${y}.webp`,s:y,r:['u'+y]});
const early=['u1899','s1899','u1897'];
const by=[early,early,early,early,['u1899','u1897','s1899'],early,early,early,
  ['u1943','s1943','u1899','s1899'],
  ['u1943','s1943','u1948'],
  ['u1953','s1953','u1959','u1948'],
  ['u1961','s1961','u1961b'],
  ['u1973','s1973'],
  ['u1981','s1981','u1982'],
  ['u1991','s1991','u1997'],
  ['u1997','a2005','a2009','s1991'],
  ['a2010','a2012','a2014','a2016','a2018'],
  ['photo','topo','a2018','s1991']];
return{list,by,frame:[-122.120503,37.44205,16900],
  intro:'Each period offers the best old maps found for it, first choice first. The USGS survey maps are shown at full detail straight from the service that holds the scans, and the aerial photos from the agencies that serve them, so they need a connection. The saved copies work offline. Everything here is public domain.'};
})();
const TOPOVIEW=id=>`https://historical1.arcgis.com/arcgis/rest/services/USA_Historical_Topographic_Maps/ImageServer/exportImage?bbox=-13594892.8,4492629.2,-13584874.1,4496973.0&bboxSR=102100&imageSR=102100&size=1900,824&format=jpg&f=image&mosaicRule=%7B%22mosaicMethod%22%3A%22esriMosaicLockRaster%22%2C%22lockRasterIds%22%3A%5B${id}%5D%7D`,
  CDFW='https://gis.wildlife.ca.gov/images/rest/services/Base_Remote_Sensing/';
const MAP_SRC=[
['usgspd','Are USGS topographic maps copyrighted? (USGS)','https://www.usgs.gov/faqs/are-us-topo-maps-copyrighted','All USGS topographic maps, old ones included, are public domain. USGS asks to be credited as the source.'],
['esrihist','USGS historical topographic maps in ArcGIS Online (Esri)','https://www.esri.com/arcgis-blog/products/imagery/imagery/usgs-historical-topographic-maps-in-arcgis-online-and-arcmap','The service that serves the USGS scans, free to the public. Credit: Historical Topographic Map Collection courtesy of the U.S. Geological Survey, Esri.'],
['u1897','USGS survey map: Palo Alto, 1897',TOPOVIEW(40541),'1:62,500. The first edition, two years before the 1899 sheet. The scan sits exactly where the 1899 one does, so it gets the same shift of about 180 m to line up.'],
['u1948','USGS survey map: Palo Alto, 1948, printed 1956',TOPOVIEW(40528),'1:62,500. The last 15-minute edition before the 1953 sheets. Its line-up with the other sheets was not checked here.'],
['u1959','USGS survey map: Mountain View, 1953, printed 1959',TOPOVIEW(34051),'1:24,000.'],
['u1961b','USGS survey map: Palo Alto, 1961, 1:62,500',TOPOVIEW(40527),'Less detail than the 1:24,000 sheets, but covers the whole area on one sheet.'],
['u1982','USGS map: Palo Alto, 1:100,000, 1982',TOPOVIEW(41531),'Metric map of the wider area.'],
['u1997','USGS survey map: Mountain View, 1997',TOPOVIEW(34043),'1:24,000. The last printed edition of the Mountain View sheet.'],
['naippd','National Agriculture Imagery Program (Wikipedia)','https://en.wikipedia.org/wiki/National_Agriculture_Imagery_Program','USDA summer aerial photos of farm states, public domain for photos taken through 2019.'],
...[2005,2009,2010,2012,2014,2016,2018].map(y=>['naip'+y,`NAIP aerial photos of California, ${y} (USDA, served by the California Department of Fish and Wildlife)`,CDFW+`NAIP_${y}/ImageServer`,'About 1 metre per pixel or finer.']),
['tnmterms','Terms of use for The National Map (USGS)','https://www.usgs.gov/faqs/what-are-terms-uselicensing-map-services-and-data-national-map','Free and public domain, with no restrictions. USGS asks for credit.'],
['tnmphoto','USGS Imagery Only base map (The National Map)','https://basemap.nationalmap.gov/arcgis/rest/services/USGSImageryOnly/MapServer','Recent USDA and USGS aerial photos.'],
['tnmtopo','USGS Topo base map (The National Map)','https://basemap.nationalmap.gov/arcgis/rest/services/USGSTopo/MapServer','Today’s USGS topographic map.']];
