import sys, numpy as np, cv2, pathops
from fontTools.ttLib import TTFont
from fontTools.pens.recordingPen import RecordingPen
from blocks import poly_of, BOLD
def caps():
    f = TTFont(BOLD); gs = f.getGlyphSet(); hm = f['hmtx']; out = {}
    for ch, n in f.getBestCmap().items():
        p = pathops.Path(); gs[n].draw(p.getPen()); out[chr(ch)] = (p, hm[n][0], 0)
    return out
def render(G, lines, sc=0.12, file='/tmp/prev.png'):
    H = int(1250 * sc); W = int(max(sum(G[ch][1] if ch in G else 250 for ch in l) for l in lines) * sc) + 40
    im = np.full((H * len(lines), W, 3), (226, 240, 247), np.uint8)
    for i, l in enumerate(lines):
        x = 20
        for ch in l:
            if ch not in G: x += 250 * sc; continue
            p, adv, lsb = G[ch]
            P = [np.array([[(x + (px + lsb) * sc) * 16, (i * H + (960 - py) * sc) * 16] for px, py in c], np.int32) for c in poly_of(p, 12)]
            if P: cv2.fillPoly(im, P, (45, 47, 56), cv2.LINE_AA, shift=4)
            x += adv * sc
    cv2.imwrite(file, im)
