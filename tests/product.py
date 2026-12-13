from PIL import Image,ImageDraw,ImageFont
im=Image.new('RGBA',(840,1080))
d=ImageDraw.Draw(im)
for i in range(24,0,-1):
 d.rounded_rectangle((66,18+i,798+i//2,1010+i),radius=32,fill=('#babcc5' if i%3 else '#8583a0'))
d.rounded_rectangle((64,18,798,1010),radius=32,fill='#183df0')
d.ellipse((219,248,739,768),fill='#ffdf31')
for i in range(19):
 y=64+i*49
 d.ellipse((88,y-4,120,y+28),fill='#07142a')
 d.rounded_rectangle((16,y,107,y+21),radius=10,fill='#13131c')
 d.line((26,y+5,98,y+5),fill='#646579',width=3)
font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
for x,y,size,txt in [(148,68,81,'TITIK'),(148,886,35,'CATATAN     /     01')]:
 d.text((x,y),txt,font=ImageFont.truetype(font,size),fill='white')
im.save('public/products/titik.png')
