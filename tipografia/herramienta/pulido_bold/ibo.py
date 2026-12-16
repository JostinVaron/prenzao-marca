"""Índice de Blanco Óptico (IBO): auditoría objetiva de espaciado y kerning para Prenzao.
Para cada par (I,D) mide, fila por fila dentro de la banda de x (0..465.33), el blanco entre
la tinta de I y la de D. Cada lado se limita a su margen mínimo + una profundidad fija (D_PROF),
como lo vería el ojo: el blanco muy profundo (dentro de una c, debajo de una T) no cuenta entero.
El promedio de ese blanco es el IBO del par. El objetivo es el IBO de nn/oo/no/on."""
import numpy as np
from fontTools.ttLib import TTFont
from fontTools.pens.recordingPen import DecomposingRecordingPen
from PIL import Image, ImageDraw
X=465.33; CAP=700.0
Y0,Y1=-300,800
def _contornos(gs,g):
    p=DecomposingRecordingPen(gs); gs[g].draw(p); polys=[];cur=[];pt=None
    for op,a in p.value:
        if op=='moveTo': cur=[a[0]]; pt=a[0]
        elif op=='lineTo': cur.append(a[0]); pt=a[0]
        elif op=='curveTo':
            p0=pt; p1,p2,p3=a
            for t in np.linspace(0,1,24)[1:]:
                u=1-t; cur.append(tuple(u**3*p0[k]+3*u*u*t*p1[k]+3*u*t*t*p2[k]+t**3*p3[k] for k in (0,1)))
            pt=p3
        elif op=='qCurveTo':
            pts=[pt]+list(a)
            # descompone quadratic spline
            for i in range(1,len(pts)-1):
                q0=pts[i-1] if i==1 else ((pts[i-1][0]+pts[i][0])/2,(pts[i-1][1]+pts[i][1])/2)
                q1=pts[i]; q2=pts[i+1] if i==len(pts)-2 else ((pts[i][0]+pts[i+1][0])/2,(pts[i][1]+pts[i+1][1])/2)
                for t in np.linspace(0,1,16)[1:]:
                    u=1-t; cur.append(tuple(u*u*q0[k]+2*u*t*q1[k]+t*t*q2[k] for k in (0,1)))
            pt=a[-1]
        elif op in('closePath','endPath'):
            if cur: polys.append(cur); cur=[]
    return polys
class Fuente:
    def __init__(s,ruta):
        s.f=TTFont(ruta); s.gs=s.f.getGlyphSet(); s.cmap=s.f.getBestCmap(); s.hm=s.f['hmtx']; s.cache={}
    def g(s,ch): return s.cmap[ord(ch)] if len(ch)==1 else ch
    def adv(s,g): return s.hm[g][0]
    def perfil(s,g):
        """devuelve (izq[y], der[y]) x de tinta más a la izquierda/derecha por fila y (1 u), nan si no hay tinta"""
        if g in s.cache: return s.cache[g]
        polys=_contornos(s.gs,g); W=1600; off=300
        acc=np.zeros((Y1-Y0,W),bool)
        for P in polys:
            m=Image.new('1',(W,Y1-Y0),0); ImageDraw.Draw(m).polygon([(x+off,Y1-y) for x,y in P],fill=1); acc^=np.array(m,bool)
        izq=np.full(Y1-Y0,np.nan); der=np.full(Y1-Y0,np.nan)
        filas=np.nonzero(acc.any(1))[0]
        for r in filas:
            xs=np.nonzero(acc[r])[0]; izq[r]=xs[0]-off; der[r]=xs[-1]+1-off
        ys=Y1-np.arange(Y1-Y0)  # y de cada fila
        s.cache[g]=(ys,izq,der,acc); return s.cache[g]
def banda_de(a,b):
    """banda vertical donde se mira el par"""
    return (0,CAP) if (a.isupper() and b.isupper()) else (0,X)
def ibo(F,a,b,k=0,prof=None,banda=None,detalle=False):
    ga,gb=F.g(a),F.g(b)
    ys,_,derA,_=F.perfil(ga); _,izqB,_,_=F.perfil(gb)
    y0,y1=banda or banda_de(a,b); sel=(ys>=y0)&(ys<y1)
    wa=F.adv(ga)-derA[sel]; wb=izqB[sel]
    P=prof if prof is not None else PROF
    # margen mínimo de cada lado dentro de la banda
    ma=np.nanmin(wa) if np.isfinite(wa).any() else P; mb=np.nanmin(wb) if np.isfinite(wb).any() else P
    wa=np.where(np.isfinite(wa),np.minimum(wa,ma+P),ma+P); wb=np.where(np.isfinite(wb),np.minimum(wb,mb+P),mb+P)
    gap=wa+wb+k
    # distancia real mínima (sin límite de profundidad) para choques
    real=(F.adv(ga)-derA)+izqB+k   # toda la altura, para choques
    dmin=np.nanmin(real) if np.isfinite(real).any() else np.inf
    if detalle: return gap.mean(),dmin,gap
    return gap.mean(),dmin
PROF=0.15*X  # profundidad visible por lado (15% de x, criterio de HT Letterspacer)

def lado(F,ch,cual,banda=(0,X),prof=None):
    """blanco medio de un lado (con su margen mínimo + profundidad), y su 'hondura' (cuánto se aleja del margen mínimo)"""
    g=F.g(ch); ys,izq,der,_=F.perfil(g); sel=(ys>=banda[0])&(ys<banda[1]); P=prof if prof is not None else PROF
    w=(izq[sel] if cual=='izq' else F.adv(g)-der[sel])
    m=np.nanmin(w); wc=np.where(np.isfinite(w),np.minimum(w,m+P),m+P)
    return wc.mean(), m, (wc-m).mean()

def ibo_par(F,a,b,k=0,banda=None,prof=None):
    """IBO del par, no aditivo: cada fila cuenta el blanco real entre las dos letras, pero no más
    que (acercamiento mínimo del par + 2 profundidades). Así un hueco hondo frente a otro hondo
    (T con o) no se cuenta como si fuera todo visible."""
    ga,gb=F.g(a),F.g(b); P=prof if prof is not None else PROF
    ys,_,derA,_=F.perfil(ga); _,izqB,_,_=F.perfil(gb)
    y0,y1=banda or banda_de(a,b); sel=(ys>=y0)&(ys<y1)
    raw=(F.adv(ga)-derA[sel])+izqB[sel]+k
    real=(F.adv(ga)-derA)+izqB+k
    dmin_b=np.nanmin(raw) if np.isfinite(raw).any() else 2*P
    gap=np.where(np.isfinite(raw),np.minimum(raw,dmin_b+2*P),dmin_b+2*P)
    dmin=np.nanmin(real) if np.isfinite(real).any() else np.inf
    return gap.mean(),dmin
