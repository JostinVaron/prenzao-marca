"""Borrador: cierra las muescas de mayúsculas Regular hacia el blanco de Bold.
Corta en el centro de cada muesca (medida en una fila) y corre a la izquierda todo lo que queda a la derecha.
Uso: muescas.py REG_OTF BOLD_TTF REG_TTF SALIDA_OTF FRACCION (1 = mismo blanco que Bold, 0.5 = mitad del camino)"""
import sys; sys.path.insert(0,'/tmp/r42')
from geo import Font
from shapely.geometry import LineString
from fontTools.ttLib import TTFont
from fontTools.pens.recordingPen import RecordingPen
from fontTools.pens.t2CharStringPen import T2CharStringPen
ro,bt,rt,out,fr=sys.argv[1:6]; fr=float(fr)
B=Font(bt); R=Font(rt)
FILAS={'H':[620,80],'M':[80],'N':[620],'U':[620],'K':[620],'X':[620],'Y':[620]}
def huecos(F,ch,y):
    s=F.shape(F.cm[ord(ch)]); i=s.intersection(LineString([(-100,y),(2000,y)]))
    seg=sorted([g.bounds for g in getattr(i,'geoms',[i])],key=lambda b:b[0])
    return [(seg[k][2],seg[k+1][0]) for k in range(len(seg)-1)]
f=TTFont(ro); gs=f.getGlyphSet(); top=f['CFF '].cff.topDictIndex[0]
for ch,ys in FILAS.items():
    cortes={}
    for y in ys:
        hr=huecos(R,ch,y); hb=huecos(B,ch,y)
        if len(hr)!=len(hb): print('salto',ch,y,len(hr),len(hb)); continue
        for (a,b),(c,d) in zip(hr,hb):
            cx=round((a+b)/2); delta=((b-a)-(d-c))*fr
            if delta>0: cortes[cx]=max(cortes.get(cx,0),delta)
    cs=sorted(cortes.items())
    def T(p):
        x,y=p; dx=sum(dl for cx,dl in cs if x>cx); return (x-dx,y)
    g=f.getBestCmap()[ord(ch)]; rp=RecordingPen(); gs[g].draw(rp)
    adv=round(gs[g].width-sum(dl for _,dl in cs))
    pen=T2CharStringPen(adv,None)
    for op,args in rp.value: getattr(pen,op)(*[T(a) for a in args])
    top.CharStrings[g]=pen.getCharString(private=top.Private,globalSubrs=f['CFF '].cff.GlobalSubrs)
    f['hmtx'][g]=(adv,f['hmtx'][g][1])
    print(ch,'cortes',[(c,round(d)) for c,d in cs],'avance',gs[g].width,'->',adv)
f.save(out)
