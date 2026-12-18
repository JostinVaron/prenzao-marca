import sys,base64; sys.path.insert(0,'/tmp/work/formas')
from lib import *
LOGO=open('/tmp/work/formas/logo_d.txt').read()
FOTO='data:image/jpeg;base64,'+base64.b64encode(open('/tmp/work/formas/foto2.jpg','rb').read()).decode()
E,N,CR,D,V,PA=C['espresso'],C['naranja'],C['crema'],C['dorado'],C['verde'],C['papel']
def lum(h):
    r,g,b=[int(h[i:i+2],16)/255 for i in (1,3,5)]
    f=lambda c: c/12.92 if c<=0.03928 else ((c+0.055)/1.055)**2.4
    return 0.2126*f(r)+0.7152*f(g)+0.0722*f(b)
def cr(a,b):
    la,lb=sorted([lum(a),lum(b)]); return (lb+0.05)/(la+0.05)
AMB={
 'BRASA':  dict(fondo=N, titular=CR, forma=E, pild=D, pild_txt=E, txt=CR, logo=CR, sep=D),
 'TOSTADO':dict(fondo=E, titular=CR, forma=N, pild=D, pild_txt=E, txt=E, logo=D, sep=E),
 'PLANCHA':dict(fondo=D, titular=E, forma=N, pild=E, pild_txt=CR, txt=E, logo=E, sep=E),
 'AJO':    dict(fondo=PA,titular=N, forma=E, pild=V, pild_txt=CR, txt=CR, logo=N, sep=N),
}
def logo(x,y,w,fill):
    s=w/2523.6931; return f'<path fill-rule="evenodd" fill="{fill}" transform="translate({x},{y}) scale({s})" d="{LOGO}"/>', 2408.4201*s
def sep_punto(x,ybase,cap,fill):
    sc=cap/700
    return text('.','bold',cap,x-153*sc,ybase-(348-95)*sc,fill)[0], 307*sc
def post(a,cid,titular=('POLLO','CHAMPIÑÓN'),precio='$17.000',linea=('POLLO','CHAMPIÑONES','QUESO')):
    A=AMB[a]; W,H=1080,1350; cap=150; u=cap/700; asta=234.67*u; m=2*asta
    b=[f'<rect width="{W}" height="{H}" fill="{A["fondo"]}"/>']
    # logo arriba derecha, ancho = 3 astas
    lw=3*asta; lg,lh=logo(W-m-lw,m*0.9,lw,A['logo']); b.append(lg)
    # titular: Bold si <=8 letras, Condensed si >8
    yb=m*0.9+cap
    for t in titular:
        k='bold' if len(t)<=8 else 'cbold'
        c2=min(cap,cap*(W-2*m)/width(t,k,cap))  # si no cabe, baja la mayuscula, nunca se deforma
        b.append(text(t,k,c2,m,yb,A['titular'])[0]); ylast=yb; yb+=c2+cap/3
    # banda inferior con ola: pico a valle = 1 asta, largo de onda = 8 tercios
    yband=H-300
    b.append(f'<path fill="{A["forma"]}" d="{ola(0,W,yband,asta,8*234.67*u,phase=0.9,hasta=H)}"/>')
    # foto en marco O
    fx,fy,fw,fh=m,ylast+cap/3,W-2*m,yband-(ylast+cap/3)+asta*0.6
    b.append(f'<clipPath id="{cid}"><path d="{marco_O(fx,fy,fw,fh)}"/></clipPath>'
             f'<image href="{FOTO}" x="{fx}" y="{fy}" width="{fw}" height="{fh}" preserveAspectRatio="xMidYMid slice" clip-path="url(#{cid})"/>')
    # pildora de precio: texto cap c/3, alto = 5/3 del texto
    pc=cap/3; ph=pc*5/3; pw=width(precio,'bold',pc)+2*ph*0.6
    py=H-m*0.55-ph-pc*1.9
    b.append(f'<path fill="{A["pild"]}" d="{pildora(m,py,pw,ph)}"/>')
    b.append(text(precio,'bold',pc,m+pw/2,py+ph/2+pc/2,A['pild_txt'],'middle')[0])
    # linea de ingredientes con separador punto, texto cap c/6
    tc=cap/6; x=m; yy=H-m*0.55
    for i,w in enumerate(linea):
        t,tw=text(w,'sansb',tc,x,yy,A['txt']); b.append(t); x+=tw
        if i<len(linea)-1:
            p,pw2=sep_punto(x+tc*0.9,yy,tc,A['sep']); b.append(p); x+=tc*1.8
    return ''.join(b)
if __name__=='__main__':
    for a in AMB: print(a, {k:round(cr(AMB[a]['fondo'],AMB[a][k]),2) for k in ('titular','forma','logo')}, 'pild',round(cr(AMB[a]['pild'],AMB[a]['pild_txt']),2),'txt/forma',round(cr(AMB[a]['forma'],AMB[a]['txt']),2))
    png(svg(1080,1350,post('BRASA','c1')),'/tmp/work/formas/post_brasa.png')
    print(width('CHAMPIÑÓN','cbold',150), width('POLLO','bold',150))

    # HOJA 2: ambientes
    W2=1600; b=[]; y=90
    b.append(text('PRENZAO · AMBIENTES DE COLOR','bold',54,70,y+54,E)[0]); y+=54+50
    for i,l in enumerate(['Borrador para auditar · 18-dic-2026 · paleta calibrada del 18-dic. Misma pieza, cuatro ambientes.',
                          'Reparto 60 / 30 / 10: fondo, forma, acento. Una pieza = un ambiente.']):
        b.append(text(l,'sans',20,70,y+20+i*36,E)[0])
    y+=110
    sc=0.62; gw=1080*sc; gh=1350*sc
    for j,a in enumerate(AMB):
        cx=70+(j%2)*(gw+60+50); cy=y+(j//2)*(gh+250)
        b.append(f'<g transform="translate({cx},{cy}) scale({sc})">{post(a,"k"+str(j))}</g>')
        A=AMB[a]
        b.append(text(a,'bold',34,cx,cy+gh+50,N if a!='BRASA' else E)[0])
        info=[f"Titular sobre fondo {cr(A['fondo'],A['titular']):.2f}:1 · logo {cr(A['fondo'],A['logo']):.2f}:1",
              f"Texto sobre la banda {cr(A['forma'],A['txt']):.2f}:1 · precio en píldora {cr(A['pild'],A['pild_txt']):.2f}:1"]
        for k,l in enumerate(info): b.append(text(l,'sans',18,cx,cy+gh+90+k*30,E)[0])
    y+=2*(gh+250)+10
    reglas=['REGLAS QUE LA IA NO SE SALTA',
      'Texto pequeño nunca en crema o dorado sobre naranja: va en espresso o dentro de una píldora.',
      'Crema sobre naranja y naranja sobre crema quedan bajo 3,5:1: solo logo y titulares grandes.',
      'Naranja, dorado y verde nunca juntos en la misma pieza. Verde solo como acento.',
      'Ningún color fuera de la paleta: nada de rojo, nada de verde lima, nada de blanco puro.',
      'Formas por pieza: 1 marco O, 1 ola, 1 goteo como máximo. La píldora puede repetirse.']
    b.append(text(reglas[0],'bold',34,70,y+34,N)[0])
    for k,l in enumerate(reglas[1:]): b.append(text('·  '+l,'sans',20,70,y+90+k*36,E)[0])
    y+=90+len(reglas)*36+40
    png(svg(W2,y,''.join(b)),'/tmp/work/formas/hoja2_ambientes.png'); print('h2',y)
