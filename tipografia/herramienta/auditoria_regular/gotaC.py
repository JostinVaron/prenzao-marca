# Gota "construcción Bold" limpia: 2 segmentos por lado.
# Abajo: fondo redondo que sube casi recto hasta la cintura (y=0, mitad de la altura, sobre guía).
# Arriba: punta redondeada. k multiplica la inclinación de los costados (Bold: 0.098).
import numpy as np
def bez(p0,p1,p2,p3,n=200):
    t=np.linspace(0,1,n)[:,None];return (1-t)**3*p0+3*(1-t)**2*t*p1+3*(1-t)*t**2*p2+t**3*p3
def _segs(W2,H2,wm,k,ap,hx,hy,L):
    m=0.098*k
    R=[((0,-H2),(hx*W2,-H2),(wm+m*hy*H2,-hy*H2),(wm,0)),
       ((wm,0),(wm-m*L*H2,L*H2),(ap*wm,H2),(0,H2))]
    Lf=[((0,H2),(-ap*wm,H2),(-wm+m*L*H2,L*H2),(-wm,0)),
        ((-wm,0),(-wm-m*hy*H2,-hy*H2),(-hx*W2,-H2),(0,-H2))]
    return R+Lf
def gotaC(W,H,k=1.0,ap=0.30,hx=0.56,hy=0.80,L=0.87):
    W2,H2=W/2,H/2;wm=W2
    for _ in range(30):
        s=_segs(W2,H2,wm,k,ap,hx,hy,L)
        xmax=max(bez(*[np.array(p,float) for p in seg])[:,0].max() for seg in s)
        wm*=W2/xmax
    return _segs(W2,H2,wm,k,ap,hx,hy,L)
