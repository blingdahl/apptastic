import sys,urllib.request,urllib.parse,io
sys.path.insert(0,'wide'); from common import merc
from PIL import Image, ImageChops, ImageStat
IDS={'1899':[40539],'1943':[40529],'1953':[34052,30180,34596,33655],'1961':[34049,30179,34595,33653],'1973':[34047,30175,34592,33651],'1981':[34046,30173,34592,33649],'1991':[34044,30171,34590,33648]}
a=merc(-300,2212); b=merc(1640,-960)
for y,ids in IDS.items():
    if y in('1899','1943'): continue
    q=urllib.parse.urlencode({'bbox':f'{a[0]},{a[1]},{b[0]},{b[1]}','bboxSR':102100,'imageSR':102100,'size':'1940,3172','format':'png','mosaicRule':'{"mosaicMethod":"esriMosaicLockRaster","lockRasterIds":%s}'%ids,'f':'image'})
    data=urllib.request.urlopen('https://historical1.arcgis.com/arcgis/rest/services/USA_Historical_Topographic_Maps/ImageServer/exportImage?'+q,timeout=180).read()
    im=Image.open(io.BytesIO(data)); im.save(f'wide/{y}.png')
    old=Image.open(f'site/survey-{y}.webp').convert('RGB')
    new=im.convert('RGB').crop((300,300,1640,2872))
    c=(200,600,1100,1900)
    d={(dx,dy):ImageStat.Stat(ImageChops.difference(old.crop(c).convert('L'),new.crop((c[0]+dx,c[1]+dy,c[2]+dx,c[3]+dy)).convert('L'))).mean[0] for dx in range(-3,4) for dy in range(-3,4)}
    best=min(d,key=d.get)
    print(y,im.mode,im.size,len(data)//1024,'KB best offset',best,round(d[best],1),'at 0',round(d[(0,0)],1),flush=True)

for y in IDS:
    if y not in('1899','1943'): Image.open(f'wide/{y}.png').convert('RGB').save(f'site/survey-{y}.webp',quality=70,method=5)
print('done')
