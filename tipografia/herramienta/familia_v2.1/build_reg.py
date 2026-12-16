import sys, pickle, pathops
sys.path.insert(0, '/home/claude/g/fam2'); sys.path.insert(0, '/home/claude/g/fam3')
import build as B2, glyphs as GL, blocks, reg
from build_bold import mark, place, contours
from fontTools.ttLib import TTFont
B2.VER = 2.100; OUT = sys.argv[1]; SB = 45
old, _ = B2.old_bold()
RG = pickle.load(open('/tmp/reg.pkl', 'rb'))
DIG = ['zero', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine']
tabw = max(RG[d][1] for d in DIG) + 2 * SB
gl = {}
for n, (v, w, x0) in RG.items():
    p = blocks.from_rec(v)
    if n in DIG: gl[n] = (B2.shifted(p, (tabw - w) / 2 - x0), round(tabw), [0x30 + DIG.index(n)])
    else: gl[n] = (B2.shifted(p, SB - x0), round(w + 2 * SB), [0x131] if n == 'dotlessi' else [ord(n)])
def sc(m, k):
    q = pathops.Path(); x0, y0, x1, y1 = m.bounds
    m.draw(B2.TransformPen(q.getPen(), (k, 0, 0, k, (1 - k) * (x0 + x1) / 2, (1 - k) * y0))); return q
acc = {k: sc(mark(old[g][0], 705), 0.8) for k, g in [('acute', 'Aacute'), ('dieresis', 'Udieresis'), ('tilde', 'Ntilde')]}
for nm, u, b, k, dy in [('aacute', 0xE1, 'a', 'acute', blocks.X - 700), ('eacute', 0xE9, 'e', 'acute', blocks.X - 700), ('iacute', 0xED, 'dotlessi', 'acute', blocks.X - 700),
                        ('oacute', 0xF3, 'o', 'acute', blocks.X - 700), ('uacute', 0xFA, 'u', 'acute', blocks.X - 700), ('udieresis', 0xFC, 'u', 'dieresis', blocks.X - 700),
                        ('ntilde', 0xF1, 'n', 'tilde', blocks.X - 700), ('Aacute', 0xC1, 'A', 'acute', 0), ('Eacute', 0xC9, 'E', 'acute', 0), ('Iacute', 0xCD, 'I', 'acute', 0),
                        ('Oacute', 0xD3, 'O', 'acute', 0), ('Uacute', 0xDA, 'U', 'acute', 0), ('Udieresis', 0xDC, 'U', 'dieresis', 0), ('Ntilde', 0xD1, 'N', 'tilde', 0)]:
    gl[nm] = (place(gl[b][0], acc[k], dy), gl[b][1], [u])
S = GL.Style(w=140, k=1.25, X=blocks.X, d=300, A=700, D=-238, o=10, sq=0.62, balls=False, rb=0, sb=SB, rd=75, gd=60, space=230, tab=False)
have = {u for v in gl.values() for u in v[2]}
sym = [n for n in GL.G if not set(GL.G[n][0]) & have]
gl.update(B2.make(S, sym))
skip = {'space', 'acute', 'grave', 'dieresis', 'underscore', 'emdash'} | set(DIG)
pairs = B2.kern(gl, S, blocks.X, skip=skip)
order = ['space'] + sorted(n for n in gl if n != 'space')
B2.save(gl, order, pairs, S, 'Prenzao', 'Regular', 400, f'{OUT}/Prenzao-Regular', round(blocks.X))
print('glifos', len(order) + 1, 'kern', len(pairs), 'simbolos', len(sym))
