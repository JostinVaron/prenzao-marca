from PIL import Image,ImageDraw,ImageFont
CR=(247,240,226);ES=(56,47,45);NA=(227,82,5);AZ=(150,140,135)
BOLD='/home/claude/prenzao-marca/tipografia/fuentes/Prenzao-Bold.otf';KIT='/tmp/reg2/Prenzao-Regular_kit.otf'
PES=set('BPEFGDRKXNIexk');LIV=set('YCywñ')
W=2400;im=Image.new('RGB',(W,1350),CR);d=ImageDraw.Draw(im)
t=ImageFont.truetype(BOLD,54);l=ImageFont.truetype(BOLD,34)
d.text((60,40),'Regular entrega 2 · peso de cada letra',font=t,fill=ES)
d.text((60,110),'Naranja = pesa de mas (7 % o mas sobre su grupo).  Gris = queda liviana.',font=l,fill=NA)
f=ImageFont.truetype(KIT,120)
def linea(txt,y):
    x=60
    for ch in txt:
        c=NA if ch in PES else AZ if ch in LIV else ES
        d.text((x,y),ch,font=f,fill=c);x+=d.textlength(ch,font=f)
for i,txt in enumerate(['HOBEPHOFGH','HODRKXNHIH','HOYCHOHUVH','nexknoyuwñ','BEFE GRANDE','Yuca frita y empanada']):
    linea(txt,190+i*190)
im.save('hoja_peso.png')
