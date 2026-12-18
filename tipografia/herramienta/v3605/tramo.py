"""Reemplaza un tramo de contorno entre dos puntos por curvas nuevas. Uso: tramo.py IN_OTF IN_TTF OUT_DIR SPEC.json
SPEC: [{glifo, desde:[x,y], hasta:[x,y], curvas:[[[x,y],[x,y],[x,y]],...]}]  (la última curva debe terminar en 'hasta')"""
import sys,os,json
from fontTools.ttLib import TTFont
from fontTools.pens.recordingPen import RecordingPen
from fontTools.pens.t2CharStringPen import T2CharStringPen
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.pens.cu2quPen import Cu2QuPen
io,it,out,sp=sys.argv[1:5]; spec=json.load(open(sp))
O=TTFont(io); T=TTFont(it); gs=O.getGlyphSet()
top=O['CFF '].cff.topDictIndex[0]
for s in spec:
    gn=s['glifo']; rp=RecordingPen(); gs[gn].draw(rp); v=rp.value
    f=lambda p:[i for i,(op,a) in enumerate(v) if a and tuple(round(c) for c in a[-1])==tuple(p)]
    i0=f(s['desde']); i1=f(s['hasta']); assert len(i0)==1 and len(i1)==1,(gn,i0,i1)
    i0,i1=i0[0],i1[0]; assert i0<i1
    nuevo=[('curveTo',[tuple(p) for p in c]) for c in s['curvas']]
    assert tuple(s['curvas'][-1][-1])==tuple(s['hasta'])
    v2=v[:i0+1]+nuevo+v[i1+1:]
    fin=RecordingPen()
    for op,a in v2: getattr(fin,op)(*[(round(p[0]),round(p[1])) for p in a])
    adv=O['hmtx'][gn][0]
    pen=T2CharStringPen(adv,None); fin.replay(pen)
    top.CharStrings[gn]=pen.getCharString(private=top.Private,globalSubrs=O['CFF '].cff.GlobalSubrs)
    tp=TTGlyphPen(None); fin.replay(Cu2QuPen(tp,0.5,reverse_direction=True))
    g=tp.glyph(); T['glyf'][gn]=g; g.recalcBounds(T['glyf']); T['hmtx'][gn]=(adv,g.xMin)
    O['hmtx'][gn]=(adv,round(min(p[0] for op,a in v2 for p in a)))
os.makedirs(out,exist_ok=True)
O.save(os.path.join(out,os.path.basename(io))); T.save(os.path.join(out,os.path.basename(it)))
