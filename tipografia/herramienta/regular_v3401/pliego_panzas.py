import sys,numpy as np
sys.path.insert(0,'/tmp/r34w/h')
from texto import Pintor
from PIL import Image,ImageDraw,ImageFont
A=Pintor('/tmp/r34w/out/v3401_antes_panzas.otf'); N=Pintor('/tmp/r34w/out/Prenzao-Regular-v3401.otf')
F=ImageFont.truetype('/home/claude/prenzao-marca/tipografia/fuentes/Prenzao-Bold.otf',34)
textos=['HBHPHRHDHEH  BPR','PROBAR BARRIO PERRO','BURRITO DE PRENZAO','Pide tu BURRITO por PRENZAO']
filas=[]
for nombre,p,col in (('Antes',A,(56,47,45)),('Ahora',N,(227,82,5))):
    a=p.linea('BPR DEH',S=0.16); h,w=a.shape[:2]
    im=Image.new('RGB',(w+210,h),(247,240,226)); im.paste(Image.fromarray(a),(210,0))
    ImageDraw.Draw(im).text((15,h//2-20),nombre,font=F,fill=col); filas.append(np.array(im))
filas.append(np.full((25,filas[-1].shape[1],3),(247,240,226),np.uint8))
def etiqueta(t,col):
    im=Image.new('RGB',(190,10),(247,240,226)); return t,col
for t in textos:
    for nombre,p,col in (('Antes',A,(56,47,45)),('Ahora',N,(227,82,5))):
        a=p.linea(t,S=0.075); h,w=a.shape[:2]
        im=Image.new('RGB',(w+210,h),(247,240,226)); im.paste(Image.fromarray(a),(210,0))
        ImageDraw.Draw(im).text((15,h//2-20),nombre,font=F,fill=col); filas.append(np.array(im))
    filas.append(np.full((25,filas[-1].shape[1],3),(247,240,226),np.uint8))
W=max(f.shape[1] for f in filas); H=sum(f.shape[0] for f in filas)
out=np.zeros((H,W,3),np.uint8); out[:]=(247,240,226); y=0
for f in filas: out[y:y+f.shape[0],:f.shape[1]]=f; y+=f.shape[0]
Image.fromarray(out).save(sys.argv[1])
