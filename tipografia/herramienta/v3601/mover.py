"""Cambia márgenes sin tocar contornos: traslada el glifo dx unidades enteras y fija el avance.
Uso: python3 -I mover.py ENTRADA SALIDA CAMBIOS_JSON   (CAMBIOS: {glifo:[margen_izq, margen_der]} sobre la caja de tinta)"""
import sys,json
from fontTools.ttLib import TTFont
from fontTools.pens.t2CharStringPen import T2CharStringPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen
src,dst,cj=sys.argv[1:4]; C=json.load(open(cj)); f=TTFont(src); gs=f.getGlyphSet(); hm=f['hmtx']
for g,(l,r) in C.items():
    bp=BoundsPen(gs); gs[g].draw(bp); x0,_,x1,_=bp.bounds
    dx=int(round(l-x0)); adv=int(round(l+(x1-x0)+r))
    if 'CFF ' in f:
        top=f['CFF '].cff.topDictIndex[0]; cs=top.CharStrings
        p=T2CharStringPen(adv,None); gs[g].draw(TransformPen(p,(1,0,0,1,dx,0)))
        cs[g]=p.getCharString(private=top.Private,globalSubrs=f['CFF '].cff.GlobalSubrs)
        hm[g]=(adv,int(round(x0+dx)))
    else:
        gl=f['glyf'][g]; c=gl.coordinates
        for i in range(len(c)): c[i]=(c[i][0]+dx,c[i][1])
        gl.recalcBounds(f['glyf']); hm[g]=(adv,gl.xMin)
    print(g,'dx',dx,'avance',adv)
f['OS/2'].recalcAvgCharWidth(f); f.save(dst)
