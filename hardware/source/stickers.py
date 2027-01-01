"""Motor and battery stickers, redrawn after the makers' photos (Waveshare ST3215 / ST3215-HS / SC09, Zeee 2200 mAh)"""
from PIL import Image,ImageDraw,ImageFont
import os; os.makedirs('img',exist_ok=True)
B='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'; R='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
for n,t2 in(('ST3215',(225,205,70)),('ST3215-HS',(225,205,70)),('SC09',(120,200,70))):
    s=Image.new('RGB',(1000,540),(9,9,11)); d=ImageDraw.Draw(s); f=ImageFont.truetype(R,118); w=d.textlength('WAVESHARE',font=f); d.text(((1000-w)/2,55),'WAVESHARE',font=f,fill=t2,stroke_width=2,stroke_fill=t2); d.rectangle((70,250,930,258),fill=(230,230,230))
    f=ImageFont.truetype(B,104 if len(n)<8 else 86); w=d.textlength(n+' ',font=f); w2=d.textlength('Servo',font=f); x=(1000-w-w2)/2; d.text((x,325),n,font=f,fill=(240,240,240)); d.text((x+w,325),'Servo',font=f,fill=t2); s.save(f'img/{n}.png')
