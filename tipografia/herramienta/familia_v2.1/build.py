import sys, os, json, math
import numpy as np, pathops
sys.path.insert(0, os.path.dirname(__file__))
import glyphs as GL
from glyphs import Style, G, outline
from fontTools.ttLib import TTFont
from fontTools.fontBuilder import FontBuilder
from fontTools.pens.t2CharStringPen import T2CharStringPen
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.pens.cu2quPen import Cu2QuPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.basePen import BasePen
from fontTools.feaLib.builder import addOpenTypeFeaturesFromString

VER = 2.000
OLD_BOLD = '/mnt/user-data/outputs/Prenzao_Entrega_Final/01_Tipografia/Prenzao-Bold.otf'
ST = {
 'sans': Style(w=84, k=1.12, X=500, d=380, A=735, D=-215, o=10, sq=0.57, balls=False, rb=0, sb=62, rd=50, gd=78, space=230, tab=True),
 'regular': Style(w=128, k=1.28, X=535, d=395, A=750, D=-215, o=11, sq=0.66, balls=True, rb=104, sb=60, rd=72, gd=76, space=240, tab=True),
 'bold': Style(w=196, k=1.3, X=560, d=330, A=735, D=-205, o=12, sq=0.64, balls=False, rb=0, sb=40, rd=98, gd=70, space=210, tab=False),
}
FAC = dict(s=1.0, r=0.6, o=0.45, d=0.2, t=0.5, p=0.75, z=0.0, T=0.0)


def shifted(p, dx):
    q = pathops.Path(); p.draw(TransformPen(q.getPen(), (1, 0, 0, 1, dx, 0))); return q


def make(S, names):
    GL.SQ[0] = S.sq
    out = {}
    tabw = None
    if S.tab:
        f = S.dc * 0.8; tabw = round(f + S.w + 2 * S.sb * 0.8)
    for n in names:
        unis, sides, fn = G[n]
        r = fn(S)
        p = outline(r[0], r[1], S)
        if len(r) > 2:
            out[n] = (pathops.Path(), r[2], unis); continue
        x0, y0, x1, y1 = p.bounds
        if sides == 'TT':
            adv = tabw if S.tab else round((x1 - x0) + 2 * S.sb * 0.9)
            lsb = (adv - (x1 - x0)) / 2
        else:
            lsb = S.sb * FAC[sides[0]]; adv = round(lsb + (x1 - x0) + S.sb * FAC[sides[1]])
        out[n] = (shifted(p, lsb - x0), adv, unis)
    return out


class Flat(BasePen):
    def __init__(s): super().__init__(None); s.E = []; s.c = []
    def _moveTo(s, p): s.c = [p]
    def _lineTo(s, p): s.c.append(p)
    def _curveToOne(s, a, b, c):
        p0 = s._getCurrentPoint()
        for t in np.linspace(0.125, 1, 8):
            u = 1 - t; s.c.append(tuple(u**3 * np.array(p0) + 3 * u * u * t * np.array(a) + 3 * u * t * t * np.array(b) + t**3 * np.array(c)))
    def _qCurveToOne(s, a, b):
        p0 = s._getCurrentPoint()
        for t in np.linspace(0.125, 1, 8):
            u = 1 - t; s.c.append(tuple(u * u * np.array(p0) + 2 * u * t * np.array(a) + t * t * np.array(b)))
    def _closePath(s):
        if s.c: s.c.append(s.c[0]); s.E.append(np.array(s.c)); s.c = []
    _endPath = _closePath

ROWS = np.arange(-240, 960, 10) + 5.0

def profile(p):
    f = Flat(); p.draw(f)
    if not f.E: return None
    e = np.concatenate([np.stack([c[:-1], c[1:]], 1) for c in f.E])   # (n,2,2)
    x0, y0, x1, y1 = e[:, 0, 0], e[:, 0, 1], e[:, 1, 0], e[:, 1, 1]
    Y = ROWS[:, None]
    m = ((y0 <= Y) & (y1 > Y)) | ((y1 <= Y) & (y0 > Y))
    with np.errstate(divide='ignore', invalid='ignore'):
        X = x0 + (Y - y0) * (x1 - x0) / (y1 - y0)
    lo = np.where(m, X, np.inf).min(1); hi = np.where(m, X, -np.inf).max(1)
    lo[~np.isfinite(lo)] = np.nan; hi[~np.isfinite(hi)] = np.nan
    return lo, hi


def kern(gl, S, X, skip, keep=None):
    P = {n: profile(v[0]) for n, v in gl.items() if n not in skip}
    P = {n: v for n, v in P.items() if v is not None}
    def gap(a, b):
        g = (gl[a][1] - P[a][1]) + P[b][0]; ok = ~np.isnan(g)
        return g[ok]
    ref_n = np.mean(gap('n', 'n')); ref_H = np.mean(gap('H', 'H'))
    top = {n: np.nanmax(np.where(np.isnan(P[n][1]), np.nan, ROWS)) for n in P}
    pairs = {}
    names = list(P)
    for a in names:
        for b in names:
            if keep is not None and (a, b) in keep: continue
            g = gap(a, b)
            if len(g) < 4: continue
            ref = ref_n if max(top[a], top[b]) < X + 80 else ref_H
            m = np.mean(np.minimum(g, ref * 2.6))
            k = 0
            if m > ref * 1.18: k = -0.7 * (m - ref * 1.18)
            elif m < ref * 0.6: k = 0.6 * (ref * 0.6 - m)
            k = max(-2.2 * S.sb - 0.3 * S.w, min(0.8 * S.sb, k))
            k = max(k, S.sb * 1.1 - g.min())   # nunca más cerca que 1.1 × margen
            k = int(round(k / 5) * 5)
            if abs(k) >= 15: pairs[(a, b)] = k
    if keep: pairs.update(keep)
    return pairs


def old_bold():
    f = TTFont(OLD_BOLD); gs = f.getGlyphSet(); hm = f['hmtx']
    gl = {}
    rev = {}
    for u, n in f.getBestCmap().items(): rev.setdefault(n, []).append(u)
    for n in f.getGlyphOrder():
        p = pathops.Path(); gs[n].draw(p.getPen())
        unis = [u for u in rev.get(n, []) if not (0x61 <= u <= 0x7a or u in (0xE1, 0xE9, 0xED, 0xF3, 0xFA, 0xFC, 0xF1, 0x2013, 0x2014))]
        gl[n] = (p, hm[n][0], unis)
    pairs = {}
    for lk in f['GPOS'].table.LookupList.Lookup:
        for st in lk.SubTable:
            if st.Format == 1:
                for i, first in enumerate(st.Coverage.glyphs):
                    for r in st.PairSet[i].PairValueRecord:
                        pairs[(first, r.SecondGlyph)] = r.Value1.XAdvance
            else:
                c1 = st.ClassDef1.classDefs; c2 = st.ClassDef2.classDefs
                firsts = st.Coverage.glyphs
                for a in firsts:
                    for b, cb in c2.items():
                        v = st.Class1Record[c1.get(a, 0)].Class2Record[cb].Value1
                        if v and v.XAdvance: pairs[(a, b)] = v.XAdvance
    return gl, pairs


def save(gl, order, pairs, S, fam, sty, weight, path_base, X):
    order = ['.notdef'] + [n for n in order if n != '.notdef']
    cmap = {}
    for n in order:
        if n in gl:
            for u in gl[n][2]: cmap[u] = n
    ps = (fam.replace(' ', '') + '-' + sty)
    names = dict(familyName=fam, styleName=sty, uniqueFontIdentifier=f'{VER:.3f};PRNZ;{ps}', fullName=f'{fam} {sty}',
                 psName=ps, version=f'Version {VER:.3f}', copyright='(c) 2026 Prenzao. Todos los derechos reservados.',
                 designer='Jostin', manufacturer='Prenzao', description='Familia tipográfica Prenzao v2')
    fea = 'languagesystem DFLT dflt;\nlanguagesystem latn dflt;\nfeature kern {\n' + ''.join(f'  pos {a} {b} {v};\n' for (a, b), v in sorted(pairs.items())) + '} kern;\n'
    bold = sty == 'Bold'
    for ttf in (False, True):
        fb = FontBuilder(1000, isTTF=ttf)
        fb.setupGlyphOrder(order); fb.setupCharacterMap(cmap)
        metrics = {'.notdef': (500, 50)}
        if ttf:
            glyf = {}
            for n in order:
                pen = TTGlyphPen(None)
                if n == '.notdef':
                    for q in (((50, 0), (50, 700), (450, 700), (450, 0)), ((100, 50), (400, 50), (400, 650), (100, 650))):
                        pen.moveTo(q[0]); [pen.lineTo(x) for x in q[1:]]; pen.closePath()
                else: gl[n][0].draw(Cu2QuPen(pen, 1.0, reverse_direction=True))
                glyf[n] = pen.glyph()
            fb.setupGlyf(glyf)
        else:
            cs = {}
            for n in order:
                pen = T2CharStringPen(500 if n == '.notdef' else gl[n][1], None)
                if n == '.notdef':
                    pen.moveTo((50, 0)); pen.lineTo((450, 0)); pen.lineTo((450, 700)); pen.lineTo((50, 700)); pen.closePath()
                    pen.moveTo((100, 50)); pen.lineTo((100, 650)); pen.lineTo((400, 650)); pen.lineTo((400, 50)); pen.closePath()
                else: gl[n][0].draw(pen)
                cs[n] = pen.getCharString()
            fb.setupCFF(ps, {'FullName': f'{fam} {sty}', 'FamilyName': fam, 'Weight': sty}, cs, {})
        for n in order[1:]:
            b = gl[n][0].bounds if len(gl[n][0]) else (0, 0, 0, 0)
            metrics[n] = (int(round(gl[n][1])), int(math.floor(b[0])))
        fb.setupHorizontalMetrics(metrics)
        fb.setupHorizontalHeader(ascent=960, descent=-240)
        nm = dict(names); nm['typographicFamily'] = 'Prenzao'; nm['typographicSubfamily'] = 'Sans' if fam == 'Prenzao Sans' else sty
        fb.setupNameTable(nm, mac=False)
        fb.setupOS2(sTypoAscender=960, sTypoDescender=-240, sTypoLineGap=0, usWinAscent=960, usWinDescent=240,
                    sxHeight=X, sCapHeight=700, usWeightClass=weight, fsType=0, achVendID='PRNZ',
                    fsSelection=(0x20 if bold else 0x40) | 0x80, version=4, ulCodePageRange1=1, ulCodePageRange2=0)
        fb.setupPost()
        fb.font['head'].fontRevision = VER
        fb.font['head'].macStyle = 1 if bold else 0
        addOpenTypeFeaturesFromString(fb.font, fea)
        fb.save(path_base + ('.ttf' if ttf else '.otf'))


if __name__ == '__main__':
    od = sys.argv[1]; os.makedirs(od, exist_ok=True)
    allnames = list(G)
    rep = {}
    for key, fam, sty, wt, fn in [('sans', 'Prenzao Sans', 'Regular', 400, 'PrenzaoSans-Regular'),
                                  ('regular', 'Prenzao', 'Regular', 400, 'Prenzao-Regular')]:
        S = ST[key]; gl = make(S, allnames)
        digits = {'zero', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine'}
        pairs = kern(gl, S, S.X, skip=digits | {'space', 'acute', 'grave', 'dieresis', 'underscore', 'emdash'})
        order = ['space'] + [n for n in allnames if n != 'space']
        save(gl, order, pairs, S, fam, sty, wt, f'{od}/{fn}', S.X)
        rep[fn] = dict(glifos=len(order) + 1, kern=len(pairs))
    # Bold: conserva lo aprobado y suma minúsculas y símbolos
    S = ST['bold']; old, oldk = old_bold()
    oldu = {u for v in old.values() for u in v[2]}
    new = [n for n in allnames if n not in old and not set(G[n][0]) <= oldu]
    gl = dict(old); gl.update(make(S, new))
    oldn = set(old) - {'.notdef'}
    keep = {k: v for k, v in oldk.items() if k[0] in oldn and k[1] in oldn}
    pairs = kern({k: v for k, v in gl.items() if k != '.notdef'}, S, S.X, skip={'space', 'acute', 'grave', 'dieresis', 'underscore', 'emdash'},
                 keep=keep)
    order = [n for n in old if n != '.notdef'] + new
    save(gl, order, pairs, S, 'Prenzao', 'Bold', 700, f'{od}/Prenzao-Bold', 700)
    rep['Prenzao-Bold'] = dict(glifos=len(order) + 1, kern=len(pairs), nuevos=len(new), kern_conservado=len(keep))
    json.dump(rep, open(f'{od}/build.json', 'w'), indent=1); print(rep)
