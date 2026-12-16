"""Hoja antes/después del pulido. Uso: python3 hoja_antes_despues.py OTF_OFICIAL PULIDO_JSON FUENTE_TITULOS SALIDA.png"""
import sys,json,numpy as np
sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__))); sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from ibo import _contornos
from lib import parse
from fontTools.ttLib import TTFont
from PIL import Image,ImageDraw,ImageFont
otf,pj,ftit,sal=sys.argv[1:5]
a=TTFont(otf);gs=a.getGlyphSet();cm=a.getBestCmap()
P=json.load(open(pj))['glyphs']
def polys_d(d):
    out=[]
    for c in parse(d):
        pts=[c['start']]
        for s in c['segs']:
            if s[0]=='L': pts.append(s[2])
            else:
                p0,p1,p2,p3=s[1:5]
                for t in np.linspace(0,1,30)[1:]:
                    u=1-t; pts.append(tuple(u**3*p0[k]+3*u*u*t*p1[k]+3*u*t*t*p2[k]+t**3*p3[k] for k in (0,1)))
        out.append(pts)
    return out
def etiqueta(ch):
    dv=float(P[ch]['desv']); n=' '.join(P[ch]['notas']) if isinstance(P[ch]['notas'],list) else str(P[ch]['notas'])
    if dv>5: return ch+'  ✱ cambio de forma',True
    if 'simetr' in n and dv<0.3: return ch+'  simetría exacta',False
    if dv>0.3: return ch+'  ajuste fino',False
    return ch+'  igual',False
FILAS=[list('abcdefghi'),list('jklmnopqr'),list('stuvwxyz')+['ñ']]
ESC=0.28; CHh=int(1150*ESC)+70
anchos=[[int(a['hmtx'][cm[ord(c)]][0]*ESC)+40 for c in f] for f in FILAS]
W=max(sum(x) for x in anchos)+40; H=len(FILAS)*CHh+170
im=Image.new('RGB',(W,H),'#F7F0E2'); d=ImageDraw.Draw(im)
ft=ImageFont.truetype(ftit,44); fs=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',17)
d.text((20,15),'Minúsculas Bold: antes y después del pulido',font=ft,fill='#382F2D')
d.text((20,75),'Relleno café = pulida (propuesta).  Línea naranja = como venía del kit.  Líneas grises = 700, x 465.33, 348, 230.67, base 0, −238.67',font=fs,fill='#382F2D')
GU=[700,465.33,348,230.67,0,-238.67]
for r,fila in enumerate(FILAS):
    ox=20
    for ch,cw in zip(fila,anchos[r]):
        oy=120+r*CHh
        def T(x,y): return (ox+15+x*ESC, oy+20+(760-y)*ESC)
        for g in GU: d.line([(ox,T(0,g)[1]),(ox+cw-10,T(0,g)[1])],fill='#D8CFC0',width=1)
        acc=np.zeros((CHh,cw),bool)
        for p in polys_d(P[ch]['d']):
            m=Image.new('1',(cw,CHh),0); ImageDraw.Draw(m).polygon([(T(x,y)[0]-ox,T(x,y)[1]-oy) for x,y in p],fill=1); acc^=np.array(m,bool)
        im.paste(Image.new('RGB',(cw,CHh),'#382F2D'),(ox,oy),Image.fromarray(acc))
        for p in _contornos(gs,cm[ord(ch)]): d.line([T(x,y) for x,y in p]+[T(*p[0])],fill='#E35205',width=2)
        lab,big=etiqueta(ch); d.text((ox+5,oy+CHh-40),lab,font=fs,fill='#E35205' if big else '#382F2D')
        ox+=cw
im.save(sal); print(im.size)
