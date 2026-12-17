from PIL import Image,ImageDraw,ImageFont
CR=(247,240,226);ES=(56,47,45);NA=(227,82,5)
BOLD='/home/claude/prenzao-marca/tipografia/fuentes/Prenzao-Bold.otf'
filas=[('Bold v2.201 (referencia)',BOLD),('Kit actual',  'R_t100.otf'),('A  construccion Bold (recomendada)','RB_k1_peq.otf'),
       ('B  construccion Bold, mas recta','RB_k05_peq.otf'),('C  la gota del kit suavizada','R_t035.otf'),('Ovalo (solo referencia: el punto normal que no queremos)','R_t000.otf')]
W=2400;H=200+len(filas)*360
im=Image.new('RGB',(W,H),CR);d=ImageDraw.Draw(im)
lab=ImageFont.truetype(BOLD,34);tit=ImageFont.truetype(BOLD,54)
d.text((60,50),'Prenzao Regular · opciones de gota',font=tit,fill=ES)
d.text((60,120),'Solo cambia la forma de la contraforma. Todo lo demas es la entrega 2 tal cual.',font=lab,fill=NA)
y=200
for n,p in filas:
    f=ImageFont.truetype(p,150);f2=ImageFont.truetype(p,84)
    d.text((60,y),n,font=lab,fill=NA)
    f=ImageFont.truetype(p,130)
    d.text((60,y+40),'ODQ PRA oabdgpq',font=f,fill=ES)
    d.text((60,y+215),'HOno pan  PRENZAO  dogo',font=f2,fill=ES)
    y+=360
    d.line((60,y-12,W-60,y-12),fill=(220,205,180),width=2)
im.save('hoja_gota.png')
# hoja 2: palabras grandes, kit vs recomendada
im=Image.new('RGB',(W,1500),CR);d=ImageDraw.Draw(im)
d.text((60,50),'Palabras · kit actual vs kit actual vs opcion A',font=tit,fill=ES)
y=150
for n,p in (('Kit actual','R_t100.otf'),('Opcion A + gota pequena en A P R','RB_k1_peq.otf'),('Bold v2.201',BOLD)):
    f=ImageFont.truetype(p,118)
    d.text((60,y),n,font=lab,fill=NA)
    d.text((60,y+40),'Hamburguesa doble',font=f,fill=ES)
    d.text((60,y+190),'PAPA PRENSADA BOGOTA',font=f,fill=ES)
    y+=440
im.save('hoja_palabras.png')
