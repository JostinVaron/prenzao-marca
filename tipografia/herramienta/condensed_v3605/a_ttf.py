import sys
from fontTools.ttLib import TTFont
from fontTools.pens.cu2quPen import Cu2QuPen
from fontTools.pens.ttGlyphPen import TTGlyphPen
otf,plantilla,o=sys.argv[1:4]
S=TTFont(otf); T=TTFont(plantilla); gs=S.getGlyphSet()
assert S.getGlyphOrder()==T.getGlyphOrder()
for gn in S.getGlyphOrder():
    tp=TTGlyphPen(None); gs[gn].draw(Cu2QuPen(tp,0.5,reverse_direction=True))
    g=tp.glyph(); T['glyf'][gn]=g; g.recalcBounds(T['glyf']); adv=S['hmtx'][gn][0]
    T['hmtx'][gn]=(adv,g.xMin if g.numberOfContours else 0)
for t in ('name','GPOS','OS/2','hhea'): T[t]=S[t]
T.save(o)
