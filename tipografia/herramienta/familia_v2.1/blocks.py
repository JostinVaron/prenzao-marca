"""Prenzao v3 · minúsculas por bloques: silueta pan + cintura + contraformas en gota (molde exacto de la O de Bold)."""
import numpy as np, cv2, potrace, pathops, math
from fontTools.ttLib import TTFont
from fontTools.pens.recordingPen import RecordingPen
from fontTools.pens.transformPen import TransformPen
BOLD = '/home/claude/g/fam3/base/Prenzao-Bold-v1300.otf'
G = 704 / 3; F = -4.0; X = F + 2 * G; T = 700.0; DS = F - G; HT = G / 2   # tercio, piso, altura x, techo, descendente, medio tercio
OX, OY, W_, H_ = 400, 1050, 2200, 1500                                  # lienzo: x_px = x+OX, y_px = OY-y

def _gota():
    f = TTFont(BOLD); r = RecordingPen(); f.getGlyphSet()['O'].draw(r)
    cs, cur = [], []
    for op, a in r.value:
        if op == 'moveTo': cur = [('M', a[0])]
        elif op == 'closePath': cs.append(cur)
        else: cur.append((op, a))
    c = min(cs, key=lambda c: max(p[0] for op in c for p in ([op[1]] if op[0] == 'M' else op[1])) - min(p[0] for op in c for p in ([op[1]] if op[0] == 'M' else op[1])))
    return c                      # contorno exacto 128 x 234.67, base abajo (y 230.67), punta arriba
GOTA = _gota()
_gx = [p[0] for op in GOTA for p in ([op[1]] if op[0] == 'M' else op[1])]
_gy = [p[1] for op in GOTA for p in ([op[1]] if op[0] == 'M' else op[1])]
GX0, GX1, GY0, GY1 = min(_gx), max(_gx), min(_gy), max(_gy)

def gota_vec(cx, y0, rot=0, s=1.0):
    """gota con base centrada en x=cx; rot 0: base abajo en y0, punta arriba; 180: base arriba en y0 (punta abajo); 90: punta a la derecha, base izquierda en x=cx, centro y0; 270: punta a la izquierda."""
    gc = (GX0 + GX1) / 2
    def tf(p):
        x, y = (p[0] - gc) * s, (p[1] - GY0) * s          # base en origen, punta +y
        if rot == 180: x, y = -x, -y
        elif rot == 90: x, y = y, -x
        elif rot == 270: x, y = -y, x
        return (cx + x, y0 + y)
    P = pathops.Path(); pen = P.getPen()
    for op in GOTA:
        if op[0] == 'M': pen.moveTo(tf(op[1]))
        elif op[0] == 'lineTo': pen.lineTo(tf(op[1][0]))
        else: pen.curveTo(*[tf(q) for q in op[1]])
    pen.closePath(); return P

def poly_of(path, n=24):
    from fontTools.pens.basePen import BasePen
    class Fl(BasePen):
        def __init__(s): super().__init__(None); s.C = []; s.c = []
        def _moveTo(s, p): s.c = [p]
        def _lineTo(s, p): s.c.append(p)
        def _curveToOne(s, a, b, c):
            p0 = np.array(s._getCurrentPoint())
            for t in np.linspace(1 / n, 1, n):
                u = 1 - t; s.c.append(tuple(u**3 * p0 + 3 * u * u * t * np.array(a) + 3 * u * t * t * np.array(b) + t**3 * np.array(c)))
        def _qCurveToOne(s, a, b):
            p0 = np.array(s._getCurrentPoint())
            for t in np.linspace(1 / n, 1, n):
                u = 1 - t; s.c.append(tuple(u * u * p0 + 2 * u * t * np.array(a) + t * t * np.array(b)))
        def _closePath(s): s.C.append(s.c); s.c = []
    f = Fl(); path.draw(f); return f.C

def px(pts): return np.array([[(x + OX) * 4, (OY - y) * 4] for x, y in pts], np.int32)   # subpíxel x4 (shift=2)

class Glyph:
    def __init__(s, rc=110, rf=45, waist=28):
        s.ink = np.zeros((H_, W_), np.uint8); s.cut = np.zeros_like(s.ink); s.holes = []; s.rc, s.rf, s.waist = rc, rf, waist
        s.ext = [1e9, -1e9]
    def _fill(s, img, polys):
        cv2.fillPoly(img, [px(p) for p in polys], 255, cv2.LINE_8, shift=2)
    def _layer(s, pts, r):
        L = np.zeros_like(s.ink); s._fill(L, [pts])
        if r and r > 2:
            k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * int(r) + 1, 2 * int(r) + 1)); L = cv2.morphologyEx(L, cv2.MORPH_OPEN, k)
        s.ink |= L
    def R(s, x0, y0, x1, y1, r=None):
        r = s.rc if r is None else r; r = min(r, 0.49 * min(x1 - x0, y1 - y0))
        s._layer([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], r); s.ext = [min(s.ext[0], y0), max(s.ext[1], y1)]; return s
    def P(s, pts, r=None):
        s._layer(pts, s.rc if r is None else r); s.ext = [min(s.ext[0], min(p[1] for p in pts)), max(s.ext[1], max(p[1] for p in pts))]; return s
    def D(s, cx, cy, w, h):        # punto: superelipse
        t = np.linspace(0, 2 * np.pi, 120); e = 2 / 3.2
        pts = [(cx + w / 2 * np.sign(np.cos(a)) * abs(np.cos(a)) ** e, cy + h / 2 * np.sign(np.sin(a)) * abs(np.sin(a)) ** e) for a in t]
        s._fill(s.ink, [pts]); s.ext = [min(s.ext[0], cy - h / 2), max(s.ext[1], cy + h / 2)]; return s
    def hole(s, cx, y0, rot=0, gs=1.0): s.holes.append(gota_vec(cx, y0, rot, gs)); return s       # contraforma cerrada exacta (vector)
    def sl(s, x, y, d, to, gs=1.0):
        """ranura: base de la gota adentro en (x,y) (extremo interior), punta hacia el borde d in up/down/left/right"""
        L = (GY1 - GY0) * gs; tw = 32 * gs
        if d == 'down': g = gota_vec(x, y, 180, gs); ch = [(x - tw, y - L + tw), (x + tw, y - L + tw), (x + tw, to), (x - tw, to)]
        if d == 'up': g = gota_vec(x, y, 0, gs); ch = [(x - tw, y + L - tw), (x + tw, y + L - tw), (x + tw, to), (x - tw, to)]
        if d == 'right': g = gota_vec(x, y, 90, gs); ch = [(x + L - tw, y - tw), (x + L - tw, y + tw), (to, y + tw), (to, y - tw)]
        if d == 'left': g = gota_vec(x, y, 270, gs); ch = [(x - L + tw, y - tw), (x - L + tw, y + tw), (to, y + tw), (to, y - tw)]
        s._fill(s.cut, poly_of(g)); s._fill(s.cut, [ch]); return s
    def ch(s, x, y, d, to, r=32):
        """canal fino (punta de gota) con remate redondo de radio 32 en (x,y)"""
        t = np.linspace(0, 2 * np.pi, 60); s._fill(s.cut, [[(x + r * math.cos(a), y + r * math.sin(a)) for a in t]])
        if d in ('left', 'right'): s._fill(s.cut, [[(x, y - r), (to, y - r), (to, y + r), (x, y + r)]])
        else: s._fill(s.cut, [[(x - r, y), (x + r, y), (x + r, to), (x - r, to)]])
        return s
    def cl(s, a, b, r=32):
        """canal inclinado de a (borde) a b (remate redondo)"""
        import math as m
        dx, dy = b[0] - a[0], b[1] - a[1]; n = m.hypot(dx, dy); ux, uy = -dy / n * r, dx / n * r
        s._fill(s.cut, [[(a[0] + ux, a[1] + uy), (b[0] + ux, b[1] + uy), (b[0] - ux, b[1] - uy), (a[0] - ux, a[1] - uy)]])
        t = np.linspace(0, 2 * np.pi, 60); s._fill(s.cut, [[(b[0] + r * m.cos(q), b[1] + r * m.sin(q)) for q in t]]); return s
    def S(s, x0, y0, x1, y1): s.sharp = getattr(s, 'sharp', []) + [(x0, y0, x1, y1)]; return s
    def slot(s, cx, y0, rot, to):  # ranura: gota + canal hasta el borde (raster)
        g = gota_vec(cx, y0, rot)
        s._fill(s.cut, poly_of(g))
        hw = (GX1 - GX0) / 2
        if rot == 0: s._fill(s.cut, [[(cx - hw, to), (cx + hw, to), (cx + hw, y0 + hw), (cx - hw, y0 + hw)]])
        if rot == 180: s._fill(s.cut, [[(cx - hw, to), (cx + hw, to), (cx + hw, y0 - hw), (cx - hw, y0 - hw)]])
        if rot == 90: s._fill(s.cut, [[(to, y0 - hw), (to, y0 + hw), (cx + hw, y0 + hw), (cx + hw, y0 - hw)]])
        if rot == 270: s._fill(s.cut, [[(to, y0 - hw), (to, y0 + hw), (cx - hw, y0 + hw), (cx - hw, y0 - hw)]])
        return s
    def cutpoly(s, pts): s._fill(s.cut, [pts]); return s
    def build(s):
        img = s.ink.copy()
        ys, xs = np.nonzero(img)
        if s.waist and len(xs):
            cx = xs.mean(); y0, y1 = ys.min(), ys.max(); yc, hh = (y0 + y1) / 2, (y1 - y0) / 2
            yy, xx = np.mgrid[0:H_, 0:W_].astype(np.float32)
            b = np.clip(1 - ((yy - yc) / hh) ** 2, 0, 1) ** 1.5
            sh = s.waist * b * np.clip((xx - cx) / 60, -1, 1)
            img = cv2.remap(img, (xx + sh).astype(np.float32), yy, cv2.INTER_LINEAR)
        k = lambda r: cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * int(r) + 1, 2 * int(r) + 1))
        if s.rf: img = cv2.morphologyEx(img, cv2.MORPH_CLOSE, k(s.rf))
        for (x0, y0, x1, y1) in getattr(s, 'sharp', []): s._fill(img, [[(x0, y0), (x1, y0), (x1, y1), (x0, y1)]])
        if getattr(s, 'sharp', None) and s.rf: img = cv2.morphologyEx(img, cv2.MORPH_CLOSE, k(s.rf))
        img[s.cut > 127] = 0
        img = cv2.morphologyEx(img, cv2.MORPH_OPEN, k(26))
        img = cv2.GaussianBlur(img, (0, 0), 1.2)
        ink = img > 127
        tr = potrace.Bitmap(~ink).trace(turdsize=20, alphamax=1.05, opttolerance=0.3)
        P = pathops.Path(); pen = P.getPen()
        f = lambda q: (q.x - OX, OY - q.y)
        for c in tr.curves:
            if c.start_point.x < 1 and c.start_point.y < 1: pass
            pen.moveTo(f(c.start_point))
            for sg in c.segments:
                if sg.is_corner: pen.lineTo(f(sg.c)); pen.lineTo(f(sg.end_point))
                else: pen.curveTo(f(sg.c1), f(sg.c2), f(sg.end_point))
            pen.closePath()
        P.simplify(fix_winding=True, clockwise=False)
        for h in s.holes: P = _diff(P, h)
        return P



def _diff(a, b): return pathops.op(a, b, pathops.PathOp.DIFFERENCE)
from fontTools.pens.recordingPen import RecordingPen as _RP
def to_rec(p): r = _RP(); p.draw(r); return r.value
def from_rec(v):
    p = pathops.Path(); pen = p.getPen()
    for op, a in v: getattr(pen, op)(*a)
    return p
