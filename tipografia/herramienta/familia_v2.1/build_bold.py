import sys, pickle, pathops
sys.path.insert(0, '/home/claude/g/fam2'); sys.path.insert(0, '/home/claude/g/fam3')
import build as B2, glyphs as GL, blocks
from fontTools.pens.recordingPen import RecordingPen
B2.OLD_BOLD = blocks.BOLD; B2.VER = 2.100
OUT = sys.argv[1]

def contours(p):
    r = RecordingPen(); p.draw(r); cs, cur = [], []
    for op, a in r.value:
        cur.append((op, a))
        if op in ('closePath', 'endPath'): cs.append(cur); cur = []
    return [blocks.from_rec(c) for c in cs]

def mark(path, ymin):
    m = pathops.Path()
    for c in contours(path):
        if c.bounds[1] > ymin: m.addPath(c)
    return m

def place(base, m, dy):
    bx0, _, bx1, _ = base.bounds; mx0, _, mx1, _ = m.bounds
    q = pathops.Path(); m.draw(B2.TransformPen(q.getPen(), (1, 0, 0, 1, (bx0 + bx1) / 2 - (mx0 + mx1) / 2, dy)))
    r = pathops.Path(); r.addPath(base); r.addPath(q); r.simplify(fix_winding=True, clockwise=False); return r

old, oldk = B2.old_bold()
gl = dict(old)
LC = pickle.load(open('/tmp/lc.pkl', 'rb'))
for ch, (v, adv, lsb) in LC.items():
    uni = [0x131] if ch == 'dotlessi' else [ord(ch)]
    gl[ch] = (B2.shifted(blocks.from_rec(v), lsb), round(adv), uni)
DY = blocks.X - 700
acc = {'acute': mark(old['Aacute'][0], 705), 'dieresis': mark(old['Udieresis'][0], 705), 'tilde': mark(old['Ntilde'][0], 705)}
for nm, u, b, k in [('aacute', 0xE1, 'a', 'acute'), ('eacute', 0xE9, 'e', 'acute'), ('iacute', 0xED, 'dotlessi', 'acute'), ('oacute', 0xF3, 'o', 'acute'),
                    ('uacute', 0xFA, 'u', 'acute'), ('udieresis', 0xFC, 'u', 'dieresis'), ('ntilde', 0xF1, 'n', 'tilde')]:
    gl[nm] = (place(gl[b][0], acc[k], DY), gl[b][1], [u])
S = GL.Style(w=196, k=1.3, X=blocks.X, d=330, A=700, D=-238, o=12, sq=0.64, balls=False, rb=0, sb=40, rd=98, gd=70, space=210, tab=False)
have = {u for v in gl.values() for u in v[2]}
sym = [n for n in GL.G if not set(GL.G[n][0]) & have and not (len(n) == 1 and n.isalpha()) and n not in ('Aacute', 'Eacute', 'Iacute', 'Oacute', 'Uacute', 'Udieresis', 'Ntilde')]
gl.update(B2.make(S, sym))
oldn = set(old) - {'.notdef'}
keep = {k: v for k, v in oldk.items() if k[0] in oldn and k[1] in oldn}
skip = {'space', 'acute', 'grave', 'dieresis', 'underscore', 'emdash'}
pairs = B2.kern({k: v for k, v in gl.items() if k != '.notdef'}, S, blocks.X, skip=skip, keep=keep)
order = [n for n in old if n != '.notdef'] + sorted(n for n in gl if n not in old)
B2.save(gl, order, pairs, S, 'Prenzao', 'Bold', 700, f'{OUT}/Prenzao-Bold', round(blocks.X))
print('glifos', len(order) + 1, 'kern', len(pairs), 'conservados', len(keep), 'simbolos', sym)
