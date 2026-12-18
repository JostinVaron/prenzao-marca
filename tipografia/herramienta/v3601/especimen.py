import sys
from PIL import Image, ImageDraw, ImageFont
D='/tmp/r36/final/'
lineas=["PRENZAO  Crème brûlée  À la carte  Ça va","Hamburguesa doble $18.900  Perro caliente $9.500",
"Cra 12 #34-56  50 % - 20:30  m²  ½ Libra  £12","AVATAR  TOYOTA  LT  PA  WA  Te  Yo  Vá  Tí",
"Añadir piña, jalapeños y cebolla. ¿Domicilio? ¡Sí!","ODQ abdgopq  @ ¼ ¾ ‰ ± × − ≠ ≤ ≥ § ¶ • ¦"]
W,H=1700,1250; im=Image.new('RGB',(W,H),'#F6EFE6'); d=ImageDraw.Draw(im)
y=20
for st in ['Bold','Regular']:
    for sz,feat in [(46,None)]:
        f=ImageFont.truetype(D+'Prenzao-%s.otf'%st,sz,layout_engine=ImageFont.Layout.RAQM)
        for t in lineas:
            d.text((30,y),t,font=f,fill='#382F2D',features=feat); y+=sz+24
    y+=30
# kern off vs on
f=ImageFont.truetype(D+'Prenzao-Bold.otf',64,layout_engine=ImageFont.Layout.RAQM)
d.text((30,y),"AVATAR TO Ty",font=f,fill='#E35205',features=['-kern']); d.text((880,y),"AVATAR TO Ty",font=f,fill='#382F2D')
im.save('/tmp/r36/esp/especimen.png')
# big @ and counters
im2=Image.new('RGB',(1600,420),'white'); d2=ImageDraw.Draw(im2)
for i,st in enumerate(['Bold','Regular']):
    f=ImageFont.truetype(D+'Prenzao-%s.ttf'%st,170,layout_engine=ImageFont.Layout.RAQM)
    d2.text((20,20+i*200),"@ODQabdgopq",font=f,fill='black')
im2.save('/tmp/r36/esp/contadores.png')
