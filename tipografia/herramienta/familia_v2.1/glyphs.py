"""Prenzao v2 — motor de trazos y dibujo de glifos (Regular, Sans y minúsculas/símbolos de Bold)."""
import math
import numpy as np
import pathops
from fontTools.pens.transformPen import TransformPen
R2 = math.radians
RC, RJ = pathops.LineCap.ROUND_CAP, pathops.LineJoin.ROUND_JOIN


class Style:
    def __init__(s, **k):
        s.__dict__.update(k)
        s.C = 700
        s.h = s.w / (2 * s.k)
        s.dc = s.d * 1.35
        s.B, s.XT, s.CT, s.AT, s.DT = s.h, s.X - s.h, s.C - s.h, s.A - s.h, s.D + s.h
        s.OT, s.OB = s.X + s.o - s.h, -s.o + s.h
        s.COT, s.AOT, s.DB = s.C + s.o - s.h, s.A + s.o - s.h, s.D - s.o + s.h


SQ = [0.56]


class St:
    def __init__(s, x, y, b=0, wf=1.0):
        s.ops = [['M', (x, y)]]; s.b0 = b; s.b1 = 0; s.wf = wf; s.p = (x, y); s.closed = False

    def L(s, x, y): s.ops.append(['L', (x, y)]); s.p = (x, y); return s
    def C(s, a, b, c): s.ops.append(['C', a, b, c]); s.p = c; return s
    def e(s, b=1): s.b1 = b; return s
    def Z(s): s.closed = True; return s

    def A(s, cx, cy, rx, ry, a0, a1):
        f = SQ[0] / 0.5523
        pt = lambda t: (cx + rx * math.cos(R2(t)), cy + ry * math.sin(R2(t)))
        if math.dist(pt(a0), s.p) > 0.01: s.L(*pt(a0))
        sg = 1 if a1 > a0 else -1
        cuts, t = [a0], a0
        while True:
            n = (math.floor(t / 90 + 1e-9) + 1) * 90 if sg > 0 else (math.ceil(t / 90 - 1e-9) - 1) * 90
            if (n - a1) * sg >= 0: cuts.append(a1); break
            cuts.append(n); t = n
        for t0, t1 in zip(cuts, cuts[1:]):
            if abs(t1 - t0) < 1e-9: continue
            kk = 4 / 3 * math.tan(R2(t1 - t0) / 4) * f
            q0, q3 = pt(t0), pt(t1)
            d0 = (-rx * math.sin(R2(t0)), ry * math.cos(R2(t0)))
            d1 = (-rx * math.sin(R2(t1)), ry * math.cos(R2(t1)))
            s.C((q0[0] + kk * d0[0], q0[1] + kk * d0[1]), (q3[0] - kk * d1[0], q3[1] - kk * d1[1]), q3)
        return s

    def pts(s): return [p for op in s.ops for p in op[1:]]

    def tf(s, fn):
        s.ops = [[op[0]] + [fn(p) for p in op[1:]] for op in s.ops]; s.p = s.ops[-1][-1]; return s


def ell(cx, cy, rx, ry, a0=0, a1=360, b=0, wf=1.0):
    st = St(cx + rx * math.cos(R2(a0)), cy + ry * math.sin(R2(a0)), b=b, wf=wf).A(cx, cy, rx, ry, a0, a1)
    if abs(a1 - a0) >= 360: st.Z()
    return st


def circle_path(cx, cy, r):
    st = ell(cx, cy, r, r)
    p = pathops.Path(); pen = p.getPen()
    pen.moveTo(st.ops[0][1])
    for op in st.ops[1:]:
        pen.curveTo(*op[1:]) if op[0] == 'C' else pen.lineTo(op[1])
    pen.closePath(); return p


def stroke_path(st, S):
    p = pathops.Path(); pen = p.getPen(); k = S.k
    T = lambda q: (q[0], q[1] * k)
    pen.moveTo(T(st.ops[0][1]))
    for op in st.ops[1:]:
        if op[0] == 'L': pen.lineTo(T(op[1]))
        else: pen.curveTo(T(op[1]), T(op[2]), T(op[3]))
    pen.closePath() if st.closed else pen.endPath()
    p.stroke(S.w * st.wf, RC, RJ, 4); p.convertConicsToQuads()
    q = pathops.Path(); p.draw(TransformPen(q.getPen(), (1, 0, 0, 1 / k, 0, 0)))
    return q


def outline(strokes, dots, S):
    res = pathops.Path()
    allp = [p for st in strokes for p in st.pts()]
    if allp:
        ys = [p[1] for p in allp]; lo, hi = min(ys) - S.h, max(ys) + S.h
    for st in strokes:
        res.addPath(stroke_path(st, S))
        if S.balls:
            for fl, (x, y) in ((st.b0, st.ops[0][1]), (st.b1, st.p)):
                if fl:
                    rb = S.rb * st.wf
                    y = min(max(y, lo + rb), hi - rb) if hi - lo > 2 * rb else y
                    res.addPath(circle_path(x, y, rb))
    for (x, y, r) in dots: res.addPath(circle_path(x, y, r))
    res.simplify(fix_winding=True, clockwise=False)
    return res


def xf(strokes, dots, fn, rs=1.0):
    for st in strokes: st.tf(fn)
    return strokes, [(*fn((x, y)), r * rs) for (x, y, r) in dots]


# ---------------------------------------------------------------- glifos
G = {}   # name -> (unicodes, sides, fn)

def g(name, uni, sides):
    def deco(f):
        G[name] = ([uni] if isinstance(uni, int) else list(uni), sides, f); return f
    return deco

ry_x = lambda S: (S.OT - S.OB) / 2
ry_c = lambda S: (S.COT - S.OB) / 2

def arch(x0, x1, S, top=None):
    top = S.OT if top is None else top
    r = (x1 - x0) / 2; ys = top - r * 0.95
    return St(x0, ys).A(x0 + r, ys, r, top - ys, 180, 0).L(x1, S.B)

def cup(x0, x1, S, top):
    r = (x1 - x0) / 2; ys = S.OB + r * 0.95
    return St(x0, top).L(x0, ys).A(x0 + r, ys, r, ys - S.OB, 180, 360)

def sshape(S, top, bot, wd):
    tot = top - bot; ru, rl = tot * 0.235, tot * 0.265; yu, yl = top - ru, bot + rl
    Ru, Rl = wd * 0.45, wd * 0.5; cx = Rl
    return St(cx + Ru * math.cos(R2(36)), yu + ru * math.sin(R2(36)), b=1).A(cx, yu, Ru, ru, 36, 270).A(cx, yl, Rl, rl, 90, -144).e()

def dm(S): return max(0.8 * S.d, S.w + 105)

# minúsculas
@g('a', 0x61, 'rs')
def _(S): d = S.d; return [St(d, S.XT).L(d, S.B), ell(d / 2, S.X / 2, d / 2, ry_x(S))], []
@g('b', 0x62, 'sr')
def _(S): d = S.d; return [St(0, S.AT).L(0, S.B), ell(d / 2, S.X / 2, d / 2, ry_x(S))], []
@g('c', 0x63, 'ro')
def _(S): R = S.d * 0.5; return [ell(R, S.X / 2, R, ry_x(S), 52, 308, b=1).e()], []
@g('d', 0x64, 'rs')
def _(S): d = S.d; return [St(d, S.AT).L(d, S.B), ell(d / 2, S.X / 2, d / 2, ry_x(S))], []
@g('e', 0x65, 'ro')
def _(S): R = S.d * 0.53; cy = S.X / 2; return [St(0, cy).L(2 * R, cy).A(R, cy, R, ry_x(S), 0, 318).e()], []
@g('f', 0x66, 'so')
def _(S):
    rf = S.d * 0.32; yF = S.AOT - rf * 0.95
    return [St(0, S.B).L(0, yF).A(rf, yF, rf, S.AOT - yF, 180, 90).L(rf * 1.4, S.AOT).e(), St(-S.d * 0.22, S.XT).L(S.d * 0.42, S.XT)], []
@g('g', 0x67, 'rs')
def _(S):
    d = S.d; yg = S.D * 0.2
    return [ell(d / 2, S.X / 2, d / 2, ry_x(S)), St(d, S.XT).L(d, yg).A(d / 2, yg, d / 2, yg - S.DB, 0, -155).e()], []
@g('h', 0x68, 'ss')
def _(S): return [St(0, S.B).L(0, S.AT), arch(0, S.d, S)], []
@g('i', 0x69, 'ss')
def _(S): return [St(0, S.B).L(0, S.XT)], [(0, S.X + S.gd + S.rd, S.rd)]
@g('j', 0x6a, 'ds')
def _(S):
    rj = S.d * 0.34; yj = S.DB + rj * 0.95
    return [St(0, S.XT).L(0, yj).A(-rj, yj, rj, yj - S.DB, 0, -100).e()], [(0, S.X + S.gd + S.rd, S.rd)]
@g('k', 0x6b, 'sd')
def _(S):
    dk = S.d * 0.86; yk = S.X * 0.32; u = 0.42
    return [St(0, S.B).L(0, S.AT), St(dk, S.XT).L(0, yk), St(u * dk, yk + u * (S.XT - yk)).L(dk * 1.04, S.B)], []
@g('l', 0x6c, 'so')
def _(S):
    rl = S.d * 0.3; yl = S.OB + rl * 0.95
    return [St(0, S.AT).L(0, yl).A(rl, yl, rl, yl - S.OB, 180, 270).L(rl * 1.3, S.OB).e()], []
@g('m', 0x6d, 'ss')
def _(S): m = dm(S); return [St(0, S.B).L(0, S.XT), arch(0, m, S), arch(m, 2 * m, S)], []
@g('n', 0x6e, 'ss')
def _(S): return [St(0, S.B).L(0, S.XT), arch(0, S.d, S)], []
@g('o', 0x6f, 'rr')
def _(S): R = S.d * 0.53; return [ell(R, S.X / 2, R, ry_x(S))], []
@g('p', 0x70, 'sr')
def _(S): d = S.d; return [St(0, S.DT).L(0, S.XT), ell(d / 2, S.X / 2, d / 2, ry_x(S))], []
@g('q', 0x71, 'rs')
def _(S): d = S.d; return [St(d, S.XT).L(d, S.DT), ell(d / 2, S.X / 2, d / 2, ry_x(S))], []
@g('r', 0x72, 'so')
def _(S):
    rr = S.d * 0.45; ys = S.OT - rr * 0.95
    return [St(0, S.B).L(0, S.XT), St(0, ys).A(rr, ys, rr, S.OT - ys, 180, 68).e()], []
@g('s', 0x73, 'rr')
def _(S): return [sshape(S, S.OT, S.OB, S.d * 0.9)], []
@g('t', 0x74, 'oo')
def _(S):
    rt = S.d * 0.3; yT = S.OB + rt * 0.95; top = S.X + (S.A - S.X) * 0.5
    return [St(0, top).L(0, yT).A(rt, yT, rt, yT - S.OB, 180, 270).L(rt * 1.3, S.OB).e(), St(-S.d * 0.22, S.XT).L(S.d * 0.42, S.XT)], []
@g('u', 0x75, 'ss')
def _(S): d = S.d; return [cup(0, d, S, S.XT), St(d, S.XT).L(d, S.B)], []
@g('v', 0x76, 'dd')
def _(S): v = S.d * 0.98; return [St(0, S.XT).L(v / 2, S.B).L(v, S.XT)], []
@g('w', 0x77, 'dd')
def _(S):
    W = max(S.d * 1.45, S.w * 2.6)
    return [St(0, S.XT).L(W * .25, S.B).L(W * .5, S.XT * 0.9).L(W * .75, S.B).L(W, S.XT)], []
@g('x', 0x78, 'dd')
def _(S): x = S.d * 0.92; return [St(0, S.XT).L(x, S.B), St(0, S.B).L(x, S.XT)], []
@g('y', 0x79, 'dd')
def _(S):
    y = S.d * 0.98; x2 = y * 0.34; t = (S.XT - S.B) / (S.XT - S.DT)
    return [St(y, S.XT).L(x2, S.DT).e(), St(0, S.XT).L(y + (x2 - y) * t, S.B)], []
@g('z', 0x7a, 'tt')
def _(S): z = S.d * 0.82; return [St(0, S.XT).L(z, S.XT).L(0, S.B).L(z, S.B)], []

# mayúsculas
@g('A', 0x41, 'dd')
def _(S):
    a = S.dc * 1.1; yb = S.C * 0.27; xl = (yb - S.B) / (S.CT - S.B) * a / 2
    return [St(0, S.B).L(a / 2, S.CT).L(a, S.B), St(xl, yb).L(a - xl, yb)], []
@g('B', 0x42, 'sr')
def _(S):
    dB = S.dc * 0.8; mid = (S.CT + S.B) / 2 + S.C * 0.03; ryu, ryl = (S.CT - mid) / 2, (mid - S.B) / 2
    rxu, rxl = min(ryu * 1.05, dB * 0.45), min(ryl * 1.05, dB * 0.5); xu, xl = dB * 0.92 - rxu, dB - rxl
    return [St(0, S.B).L(0, S.CT), St(0, S.CT).L(xu, S.CT).A(xu, (S.CT + mid) / 2, rxu, ryu, 90, -90).L(0, mid),
            St(0, mid).L(xl, mid).A(xl, (mid + S.B) / 2, rxl, ryl, 90, -90).L(0, S.B)], []
@g('C', 0x43, 'ro')
def _(S): R = S.dc * 0.58; return [ell(R, S.C / 2, R, ry_c(S), 48, 312, b=1).e()], []
@g('D', 0x44, 'sr')
def _(S):
    dD = S.dc * 0.95; ry = (S.CT - S.B) / 2; rx = min(ry, dD * 0.6); xs = dD - rx
    return [St(0, S.B).L(0, S.CT), St(0, S.CT).L(xs, S.CT).A(xs, (S.CT + S.B) / 2, rx, ry, 90, -90).L(0, S.B)], []
@g('E', 0x45, 'so')
def _(S):
    e = S.dc * 0.72; ym = (S.CT + S.B) / 2
    return [St(e, S.CT).L(0, S.CT).L(0, S.B).L(e, S.B), St(0, ym).L(e * 0.88, ym)], []
@g('F', 0x46, 'so')
def _(S):
    e = S.dc * 0.72; ym = (S.CT + S.B) / 2 - S.C * 0.02
    return [St(e, S.CT).L(0, S.CT).L(0, S.B), St(0, ym).L(e * 0.85, ym)], []
@g('G', 0x47, 'rr')
def _(S): R = S.dc * 0.58; return [ell(R, S.C / 2, R, ry_c(S), 48, 360, b=1).L(R * 1.12, S.C / 2)], []
@g('H', 0x48, 'ss')
def _(S):
    d = S.dc; ym = (S.CT + S.B) / 2
    return [St(0, S.B).L(0, S.CT), St(d, S.B).L(d, S.CT), St(0, ym).L(d, ym)], []
@g('I', 0x49, 'ss')
def _(S): return [St(0, S.B).L(0, S.CT)], []
@g('J', 0x4a, 'os')
def _(S):
    dJ = S.dc * 0.7; r = dJ / 2; yJ = S.OB + r * 0.95
    return [St(dJ, S.CT).L(dJ, yJ).A(r, yJ, r, yJ - S.OB, 0, -168).e()], []
@g('K', 0x4b, 'sd')
def _(S):
    k = S.dc * 0.85; yk = S.C * 0.33; u = 0.42
    return [St(0, S.B).L(0, S.CT), St(k, S.CT).L(0, yk), St(u * k, yk + u * (S.CT - yk)).L(k * 1.04, S.B)], []
@g('L', 0x4c, 'so')
def _(S): return [St(0, S.CT).L(0, S.B).L(S.dc * 0.68, S.B)], []
@g('M', 0x4d, 'ss')
def _(S): m = S.dc * 1.25; return [St(0, S.B).L(0, S.CT).L(m / 2, S.C * 0.3).L(m, S.CT).L(m, S.B)], []
@g('N', 0x4e, 'ss')
def _(S): d = S.dc; return [St(0, S.B).L(0, S.CT).L(d, S.B).L(d, S.CT)], []
@g('O', 0x4f, 'rr')
def _(S): R = S.dc * 0.6; return [ell(R, S.C / 2, R, ry_c(S))], []
def _bowl(S, pm, dP):
    ry = (S.CT - pm) / 2; rx = min(ry * 1.05, dP * 0.55); xp = dP - rx
    return St(0, S.CT).L(xp, S.CT).A(xp, (S.CT + pm) / 2, rx, ry, 90, -90).L(0, pm), xp
@g('P', 0x50, 'sr')
def _(S): b, _x = _bowl(S, S.C * 0.42, S.dc * 0.8); return [St(0, S.B).L(0, S.CT), b], []
@g('Q', 0x51, 'rr')
def _(S): R = S.dc * 0.6; return [ell(R, S.C / 2, R, ry_c(S)), St(R * 1.2, S.C * 0.2).L(R * 2.02, -S.C * 0.03)], []
@g('R', 0x52, 'sd')
def _(S):
    pm = S.C * 0.44; dP = S.dc * 0.8; b, xp = _bowl(S, pm, dP)
    return [St(0, S.B).L(0, S.CT), b, St(xp * 0.85, pm).L(dP * 1.02, S.B)], []
@g('S', 0x53, 'rr')
def _(S): return [sshape(S, S.COT, S.OB, S.dc * 0.78)], []
@g('T', 0x54, 'tt')
def _(S): t = S.dc * 0.94; return [St(0, S.CT).L(t, S.CT), St(t / 2, S.CT).L(t / 2, S.B)], []
@g('U', 0x55, 'ss')
def _(S): d = S.dc; return [cup(0, d, S, S.CT).L(d, S.CT)], []
@g('V', 0x56, 'dd')
def _(S): v = S.dc * 1.06; return [St(0, S.CT).L(v / 2, S.B).L(v, S.CT)], []
@g('W', 0x57, 'dd')
def _(S):
    W = max(S.dc * 1.62, S.w * 3.4)
    return [St(0, S.CT).L(W * .25, S.B).L(W * .5, S.CT * 0.97).L(W * .75, S.B).L(W, S.CT)], []
@g('X', 0x58, 'dd')
def _(S): x = S.dc * 0.98; return [St(0, S.CT).L(x, S.B), St(0, S.B).L(x, S.CT)], []
@g('Y', 0x59, 'dd')
def _(S):
    y = S.dc * 1.04; yy = S.C * 0.42
    return [St(0, S.CT).L(y / 2, yy).L(y, S.CT), St(y / 2, yy).L(y / 2, S.B)], []
@g('Z', 0x5a, 'tt')
def _(S): z = S.dc * 0.86; return [St(0, S.CT).L(z, S.CT).L(0, S.B).L(z, S.B)], []

# cifras (ancho tabular en Sans y Regular)
def fw(S): return S.dc * 0.8
@g('zero', 0x30, 'TT')
def _(S): f = fw(S); return [ell(f / 2, S.C / 2, f / 2, ry_c(S))], []
@g('one', 0x31, 'TT')
def _(S): f = fw(S); return [St(f * 0.12, S.C * 0.76).L(f * 0.56, S.CT).L(f * 0.56, S.B)], []
@g('two', 0x32, 'TT')
def _(S):
    f = fw(S); y2 = S.COT - f / 2 * 0.95
    st = St(0, 0, b=1); st.ops = [['M', (f / 2 + f / 2 * math.cos(R2(165)), y2 + (S.COT - y2) * math.sin(R2(165)))]]; st.p = st.ops[0][1]
    return [st.A(f / 2, y2, f / 2, S.COT - y2, 165, -28).L(f * 0.02, S.B).L(f, S.B)], []
@g('three', 0x33, 'TT')
def _(S):
    f = fw(S); mid = S.C * 0.56; ru, rl = (S.COT - mid) / 2, (mid - S.OB) / 2
    return [ell(f / 2, mid + ru, f * 0.42, ru, 150, -90, b=1).L(f * 0.3, mid),
            St(f * 0.3, mid).L(f / 2, mid).A(f / 2, mid - rl, f * 0.5, rl, 90, -150).e()], []
@g('four', 0x34, 'TT')
def _(S): f = fw(S); return [St(f * 0.72, S.B).L(f * 0.72, S.CT).L(0, S.C * 0.3).L(f, S.C * 0.3)], []
@g('five', 0x35, 'TT')
def _(S):
    f = fw(S); top = S.C * 0.6; y5 = (top + S.OB) / 2; ry = (top - S.OB) / 2
    x5, yy = f / 2 + f / 2 * math.cos(R2(145)), y5 + ry * math.sin(R2(145))
    return [St(f * 0.88, S.CT).L(f * 0.12, S.CT).L(x5, yy).A(f / 2, y5, f / 2, ry, 145, -150).e()], []
def _six(S):
    f = fw(S); r6 = S.C * 0.29; y6 = S.OB + r6
    return [ell(f / 2, y6, f / 2, r6), St(0, y6).A(f * 0.55, y6, f * 0.55, S.COT - y6, 180, 62).e()], []
@g('six', 0x36, 'TT')
def _(S): return _six(S)
@g('seven', 0x37, 'TT')
def _(S): f = fw(S); return [St(0, S.CT).L(f, S.CT).L(f * 0.28, S.B)], []
@g('eight', 0x38, 'TT')
def _(S):
    f = fw(S); mid = S.C * 0.55
    return [ell(f / 2, (S.OB + mid) / 2, f / 2, (mid - S.OB) / 2), ell(f / 2, (mid + S.COT) / 2, f * 0.43, (S.COT - mid) / 2)], []
@g('nine', 0x39, 'TT')
def _(S): f = fw(S); st, dt = _six(S); return xf(st, dt, lambda p: (f - p[0], S.C - p[1]))

# puntuación y símbolos
@g('space', (0x20, 0xA0), 'zz')
def _(S): return [], [], S.space
@g('period', 0x2e, 'pp')
def _(S): return [], [(0, S.rd, S.rd)]
def _comma(S): return [St(S.rd * 0.3, S.rd * 0.6, wf=0.85).L(-S.rd * 0.5, -S.rd * 2.1)], [(0, S.rd, S.rd)]
@g('comma', 0x2c, 'pp')
def _(S): return _comma(S)
@g('colon', 0x3a, 'pp')
def _(S): return [], [(0, S.rd, S.rd), (0, S.X - S.rd, S.rd)]
@g('semicolon', 0x3b, 'pp')
def _(S): st, dt = _comma(S); return st, dt + [(0, S.X - S.rd, S.rd)]
def _excl(S): return [St(0, S.CT).L(0, S.C * 0.32)], [(0, S.rd, S.rd)]
@g('exclam', 0x21, 'pp')
def _(S): return _excl(S)
@g('exclamdown', 0xA1, 'pp')
def _(S): st, dt = _excl(S); return xf(st, dt, lambda p: (-p[0], S.X - p[1]))
def _ques(S):
    rq = S.d * 0.48; ryq = S.C * 0.24; yq = S.COT - ryq
    return [ell(rq, yq, rq, ryq, 160, -90, b=1).L(rq, S.C * 0.31)], [(rq, S.rd, S.rd)]
@g('question', 0x3f, 'pp')
def _(S): return _ques(S)
@g('questiondown', 0xBF, 'pp')
def _(S): st, dt = _ques(S); return xf(st, dt, lambda p: (-p[0], S.X - p[1]))
@g('quotesingle', 0x27, 'pp')
def _(S): return [St(0, S.CT).L(0, S.C * 0.66)], []
@g('quotedbl', 0x22, 'pp')
def _(S): gq = S.w + S.d * 0.25; return [St(0, S.CT).L(0, S.C * 0.66), St(gq, S.CT).L(gq, S.C * 0.66)], []
def _qr(S, dx=0):
    st, dt = _comma(S); return xf(st, dt, lambda p: (p[0] + dx, p[1] + S.C - 2 * S.rd))
def _ql(S, dx=0):
    st, dt = _comma(S); K = S.CT - 2.1 * S.rd
    return xf(st, dt, lambda p: (dx - p[0], K - p[1]))
@g('quoteright', 0x2019, 'pp')
def _(S): return _qr(S)
@g('quoteleft', 0x2018, 'pp')
def _(S): return _ql(S)
@g('quotedblright', 0x201D, 'pp')
def _(S):
    gq = S.rd * 2 + S.w * 0.5; a, b = _qr(S); c, d = _qr(S, gq); return a + c, b + d
@g('quotedblleft', 0x201C, 'pp')
def _(S):
    gq = S.rd * 2 + S.w * 0.5; a, b = _ql(S); c, d = _ql(S, gq); return a + c, b + d
def _bar(S, wd, y): return [St(0, y).L(wd, y)], []
@g('hyphen', (0x2D, 0x2010), 'pp')
def _(S): return _bar(S, S.d * 0.6, S.X * 0.47)
@g('endash', 0x2013, 'pp')
def _(S): return _bar(S, S.d * 1.1, S.X * 0.47)
@g('emdash', 0x2014, 'zz')
def _(S): return _bar(S, 1000 - S.w - 40, S.X * 0.47)
@g('underscore', 0x5F, 'zz')
def _(S): return _bar(S, S.d * 1.2, -110)
@g('slash', 0x2F, 'pp')
def _(S): return [St(0, S.D * 0.45).L(S.dc * 0.55, S.AT)], []
@g('backslash', 0x5C, 'pp')
def _(S): return [St(0, S.AT).L(S.dc * 0.55, S.D * 0.45)], []
@g('bar', (0x7C, 0xA6), 'ss')
def _(S): return [St(0, S.DT).L(0, S.AT)], []
def _paren(S):
    rp = S.dc * 0.6; cy = (S.AT + S.DT) / 2; ry = (S.AT - S.DT) / 2 / math.sin(R2(65))
    return [ell(rp, cy, rp, ry, 115, 245)], []
@g('parenleft', 0x28, 'rp')
def _(S): return _paren(S)
@g('parenright', 0x29, 'pr')
def _(S): st, dt = _paren(S); return xf(st, dt, lambda p: (-p[0], p[1]))
def _brk(S): db = S.d * 0.42; return [St(db, S.AT).L(0, S.AT).L(0, S.DT).L(db, S.DT)], []
@g('bracketleft', 0x5B, 'sp')
def _(S): return _brk(S)
@g('bracketright', 0x5D, 'ps')
def _(S): st, dt = _brk(S); return xf(st, dt, lambda p: (-p[0], p[1]))
def _brc(S):
    db = S.d * 0.42; H = S.AT - S.DT; cy = (S.AT + S.DT) / 2; x = db * 0.45
    return [St(db, S.AT).L(x, S.AT).L(x, cy + H * 0.07).L(0, cy).L(x, cy - H * 0.07).L(x, S.DT).L(db, S.DT)], []
@g('braceleft', 0x7B, 'pp')
def _(S): return _brc(S)
@g('braceright', 0x7D, 'pp')
def _(S): st, dt = _brc(S); return xf(st, dt, lambda p: (-p[0], p[1]))
def _chev(S, x):
    gw, gh, cy = S.X * 0.22, S.X * 0.24, S.X * 0.47
    return St(x + gw, cy + gh).L(x, cy).L(x + gw, cy - gh)
def _gw(S): return S.X * 0.22 + S.w * 0.95
@g('guillemotleft', 0xAB, 'pp')
def _(S): return [_chev(S, 0), _chev(S, _gw(S))], []
@g('guillemotright', 0xBB, 'pp')
def _(S): return xf([_chev(S, 0), _chev(S, _gw(S))], [], lambda p: (-p[0], p[1]))
@g('guilsinglleft', 0x2039, 'pp')
def _(S): return [_chev(S, 0)], []
@g('guilsinglright', 0x203A, 'pp')
def _(S): return xf([_chev(S, 0)], [], lambda p: (-p[0], p[1]))
@g('ellipsis', 0x2026, 'pp')
def _(S): s = 2 * S.rd + S.w * 0.6; return [], [(i * s, S.rd, S.rd) for i in range(3)]
@g('periodcentered', 0xB7, 'pp')
def _(S): return [], [(0, S.X * 0.48, S.rd)]
@g('bullet', 0x2022, 'pp')
def _(S): return [], [(0, S.X * 0.48, S.rd * 1.6)]
@g('asterisk', 0x2A, 'pp')
def _(S):
    c, ra = S.C * 0.74, S.C * 0.15
    return [St(-ra * math.cos(R2(a)), c - ra * math.sin(R2(a)), wf=0.85).L(ra * math.cos(R2(a)), c + ra * math.sin(R2(a))) for a in (90, 30, 150)], []
@g('numbersign', 0x23, 'pp')
def _(S):
    d = S.dc; t, b = S.C * 0.82, S.C * 0.02; sl = (t - b) * 0.14
    return [St(d * 0.3, b).L(d * 0.3 + sl, t), St(d * 0.66, b).L(d * 0.66 + sl, t),
            St(0.04 * d, S.C * 0.3).L(d * 0.9, S.C * 0.3), St(0.1 * d, S.C * 0.54).L(d * 0.96, S.C * 0.54)], []
@g('percent', 0x25, 'pp')
def _(S):
    W = S.dc * 1.1; r, ry = S.dc * 0.2, S.C * 0.16
    return [ell(r, S.CT - ry, r, ry, wf=0.9), ell(W - r, S.B + ry, r, ry, wf=0.9), St(W * 0.2, S.B).L(W * 0.8, S.CT, ) .L(W * 0.8, S.CT)], []
@g('dollar', 0x24, 'rr')
def _(S):
    wd = S.dc * 0.78; x = wd * 0.5
    return [sshape(S, S.COT, S.OB, wd), St(x, S.COT + S.C * 0.07, wf=0.9).L(x, S.OB - S.C * 0.07)], []
@g('at', 0x40, 'rr')
def _(S):
    cy = (S.C + S.D * 0.4) / 2; R = (S.C - S.D * 0.4) / 2 - S.h; ri = R * 0.4; cx = R
    return [ell(cx, cy, ri, ri * 1.05, wf=0.85),
            St(cx + ri, cy + ri, wf=0.85).L(cx + ri, cy - ri * 0.5).C((cx + ri, cy - ri * 1.2), (cx + R, cy - ri * 1.2), (cx + R, cy)).A(cx, cy, R, R * 0.95, 0, 318)], []
@g('ampersand', 0x26, 'rd')
def _(S):
    W = S.dc; yc = S.C * 0.77; rx = W * 0.21; ry = S.COT - yc
    bx, bt = W * 0.4, yc - ry * 0.85; by = (S.OB + bt) / 2; bry = (bt - S.OB) / 2; brx = W * 0.4
    return [ell(W * 0.36, yc, rx, ry),
            St(W * 0.36 - rx * 0.75, yc - ry * 0.66).L(W * 1.02, S.B),
            St(W * 0.36 + rx * 0.7, yc - ry * 0.7).A(bx, by, brx, bry, 70, 330).L(W * 0.98, S.C * 0.4)], []
@g('degree', 0xB0, 'pp')
def _(S): r = S.C * 0.12; return [ell(r, S.CT - r, r, r, wf=0.8)], []
def _small(S, name, s, dx, dy, wf):
    st, dt = G[name][2](S)[:2]
    for x in st: x.wf = wf
    return xf(st, dt, lambda p: (dx + s * p[0], dy + s * p[1]), s)
@g('ordfeminine', 0xAA, 'pp')
def _(S):
    st, dt = _small(S, 'a', 0.58, 0, S.C - 0.58 * (S.X + S.o), 0.75)
    return st + [St(0, S.C * 0.36, wf=0.75).L(S.d * 0.58, S.C * 0.36)], dt
@g('ordmasculine', 0xBA, 'pp')
def _(S):
    st, dt = _small(S, 'o', 0.58, 0, S.C - 0.58 * (S.X + S.o), 0.75)
    return st + [St(0, S.C * 0.36, wf=0.75).L(S.d * 0.58 * 1.06, S.C * 0.36)], dt
@g('cent', 0xA2, 'ro')
def _(S):
    st, dt = G['c'][2](S); x = S.d * 0.55
    return st + [St(x, S.OB - S.X * 0.14, wf=0.85).L(x, S.OT + S.X * 0.14)], dt
@g('euro', 0x20AC, 'ro')
def _(S):
    R = S.dc * 0.56; x0 = S.dc * 0.14
    return [ell(x0 + R, S.C / 2, R, ry_c(S), 50, 310, b=1).e(),
            St(0, S.C * 0.58, wf=0.85).L(S.dc * 0.72, S.C * 0.58), St(0, S.C * 0.42, wf=0.85).L(S.dc * 0.66, S.C * 0.42)], []
def _ring(S): R = ry_c(S); return ell(R, S.C / 2, R, R, wf=0.7), R
@g('copyright', 0xA9, 'rr')
def _(S): o, R = _ring(S); return [o, ell(R, S.C / 2, R * 0.46, R * 0.5, 48, 312, wf=0.7)], []
@g('registered', 0xAE, 'rr')
def _(S):
    o, R = _ring(S); s = 0.42; dP = S.dc * 0.8
    st, dt = _small(S, 'R', s, R - s * dP * 0.51, S.C / 2 - s * S.C / 2, 0.7); return [o] + st, dt
@g('trademark', 0x2122, 'pp')
def _(S):
    s = 0.38; y = S.C - s * S.C
    a, _1 = _small(S, 'T', s, 0, y, 0.7); b, _2 = _small(S, 'M', s, s * S.dc * 0.94 + S.w * 0.9, y, 0.7); return a + b, []
def _math(S): return S.X * 0.5, S.dc * 0.74
@g('plus', 0x2B, 'pp')
def _(S): my, mw = _math(S); return [St(0, my).L(mw, my), St(mw / 2, my - mw / 2).L(mw / 2, my + mw / 2)], []
@g('minus', 0x2212, 'pp')
def _(S): my, mw = _math(S); return [St(0, my).L(mw, my)], []
@g('equal', 0x3D, 'pp')
def _(S):
    my, mw = _math(S); sp = (2 * S.h + S.X * 0.15) / 2
    return [St(0, my + sp).L(mw, my + sp), St(0, my - sp).L(mw, my - sp)], []
@g('less', 0x3C, 'pp')
def _(S): my, mw = _math(S); return [St(mw, my + mw * 0.42).L(0, my).L(mw, my - mw * 0.42)], []
@g('greater', 0x3E, 'pp')
def _(S): my, mw = _math(S); return [St(0, my + mw * 0.42).L(mw, my).L(0, my - mw * 0.42)], []
@g('multiply', 0xD7, 'pp')
def _(S):
    my, mw = _math(S); a = mw * 0.36
    return [St(-a, my - a).L(a, my + a), St(-a, my + a).L(a, my - a)], []
@g('divide', 0xF7, 'pp')
def _(S):
    my, mw = _math(S); dd = S.h + S.rd + S.X * 0.1
    return [St(0, my).L(mw, my)], [(mw / 2, my + dd, S.rd), (mw / 2, my - dd, S.rd)]
@g('asciicircum', 0x5E, 'pp')
def _(S): a = S.dc * 0.3; return [St(0, S.C * 0.55).L(a, S.CT).L(2 * a, S.C * 0.55)], []
def _tilde(S, cx, y0, tw, th, wf=0.85):
    return St(cx - tw / 2, y0 + th * 0.1, wf=wf).C((cx - tw * 0.15, y0 + th * 1.25), (cx + tw * 0.15, y0 - th * 0.25), (cx + tw / 2, y0 + th * 0.9))
@g('asciitilde', 0x7E, 'pp')
def _(S): return [_tilde(S, 0, S.X * 0.4, S.dc * 0.75, S.X * 0.2)], []


# acentos
def accent(kind, cx, S, cap):
    sc = 0.8 if cap else 1.0
    y0 = (S.C * 1.07 if cap else S.X * 1.13) + S.h
    aw, ha = S.d * 0.15 * sc, S.X * 0.24 * sc
    if kind == 'acute': return [St(cx - aw, y0, wf=0.92).L(cx + aw * 1.1, y0 + ha)], []
    if kind == 'grave': return [St(cx + aw, y0, wf=0.92).L(cx - aw * 1.1, y0 + ha)], []
    if kind == 'dieresis':
        dx = S.rd + S.w * 0.45; r = S.rd * 0.95
        return [], [(cx - dx, y0 - S.h + r, r), (cx + dx, y0 - S.h + r, r)]
    if kind == 'tilde': return [_tilde(S, cx, y0, S.d * 0.72 * sc, S.X * 0.16 * sc)], []

def with_acc(base, kind, cap=False, dotless=False):
    def f(S):
        st, dt = G[base][2](S)[:2]
        if dotless: dt = []
        xs = [p[0] for s in st for p in s.pts()] + [x for x, _y, _r in dt]
        a, b = accent(kind, (min(xs) + max(xs)) / 2, S, cap)
        return st + a, dt + b
    return f

for nm, u, b, kd, cap in [('aacute', 0xE1, 'a', 'acute', 0), ('eacute', 0xE9, 'e', 'acute', 0), ('iacute', 0xED, 'i', 'acute', 0),
                          ('oacute', 0xF3, 'o', 'acute', 0), ('uacute', 0xFA, 'u', 'acute', 0), ('udieresis', 0xFC, 'u', 'dieresis', 0),
                          ('ntilde', 0xF1, 'n', 'tilde', 0), ('Aacute', 0xC1, 'A', 'acute', 1), ('Eacute', 0xC9, 'E', 'acute', 1),
                          ('Iacute', 0xCD, 'I', 'acute', 1), ('Oacute', 0xD3, 'O', 'acute', 1), ('Uacute', 0xDA, 'U', 'acute', 1),
                          ('Udieresis', 0xDC, 'U', 'dieresis', 1), ('Ntilde', 0xD1, 'N', 'tilde', 1)]:
    G[nm] = ([u], G[b][1], with_acc(b, kd, cap, dotless=(b == 'i')))
for nm, u, kd in [('acute', 0xB4, 'acute'), ('grave', 0x60, 'grave'), ('dieresis', 0xA8, 'dieresis')]:
    G[nm] = ([u], 'pp', (lambda kd: lambda S: accent(kd, 0, S, False))(kd))
