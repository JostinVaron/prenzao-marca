"""Hoja de kerning: mismas palabras con la fuente oficial (antes) y la propuesta (después), en 3 tamaños.
Uso: python3 hoja_kerning2.py OFICIAL.otf PROPUESTA.otf SALIDA.png"""
import sys
from PIL import Image,ImageDraw,ImageFont
a,b,sal=sys.argv[1:4]
FS=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',18)
BLOQ=[(110,['Tono Tarde Yoyo','Pan Ventas Lomo']),(56,['hamburguesa salchipapa costilla','Tunal Bonavista Bogotá Pídelo ya']),(24,['perro caliente con papas fritas, gaseosa y jugo natural · domicilios en Ciudad Bolívar · combo de mazorca, chorizo y tocineta'])]
H=60
for sz,ls in BLOQ: H+=2*len(ls)*int(sz*1.3)+50
im=Image.new('RGB',(1900,H+20),'#F7F0E2'); d=ImageDraw.Draw(im); y=20
d.text((20,y),'Kerning de minúsculas: naranja = fuente oficial hoy (sin kerning en minúsculas), café = propuesta pulida con espaciado y kerning',font=FS,fill='#382F2D'); y+=40
for sz,ls in BLOQ:
    fa=ImageFont.truetype(a,sz); fb=ImageFont.truetype(b,sz)
    d.text((20,y),f'{sz} px',font=FS,fill='#382F2D'); y+=26
    for l in ls:
        d.text((20,y),l,font=fa,fill='#E35205'); y+=int(sz*1.3)
        d.text((20,y),l,font=fb,fill='#382F2D'); y+=int(sz*1.3)
    y+=24
im.crop((0,0,1900,y+10)).save(sal); print(im.size)
