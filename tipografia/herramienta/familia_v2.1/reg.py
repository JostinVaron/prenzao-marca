"""Prenzao Regular v2.1: misma construcción de la Bold (pan + cintura + gota), más liviana."""
from blocks import Glyph, F, X, T, DS, G
GL0, GW0 = 704 / 3, 128.0
s = 150.0; gl = 1.25; gc = 1.70; ge = 1.06; gm = 0.85    # asta; escala de gota: minúsc., mayúsc., ranuras E/M/N, bolsas B/8
rc_b, rc_s, WA = 120, 80, 20
def Gy(**k): k.setdefault('waist', WA); k.setdefault('rf', 35); return Glyph(**k)
# ---- minúsculas
c = GW0 * gl; Lg = GL0 * gl; wl = (X - F - Lg) / 2; W2 = 2 * s + c; cx2 = s + c / 2; hb = s * 0.55
ce = GW0 * ge; sm = s * 0.9; Wm = 3 * sm + 2 * ce
def o_(rc=rc_b): return Gy(rc=rc).R(0, F, W2, X).hole(cx2, F + wl, 0, gl)
def notch(g, x): return g.cutpoly([(x - 26, X + 60), (x + 26, X + 60), (x, X - 55)])
yA, yB = F + (X - F) * 0.69, F + (X - F) * 0.31
L = {}
L['a'] = lambda: notch(o_().S(W2 - s * 0.5, F, W2, X), W2 - s * 0.62)
L['b'] = lambda: o_().R(0, F, s, T).S(0, F, s * 0.5, X)
L['c'] = lambda: Gy(rc=rc_b).R(0, F, W2, X).sl(s * 0.78, (F + X) / 2, 'right', W2 + 80, ge)
L['d'] = lambda: o_().R(W2 - s, F, W2, T).S(W2 - s * 0.5, F, W2, X)
L['e'] = lambda: Gy(rc=rc_b).R(0, F, W2, X).hole((W2 - GL0 * ge) / 2, X - wl * 0.9 - ce / 2, 90, ge).ch(W2 * 0.5, F + wl * 1.1, 'right', W2 + 80, 26)
L['f'] = lambda: Gy(rc=rc_s).R(0, F, s, T).R(0, T - hb, s + 130, T).R(-80, X - hb, s + 100, X)
L['g'] = lambda: notch(o_().R(W2 - s, DS, W2, X).R(0, DS, W2, DS + hb).S(W2 - s * 0.5, F - 40, W2, X), W2 - s * 0.62)
L['h'] = lambda: Gy(rc=rc_b).R(0, F, s, T).R(0, F, W2, X).sl(cx2, X - wl, 'down', F - 80, gl)
L['i'] = lambda: Gy(rc=rc_s).R(0, F, s, X).D(s / 2, X + 135, s * 1.1, s * 1.0)
L['dotlessi'] = lambda: Gy(rc=rc_s).R(0, F, s, X)
L['j'] = lambda: Gy(rc=rc_s).R(0, DS, s, X).R(-130, DS, s, DS + hb).D(s / 2, X + 135, s * 1.1, s * 1.0)
L['k'] = lambda: Gy(rc=rc_s).R(0, F, s, T).R(0, F, 2 * s + ce, X).cutpoly([(2 * s + ce + 80, X + 80), (s + 30, (F + X) / 2), (2 * s + ce + 80, F - 80)])
L['l'] = lambda: Gy(rc=rc_s).R(0, F, s, T).R(0, F, s + 90, F + hb)
L['m'] = lambda: Gy(rc=rc_b).R(0, F, Wm, X).sl(sm + ce / 2, X - wl, 'down', F - 80, ge).sl(2 * sm + 1.5 * ce, X - wl, 'down', F - 80, ge)
L['n'] = lambda: Gy(rc=rc_b).R(0, F, W2, X).sl(cx2, X - wl, 'down', F - 80, gl)
L['o'] = lambda: o_(150)
L['p'] = lambda: notch(o_().R(0, DS, s, X).S(0, F + wl, s * 0.5, X), s * 0.62)
L['q'] = lambda: notch(o_().R(W2 - s, DS, W2, X).S(W2 - s * 0.5, F + wl, W2, X), W2 - s * 0.62)
L['r'] = lambda: Gy(rc=rc_s).R(0, F, s, X).R(0, X - hb - 30, s + 150, X)
L['s'] = lambda: Gy(rc=rc_b).R(0, F, W2, X).ch(W2 * 0.36, yA, 'right', W2 + 80, 28).ch(W2 * 0.64, yB, 'left', -80, 28)
L['t'] = lambda: Gy(rc=rc_s).R(0, F, s, X + 150).R(-80, X - hb, s + 100, X).R(0, F, s + 90, F + hb)
L['u'] = lambda: Gy(rc=rc_b).R(0, F, W2, X).sl(cx2, F + wl, 'up', X + 80, gl)
L['v'] = lambda: Gy(rc=rc_s).P([(0, X), (W2, X), (W2 - 95, F), (95, F)]).sl(cx2, F + wl, 'up', X + 80, gl)
L['w'] = lambda: Gy(rc=rc_s).P([(0, X), (Wm, X), (Wm - 95, F), (95, F)]).sl(sm + ce / 2, F + wl, 'up', X + 80, ge).sl(2 * sm + 1.5 * ce, F + wl, 'up', X + 80, ge)
def _x(W, y0, y1, k=1.0):
    m = (y0 + y1) / 2
    return Gy(rc=rc_s).R(0, y0, W, y1).cutpoly([(W / 2 - 80 * k, y1 + 80), (W / 2 + 80 * k, y1 + 80), (W / 2, m + 60 * k)]).cutpoly([(W / 2 - 80 * k, y0 - 80), (W / 2 + 80 * k, y0 - 80), (W / 2, m - 60 * k)]).cutpoly([(-80, m + 60 * k), (-80, m - 60 * k), (s * 0.55, m)]).cutpoly([(W + 80, m + 60 * k), (W + 80, m - 60 * k), (W - s * 0.55, m)])
L['x'] = lambda: _x(W2, F, X)
L['y'] = lambda: Gy(rc=rc_b).R(0, F, W2, X).sl(cx2, F + wl, 'up', X + 80, gl).R(W2 - s, DS, W2, F + 5).R(25, DS, W2, DS + hb)
L['z'] = lambda: Gy(rc=50).R(0, F, W2, X).cl((-90, (F + X) / 2 + 5), (W2 * 0.74, yA + 25), 28).cl((W2 + 90, (F + X) / 2 - 5), (W2 * 0.26, yB - 25), 28)
# ---- mayúsculas
cC = GW0 * gc; LC = GL0 * gc; wc = (T - F - LC) / 2; W = 2 * s + cC; cy = (F + T) / 2; cE = GW0 * ge
gs_ = gm; LS = GL0 * gs_
U = {}
U['A'] = lambda: Gy(rc=rc_s).P([(0, F), (W, F), (W * 0.78, T), (W * 0.22, T)]).hole(W / 2, T - s * 0.75 - LS, 0, gs_).sl(W / 2, 250, 'down', F - 80, ge)
U['B'] = lambda: Gy(rc=rc_b).R(0, F, W, T).S(0, F, s * 0.5, T).hole(s + cC / 2 - 15, F + 95, 0, gs_ * 0.8).hole(s + cC / 2 - 15, T - 95 - LS * 0.8, 0, gs_ * 0.8).ch(W - s * 0.45, cy, 'right', W + 80, 26)
U['C'] = lambda: Gy(rc=rc_b + 30).R(0, F, W, T).sl(s * 0.85, cy, 'right', W + 80, gc * 0.75)
U['D'] = lambda: Gy(rc=rc_b + 30).R(0, F, W, T).S(0, F, s * 0.5, T).hole(s + cC / 2, F + wc, 0, gc)
yE1, yE2 = F + (T - F - 2 * cE) / 3 + cE / 2, T - (T - F - 2 * cE) / 3 - cE / 2
U['E'] = lambda: Gy(rc=rc_s).R(0, F, W * 0.9, T).sl(s * 0.95, yE1, 'right', W + 80, ge).sl(s * 0.95, yE2, 'right', W + 80, ge)
U['F'] = lambda: Gy(rc=rc_s).R(0, F, s, T).R(0, T - (yE2 - yE1) / 2 + 10 - 70, W * 0.9, T).R(0, yE1 + 50, W * 0.78, yE2 - 75)
U['G'] = lambda: Gy(rc=rc_b + 30).R(0, F, W, T).sl(s * 0.85, cy + 130, 'right', W + 80, ge).hole(s * 0.85, cy - 150, 90, ge * 0.85)
U['H'] = lambda: Gy(rc=rc_s).R(0, F, W, T).sl(s + cC / 2, cy - s / 2, 'down', F - 80, gc).sl(s + cC / 2, cy + s / 2, 'up', T + 80, gc)
U['I'] = lambda: Gy(rc=rc_s).R(0, F, s, T)
U['J'] = lambda: Gy(rc=rc_s).R(W - s, F, W, T).R(0, F, W, T * 0.5).sl((W - s) / 2, F + s * 0.85, 'up', T * 0.5 + 80, ge)
U['K'] = lambda: Gy(rc=rc_s).R(0, F, s, T).R(0, F, W * 1.02, T).cutpoly([(W * 1.02 + 90, T + 90), (s + 35, cy), (W * 1.02 + 90, F - 90)])
U['L'] = lambda: Gy(rc=rc_s).R(0, F, s, T).R(0, F, W * 0.86, F + s)
WM = 2 * s + 2.3 * cC
U['M'] = lambda: Gy(rc=rc_s).R(0, F, WM, T).cutpoly([(s, F - 80), (WM / 2 - s * 0.55, F - 80), (s, T - s * 1.15)]).cutpoly([(WM - s, F - 80), (WM / 2 + s * 0.55, F - 80), (WM - s, T - s * 1.15)]).cutpoly([(s * 1.05, T + 80), (WM - s * 1.05, T + 80), (WM / 2, F + s * 1.2)])
U['N'] = lambda: Gy(rc=rc_s).R(0, F, W, T).cutpoly([(s, F - 80), (W - s * 0.95, F - 80), (s, T - s * 1.15)]).cutpoly([(W - s, T + 80), (s * 0.95, T + 80), (W - s, F + s * 1.15)])
U['O'] = lambda: Gy(rc=rc_b + 60).R(0, F, W, T).hole(s + cC / 2, F + wc, 0, gc)
U['P'] = lambda: Gy(rc=rc_s).R(0, F, s, T).R(0, F + 704 * 0.34, W, T).hole(s + cC / 2, F + 704 * 0.34 + s * 0.7, 0, gs_ * 0.95)
U['Q'] = lambda: Gy(rc=rc_b + 60).R(0, F, W, T).hole(s + cC / 2, F + wc, 0, gc).R(W * 0.5, F - 90, W * 1.02, F + 120, 45)
U['R'] = lambda: Gy(rc=rc_s).R(0, F, s, T).R(0, F + 704 * 0.4, W, T, 150).hole(s + cC / 2 - 10, F + 704 * 0.4 + s * 0.6, 0, gs_ * 0.85).P([(W * 0.33, F + 704 * 0.45), (W * 0.33 + s * 1.15, F + 704 * 0.45), (W * 1.03, F), (W * 1.03 - s * 1.15, F)], 40)
U['S'] = lambda: Gy(rc=rc_b + 30).R(0, F, W, T).ch(W * 0.32, F + 704 * 0.69, 'right', W + 80, 30).ch(W * 0.68, F + 704 * 0.31, 'left', -80, 30)
U['T'] = lambda: Gy(rc=rc_s).R(0, T - s, W * 1.05, T).R(W * 0.525 - s / 2, F, W * 0.525 + s / 2, T)
U['U'] = lambda: Gy(rc=rc_b).R(0, F, W, T).sl(s + cC / 2, F + s, 'up', T + 80, gc)
U['V'] = lambda: Gy(rc=rc_s).P([(0, T), (W, T), (W * 0.8, F), (W * 0.2, F)]).sl(W / 2, F + s * 0.9, 'up', T + 80, gc)
U['W'] = lambda: Gy(rc=rc_s).R(0, F, WM, T).cutpoly([(s, T + 80), (WM / 2 - s * 0.55, T + 80), (s, F + s * 1.15)]).cutpoly([(WM - s, T + 80), (WM / 2 + s * 0.55, T + 80), (WM - s, F + s * 1.15)]).cutpoly([(s * 1.05, F - 80), (WM - s * 1.05, F - 80), (WM / 2, T - s * 1.2)])
U['X'] = lambda: _x(W * 1.02, F, T, 1.25)
U['Y'] = lambda: Gy(rc=rc_s).R(0, T * 0.42, W, T).sl(W / 2, T * 0.42 + s * 0.75, 'up', T + 80, ge * 1.2).R(W / 2 - s / 2, F, W / 2 + s / 2, T * 0.5)
U['Z'] = lambda: Gy(rc=50).R(0, F, W, T).cl((-90, cy + 5), (W * 0.74, F + 704 * 0.69 + 30), 30).cl((W + 90, cy - 5), (W * 0.26, F + 704 * 0.31 - 30), 30)
# ---- cifras (tabulares)
Wd = 2 * s + cE * 1.05
D = {}
D['zero'] = lambda: Gy(rc=rc_b + 30).R(0, F, Wd, T).hole(Wd / 2, F + (704 - GL0 * 1.3) / 2, 0, 1.3)
D['one'] = lambda: Gy(rc=rc_s).R(Wd * 0.5 - s * 0.3, F, Wd * 0.5 + s * 0.7, T).R(Wd * 0.12, T - s * 0.85, Wd * 0.5 + s * 0.7, T)
D['two'] = lambda: Gy(rc=rc_b).R(0, F, Wd, T).cl((-90, cy + 10), (Wd * 0.7, F + 704 * 0.69 + 20), 28).cl((Wd + 90, cy - 30), (Wd * 0.3, F + 704 * 0.27), 28).S(0, F, Wd, F + s * 0.6)
D['three'] = lambda: Gy(rc=rc_b).R(0, F, Wd, T).ch(Wd * 0.64, F + 704 * 0.7, 'left', -80, 28).ch(Wd * 0.64, F + 704 * 0.3, 'left', -80, 28)
D['four'] = lambda: Gy(rc=rc_s).R(0, F + 190, Wd, T).R(Wd - s * 1.15, F, Wd - s * 0.15, T).sl(Wd * 0.3, F + 190 + s * 0.75, 'up', T + 80, ge)
D['five'] = lambda: Gy(rc=rc_b).R(0, F, Wd, T).S(0, T - s * 0.6, Wd, T).ch(Wd * 0.34, F + 704 * 0.69, 'right', Wd + 80, 28).ch(Wd * 0.66, F + 704 * 0.3, 'left', -80, 28)
D['six'] = lambda: Gy(rc=rc_b).R(0, F, Wd, T).hole(Wd / 2, F + s * 0.8, 0, gs_ * 0.9).ch(Wd * 0.36, F + 704 * 0.74, 'right', Wd + 80, 28)
D['seven'] = lambda: Gy(rc=rc_s).R(0, T - s, Wd, T).P([(Wd - s * 1.15, T - s + 5), (Wd, T - s + 5), (Wd * 0.45 + s * 0.6, F), (Wd * 0.45 - s * 0.6, F)], 40)
D['eight'] = lambda: Gy(rc=rc_b).R(0, F, Wd, T).hole(Wd / 2, F + 95, 0, gs_ * 0.8).hole(Wd / 2, T - 95 - LS * 0.8, 0, gs_ * 0.8).ch(Wd - s * 0.4, cy, 'right', Wd + 80, 24).ch(s * 0.4, cy, 'left', -80, 24)
D['nine'] = lambda: Gy(rc=rc_b).R(0, F, Wd, T).hole(Wd / 2, T - s * 0.8, 180, gs_ * 0.9).ch(Wd * 0.64, F + 704 * 0.26, 'left', -80, 28)
ALL = {**L, **U, **D}
