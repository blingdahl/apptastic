import colorsys
from PIL import Image
for y in (1943,1953,1961):
    im=Image.open(f'wide/{y}.png').convert('RGB')
    out=Image.new('RGBA',im.size,(0,0,0,0));px=out.load();src=im.load()
    for Y in range(im.height):
        for X in range(im.width):
            r,g,b=src[X,Y];h,l,s=colorsys.rgb_to_hls(r/255,g/255,b/255)
            if 0.028<h<0.105 and s>0.33 and 0.25<l<0.66 and r-b>55 and r-g>25: px[X,Y]=(150,84,30,235)
    out.save(f'wide/elev{y}.png')
    bg=Image.new('RGB',im.size,'white');bg.paste(out,(0,0),out);bg.resize((im.width//3,im.height//3),Image.LANCZOS).save(f'wide/elevv{y}.png')
v=Image.new('RGB',(1940,1058),'white')
for k,y in enumerate((1943,1953,1961)): v.paste(Image.open(f'wide/elevv{y}.png'),(k*647,0))
v.save('wide/elevcmp.png')
