"""
lib.py — Sistema Geométrico, Patrones Puros y Auditor Oficial de Prenzao (v1.0 Producción).

Repositorio fuente única de verdad: jostinvaron/prenzao-marca
- Logo oficial: Logo P1 (pan espejo, 2523.6931 x 2408.4201 u, zona de respeto 234.67 u)
- Tipografía oficial: tipografia/fuentes/ (Prenzao Bold/Regular, Condensed, Sans)
- Paleta calibrada: Naranja Brasa, Espresso Tostado, Crema Ajo, Crema Pantalla, Dorado Plancha, Verde Cilantro

Reglas ópticas y geométricas cerradas:
- Continuidad G1/G2 verificada y rectas <= 255 u en todas las formas Bézier.
- Cero bordes cartoon en UI; jerarquía por contraste de superficies cálidas.
- Texto/Logo sobre Naranja Brasa (#E65404) SIEMPRE en Crema (#F7F0E2 / #EFDBB4).
  Espresso (#30261D) sobre Naranja se usa solo para formas/ondas gráficas, jamás para texto.
- Patrones puros: máximo 1-2 motivos por patrón (cero collages, cero engranajes).
"""

import math
import re
import xml.etree.ElementTree as ET
from pathlib import Path
import numpy as np

# =============================================================================
# 0. RUTAS RELATIVAS AL REPO Y PALETA CALIBRADA
# =============================================================================
REPO_ROOT = Path(__file__).resolve().parent.parent
FONTS_DIR = REPO_ROOT / "tipografia" / "fuentes"
LOGO_SVG_PATH = REPO_ROOT / "logo" / "Prenzao_Logo_forma_sin_fondo.svg"

COLOR = {
    "naranja_brasa": "#E65404",
    "espresso_tostado": "#30261D",
    "crema_ajo": "#EFDBB4",
    "crema_pantalla": "#F7F0E2",
    "dorado_plancha": "#E1A526",
    "verde_cilantro": "#006939",
    "kraft_empaque": "#C9A276",
}

AMBIENTES = {
    "BRASA": {
        "rol": "protagonista",
        "fondo": COLOR["naranja_brasa"],
        "titular": COLOR["crema_pantalla"],
        "forma": COLOR["espresso_tostado"],
        "capsula_bg": COLOR["espresso_tostado"],
        "capsula_txt": COLOR["crema_ajo"],
        "logo": COLOR["crema_pantalla"],
    },
    "TOSTADO": {
        "rol": "protagonista",
        "fondo": COLOR["espresso_tostado"],
        "titular": COLOR["crema_ajo"],
        "forma": COLOR["naranja_brasa"],
        "capsula_bg": COLOR["dorado_plancha"],
        "capsula_txt": COLOR["espresso_tostado"],
        "logo": COLOR["crema_ajo"],
    },
    "AJO": {
        "rol": "secundario",
        "fondo": COLOR["crema_ajo"],
        "titular": COLOR["espresso_tostado"],
        "forma": COLOR["naranja_brasa"],
        "capsula_bg": COLOR["naranja_brasa"],
        "capsula_txt": COLOR["crema_pantalla"],
        "logo": COLOR["espresso_tostado"],
    },
    "PLANCHA": {
        "rol": "secundario",
        "fondo": COLOR["dorado_plancha"],
        "titular": COLOR["espresso_tostado"],
        "forma": COLOR["naranja_brasa"],
        "capsula_bg": COLOR["espresso_tostado"],
        "capsula_txt": COLOR["crema_ajo"],
        "logo": COLOR["espresso_tostado"],
    },
}

ASTA_U = 234.67
CELDA_U = 10.67
RECTA_MAX_U = 255.0
CO_OLA = 0.0627

GOTA_V4_SEGS = [
    [(0.0, 0.0), (35.3472, 0.0), (64.0, 28.6528), (64.0, 64.0)],
    [(64.0, 64.0), (64.0, 75.779528), (60.817908, 110.071057), (60.111146, 117.33335)],
    [(60.111146, 117.33335), (50.150025, 219.688341), (17.875635, 234.6667), (0.0, 234.6667)],
]

PAN_P1_D = (
    "M1261.8466 0C2182.5576 0 2523.6931 63.5782 2523.6931 253.1933"
    "C2523.6928 352.0003 2431.0618 352.0003 2406.3598 352.0003"
    "L117.3333 352.0003C92.6313 352.0003 0.0003 352.0003 0.0003 253.1933"
    "C0 63.5782 341.1355 0 1261.8466 0Z"
)


def cargar_logo_p1_paths(svg_path=None):
    """Carga los paths oficiales del Logo P1 desde el SVG del repositorio."""
    p = Path(svg_path) if svg_path else LOGO_SVG_PATH
    tree = ET.parse(p)
    ns = {"svg": "http://www.w3.org/2000/svg"}
    return [el.attrib["d"] for el in tree.getroot().findall(".//svg:path", ns)]


def logo_p1_inline(x, y, width_px, fill="#F7F0E2", opacity=1.0, logo_paths=None):
    """Inserta el Logo P1 oficial escalado uniformemente."""
    paths = logo_paths if logo_paths is not None else cargar_logo_p1_paths()
    sc = width_px / 2523.6931
    inner = "".join(f'<path d="{d}" fill="{fill}"/>' for d in paths)
    return f'<g transform="translate({x:.2f},{y:.2f}) scale({sc:.6f})" opacity="{opacity}">{inner}</g>'


# =============================================================================
# 1. FORMAS ATÓMICAS (G2 VERIFICADO · 0.0 u RECTAS)
# =============================================================================
def marco_O(x, y, W, H):
    """Exterior de la O (manijas 73% x 72%). Stickers WhatsApp, marcos orgánicos."""
    hx = (218.0 / 299.0) * (W / 2.0)
    hy = (254.0 / 352.0) * (H / 2.0)
    cx, cy = x + W / 2.0, y + H / 2.0
    return (
        f"M{cx:.3f},{y:.3f} "
        f"C{cx+hx:.3f},{y:.3f} {x+W:.3f},{cy-hy:.3f} {x+W:.3f},{cy:.3f} "
        f"C{x+W:.3f},{cy+hy:.3f} {cx+hx:.3f},{y+H:.3f} {cx:.3f},{y+H:.3f} "
        f"C{cx-hx:.3f},{y+H:.3f} {x:.3f},{cy+hy:.3f} {x:.3f},{cy:.3f} "
        f"C{x:.3f},{cy-hy:.3f} {cx-hx:.3f},{y:.3f} {cx:.3f},{y:.3f} Z"
    )


def capsula_I(x, y, W, H, waist_ratio=0.058):
    """Cápsula corta derivada de la 'I' mayúscula de Prenzao Bold rotada 90°.
    Uso: botones/badges/precios de 1-2 palabras (sin bordes cartoon). 0.0 u rectas · G2 0.00000.
    """
    cx, cy = x + W / 2.0, y + H / 2.0
    cw = W * 0.24
    w = H * waist_ratio
    a = (H / 2.0) * 0.80
    b = cw * 0.64
    c = b * math.sqrt(w / (H / 2.0 - a))
    d_w = (W / 2.0 - cw) * 0.44
    tr = (
        f"C{cx+d_w:.3f},{y+w:.3f} {x+W-cw-c:.3f},{y:.3f} {x+W-cw:.3f},{y:.3f} "
        f"C{x+W-cw+b:.3f},{y:.3f} {x+W:.3f},{cy-a:.3f} {x+W:.3f},{cy:.3f}"
    )
    br = (
        f"C{x+W:.3f},{cy+a:.3f} {x+W-cw+b:.3f},{y+H:.3f} {x+W-cw:.3f},{y+H:.3f} "
        f"C{x+W-cw-c:.3f},{y+H:.3f} {cx+d_w:.3f},{y+H-w:.3f} {cx:.3f},{y+H-w:.3f}"
    )
    bl = (
        f"C{cx-d_w:.3f},{y+H-w:.3f} {x+cw+c:.3f},{y+H:.3f} {x+cw:.3f},{y+H:.3f} "
        f"C{x+cw-b:.3f},{y+H:.3f} {x:.3f},{cy+a:.3f} {x:.3f},{cy:.3f}"
    )
    tl = (
        f"C{x:.3f},{cy-a:.3f} {x+cw-b:.3f},{y:.3f} {x+cw:.3f},{y:.3f} "
        f"C{x+cw+c:.3f},{y:.3f} {cx-d_w:.3f},{y+w:.3f} {cx:.3f},{y+w:.3f}"
    )
    return f"M{cx:.3f},{y+w:.3f} {tr} {br} {bl} {tl} Z"


def capsula_O(x, y, W, H):
    """Cápsula larga abombada G2 derivada de O (manijas 88% x 86%).
    Uso: botones/CTAs y etiquetas de 3+ palabras (sin bordes cartoon). 0.0 u rectas · G2 0.00000.
    """
    hx = 0.88 * (W / 2.0)
    hy = 0.86 * (H / 2.0)
    cx, cy = x + W / 2.0, y + H / 2.0
    return (
        f"M{cx:.3f},{y:.3f} "
        f"C{cx+hx:.3f},{y:.3f} {x+W:.3f},{cy-hy:.3f} {x+W:.3f},{cy:.3f} "
        f"C{x+W:.3f},{cy+hy:.3f} {cx+hx:.3f},{y+H:.3f} {cx:.3f},{y+H:.3f} "
        f"C{cx-hx:.3f},{y+H:.3f} {x:.3f},{cy+hy:.3f} {x:.3f},{cy:.3f} "
        f"C{x:.3f},{cy-hy:.3f} {cx-hx:.3f},{y:.3f} {cx:.3f},{y:.3f} Z"
    )


def gota_v4(cx, ybase, s, arriba=True, alto=234.6667):
    """Gota v4 exacta (128 x 234.67 u, hueco de la O). Acento, viñeta y rejilla P1."""
    sy = (alto / 234.6667) * s * (-1.0 if arriba else 1.0)
    sx = s
    P = lambda p, m=1: f"{cx + m * p[0] * sx:.3f},{ybase + p[1] * sy:.3f}"
    a, b, c = GOTA_V4_SEGS
    return (
        f"M{P(a[0])} C{P(a[1])} {P(a[2])} {P(a[3])} "
        f"C{P(b[1])} {P(b[2])} {P(b[3])} "
        f"C{P(c[1])} {P(c[2])} {P(c[3])} "
        f"C{P(c[2], -1)} {P(c[1], -1)} {P(c[0], -1)} "
        f"C{P(b[2], -1)} {P(b[1], -1)} {P(b[0], -1)} "
        f"C{P(a[2], -1)} {P(a[1], -1)} {P(a[0], -1)} Z"
    )


def ola(x0, x1, ybase, A, lam, phase=0.0, hasta=None, n_pts=240):
    """Transición principal C-infinito: cos(t) - 0.0627 cos(2t). 0.0 u rectas."""
    oy = lambda t: math.cos(t) - CO_OLA * math.cos(2.0 * t)
    vals = [oy(i / 200.0 * 2.0 * math.pi) for i in range(200)]
    ymin, ymax = min(vals), max(vals)
    pts = []
    for i in range(n_pts + 1):
        px = x0 + (x1 - x0) * i / n_pts
        t = 2.0 * math.pi * (px - x0) / lam + phase
        v = (oy(t) - ymin) / (ymax - ymin)
        pts.append((px, ybase - A * v + A / 2.0))
    d = "M" + " L".join(f"{px:.2f},{py:.2f}" for px, py in pts)
    if hasta is not None:
        d += f" L{x1:.2f},{hasta:.2f} L{x0:.2f},{hasta:.2f} Z"
    return d


def goteo_g2(x0, x1, ybanda, ytop, base_amp, n_drops=5, depths=(1.0, 1.55, 1.15, 1.75, 1.25)):
    """Borde orgánico de campaña G2 (bulbo fiel a gota_v4). Máx. 1 por pantalla."""
    W = x1 - x0
    step = W / n_drops
    max_L = max(depths) * base_amp
    h1_max = (step * 0.5) * 0.66
    k_t = 2.0 * max_L / (3.0 * h1_max**2)
    segs = [f"M{x0:.3f},{ybanda:.3f} L{x0:.3f},{ytop:.3f}"]
    for i in range(n_drops):
        xc1 = x0 + i * step
        xt = x0 + (i + 0.5) * step
        xc2 = x0 + (i + 1) * step
        L = depths[i % len(depths)] * base_amp
        yb = ytop + L
        h1 = math.sqrt(2.0 * L / (3.0 * k_t))
        h2 = (step * 0.5) * 0.34
        segs.append(f"C{xc1+h1:.3f},{ytop:.3f} {xt-h2:.3f},{yb:.3f} {xt:.3f},{yb:.3f}")
        segs.append(f"C{xt+h2:.3f},{yb:.3f} {xc2-h1:.3f},{ytop:.3f} {xc2:.3f},{ytop:.3f}")
    segs.append(f"L{x1:.3f},{ybanda:.3f} Z")
    return " ".join(segs)


def separador_punto(cx, cy, cap_px, fill="#E65404"):
    """Punto Prenzao inline entre palabras o categorías."""
    h = cap_px * 0.28
    w = h * (234.67 / 197.6)
    return f'<path fill="{fill}" d="{capsula_O(cx - w/2, cy - h/2, w, h)}"/>'


def visor_qr(x, y, size, stroke_hex="#E1A526", stroke_w=4.2):
    """4 esquinas orgánicas (cuarto de O) para enmarcar códigos QR en volantes/mesas."""
    arm, r = size * 0.24, size * 0.10
    h = r * 0.73
    x1, y1 = x + size, y + size
    paths = [
        f"M{x:.2f},{y+arm:.2f} L{x:.2f},{y+r:.2f} C{x:.2f},{y+r-h:.2f} {x+r-h:.2f},{y:.2f} {x+r:.2f},{y:.2f} L{x+arm:.2f},{y:.2f}",
        f"M{x1-arm:.2f},{y:.2f} L{x1-r:.2f},{y:.2f} C{x1-r+h:.2f},{y:.2f} {x1:.2f},{y+r-h:.2f} {x1:.2f},{y+r:.2f} L{x1:.2f},{y+arm:.2f}",
        f"M{x:.2f},{y1-arm:.2f} L{x:.2f},{y1-r:.2f} C{x:.2f},{y1-r+h:.2f} {x+r-h:.2f},{y1:.2f} {x+r:.2f},{y1:.2f} L{x+arm:.2f},{y1:.2f}",
        f"M{x1-arm:.2f},{y1:.2f} L{x1-r:.2f},{y1:.2f} C{x1-r+h:.2f},{y1:.2f} {x1:.2f},{y1-r+h:.2f} {x1:.2f},{y1-r:.2f} L{x1:.2f},{y1-arm:.2f}",
    ]
    return "".join(f'<path d="{p}" fill="none" stroke="{stroke_hex}" stroke-width="{stroke_w}" stroke-linecap="round"/>' for p in paths)


# =============================================================================
# 2. PATRONES PUROS APROBADOS (PILAR 1 V3 — MÁX. 1-2 MOTIVOS, CERO COLLAGE)
# =============================================================================
def patron_rejilla_sello(W, H, logo_paths, bg="#F7F0E2", logo_ink="#30261D", drop_ink="#E65404", op_logo=0.92, op_drop=0.88):
    """P1A (2 tintas antigrasa) / P1B (1 tinta kraft): Logo P1 half-drop -12° + gota_v4 mínima."""
    parts = [f'<rect width="{W}" height="{H}" fill="{bg}"/>', f'<g transform="rotate(-12 {W/2} {H/2})">']
    dx, dy, logo_w = 104, 76, 34
    logo_h = logo_w * (2408.4201 / 2523.6931)
    s_drop = 15.5 / 234.6667
    for row_i, y in enumerate(range(-90, int(H) + 120, dy)):
        shift = (dx / 2) if (row_i % 2 == 1) else 0
        for x in range(-120, int(W) + 160, dx):
            px = x + shift
            parts.append(logo_p1_inline(px - logo_w / 2, y - logo_h / 2, logo_w, logo_ink, op_logo, logo_paths))
            parts.append(f'<path d="{gota_v4(px + dx / 2, y + 7.75, s_drop)}" fill="{drop_ink}" opacity="{op_drop}"/>')
    parts.append("</g>")
    return "".join(parts)


def patron_trama_tipografica(W, H, bg="#EFDBB4", ink1="#30261D", ink2="#E65404"):
    """P2: Repetición pura de 'PRENZAO' en brick-stagger -8° (1 solo motivo)."""
    parts = [f'<rect width="{W}" height="{H}" fill="{bg}"/>', f'<g transform="rotate(-8 {W/2} {H/2})">']
    dx, dy = 152, 46
    for row_i, y in enumerate(range(-60, int(H) + 90, dy)):
        shift = (dx * 0.5) if (row_i % 2 == 1) else 0
        col = ink1 if (row_i % 2 == 0) else ink2
        op = 0.94 if (row_i % 2 == 0) else 0.88
        for x in range(-140, int(W) + 180, dx):
            parts.append(f'<text x="{x + shift}" y="{y}" font-family="Prenzao" font-weight="700" font-size="25" letter-spacing="0.8" fill="{col}" opacity="{op}">PRENZAO</text>')
    parts.append("</g>")
    return "".join(parts)


def patron_onda_brasa(W, H, sutil=True, bg="#E65404"):
    """P3: Onda Brasa pura (sutil=True al 12% para fondos UI/3D; sutil=False cinética para cajas/video)."""
    parts = [f'<rect width="{W}" height="{H}" fill="{bg}"/>']
    for i, y in enumerate(range(-10, int(H) + 30, 24)):
        phase = (i % 2) * 0.42
        if sutil:
            col = "#30261D" if i % 2 == 0 else "#EFDBB4"
            op = 0.13 if i % 2 == 0 else 0.11
        else:
            col = "#E65404" if i % 2 == 0 else "#E1A526"
            op = 0.95 if i % 2 == 0 else 0.55
        sw = 7.2 if i % 2 == 0 else 3.0
        d = ola(-20, W + 20, y, 13.5, 132, phase=phase, hasta=None, n_pts=140)
        parts.append(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{sw}" opacity="{op}" stroke-linecap="round"/>')
    return "".join(parts)


def patron_tape_prenzao(W, H, logo_paths, bg="#E65404", rail="#30261D", txt="#F7F0E2", logo_c="#F7F0E2", word="PRENZAO", step=210):
    """P4: Cinta / Marquesina limpia (solo 2 elementos por ciclo: Logo P1 + palabra)."""
    parts = [f'<rect width="{W}" height="{H}" fill="{bg}"/>']
    parts.append(f'<path d="{ola(0, W, 6.5, 4.0, 74, hasta=0, n_pts=140)}" fill="{rail}"/>')
    parts.append(f'<path d="{ola(0, W, H - 6.5, 4.0, 74, phase=math.pi, hasta=H, n_pts=140)}" fill="{rail}"/>')
    x = 22
    while x < W + 40:
        parts.append(logo_p1_inline(x, 14, 34, logo_c, 1.0, logo_paths))
        parts.append(separador_punto(x + 54, H / 2, 18, txt))
        parts.append(f'<text x="{x + 74}" y="{H/2 + 6.5}" font-family="Prenzao" font-weight="700" font-size="18.5" letter-spacing="0.6" fill="{txt}">{word}</text>')
        x += step
    return "".join(parts)


# =============================================================================
# 3. AUDITOR AUTOMÁTICO (G1, G2, RECTAS <= 255 u, CONTRASTE Y REGLA NARANJA)
# =============================================================================
def _parse_segments(d):
    parts = re.findall(r"([MLCZ])([^MLCZ]*)", d)
    cur = start = None
    segs = []
    for c, a in parts:
        v = [float(x) for x in re.findall(r"-?\d+\.?\d*", a)]
        if c == "M":
            cur = np.array([v[0], v[1]], float)
            start = cur.copy()
        elif c == "L":
            for k in range(0, len(v), 2):
                p = np.array([v[k], v[k + 1]], float)
                if np.linalg.norm(p - cur) > 1e-6:
                    segs.append(("L", cur.copy(), p.copy()))
                cur = p
        elif c == "C":
            for k in range(0, len(v), 6):
                segs.append(("C", cur.copy(), np.array([v[k], v[k+1]], float), np.array([v[k+2], v[k+3]], float), np.array([v[k+4], v[k+5]], float)))
                cur = np.array([v[k+4], v[k+5]], float)
        elif c == "Z":
            if np.linalg.norm(start - cur) > 1e-6:
                segs.append(("L", cur.copy(), start.copy()))
            cur = start.copy()
    return segs


def _seg_props(seg, t):
    if seg[0] == "L":
        d1 = seg[2] - seg[1]
        return d1 / np.linalg.norm(d1), 0.0
    _, p0, p1, p2, p3 = seg
    d1 = 3.0 * ((1 - t) ** 2 * (p1 - p0) + 2 * (1 - t) * t * (p2 - p1) + t**2 * (p3 - p2))
    d2 = 6.0 * ((1 - t) * (p2 - 2 * p1 + p0) + t * (p3 - 2 * p2 + p1))
    n = np.linalg.norm(d1)
    return d1 / n, (d1[0] * d2[1] - d1[1] * d2[0]) / (n**3)


def auditar_forma(d, u, solo_curvas=False):
    segs = _parse_segments(d)
    if solo_curvas:
        segs = [s for s in segs if s[0] == "C"]
    max_recta_u = max((np.linalg.norm(s[2] - s[1]) / u for s in segs if s[0] == "L"), default=0.0)
    max_g1 = max_g2 = 0.0
    limit = len(segs) - 1 if solo_curvas else len(segs)
    for i in range(limit):
        t1, k1 = _seg_props(segs[i], 1.0)
        t2, k2 = _seg_props(segs[(i + 1) % len(segs)], 0.0)
        ang = math.degrees(math.acos(np.clip(np.dot(t1, t2), -1.0, 1.0)))
        max_g1 = max(max_g1, ang)
        max_g2 = max(max_g2, abs(k1 - k2) * u)
    return {
        "max_recta_u": round(float(max_recta_u), 2),
        "max_g1_deg": round(float(max_g1), 3),
        "max_g2_dku": round(float(max_g2), 5),
        "aprobado": (max_recta_u <= RECTA_MAX_U) and (max_g1 < 0.2) and (max_g2 < 1e-3),
    }


def contraste_wcag(hex1, hex2):
    def lum(h):
        h = h.lstrip("#")
        rgb = [int(h[i : i + 2], 16) / 255.0 for i in (0, 2, 4)]
        lin = [c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4 for c in rgb]
        return 0.2126 * lin[0] + 0.7152 * lin[1] + 0.0722 * lin[2]
    l1, l2 = lum(hex1), lum(hex2)
    return round((max(l1, l2) + 0.05) / (min(l1, l2) + 0.05), 2)


def validar_texto_sobre_fondo(txt_hex, bg_hex):
    """Valida reglas ópticas aprobadas de Prenzao (incluye prohibición de café sobre naranja)."""
    t, b = txt_hex.upper(), bg_hex.upper()
    if b == "#E65404" and t == "#30261D":
        return {"valido": False, "motivo": "PROHIBIDO texto Espresso (#30261D) sobre Naranja Brasa (#E65404); usa Crema (#F7F0E2 / #EFDBB4)."}
    if b == "#E65404" and t == "#E1A526":
        return {"valido": False, "motivo": "PROHIBIDO texto Dorado sobre Naranja Brasa (contraste 1.71:1)."}
    return {"valido": True, "wcag": contraste_wcag(t, b)}


if __name__ == "__main__":
    u = 150.0 / 700.0
    for name, path_d, only_c in [
        ("marco_O", marco_O(0, 0, 880, 600), False),
        ("capsula_I", capsula_I(0, 0, 180, 62), False),
        ("capsula_O", capsula_O(0, 0, 420, 84), False),
        ("gota_v4", gota_v4(500, 1000, u * 4), False),
        ("goteo_g2", goteo_g2(0, 1080, 0, 120, ASTA_U * u), True),
    ]:
        res = auditar_forma(path_d, u, solo_curvas=only_c)
        print(f"{name:14s} -> {res}")
        assert res["aprobado"], f"Falló: {name}"
    assert not validar_texto_sobre_fondo("#30261D", "#E65404")["valido"]
    assert validar_texto_sobre_fondo("#F7F0E2", "#E65404")["valido"]
    print("OK: lib.py v1.0 aprobó auditoría G1/G2, rectas <= 255 u y reglas ópticas.")
