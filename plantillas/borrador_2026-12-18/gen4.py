import sys,re,math; sys.path.insert(0,'/tmp/work/formas')
from gen2 import *
RECTA_MAX=255
K_IMG=1.1; PUNTO=(640,470)  # u: brazo de la E, la recta mas larga de Prenzao Bold
def placa(x,y,w,h,fill):
    return f'<path fill="{fill}" d="{marco_O(x,y,w,h)}"/>', marco_O(x,y,w,h)
def post_v3(fondo=E,titc=CR,placac=D,cid='g3',titular=('POLLO','CHAMPIÑÓN'),precio='$17.000',
            linea=('Pollo','Champiñones','Queso'),logoc=D,precioc=D,sepc=N,txtc=CR):
    W,H=1080,1350; cap=150; u=cap/700; asta=234.67*u; ter=cap/3; m=2*asta
    b=[f'<rect width="{W}" height="{H}" fill="{fondo}"/>']; ds=[]
    # titular prensado: interlineado de un tercio, Bold arriba y su version prensada (Condensed) abajo
    yb=m+cap
    b.append(text(titular[0],'bold',cap,m,yb,titc)[0])
    c2=min(cap,cap*(W-2*m)/width(titular[1],'cbold',cap))
    yb2=yb+ter+c2; b.append(text(titular[1],'cbold',c2,m,yb2,titc)[0])
    # gota centrada con la foto adentro (punta arriba), del titular al margen de abajo
    gtop=yb2+ter*1.5; gbot=H-m
    gh=gbot-gtop; s=gh/234.6667; gw=128*s; cx=W-m-gw/2
    gd=gota(cx,gbot,s,arriba=True); ds.append(gd)
    k=K_IMG; px,py=PUNTO
    bx,by=cx, gtop+gh*0.60
    ix,iy=bx-px*k, by-py*k
    b.append(f'<clipPath id="{cid}"><path d="{gd}"/></clipPath>'
             f'<image href="{FOTO}" x="{ix}" y="{iy}" width="{1500*k}" height="{990*k}" preserveAspectRatio="none" clip-path="url(#{cid})"/>')
    cubre = ix<=cx-gw/2 and ix+1500*k>=cx+gw/2 and iy<=gtop and iy+990*k>=gbot
    # logo junto a la punta, a la izquierda (zona angosta de la gota)
    lw=3*asta*1.3; ylg=gtop+ter*0.5
    lg,lh=logo(m,ylg,lw,logoc); b.append(lg)
    logo_ok = lw <= libre(cx,gbot,s,ylg,ylg+lh,m)-ter
    # abajo a la izquierda, alineado con la base de la gota: precio (mayuscula c/3) e ingredientes (c/5.5)
    tc=cap/5.5; pc=cap/3
    yy=gbot-(len(linea)-1)*tc*2.1
    yp=yy-tc*1.0-ter*1.4
    lado=libre(cx,gbot,s,yp-pc,yp,m)-ter
    precio_ok = width(precio,'bold',pc) <= lado
    b.append(text(precio,'bold',pc,m,yp,precioc)[0])
    ancho_ing=max(width(w,'sansb',tc) for w in linea)+tc*1.3
    libre_ing=libre(cx,gbot,s,yy-tc,gbot,m)-ter
    for w in linea:
        p,pw=sep_punto(m+tc*0.45,yy,tc,sepc); b.append(p)
        b.append(text(w,'sansb',tc,m+tc*1.3,yy,txtc)[0]); yy+=tc*2.1
    info=dict(ing_ok=ancho_ing<=libre_ing,precio_ok=precio_ok,logo_ok=logo_ok,cubre=cubre,gota=(round(gw),round(gh)),precio_cap=round(pc),gbot=round(gbot))
    return ''.join(b), ds, info
def gota_mitad(yu):
    """medio ancho (unidades) de la gota v4 a la altura yu (0 = base, 234.67 = punta)"""
    best=0
    for seg in GOTA:
        for i in range(201):
            t=i/200; p=[(1-t)**3*seg[0][j]+3*(1-t)**2*t*seg[1][j]+3*(1-t)*t**2*seg[2][j]+t**3*seg[3][j] for j in (0,1)]
            if abs(p[1]-yu)<1.2: best=max(best,p[0])
    return best
def libre(cx,gbot,s,y_arriba,y_abajo,m):
    """ancho libre entre el margen y la gota en una franja de alto"""
    w=0
    for k in range(21):
        y=y_arriba+(y_abajo-y_arriba)*k/20
        yu=(gbot-y)/s
        if 0<=yu<=234.67: w=max(w,gota_mitad(yu)*s)
    return cx-w-m
def auditar_rectas(ds,u):
    out=[]
    for d in ds:
        toks=re.findall(r'[MLCZ]|-?\d+\.?\d*',d); i=0; cur=None; start=None; cmd=None; nums=[]
        # parse simple
        parts=re.findall(r'([MLCZ])([^MLCZ]*)',d)
        for c,a in parts:
            v=[float(x) for x in re.findall(r'-?\d+\.?\d*',a)]
            if c=='M': cur=(v[0],v[1]); start=cur
            elif c=='L':
                for k in range(0,len(v),2):
                    p=(v[k],v[k+1]); out.append(math.dist(cur,p)/u); cur=p
            elif c=='C':
                for k in range(0,len(v),6): cur=(v[k+4],v[k+5])
            elif c=='Z': out.append(math.dist(cur,start)/u); cur=start
    return max(out) if out else 0
def curv_juntas(x,y,W,H):
    """curvatura a cada lado de las juntas del contorno O estirado"""
    import numpy as np
    hx=218/299*W/2; hy=254/352*H/2; cx,cy=x+W/2,y+H/2
    P=lambda *a: np.array(a,float)
    seg=[(P(cx,y),P(cx+hx,y),P(x+W,cy-hy),P(x+W,cy)),(P(x+W,cy),P(x+W,cy+hy),P(cx+hx,y+H),P(cx,y+H))]
    def k(b,t):
        p0,p1,p2,p3=b
        d1=3*((1-t)**2*(p1-p0)+2*(1-t)*t*(p2-p1)+t**2*(p3-p2)); d2=6*((1-t)*(p2-2*p1+p0)+t*(p3-2*p2+p1))
        return (d1[0]*d2[1]-d1[1]*d2[0])/np.linalg.norm(d1)**3
    return k(seg[0],1),k(seg[1],0),k(seg[0],0),k(seg[1],1)
if __name__=='__main__':
    s,ds,info=post_v3()
    u=150/700
    print('recta max (u):',round(auditar_rectas(ds,u),1),'limite',RECTA_MAX)
    print('info',info)
    #print('curvatura juntas placa (fin seg1, inicio seg2, centro arriba, centro abajo):',curv_juntas(0,0,880,50.3))
    png(svg(1080,1350,s),'/tmp/work/formas/post_v3.png')
