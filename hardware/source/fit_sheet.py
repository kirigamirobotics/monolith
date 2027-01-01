from PIL import Image,ImageDraw,ImageFont
import json
f=lambda s,w:(lambda x:(x.set_variation_by_axes([w]),x)[1])(ImageFont.truetype('fonts/RobotoMono.ttf',s))
W,H,T,Cp=1200,900,84,190; BG=(24,25,27); im=Image.new('RGB',(2*W,2*(T+H+Cp)),BG); d=ImageDraw.Draw(im)
PAN=[('hand','FINGERS',['Before: the fingers could not be put onto the motor.','Now: they slide over it from below. A hub on the','shaft and three screws lock them.'],
      dict(motor=('Motor shaft',-150,-70),fingers=('Fingers',-190,30),hub=('Hub',40,-110),screws=('3 screws',40,90))),
     ('cap','JOINT CAPS',['Before: nothing held the eight round caps.','Now: they are soft. A hollow stub on the back','snaps into the hole in the bracket.'],
      dict(cap=('Cap, turned over',-60,150),hole=('Hole it snaps into',-420,60),on=('A cap in place',-330,-60))),
     ('heel','HEEL ROLLERS (foot upside down)',['Before: the axle pin could slide out of the foot.','Now: the axle is a long screw with plastic all round','it, put in from the inner side of the foot.'],
      dict(roller=('Roller',60,-90),pin=('Screw = axle',-60,130),hole=('Goes in here',-330,-150))),
     ('batt','BATTERY',['Before: the battery could slide about a centimetre.','Now: rails, ribs and stops in the bay, two fins on','the door and posts above hold it in place.'],
      dict(batt=('Battery',120,-150),door=('Door with two fins',-380,110),bay=('Rails, ribs, stops',-330,-170)))]
for i,(k,title,cap,lab) in enumerate(PAN):
    ox,oy=(i%2)*W,(i//2)*(T+H+Cp); a=Image.open(f'out/fix_{k}.png').convert('RGB').resize((W,H)); im.paste(a,(ox,oy+T)); p=json.load(open(f'fix_{k}.json'))
    d.text((ox+36,oy+20),title,font=f(40,600),fill=(240,240,240))
    for key,(t,dx,dy) in lab.items():
        x=ox+p[key][0]*W; y=oy+T+(1-p[key][1])*H; x2,y2=x+dx,y+dy; w=f(28,600).getlength(t); xx=min(max(ox+14,x2-(0 if dx>0 else w)),ox+W-w-14)
        d.line([(x,y),(x2,y2)],fill=(18,18,20),width=3); d.ellipse((x-6,y-6,x+6,y+6),fill=(18,18,20)); d.rectangle((xx-10,y2-20,xx+w+10,y2+20),fill=BG); d.text((xx,y2-18),t,font=f(28,600),fill=(255,255,255))
    for j,l in enumerate(cap): d.text((ox+36,oy+T+H+22+j*46),l,font=f(30,600 if l.startswith('Before') else 400),fill=(255,168,80) if l.startswith('Before') else (225,227,230))
    if i%2: d.line([(ox,oy),(ox,oy+T+H+Cp)],fill=BG,width=8)
im=im.resize((1800,1761)); im.save('out/fit_check.png'); print(im.size)
