import os; HERE=os.path.dirname(os.path.abspath(__file__))
from PIL import Image,ImageDraw,ImageFont
f=lambda s,w:(lambda x:(x.set_variation_by_axes([w]),x)[1])(ImageFont.truetype('fonts/RobotoMono.ttf',s))
c=[('monolith_small','SMALL','64 x 131 mm'),('monolith','LARGE','78 x 163 mm'),('monolith_big','EXTRA LARGE','83.5 x 171 mm')]; W,H=700,800
im=Image.new('RGB',(3*W,2*H+130),(24,25,27)); d=ImageDraw.Draw(im)
for i,(n,t,u) in enumerate(c):
    d.text((i*W+30,20),t,font=f(44,600),fill=(240,240,240)); d.text((i*W+30,78),u,font=f(28,400),fill=(170,172,176))
    for j,v in enumerate(('size','sizeb')): im.paste(Image.open(f'out/{n}_{v}.png').convert('RGB').crop((100,130,800,930)),(i*W,130+j*H))
    if i: d.line([(i*W,0),(i*W,2*H+130)],fill=(24,25,27),width=6)
im.save(HERE+'/out/phone_sizes.png')
