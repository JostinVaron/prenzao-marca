"""Cambia la punta del palo del medio de la M Regular por un pie redondo con la construcción del pie de Bold (escalado). Uso: pie_m.py IN_OTF IN_TTF OUT_DIR"""
import sys,os
from fontTools.ttLib import TTFont
from fontTools.pens.recordingPen import RecordingPen
from fontTools.pens.t2CharStringPen import T2CharStringPen
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.pens.cu2quPen import Cu2QuPen
io,it,out=sys.argv[1:4]
O=TTFont(io); gs=O.getGlyphSet(); rp=RecordingPen(); gs['M'].draw(rp); v=rp.value
# localizar tramo: desde el punto (277,113) hasta (380,111)
i0=[i for i,(op,a) in enumerate(v) if a and tuple(round(c) for c in a[-1])==(277,113)][0]
i1=[i for i,(op,a) in enumerate(v) if a and tuple(round(c) for c in a[-1])==(380,111)][0]
x0,yA=v[i0][1][-1]; x1,yB=v[i1][1][-1]
bold=[[(321,91),(325,45),(351,18)],[(356,12),(373,-4),(407,-4)],[(442,-4),(458,12),(464,18)],[(489,45),(493,91),(494,106)]]
cx=(x0+x1)/2; sx=(x1-x0)/(494-320)
def m(p): x,y=p; return (cx+(x-407)*sx, -4+(y+4)*((yA+yB)/2+4)/110)
nuevo=[('curveTo',[m(p) for p in c]) for c in bold]
nuevo[-1]=('curveTo',[nuevo[-1][1][0],(x1,yB-15),(x1,yB)])
nuevo[0]=('curveTo',[(x0,yA-15)]+nuevo[0][1][1:])
v2=v[:i0+1]+nuevo+v[i1+1:]
fin=RecordingPen()
for op,a in v2: getattr(fin,op)(*[(round(p[0]),round(p[1])) for p in a])
top=O['CFF '].cff.topDictIndex[0]; adv=O['hmtx']['M'][0]
pen=T2CharStringPen(adv,None); fin.replay(pen)
top.CharStrings['M']=pen.getCharString(private=top.Private,globalSubrs=O['CFF '].cff.GlobalSubrs)
T=TTFont(it); tp=TTGlyphPen(None); fin.replay(Cu2QuPen(tp,0.5,reverse_direction=True))
g=tp.glyph(); T['glyf']['M']=g; g.recalcBounds(T['glyf']); T['hmtx']['M']=(adv,g.xMin)
os.makedirs(out,exist_ok=True)
O.save(os.path.join(out,os.path.basename(io))); T.save(os.path.join(out,os.path.basename(it)))
for op,a in nuevo: print(op,[tuple(round(c) for c in p) for p in a])
