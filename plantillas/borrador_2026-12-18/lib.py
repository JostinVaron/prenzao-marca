import uharfbuzz as hb, math
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
P='/mnt/project-files/prenzao/'
FONTS={'bold':P+'v3605/Prenzao-Bold.otf','reg':P+'v3605/Prenzao-Regular.otf',
 'cbold':P+'condensed_v3605/PrenzaoCondensed-Bold.otf','creg':P+'condensed_v3605/PrenzaoCondensed-Regular.otf',
 'sans':P+'v3602j/PrenzaoSans-Regular.otf','sansb':P+'v3602j/PrenzaoSans-Bold.otf'}
_c={}
def _load(k):
    if k not in _c:
        data=open(FONTS[k],'rb').read()
        face=hb.Face(data); font=hb.Font(face)
        tt=TTFont(FONTS[k]); _c[k]=(font,tt.getGlyphSet(),tt.getGlyphOrder(),tt['head'].unitsPerEm)
    return _c[k]
C={'naranja':'#E65404','espresso':'#30261D','crema':'#EFDBB4','dorado':'#E1A526','verde':'#006939','papel':'#F7F0E2'}
def text(s,k,cap,x,y,fill,anchor='start',track=0):
    """cap = altura de mayuscula en px; y = linea base. Devuelve (svg, ancho)"""
    font,gs,order,upm=_load(k)
    size=cap/0.7
    buf=hb.Buffer(); buf.add_str(s); buf.guess_segment_properties()
    hb.shape(font,buf,{'kern':True,'liga':True})
    sc=size/upm; adv=0; parts=[]
    for info,pos in zip(buf.glyph_infos,buf.glyph_positions):
        g=order[info.codepoint]
        sp=SVGPathPen(gs); tp=TransformPen(sp,(sc,0,0,-sc,adv*sc+pos.x_offset*sc,-pos.y_offset*sc))
        gs[g].draw(tp); d=sp.getCommands()
        if d: parts.append(d)
        adv+=pos.x_advance+track*upm/1000
    w=adv*sc
    if anchor=='middle': x-=w/2
    elif anchor=='end': x-=w
    return f'<path transform="translate({x:.2f},{y:.2f})" fill="{fill}" d="{" ".join(parts)}"/>',w
def width(s,k,cap,track=0): return text(s,k,cap,0,0,'#000',track=track)[1]

K=24.703/117.333  # manija corta de la esquina LAT (0.2105)
def lat_rect(x,y,W,H,cw,ch):
    """rectangulo con esquinas LAT (cw x ch). Solo G2 si H==2ch (pildora) o W==2cw."""
    k=K*cw
    return (f'M{x+cw},{y} L{x+W-cw},{y} C{x+W-cw+k},{y} {x+W},{y} {x+W},{y+ch} '
            f'L{x+W},{y+H-ch} C{x+W},{y+H} {x+W-cw+k},{y+H} {x+W-cw},{y+H} '
            f'L{x+cw},{y+H} C{x+cw-k},{y+H} {x},{y+H} {x},{y+H-ch} '
            f'L{x},{y+ch} C{x},{y} {x+cw-k},{y} {x+cw},{y} Z')
def pildora(x,y,W,H):
    """el punto Prenzao estirado: 4 esquinas LAT, alto = 2 esquinas (G2 por simetria)"""
    s=H/197.6; cw=117.333*s; ch=H/2
    W=max(W,2*cw)
    return lat_rect(x,y,W,H,cw,ch)
def marco_O(x,y,W,H):
    """contorno exterior de la O de Prenzao Bold estirado a W x H (4 cuartos, G2)"""
    hx=218/299*W/2; hy=254/352*H/2  # manijas de la O: 218 de 299, 254 de 352
    cx,cy=x+W/2,y+H/2
    return (f'M{cx},{y} C{cx+hx},{y} {x+W},{cy-hy} {x+W},{cy} C{x+W},{cy+hy} {cx+hx},{y+H} {cx},{y+H} '
            f'C{cx-hx},{y+H} {x},{cy+hy} {x},{cy} C{x},{cy-hy} {cx-hx},{y} {cx},{y} Z')
def tarjeta_I(x,y,W,H,u):
    """tarjeta con esquinas LAT de la escala u y lados con la campana de la I (cintura 19/704 del alto)"""
    cw=117.333*u*2; ch=98.8*u*2
    w=19/704*H*0.5
    k=K*cw; my=y+H/2
    # lados: de (x+W,y+ch) baja a cintura (x+W-w,my) y sube simetrico; curvatura LAT en el arranque
    r=158.09*u*2  # radio de la LAT en su extremo
    return (f'M{x+cw},{y} L{x+W-cw},{y} C{x+W-cw+k},{y} {x+W},{y} {x+W},{y+ch} '
            f'C{x+W},{y+ch+(my-y-ch)*0.33} {x+W-w},{my-(my-y-ch)*0.45} {x+W-w},{my} '
            f'C{x+W-w},{my+(my-y-ch)*0.45} {x+W},{y+H-ch-(my-y-ch)*0.33} {x+W},{y+H-ch} '
            f'C{x+W},{y+H} {x+W-cw+k},{y+H} {x+W-cw},{y+H} L{x+cw},{y+H} C{x+cw-k},{y+H} {x},{y+H} {x},{y+H-ch} '
            f'C{x},{y+H-ch-(my-y-ch)*0.33} {x+w},{my+(my-y-ch)*0.45} {x+w},{my} '
            f'C{x+w},{my-(my-y-ch)*0.45} {x},{y+ch+(my-y-ch)*0.33} {x},{y+ch} C{x},{y} {x+cw-k},{y} {x+cw},{y} Z')
CO=0.0627  # cresta ancha / valle angosto: radios 5:3 (punta del brazo de la E 107 vs base de la gota 64)
def ola_y(t): return math.cos(t)-CO*math.cos(2*t)
def ola(x0,x1,ybase,A,lam,phase=0,lado='abajo',hasta=None,n=400):
    """banda con borde de ola. A = pico a valle. lado: hacia donde se rellena. hasta = y del otro borde"""
    amp=A/(2*(1+0.0))  # normalizado abajo
    ymin=min(ola_y(t/n*2*math.pi) for t in range(n)); ymax=max(ola_y(t/n*2*math.pi) for t in range(n))
    pts=[]
    N=int((x1-x0)/lam*80)+2
    for i in range(N+1):
        x=x0+(x1-x0)*i/N; t=2*math.pi*(x-x0)/lam+phase
        v=(ola_y(t)-ymin)/(ymax-ymin)  # 0..1, 1=cresta
        pts.append((x,ybase-A*v+A/2))
    d='M'+' L'.join(f'{px:.2f},{py:.2f}' for px,py in pts)
    if hasta is not None: d+=f' L{x1},{hasta} L{x0},{hasta} Z'
    return d
GOTA=[(0,0),(35.3472,0),(64,28.6528),(64,64)],[(64,64),(64,75.779528),(60.817908,110.071057),(60.111146,117.33335)],[(60.111146,117.33335),(50.150025,219.688341),(17.875635,234.6667),(0,234.6667)]
def gota(cx,ybase,s,arriba=True,alto=234.6667):
    """gota v4 (128 x 234.67) con la base redonda en ybase. arriba=True: punta hacia arriba."""
    sy=(alto/234.6667)*s*(-1 if arriba else 1); sx=s
    def P(p,m=1): return f'{cx+m*p[0]*sx:.2f},{ybase+p[1]*sy:.2f}'
    a,b,c=GOTA
    d=f'M{P(a[0])} C{P(a[1])} {P(a[2])} {P(a[3])} C{P(b[1])} {P(b[2])} {P(b[3])} C{P(c[1])} {P(c[2])} {P(c[3])}'
    d+=f' C{P(c[2],-1)} {P(c[1],-1)} {P(c[0],-1)} C{P(b[2],-1)} {P(b[1],-1)} {P(b[0],-1)} C{P(a[2],-1)} {P(a[1],-1)} {P(a[0],-1)} Z'
    return d
def goteo(x0,x1,ytop,u,patron=((2,1.0),(3.5,0.773),(2.5,1.0),(4,0.773),(3,1.0))):
    """borde de goteo: banda hasta ytop y gotas colgando (punta pegada a la banda, base redonda abajo).
    patron: (separacion en tercios, alto relativo: 1 = gota grande, 0.773 = gota pequena 17/22)"""
    G=234.6667*u; s=u*1.0; out=[]
    x=x0+G*0.8; i=0
    while x<x1-G*0.5:
        sep,al=patron[i%len(patron)]
        h=234.6667*al*s
        # gota colgando: base redonda abajo, punta arriba metida en la banda
        out.append(gota(x,ytop+h-G*0.18,s,arriba=True,alto=234.6667*al))
        x+=sep*G*0.5; i+=1
    return out
def pan(x,y,W,arriba=True):
    """pan del logo P1 escalado al ancho W (alto = W*352/2523.69)"""
    s=W/2523.6931
    d=('M1261.8466 0C2182.5576 0 2523.6931 63.5782 2523.6931 253.1933C2523.6928 352.0003 2431.0618 352.0003 2406.3598 352.0003'
       'L117.3333 352.0003C92.6313 352.0003 0.0003 352.0003 0.0003 253.1933C0 63.5782 341.1355 0 1261.8466 0Z')
    t=f'translate({x},{y}) scale({s})' if arriba else f'translate({x},{y+352.0003*s}) scale({s},{-s})'
    return f'<path transform="{t}" d="{d}"'

def goteo_banda(x0,x1,ybanda,ytop,u,largos=(1.3,2.2,1.6,2.6,1.9),seps=(3.4,4.2,3.0,4.6,3.7)):
    """banda (de ybanda a ytop) con gotas colgando. Bulbo = base de la gota v4 con ancho = asta del titular (234.67u).
    Cuello = 0.62 del bulbo (ancho de la gota v4 a 3/4 de su alto). Unión cóncava = esquina LAT a media escala."""
    s=234.6667*u/128; G=234.6667*u
    r=64*s; cw=117.333*s*0.5; ch=98.8*s*0.5; k=K*cw
    wt=r*0.62
    d=f'M{x0},{ybanda} L{x0},{ytop}'
    cx=x0+G*1.8; i=0
    while cx+r+cw<x1-G*0.8:
        L=largos[i%len(largos)]*G + r
        yb=ytop+L; yr=yb-r; h=yr-(ytop+ch)
        d+=(f' L{cx-wt-cw},{ytop} C{cx-wt-cw+k},{ytop} {cx-wt},{ytop} {cx-wt},{ytop+ch}'
            f' C{cx-wt},{ytop+ch+h*0.55} {cx-r},{yr-h*0.45} {cx-r},{yr}'
            f' C{cx-r},{yr+28.6528*s} {cx-35.3472*s},{yb} {cx},{yb}'
            f' C{cx+35.3472*s},{yb} {cx+r},{yr+28.6528*s} {cx+r},{yr}'
            f' C{cx+r},{yr-h*0.45} {cx+wt},{ytop+ch+h*0.55} {cx+wt},{ytop+ch}'
            f' C{cx+wt},{ytop} {cx+wt+cw-k},{ytop} {cx+wt+cw},{ytop}')
        cx+=seps[i%len(seps)]*G; i+=1
    d+=f' L{x1},{ytop} L{x1},{ybanda} Z'
    return d
def svg(W,H,body,bg=C['papel']):
    return f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><rect width="{W}" height="{H}" fill="{bg}"/>{body}</svg>'
def png(s,out,scale=1):
    import cairosvg; cairosvg.svg2png(bytestring=s.encode(),write_to=out,scale=scale)
