"""Especímenes y medidas para la auditoría de minúsculas (versión leída de cada fuente).

Uso (desde la raíz del repo):
    python3 tipografia/herramienta/auditoria/especimenes_auditoria.py

Genera:
  tipografia/especimenes/auditoria/<Estilo>_minusculas.png   (a–z + ñ, una celda por letra, con guías)
  tipografia/especimenes/auditoria/<Estilo>_palabras.png     (palabras reales y cadenas de espaciado)
  tipografia/especimenes/auditoria/grupo_<letras>.png        (un grupo, los 3 estilos lado a lado, con H y O de Bold de referencia)
  tipografia/auditoria/medidas_minusculas.md                 (medidas por código de cada minúscula)

Solo lee las fuentes: no cambia ningún glifo. Necesita fontTools y Pillow.
"""
import os, sys, datetime
from fontTools.ttLib import TTFont
from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.recordingPen import RecordingPen
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
FUENTES = os.path.join(ROOT, 'tipografia', 'fuentes')
OUT_IMG = os.path.join(ROOT, 'tipografia', 'especimenes', 'auditoria')
OUT_MD = os.path.join(ROOT, 'tipografia', 'auditoria', 'medidas_minusculas.md')

# Paleta oficial (color/paleta.json)
CREMA = '#F7F0E2'; ESPRESSO = '#382F2D'; NARANJA = '#E35205'; DORADO = '#F2A900'; VERDE = '#00843D'

ESTILOS = [
    ('Bold', 'Prenzao-Bold.otf'),
    ('Regular', 'Prenzao-Regular.otf'),
    ('Sans', 'PrenzaoSans-Regular.otf'),
]
MINUS = list('abcdefghijklmnopqrstuvwxyz') + ['ñ']
GRUPOS = ['nmhu', 'bdpq', 'aes', 'cog', 'ftrjil', 'kvwxyz']
PALABRAS = [
    'nnonnhnunmn  hhohhuhmhnh  uuouunumu',
    'sándwich cubano hamburguesa doble',
    'papas, gaseosa y salsa de ajo',
    'pan prensado jamón queso piña',
    'menú del día · domicilios · prenzao',
]
DESC = -238.67  # 1 tercio bajo la línea base (familia v2.100)
TECHO = 700.0
FUENTE_TXT = os.path.join('/usr/share/fonts/truetype/dejavu', 'DejaVuSans.ttf')


def label_font(px):
    try:
        return ImageFont.truetype(FUENTE_TXT, px)
    except OSError:
        return ImageFont.load_default()


class Estilo:
    def __init__(self, nombre, archivo):
        self.nombre = nombre
        self.path = os.path.join(FUENTES, archivo)
        self.tt = TTFont(self.path)
        self.gs = self.tt.getGlyphSet()
        self.cmap = self.tt.getBestCmap()
        self.upm = self.tt['head'].unitsPerEm
        self.xh = self.medir('x')['yMax']
        self.version = self.tt['name'].getDebugName(5).replace('Version ', '')

    def gname(self, ch):
        return self.cmap[ord(ch)]

    def medir(self, ch):
        g = self.gname(ch)
        bp = BoundsPen(self.gs); self.gs[g].draw(bp)
        xMin, yMin, xMax, yMax = bp.bounds
        adv = self.tt['hmtx'][g][0]
        rp = RecordingPen(); self.gs[g].draw(rp)
        contornos = sum(1 for op, _ in rp.value if op == 'closePath' or op == 'endPath')
        nodos = sum(1 for op, _ in rp.value if op in ('moveTo', 'lineTo', 'curveTo', 'qCurveTo'))
        return dict(glifo=g, avance=adv, lsb=xMin, rsb=adv - xMax, xMin=xMin, xMax=xMax,
                    yMin=yMin, yMax=yMax, contornos=contornos, nodos=nodos)

    def raster(self, ch):
        """Glifo a 1 px por unidad: imagen L, origen (0,0) en x=0, base y=TECHO+50."""
        m = self.medir(ch)
        f = ImageFont.truetype(self.path, self.upm)
        W = int(m['avance'] + 200); H = int(TECHO + 50 - DESC + 50)
        im = Image.new('L', (W, H), 0)
        ImageDraw.Draw(im).text((100, TECHO + 50), ch, font=f, fill=255, anchor='ls')
        return im, 100, TECHO + 50

    def tramos_fila(self, ch, y):
        im, ox, base = self.raster(ch)
        row = int(round(base - y)); px = im.load(); W = im.size[0]
        tr, ini = [], None
        for x in range(W):
            on = px[x, row] >= 128
            if on and ini is None: ini = x
            if not on and ini is not None: tr.append(x - ini); ini = None
        if ini is not None: tr.append(W - ini)
        return tr

    def tramos_columna(self, ch, x):
        im, ox, base = self.raster(ch)
        col = int(round(ox + x)); px = im.load(); H = im.size[1]
        tr, ini = [], None
        for yy in range(H):
            on = px[col, yy] >= 128
            if on and ini is None: ini = yy
            if not on and ini is not None: tr.append(yy - ini); ini = None
        if ini is not None: tr.append(H - ini)
        return tr


def dibujar_guias(d, x0, x1, base, s, e, lf=None):
    for y, nombre, col in [(TECHO, 'techo 700', NARANJA), (e.xh, f'x {e.xh:.2f}', NARANJA),
                           (0, 'base 0', NARANJA), (DESC, f'desc {DESC}', NARANJA)]:
        yy = base - y * s
        d.line([(x0, yy), (x1, yy)], fill=col, width=2)
        if lf is not None:
            d.text((x0 + 4, yy - 2), nombre, font=lf, fill=col, anchor='ld')


def hoja_minusculas(e):
    s = 0.22  # px por unidad
    cols = 7; cw = 260; ch_ = int((TECHO - DESC) * s + 140)
    filas = (len(MINUS) + cols - 1) // cols
    W = cols * cw + 40; H = filas * ch_ + 90
    im = Image.new('RGB', (W, H), CREMA); d = ImageDraw.Draw(im)
    f = ImageFont.truetype(e.path, int(e.upm * s))
    lf = label_font(13); tf = label_font(26)
    d.text((20, 20), f'Prenzao {e.nombre} v{e.version} · minúsculas · {e.upm} u/em · 1 px = {1/s:.2f} u', font=tf, fill=ESPRESSO)
    for i, c in enumerate(MINUS):
        cx = 20 + (i % cols) * cw; cy = 70 + (i // cols) * ch_
        base = cy + 50 + TECHO * s
        m = e.medir(c)
        x0 = cx + (cw - m['avance'] * s) / 2
        dibujar_guias(d, cx, cx + cw - 10, base, s, e, lf if i % cols == 0 else None)
        # caja de avance (origen y avance) en dorado
        d.line([(x0, base - TECHO * s), (x0, base - DESC * s)], fill=DORADO, width=2)
        d.line([(x0 + m['avance'] * s, base - TECHO * s), (x0 + m['avance'] * s, base - DESC * s)], fill=DORADO, width=2)
        d.text((x0, base), c, font=f, fill=ESPRESSO, anchor='ls')
        d.text((cx + 6, cy + 4), f"{c}  ({m['glifo']})  av {m['avance']:.0f}", font=label_font(15), fill=ESPRESSO)
    return im


def hoja_palabras(e):
    W = 2000; im = Image.new('RGB', (W, 120 + 3 * len(PALABRAS) * 70), CREMA); d = ImageDraw.Draw(im)
    tf = label_font(26)
    d.text((20, 20), f'Prenzao {e.nombre} v{e.version} · palabras y espaciado', font=tf, fill=ESPRESSO)
    y = 90
    for px in (72, 40, 20):
        f = ImageFont.truetype(e.path, px)
        d.text((20, y), f'{px} px', font=label_font(14), fill=NARANJA)
        y += 18
        for t in PALABRAS:
            d.text((20, y + px), t, font=f, fill=ESPRESSO, anchor='ls')
            y += int(px * 1.35)
        y += 20
    return im.crop((0, 0, W, y + 10))


def hoja_grupo(estilos, letras):
    s = 0.30
    ref = estilos[0]
    filas = [(e.nombre, e) for e in estilos]
    rowh = int((TECHO - DESC) * s + 70)
    W = 2600; H = 80 + rowh * len(filas)
    im = Image.new('RGB', (W, H), CREMA); d = ImageDraw.Draw(im)
    d.text((20, 20), f'Grupo «{" ".join(letras)}» en los 3 estilos · referencia: H y O de Bold (aprobadas) · 1 px = {1/s:.2f} u',
           font=label_font(24), fill=ESPRESSO)
    lf = label_font(13)
    for r, (nombre, e) in enumerate(filas):
        top = 70 + r * rowh; base = top + 20 + TECHO * s
        dibujar_guias(d, 10, W - 10, base, s, e, lf)
        d.text((20, top - 2), nombre, font=label_font(20), fill=NARANJA)
        x = 170
        fref = ImageFont.truetype(ref.path, int(ref.upm * s))
        for c in 'HO':
            m = ref.medir(c)
            d.text((x, base), c, font=fref, fill=VERDE, anchor='ls'); x += m['avance'] * s + 40
        x += 40
        f = ImageFont.truetype(e.path, int(e.upm * s))
        for c in letras:
            m = e.medir(c)
            d.line([(x, base - TECHO * s), (x, base - DESC * s)], fill=DORADO, width=1)
            d.text((x, base), c, font=f, fill=ESPRESSO, anchor='ls')
            x += m['avance'] * s
            d.line([(x, base - TECHO * s), (x, base - DESC * s)], fill=DORADO, width=1)
            x += 40
        palabra = {'nmhu': 'humano', 'bdpq': 'pidebq', 'aes': 'asesa', 'cog': 'cocoge',
                   'ftrjil': 'filtrji', 'kvwxyz': 'kiwzyx'}.get(letras, letras)
        d.text((x + 60, base), palabra, font=f, fill=ESPRESSO, anchor='ls')
    return im


def medidas(estilos):
    hoy = datetime.date.today().isoformat()
    L = [f'# Medidas de las minúsculas · ' + ', '.join(f'{e.nombre} v{e.version}' for e in estilos) + f' · {hoy}', '',
         'Medidas por código (CONFIRMADAS el día de arriba) sobre los OTF de `tipografia/fuentes/`. Unidades de fuente: 1000 u por em.',
         'Regenerar: `python3 tipografia/herramienta/auditoria/especimenes_auditoria.py`.', '',
         '- **avance / LSB / RSB**: ancho del glifo y márgenes izquierdo y derecho.',
         '- **alto / bajo**: punto más alto y más bajo de la tinta.',
         '- **trazos a ½ x**: anchos de los tramos de tinta en una línea horizontal a media altura x (izquierda a derecha). Sirve para comparar astas.',
         '- **trazos al centro**: tramos de tinta en una línea vertical en el centro de la caja de tinta (de arriba a abajo). Sirve para arcos y barras.',
         '- Raster a 1 px por unidad: error de ±1 u.', '',
         'Referencias de Bold (aprobadas): asta de la H = 234,67 u; altura de mayúscula 700; gota grande 128 × 234,67; gota pequeña 128 × 181,33.', '']
    for e in estilos:
        hb = e.tramos_fila('H', 520)
        L += [f'## {e.nombre} · altura x medida = {e.xh:.2f} u · H (mayúscula) a y=520: tramos {hb}', '',
              '| Letra | Glifo | Avance | LSB | RSB | Alto | Bajo | Contornos | Nodos | Trazos a ½ x | Trazos al centro |',
              '|---|---|---|---|---|---|---|---|---|---|---|']
        for c in MINUS:
            m = e.medir(c)
            fil = e.tramos_fila(c, e.xh / 2)
            colx = (m['xMin'] + m['xMax']) / 2
            col = e.tramos_columna(c, colx)
            L.append(f"| {c} | {m['glifo']} | {m['avance']:.0f} | {m['lsb']:.0f} | {m['rsb']:.0f} | {m['yMax']:.1f} | {m['yMin']:.1f} | "
                     f"{m['contornos']} | {m['nodos']} | {', '.join(map(str, fil))} | {', '.join(map(str, col))} |")
        L.append('')
    return '\n'.join(L)


def main():
    os.makedirs(OUT_IMG, exist_ok=True); os.makedirs(os.path.dirname(OUT_MD), exist_ok=True)
    estilos = [Estilo(n, a) for n, a in ESTILOS]
    for e in estilos:
        hoja_minusculas(e).save(os.path.join(OUT_IMG, f'{e.nombre}_minusculas.png'), optimize=True)
        hoja_palabras(e).save(os.path.join(OUT_IMG, f'{e.nombre}_palabras.png'), optimize=True)
    for g in GRUPOS:
        hoja_grupo(estilos, g).save(os.path.join(OUT_IMG, f'grupo_{g}.png'), optimize=True)
    with open(OUT_MD, 'w') as fh:
        fh.write(medidas(estilos))
    print('listo', OUT_IMG, OUT_MD)


if __name__ == '__main__':
    main()
