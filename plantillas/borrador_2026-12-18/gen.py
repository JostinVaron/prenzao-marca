import sys,base64; sys.path.insert(0,'.')
from lib import *
LOGO=open('logo_d.txt').read()
FOTO='data:image/jpeg;base64,'+base64.b64encode(open('foto2.jpg','rb').read()).decode()
E,N,CR,D,V,PA=C['espresso'],C['naranja'],C['crema'],C['dorado'],C['verde'],C['papel']
def logo(x,y,w,fill):
    s=w/2523.6931; return f'<path fill-rule="evenodd" fill="{fill}" transform="translate({x},{y}) scale({s})" d="{LOGO}"/>', 2408.4201*s
def glyph(ch,k,cap,x,y,fill): return text(ch,k,cap,x,y,fill)[0]
def wrap(par,k,cap,maxw):
    out=[];cur=''
    for w in par.split(' '):
        t=(cur+' '+w).strip()
        if width(t,k,cap)>maxw and cur: out.append(cur); cur=w
        else: cur=t
    if cur: out.append(cur)
    return out
def lines(ls,x,y,cap,fill,k='sans',lh=1.75,maxw=None):
    if maxw: ls=[l for p in ls for l in wrap(p,k,cap,maxw)]
    out=[]
    for i,l in enumerate(ls): out.append(text(l,k,cap,x,y+i*cap*lh,fill)[0])
    return ''.join(out), len(ls)*cap*lh
def sep_punto(x,ybase,cap,fill):
    """el punto de Prenzao subido al centro de la mayuscula (348/700)"""
    sc=cap/700; # punto 235x198 en unidades, centrado en y=95
    return glyph('.','bold',cap,x-153*sc,ybase-(348-95)*sc,fill), 307*sc

# ---------------- HOJA 1: de la letra a la forma ----------------
W=1600; b=[]; y=90
b.append(text('PRENZAO · SISTEMA DE FORMAS','bold',54,70,y+54,E)[0]); y+=54+40
b.append(lines(['Borrador para auditar · 18-dic-2026 · sale de Prenzao Bold v3.605 y del logo P1.',
 'Regla madre: u = altura de mayúscula del titular de la pieza / 700. Toda forma se mide en u.'],70,y+20,20,E)[0]); y+=110
rows=[]
def row(titulo,origen_svg,forma_svg,txt,h=360,fh=150):
    global y
    b.append(f'<line x1="70" x2="{W-70}" y1="{y}" y2="{y}" stroke="{E}" stroke-opacity=".18" stroke-width="2"/>')
    y0=y+30
    b.append(origen_svg(y0))
    b.append(text(titulo.upper(),'bold',34,460,y0+34,N)[0])
    t,th=lines(txt,460,y0+34+50,19,E,maxw=W-70-460)
    b.append(t)
    yf=y0+34+50+th
    b.append(forma_svg(yf))
    y=max(y0+300, yf+fh)+30
# 1 pildora
def o1(y0):
    return glyph('.','bold',300,110,y0+250,E)+text('el punto','sans',18,110,y0+300,E)[0]
def f1(y0):
    yy=y0+15; out=f'<path fill="{D}" d="{pildora(460,yy,330,90)}"/>'+text('$17.000','bold',54,625,yy+45+27,E,'middle')[0]
    out+=f'<path fill="{E}" d="{pildora(830,yy+15,420,60)}"/>'+text('HECHO AL MOMENTO','sansb',22,1040,yy+15+30+11,CR,'middle')[0]
    return out
row('PÍLDORA = el punto estirado',o1,f1,[
 'El punto de Prenzao Bold son 4 esquinas LAT (117,33 × 98,8 u) sin recta entre ellas.',
 'Se estira solo a lo ancho. El alto siempre es 2 esquinas: el remate no es medio círculo.',
 'Alto = mayúscula del texto × 5/3 (un tercio de aire arriba y otro abajo). Precios, etiquetas, botones.'],h=380)
# 2 marco O
def o2(y0): return glyph('O','bold',240,110,y0+260,E)+text('la O, por fuera','sans',18,110,y0+300,E)[0]
def f2(y0):
    x,yy,w,h=460,y0+15,460,260
    return (f'<clipPath id="cO"><path d="{marco_O(x,yy,w,h)}"/></clipPath>'
            f'<image href="{FOTO}" x="{x}" y="{yy}" width="{w}" height="{h}" preserveAspectRatio="xMidYMid slice" clip-path="url(#cO)"/>')
row('MARCO O = la O estirada',o2,f2,fh=290,txt=[
 'Exterior de la O: 4 cuartos con manijas de 218/299 (73 %) y 254/352 (72 %).',
 'Es curva continua (G2) en todo el contorno: no tiene esquinas ni rectas.',
 'Se estira al tamaño de la foto, nunca a cuadrado recortado.',
 'Uso: la foto protagonista. Una por pieza.'])
# 3 tarjeta I
def o3(y0): return glyph('I','bold',240,150,y0+260,E)+text('la I y su cintura','sans',18,110,y0+300,E)[0]
def f3(y0): return f'<path fill="{D}" d="{tarjeta_I(460,y0+15,340,220,0.1)}"/>'
row('TARJETA I = esquina LAT + cintura de la I',o3,f3,fh=250,txt=[
 'Esquinas LAT al doble de la escala: la esquina mide lo mismo que el asta del titular.',
 'Los lados llevan la cintura de la I (19 de 704 del alto). Sin esa cintura la esquina',
 'empalmaría con una recta y perdería el G2.',
 'Uso: tarjetas de la carta, catálogo de WhatsApp, botones grandes del POS.'])
# 4 ola
def o4(y0): return glyph('E','bold',240,120,y0+260,E)+text('brazo de la E','sans',18,110,y0+300,E)[0]
def f4(y0): return f'<path fill="{N}" d="{ola(460,W-70,y0+60,36,8*234.67*0.11*1.9,hasta=y0+120)}"/>'
row('OLA = brazo de la E + base de la gota',o4,f4,[
 'Cresta ancha como la punta del brazo de la E; valle angosto como la base de la gota (r 64).',
 'Razón de radios 5:3. Curva continua, sin picos.',
 'Pico a valle = asta del titular (234,67 u). Largo de onda = 8 tercios (1.877 u).',
 'Uso: divisor entre dos bandas de color. Máximo una por pieza y siempre horizontal.'],h=380)
# 5 goteo
def o5(y0):
    out=glyph('O','bold',240,110,y0+260,E)
    s=240/700
    out+=f'<path fill="{N}" d="{gota(110+318*s, y0+260-231*s, s)}"/>'
    return out+text('el hueco de la O','sans',18,110,y0+300,E)[0]
def f5(y0): return f'<path fill="{E}" d="{goteo_banda(460,W-70,y0+15,y0+40,0.11)}"/>'
row('GOTEO = el hueco de la O colgando',o5,f5,[
 'Bulbo = base de la gota v4, con el ancho del asta del titular.',
 'Cuello = 0,62 del bulbo (lo que mide la gota a 3/4 de su alto). Unión con esquina LAT.',
 'Largos y separaciones fijos en tercios, no al azar: así la IA no inventa.',
 'Uso: queso, salsa de ajo, miel. Solo colgando de una banda y una vez por pieza.'],h=400)
# 6 pan
def o6(y0): return logo(100,y0+40,240,E)[0]
def f6(y0): return f'{pan(460,y0+20,340)} fill="{N}"/>{pan(460,y0+82,340,arriba=False)} fill="{N}"/>'
row('PAN = el pan espejo del logo P1',o6,f6,[
 'Mismo dibujo del logo escalado al ancho de la pieza (alto = ancho × 0,1395).',
 'Pan arriba para encabezado y pan abajo para pie: la pieza se arma como un',
 'sándwich prensado. No va en la misma franja que el logo (se repetiría).',
 'Uso: carta, historias, aviso y pantallas grandes.'])
# 7 separador
def o7(y0): return glyph('.','bold',300,110,y0+200,E)+text('el punto, subido','sans',18,110,y0+300,E)[0]
def f7(y0):
    yy=y0+50; x=460; out=''
    for i,wd in enumerate(['POLLO','CHAMPIÑÓN','QUESO']):
        t,w=text(wd,'sansb',30,x,yy,E); out+=t; x+=w
        if i<2:
            p,pw=sep_punto(x+26,yy,30,N); out+=p; x+=52
    return out
row('SEPARADOR = el punto de la marca',o7,f7,[
 'Entre palabras va el punto de Prenzao subido al centro de la mayúscula (348 u),',
 'en naranja o dorado. Nunca un punto genérico ni una viñeta de otra fuente.'],h=360)
H1=y+40
png(svg(W,H1,''.join(b)),'hoja1_formas.png')
print('h1',H1)
