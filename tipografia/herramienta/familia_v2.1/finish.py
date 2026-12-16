"""Métricas verticales de familia: el mismo valor en hhea, typo y win, cubriendo el bbox de las 3 fuentes."""
import sys, glob, math
from fontTools.ttLib import TTFont
fs = sorted(glob.glob(sys.argv[1] + '/*.otf') + glob.glob(sys.argv[1] + '/*.ttf'))
T = [TTFont(f) for f in fs]
for t in T: t['head'].recalc if False else None
ymax = max(t['head'].yMax for t in T); ymin = min(t['head'].yMin for t in T)
A = max(960, math.ceil(ymax / 10) * 10); D = max(240, math.ceil(-ymin / 10) * 10)
for f, t in zip(fs, T):
    o = t['OS/2']; h = t['hhea']
    h.ascent, h.descent, h.lineGap = A, -D, 0
    o.sTypoAscender, o.sTypoDescender, o.sTypoLineGap, o.usWinAscent, o.usWinDescent = A, -D, 0, A, D
    t.save(f)
print('familia: asc', A, 'desc', -D, 'yMax', ymax, 'yMin', ymin)
# signos matemáticos con el mismo ancho (centrados)
from fontTools.pens.t2CharStringPen import T2CharStringPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen
MATH = [0x2B, 0x2212, 0x3D, 0x3C, 0x3E, 0xD7, 0xF7, 0xB1, 0x7E]
for f in fs:
    t = TTFont(f); cm = t.getBestCmap(); hm = t['hmtx']; gs = t.getGlyphSet()
    ns = sorted({cm[u] for u in MATH if u in cm}); W = max(hm[n][0] for n in ns)
    for n in ns:
        b = BoundsPen(gs); gs[n].draw(b); x0, _, x1, _ = b.bounds; dx = round((W - (x1 - x0)) / 2 - x0)
        if 'CFF ' in t:
            cff = t['CFF '].cff; td = cff.topDictIndex[0]; cs = td.CharStrings
            pen = T2CharStringPen(W, None); gs[n].draw(TransformPen(pen, (1, 0, 0, 1, dx, 0)))
            c = pen.getCharString(private=td.Private, globalSubrs=cff.GlobalSubrs); cs[n] = c
        else:
            g = t['glyf'][n]; g.coordinates.translate((dx, 0)); g.recalcBounds(t['glyf'])
        hm[n] = (W, hm[n][1] + dx)
    t.save(f)
print('signos matemáticos igualados')
# TTF: control de dropout y gasp (render limpio en Windows)
from fontTools.ttLib import newTable
from fontTools.ttLib.tables import ttProgram
for f in fs:
    if not f.endswith('.ttf'): continue
    t = TTFont(f); p = newTable('prep'); p.program = ttProgram.Program()
    p.program.fromAssembly(['PUSHW[ ]', '511', 'SCANCTRL[ ]', 'PUSHB[ ]', '4', 'SCANTYPE[ ]']); t['prep'] = p
    g = newTable('gasp'); g.version = 1; g.gaspRange = {65535: 15}; t['gasp'] = g; t.save(f)
print('ttf: prep + gasp')
