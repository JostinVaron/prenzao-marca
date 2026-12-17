"""Pliego de prueba: Regular v3.400 (otra IA) contra v3.401 (propuesta), con títulos en Prenzao Bold."""
import sys,numpy as np
sys.path.insert(0,'/tmp/r34w/h')
from texto import Pintor
from PIL import Image,ImageDraw,ImageFont
BOLD='/home/claude/prenzao-marca/tipografia/fuentes/Prenzao-Bold.otf'
V34='/tmp/reg3400.h2Eh/Prenzao-Regular_aprobada_v3400.otf'; V341='/tmp/r34w/out/Prenzao-Regular-v3401.otf'
CREMA=(247,240,226); ESP=(56,47,45); NAR=(227,82,5)
A=Pintor(V34); N=Pintor(V341)
def titulo(txt,W,size=34,color=NAR):
    f=ImageFont.truetype(BOLD,size); im=Image.new('RGB',(W,int(size*1.6)),CREMA); ImageDraw.Draw(im).text((20,6),txt,font=f,fill=color); return np.array(im)
def pliego(bloques,ruta,W=1800):
    filas=[]
    for t,txt in bloques:
        filas.append(titulo(t,W,30))
        for lab,P in (('v3.400 de la otra IA',A),('v3.401 propuesta',N)):
            filas.append(titulo(lab,W,20,ESP)); l=P.linea(txt,S=0.075); filas.append(l)
    Wm=max(f.shape[1] for f in filas); H=sum(f.shape[0] for f in filas)
    out=np.zeros((H,Wm,3),np.uint8); out[:]=CREMA; y=0
    for f in filas: out[y:y+f.shape[0],:f.shape[1]]=f; y+=f.shape[0]
    Image.fromarray(out).save(ruta)
pliego([('Minúsculas en texto','hamburguesa doble con papas y salsa de la casa'),
        ('Peso: v x z s y vecinas','vaso extra pizza zona exacta nevera'),
        ('Mayúsculas','PRENZAO COCINA OCULTA TALLER LAVA'),
        ('Cifras y signos','$ 18.900 · 2 x 1 (hoy) ¿pedido? ¡listo! 50 % - 20:30'),
        ('Tildes','Ñame ÁREA ÉXITO ÍNDICE ÓRDENES ÚNICO pingüino canción jamón está aquí'),
        ('Kerning: pares difíciles','AVATAR LTV TOYOTA Pa. Te, Vo Ya ry F. P,')],'/tmp/r34w/pliego_v3401.png')
