import os; HERE=os.path.dirname(os.path.abspath(__file__))
from PIL import Image,ImageDraw,ImageFont
import json
f=lambda s,w:(lambda x:(x.set_variation_by_axes([w]),x)[1])(ImageFont.truetype('fonts/RobotoMono.ttf',s))
a=Image.open('out/wheel_open.png').convert('RGB'); b=Image.open('out/wheel_closed.png').convert('RGB'); k=1700/a.width; a=a.resize((1700,900)); b=b.resize((1100,900)); p=json.load(open('wheel.json')); X=lambda q:(q[0]*1700,(1-q[1])*900+70)
im=Image.new('RGB',(1700,1640),(24,25,27)); d=ImageDraw.Draw(im); im.paste(a,(0,70)); d.rectangle((0,860,1700,1640),fill=(24,25,27)); d.text((40,14),'REAR WHEEL, PULLED APART',font=f(36,600),fill=(240,240,240))
(x0,y0),(x1,y1)=map(X,p['axis']); n=60
for i in range(n):
    if i%2==0: d.line([(x0+(x1-x0)*i/n,y0+(y1-y0)*i/n),(x0+(x1-x0)*(i+.9)/n,y0+(y1-y0)*(i+.9)/n)],fill=(255,150,50),width=3)
for key,num,t,yy in (('motor','1','Motor',260),('plate','2','Shaft plate',200),('disc','3','Disc',260),('screws','4','Screws',200),('tyre','5','Tyre',260),('cover','6','Cover',320)):
    x,y=X(p[key]); y2=yy; d.line([(x,y),(x,y2)],fill=(20,20,22),width=3); d.ellipse((x-6,y-6,x+6,y+6),fill=(20,20,22)); w=f(26,600).getlength(num+' '+t); xx=min(max(12,x-w/2-(45 if key=='motor' else 0)),1690-w); d.rectangle((xx-10,y2-38,xx+w+10,y2),fill=(24,25,27)); d.text((xx,y2-36),num+' '+t,font=f(26,600),fill=(255,255,255))
d.text((40,900),'ASSEMBLED',font=f(36,600),fill=(240,240,240)); im.paste(b.crop((60,180,1010,830)).resize((950,650)),(0,960))
S=[('1','The motor is screwed to the foot.'),('2','Its metal shaft plate sticks out.'),('3','The wheel disc sits on that plate.'),('4','Four screws fix the disc to it.'),('5','The tyre stretches over the disc. A','rib inside locks into a groove.'),('6','The cover snaps in and hides the','screws. Hook it out by the holes.')]; y=985
for s in S:
    d.text((990,y),s[0],font=f(30,600),fill=(255,168,80))
    for l in s[1:]: d.text((1030,y),l,font=f(27,400),fill=(225,227,230)); y+=40
    y+=46
im.save(HERE+'/out/rear_wheel.png')
