from PIL import Image,ImageDraw,ImageFont
CR=(247,240,226);ES=(56,47,45);NA=(227,82,5)
BOLD='/home/claude/prenzao-marca/tipografia/fuentes/Prenzao-Bold.otf'
cols=[('Bold',BOLD),('Kit (actual)','R_t100.otf'),('A: Bold k=1','RB_k1.otf'),('B: Bold k=0.5','RB_k05.otf'),('C: kit suave','R_t035.otf'),('Ovalo (no)','R_t000.otf')]
W=2400;H=1300;im=Image.new('RGB',(W,H),CR);d=ImageDraw.Draw(im)
lab=ImageFont.truetype(BOLD,36)
for i,(n,p) in enumerate(cols):
    x=40+i*395;f=ImageFont.truetype(p,520)
    d.text((x,30),n,font=lab,fill=NA)
    d.text((x,60),'O',font=f,fill=ES)
    d.text((x+20,640),'o',font=f,fill=ES)
im.save('hoja_zoom.png')
