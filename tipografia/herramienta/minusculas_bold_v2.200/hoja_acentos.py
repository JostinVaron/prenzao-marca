import sys
from PIL import Image, ImageDraw, ImageFont
out=sys.argv[1]; filas=list(zip(sys.argv[2::2],sys.argv[3::2]))
ESP='#382F2D'; NAR='#E35205'
W=2600; H=140+len(filas)*560
im=Image.new('RGB',(W,H),'#F7F0E2'); d=ImageDraw.Draw(im)
lab=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',34)
d.text((30,30),'Prenzao Bold · acentos de minúscula · propuesta para auditar (16-dic-2026)',font=lab,fill=ESP)
for k,(nombre,p) in enumerate(filas):
    y=110+k*560; s=260; base=y+80+int(0.7*s)+60
    d.text((30,y),nombre,font=lab,fill=NAR)
    for gy,c in [(0,'#c9bba3'),(-0.46533*s,'#c9bba3'),(-0.7*s,'#c9bba3'),(-0.905*s,'#e0d3bb')]:
        d.line([(30,base+gy),(W-30,base+gy)],fill=c,width=1)
    f=ImageFont.truetype(p,s)
    d.text((30,base),'aá eé ií oó uúü ñ',font=f,fill=ESP,anchor='ls')
    f2=ImageFont.truetype(p,110)
    d.text((30,base+150),'menú del día · sándwich · jamón · pingüino · ÁÉÍÓÚÜ',font=f2,fill=ESP,anchor='ls')
im.save(out)
