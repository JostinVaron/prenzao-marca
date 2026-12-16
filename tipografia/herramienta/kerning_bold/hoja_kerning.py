"""Hoja de comparación: Bold sin kerning de minúsculas vs propuesta.
Uso: python3 -I hoja_kerning.py SIN.otf CON.otf SALIDA.png"""
import sys
from PIL import Image, ImageDraw, ImageFont
sin, con, out = sys.argv[1:4]
ESP = '#382F2D'; NAR = '#E35205'; VER = '#00843D'
LINEAS = ['Prenzao · Tunal · Tostada · Yuca',
          'Taco · Wafle · Vaso · Pan',
          'refajo · café · tajada · avena',
          'chorizo · kumis · fofo · ojo',
          'sándwich · jamón · pingüino',
          'rayo · kayak · lleva · fresa']
lab = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 30)
W = 2600; H = 120 + len(LINEAS) * 330
im = Image.new('RGB', (W, H), '#F7F0E2'); d = ImageDraw.Draw(im)
d.text((30, 30), 'Prenzao Bold v2.200 · kerning de minúsculas · arriba sin kerning, abajo la propuesta', font=lab, fill=ESP)
fs = ImageFont.truetype(sin, 120, layout_engine=ImageFont.Layout.RAQM)
fc = ImageFont.truetype(con, 120, layout_engine=ImageFont.Layout.RAQM)
for i, t in enumerate(LINEAS):
    y = 110 + i * 330
    d.text((30, y + 10), 'sin', font=lab, fill=NAR); d.text((110, y + 130), t, font=fs, fill=ESP, anchor='ls')
    d.text((30, y + 160), 'con', font=lab, fill=VER); d.text((110, y + 280), t, font=fc, fill=ESP, anchor='ls')
im.save(out)
