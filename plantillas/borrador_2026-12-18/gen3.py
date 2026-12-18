import sys; sys.path.insert(0,'/tmp/work/formas')
from gen2 import *
def placa(x,y,w,ph,marcas=0,mx0=None):
    out=f'<path fill="{D}" d="{pildora(x,y,w,ph)}"/>'
    mh=ph/6
    for k in range(marcas):
        x0=mx0 if mx0 else x+ph*1.1
        out+=f'<path fill="{E}" d="{pildora(x0,y+ph*0.3+k*ph*0.27,x+w-ph*0.9-x0,mh)}"/>'
    return out
def post_prensa(cid='g1',titular=('POLLO','CHAMPIÑÓN'),precio='$17.000',linea=('POLLO','CHAMPIÑONES','QUESO')):
    W,H=1080,1350; cap=150; u=cap/700; asta=234.67*u; m=2*asta; ter=cap/3
    ph=0.6*asta*2*0.62*1.25  # alto de placa
    b=[f'<rect width="{W}" height="{H}" fill="{E}"/>']
    y1=m*0.45
    b.append(placa(m*0.5,y1,W-m,ph,marcas=2))
    # titular prensado: Bold arriba, su version prensada (Condensed) abajo
    yb=y1+ph+ter
    c1=cap; b.append(text(titular[0],'bold',c1,m,yb+c1,CR)[0])
    lw=3*asta; lg,lh=logo(W-m-lw,yb+c1-lw*0.954,lw,D); b.append(lg)
    yb+=c1+ter*0.7
    c2=min(cap,cap*(W-2*m)/width(titular[1],'cbold',cap)); b.append(text(titular[1],'cbold',c2,m,yb+c2,CR)[0]); yb+=c2
    # foto prensada entre dos placas, de borde a borde
    y2=yb+ter*0.9; y3=H-m*1.55-ph
    fy=y2+ph/2; fh=y3+ph/2-fy
    px0=m*0.5+ph*0.5; pw=W-2*px0
    b.append(f'<clipPath id="{cid}"><path d="{tarjeta_I(px0,fy,pw,fh,u)}"/></clipPath>'
             f'<image href="{FOTO}" x="{px0}" y="{fy}" width="{pw}" height="{fh}" preserveAspectRatio="xMidYMid slice" clip-path="url(#{cid})"/>')
    b.append(placa(m*0.5,y2,W-m,ph))
    b.append(placa(m*0.5,y3,W-m,ph))
    # la gota se sale de la prensa con el precio (punta arriba, base redonda abajo)
    gw=W*0.30; s=gw/128; cx=W-m-gw/2; ybase=H-m*0.35
    b.append(f'<path fill="{D}" d="{gota(cx,ybase,s,arriba=True)}"/>')
    pc=gw*0.74/ (width(precio,'cbold',100)/100)
    b.append(text(precio,'cbold',pc,cx,ybase-64*s+pc/2,E,'middle')[0])
    tc=cap/6; x=m; yy=H-m*0.55
    for i,w in enumerate(linea):
        t,tw=text(w,'sansb',tc,x,yy,CR); b.append(t); x+=tw
        if i<len(linea)-1:
            p,pw2=sep_punto(x+tc*0.9,yy,tc,N); b.append(p); x+=tc*1.8
    return ''.join(b)
if __name__=='__main__':
    png(svg(1080,1350,post_prensa()),'/tmp/work/formas/post_prensa.png')
