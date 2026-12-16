import sys
from PIL import Image, ImageDraw, ImageFont
d=sys.argv[1]; out=sys.argv[2]; sz=int(sys.argv[3]) if len(sys.argv)>3 else 64
F=[('Prenzao-Bold.otf','BOLD'),('Prenzao-Regular.otf','REGULAR'),('PrenzaoSans-Regular.otf','SANS')]
L=["ABCDEFGHIJKLMNÑOPQRSTUVWXYZ","abcdefghijklmnñopqrstuvwxyz","0123456789 $%&@#*+=<>/\\|","áéíóúü ¿?¡!«»‹›()[]{}©®™€¢ºª°…·•_-–—","Sándwich Cubano $18.900 – Prenzao","Hamburguesa doble, papas y gaseosa."]
W=2000; H=len(F)*(len(L)*int(sz*1.35)+40)+20
im=Image.new('RGB',(W,H),'#F7F0E2'); dr=ImageDraw.Draw(im); y=10
for f,lab in F:
    ft=ImageFont.truetype(f'{d}/{f}',sz,layout_engine=ImageFont.Layout.RAQM)
    dr.text((10,y),lab,fill='#E35205',font=ImageFont.truetype('DejaVuSans.ttf',22)); y+=30
    for l in L: dr.text((20,y),l,fill='#382F2D',font=ft); y+=int(sz*1.35)
    y+=10
im.save(out)
