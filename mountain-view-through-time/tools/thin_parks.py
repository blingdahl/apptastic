# Flesh out park cards with size, address and facilities from the Mountain View Voice resource guide (2023).
import json
INFO={
'Del Medio Park':('0.35','380 Del Medio Avenue','a mini-park with sand play, picnic tables and a walking path'),
'Klein Park':('1','Ortega Avenue and California Street','basketball, a playground and a picnic area'),
'Devonshire Park':('0.65','62 Devonshire Avenue','play equipment, swings, an arbor and picnic tables'),
'Landels Park':('10','Dana Street and Calderon Avenue','basketball, soccer, football, softball, volleyball, a playground, picnic area and trail access'),
'Bubb Park':('9','Barbara Avenue and Montalto Drive','basketball, volleyball, softball, a sports field, playground, horseshoes, restrooms and picnic area'),
'Magnolia Park':('1.1','Magnolia Lane and Whisman Station Drive','a playground, picnic area and fountain'),
'Castro Park':('5.5','Toft and Latham streets','basketball, volleyball, a playground and picnic area'),
'Eagle Park':('6','650 Franklin Street','a playground, swimming pool, picnic area and restrooms'),
'Mariposa Park':('0.6','305 Mariposa Avenue','a playground, picnic area and water and sand play'),
'Evandale Park':('','Evandale Avenue and Piazza Drive','a playground and picnic tables'),
'Charleston Park':('7','Charleston Road and Shoreline Boulevard','a large lawn, views and restrooms'),
'McKelvey Park':('','Miramonte Avenue and Park Drive','baseball and softball fields and restrooms'),
'Fairmont Park':('','476 Fairmont Avenue','an open lawn, picnic tables and a playground'),
'Mercy-Bush Park':('0.6','513 Bush Street','play and picnic areas'),
'Chetwood Park':('0.92','Pacific and Whisman Station drives','a picnic area'),
'Gemello Park':('0.5','Marich Way and Solana Court','a playground and picnic area'),
'Cooper Park':('11','Chesley Avenue and Yorkton Drive','basketball, tennis, softball, a sports field, playground, picnic area and restrooms'),
'Heritage Park':('1.2','771 North Rengstorff Avenue','the historic Immigrant House, an old windmill, native beehives and a demonstration garden'),
'Monta Loma Park':('7','460 Thompson Avenue','baseball, basketball, a playground, picnic area and restrooms'),
'Creekside Park':('0.78','Easy Street and Gladys Avenue','a playground, picnic area and trail access'),
'Mora Park':('','Ortega Avenue and Mora Place','fitness equipment, an open lawn and a public art bench'),
'Crittenden School Park':('11.24','1701 Rock Street','softball, soccer, basketball and restrooms'),
'Pioneer Park':('5','1146 Church Street, behind City Hall','lawns, oak trees, paths, benches and a rock garden'),
'Cuesta Park':('25','615 Cuesta Drive','barbecues, picnic areas, bocce, tennis, volleyball, horseshoes, a playground and restrooms'),
'Amy Imai School Park':('5.1','253 Martens Avenue','a playground, baseball and soccer'),
'Pyramid Park':('','Infinity Way and Pyramid Way','a basketball court, dog park, fitness equipment, picnic tables, playground and public art'),
'Dana Park':('0.3','Dana and Oak streets','a play area'),
'Jackson Park':('0.84','Jackson Street and Stierlin Road','a playground and picnic area'),
'Rengstorff Park':('23','201 South Rengstorff Avenue','ball fields, tennis, swimming, a skate park, playground, barbecues, restrooms and a community center'),
'Rex-Manor Park':('1','Farley Street and Central Expressway','a playground and picnic area'),
'San Veron Park':('2.08','San Veron Avenue and Middlefield Road','basketball, volleyball, a playground and picnic area'),
'Schaefer Park':('2','914 Mountain View Avenue','a playground and walking path'),
'Sierra Vista Park':('0.8','Sierra Vista Avenue and Plymouth Street','a playground and picnic area'),
'Springer School Park':('3.25','1120 Rose Avenue','soccer and a playground'),
'Stevenson Park':('12','750 San Pierre Way','basketball, soccer, football, softball, tennis, a playground, picnic area and restrooms'),
'Sylvan Park':('9','Sylvan Avenue and Devoto Street','tennis, horseshoes, a playground, barbecues, picnic area and restrooms'),
'Thaddeus Park':('0.68','2395 Middlefield Road','a playground and picnic area'),
'Varsity Park':('0.45','Jefferson Drive and Duke Way','basketball, a playground and picnic area'),
'Whisman School Park':('','Easy Street and Middlefield Road',''),
'Wyandotte Park':('','2254 Wyandotte Street','fitness equipment, an open lawn, picnic tables, a playground and public art'),
}
P=json.load(open('site/places.json'));done=set()
for p in P:
    if p[0]!='park' or p[1] not in INFO or 'The city guide' in p[5]: continue
    size,addr,has=INFO[p[1]]
    t='The city guide of 2023 lists it'+(f' as {size} acre'+('' if float(size)<=1 else 's') if size else '')+f' at {addr}'+(f', with {has}' if has else '')+'.'
    base=p[5]
    if base.startswith('Today’s park, from OpenStreetMap.'):
        base='No opening date was found, and no survey sheet used here labels it, so it is shown only in the 2020s.'
    p[5]=base+' '+t;done.add(p[1])
    if 'mvvguide' not in p[7]: p[7]=p[7]+['mvvguide']
json.dump(P,open('site/places.json','w'),separators=(',',':'),ensure_ascii=False)
s=open('site/index.html').read()
if "'mvvguide'" not in s and '"mvvguide"' not in s:
    s=s.replace('const SRC=[\n','const SRC=[\n'+json.dumps(['mvvguide','Info Mountain View 2023–24, resource guide (Mountain View Voice)','https://www.mv-voice.com/wp-content/uploads/2024/06/2023_09_15.info_.mv_.section1.pdf','Park sizes, addresses and facilities.'],ensure_ascii=False)+',\n',1)
    open('site/index.html','w').write(s)
print('parks filled',len(done),'unmatched',sorted(set(INFO)-done))
