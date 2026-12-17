import sys,numpy as np
sys.path.insert(0,'/tmp/r34w/h')
from texto import Pintor
from PIL import Image,ImageDraw,ImageFont
CREMA=(247,240,226); ESP=(56,47,45); NAR=(227,82,5)
A=Pintor('/tmp/r34w/out/Prenzao-Regular-v3401.otf'); B=Pintor('/tmp/r34w/out/v3401_minus14.otf')
F=ImageFont.truetype('/home/claude/prenzao-marca/tipografia/fuentes/Prenzao-Bold.otf',30)
textos=['hamburguesa doble con papas','minimo nonono illumina','Pide tu burrito por Prenzao','salchipapa con queso y tocineta']
filas=[]
for t in textos:
    for lab,p,col in (('A  +21',A,NAR),('B  +14',B,ESP)):
        a=p.linea(t,S=0.075); h,w=a.shape[:2]
        im=Image.new('RGB',(w+190,h),CREMA); im.paste(Image.fromarray(a),(190,0))
        ImageDraw.Draw(im).text((15,h//2-18),lab,font=F,fill=col); filas.append(np.array(im))
    filas.append(np.full((22,10,3),CREMA,np.uint8))
W=max(f.shape[1] for f in filas); H=sum(f.shape[0] for f in filas)
out=np.zeros((H,W,3),np.uint8); out[:]=CREMA; y=0
for f in filas: out[y:y+f.shape[0],:f.shape[1]]=f; y+=f.shape[0]
Image.fromarray(out).save(sys.argv[1])
