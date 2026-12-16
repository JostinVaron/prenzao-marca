"""Propuesta de kerning para las minúsculas de Prenzao Bold v2.200.

Usa el mismo método de la familia v2.1 (perfil óptico cada 10 u, ajuste hacia
el blanco de n-n o H-H, tope de 1,1 × margen) con los valores de las minúsculas
nuevas: margen 33 y asta 211. Los 5386 pares que ya existen (mayúsculas, cifras
y signos) no se tocan. Solo se calculan pares donde entra una minúscula.

Uso, desde la raíz del repo:
  python3 -I tipografia/herramienta/kerning_bold/kerning_minusculas.py ENTRADA.otf SALIDA_BASE
Escribe SALIDA_BASE.otf, SALIDA_BASE.ttf y SALIDA_BASE_pares.tsv.
"""
import sys
import numpy as np
from fontTools.ttLib import TTFont
from fontTools.pens.basePen import BasePen
from fontTools.feaLib.builder import addOpenTypeFeaturesFromString

SB, W, X = 33.0, 211.0, 465.33
LC = set('abcdefghijklmnopqrstuvwxyz') | {'ntilde', 'aacute', 'eacute', 'iacute', 'oacute', 'uacute', 'udieresis', 'dotlessi'}
SKIP = {'space', 'acute', 'grave', 'dieresis', 'underscore', 'emdash', '.notdef', 'nbspace', 'uni00A0'}
ROWS = np.arange(-240, 960, 10) + 5.0


class Flat(BasePen):
    def __init__(s, gs): super().__init__(gs); s.E = []; s.c = []
    def _moveTo(s, p): s.c = [p]
    def _lineTo(s, p): s.c.append(p)
    def _curveToOne(s, a, b, c):
        p0 = np.array(s._getCurrentPoint())
        for t in np.linspace(0.0625, 1, 16):
            u = 1 - t
            s.c.append(tuple(u**3 * p0 + 3*u*u*t*np.array(a) + 3*u*t*t*np.array(b) + t**3*np.array(c)))
    def _qCurveToOne(s, a, b):
        p0 = np.array(s._getCurrentPoint())
        for t in np.linspace(0.125, 1, 8):
            u = 1 - t; s.c.append(tuple(u*u*p0 + 2*u*t*np.array(a) + t*t*np.array(b)))
    def _closePath(s):
        if s.c: s.c.append(s.c[0]); s.E.append(np.array(s.c)); s.c = []
    _endPath = _closePath


def perfil(gs, n):
    f = Flat(gs); gs[n].draw(f)
    if not f.E: return None
    e = np.concatenate([np.stack([c[:-1], c[1:]], 1) for c in f.E])
    x0, y0, x1, y1 = e[:, 0, 0], e[:, 0, 1], e[:, 1, 0], e[:, 1, 1]
    Y = ROWS[:, None]
    m = ((y0 <= Y) & (y1 > Y)) | ((y1 <= Y) & (y0 > Y))
    with np.errstate(divide='ignore', invalid='ignore'):
        Xs = x0 + (Y - y0) * (x1 - x0) / (y1 - y0)
    lo = np.where(m, Xs, np.inf).min(1); hi = np.where(m, Xs, -np.inf).max(1)
    lo[~np.isfinite(lo)] = np.nan; hi[~np.isfinite(hi)] = np.nan
    return lo, hi


def pares_viejos(f):
    st = f['GPOS'].table.LookupList.Lookup[0].SubTable[0]
    return {(a, r.SecondGlyph): r.Value1.XAdvance for a, ps in zip(st.Coverage.glyphs, st.PairSet) for r in ps.PairValueRecord}


def calcular(f):
    gs = f.getGlyphSet(); hm = f['hmtx']
    P = {n: perfil(gs, n) for n in f.getGlyphOrder() if n not in SKIP}
    P = {n: v for n, v in P.items() if v is not None}
    def gap(a, b):
        g = (hm[a][0] - P[a][1]) + P[b][0]; return g[~np.isnan(g)]
    ref_n = np.mean(gap('n', 'n')); ref_H = np.mean(gap('H', 'H'))
    top = {n: np.nanmax(np.where(np.isnan(P[n][1]), np.nan, ROWS)) for n in P}
    nuevos = {}
    for a in P:
        for b in P:
            if a not in LC and b not in LC: continue
            g = gap(a, b)
            if len(g) < 4: continue
            ref = ref_n if max(top[a], top[b]) < X + 80 else ref_H
            m = np.mean(np.minimum(g, ref * 2.6))
            k = 0
            if m > ref * 1.18: k = -0.7 * (m - ref * 1.18)
            elif m < ref * 0.6: k = 0.6 * (ref * 0.6 - m)
            k = max(-2.2 * SB - 0.3 * W, min(0.8 * SB, k))
            k = max(k, SB * 1.1 - g.min())
            k = int(round(k / 5) * 5)
            if abs(k) >= 15: nuevos[(a, b)] = k
    return nuevos, ref_n, ref_H


def escribir(path_in, base, pares):
    fea = 'languagesystem DFLT dflt;\nlanguagesystem latn dflt;\nfeature kern {\n' + \
          ''.join(f'  pos {a} {b} {v};\n' for (a, b), v in sorted(pares.items())) + '} kern;\n'
    for ext in ('otf', 'ttf'):
        f = TTFont(path_in.rsplit('.', 1)[0] + '.' + ext)
        del f['GPOS']
        addOpenTypeFeaturesFromString(f, fea)
        f.save(f'{base}.{ext}')


if __name__ == '__main__':
    ent, base = sys.argv[1:3]
    f = TTFont(ent)
    viejos = pares_viejos(f)
    assert not any(a in LC or b in LC for a, b in viejos), 'hay pares viejos con minúsculas'
    nuevos, rn, rh = calcular(f)
    todos = dict(viejos); todos.update(nuevos)
    escribir(ent, base, todos)
    with open(f'{base}_pares.tsv', 'w') as t:
        t.write('izq\tder\tvalor\n')
        for (a, b), v in sorted(nuevos.items(), key=lambda kv: kv[1]): t.write(f'{a}\t{b}\t{v}\n')
    print(f'blanco n-n {rn:.1f} · H-H {rh:.1f} · pares conservados {len(viejos)} · nuevos con minúsculas {len(nuevos)} · total {len(todos)}')
