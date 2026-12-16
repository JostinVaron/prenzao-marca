# Motor de pulido: nodos con manijas, resolvedor G2 por longitudes de manija
import math, numpy as np, sys
sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from lib import parse, tod, curv_end, tang, GUIDES
from scipy.optimize import least_squares

def to_nodes(d):
    """contornos -> lista de listas de nodos {p,hin,hout}; solo curvas C (las L se vuelven C degeneradas)"""
    out=[]
    for c in parse(d):
        segs=c['segs']; n=len(segs); nodes=[]
        for i,s in enumerate(segs):
            if s[0]=='L':
                p0,p3=s[1],s[2]; p1=(p0[0]+(p3[0]-p0[0])/3,p0[1]+(p3[1]-p0[1])/3); p2=(p0[0]+2*(p3[0]-p0[0])/3,p0[1]+2*(p3[1]-p0[1])/3)
                s=('C',p0,p1,p2,p3)
            nodes.append({'p':s[1],'hout':s[2],'hin_next':s[3]})
        # reorganizar: nodo i tiene hin = segmento i-1 p2
        N=[]
        for i in range(n):
            N.append({'p':np.array(nodes[i]['p'],float),'hout':np.array(nodes[i]['hout'],float),'hin':np.array(nodes[i-1]['hin_next'],float)})
        out.append(N)
    return out

def from_nodes(C):
    cs=[]
    for N in C:
        n=len(N); segs=[]
        for i in range(n):
            a=N[i];b=N[(i+1)%n]
            segs.append(('C',tuple(a['p']),tuple(a['hout']),tuple(b['hin']),tuple(b['p'])))
        cs.append({'start':tuple(N[0]['p']),'segs':segs})
    return tod(cs)

def seg(N,i):
    a=N[i];b=N[(i+1)%len(N)]
    return ('C',tuple(a['p']),tuple(a['hout']),tuple(b['hin']),tuple(b['p']))

def g2(C):
    """max |dk| y max ángulo G1 (grados)"""
    mk=0;ma=0
    for N in C:
        n=len(N)
        for i in range(n):
            s_in=seg(N,i-1); s_out=seg(N,i)
            a=abs((tang(s_in,1)-tang(s_out,0)+math.pi)%(2*math.pi)-math.pi)
            ma=max(ma,math.degrees(a)); mk=max(mk,abs(curv_end(s_in,1)-curv_end(s_out,0)))
    return mk,ma

def resolver_g2(C, fijos=(), lam=1e-3, tol=1e-11, post=None):
    """Ajusta longitudes de manijas (direcciones fijas) para G2 exacto. fijos = set de (contorno,nodo) que no se tocan."""
    vars_=[]
    for ci,N in enumerate(C):
        for ni,nd in enumerate(N):
            if (ci,ni) in fijos: continue
            for k in ('hin','hout'):
                v=nd[k]-nd['p']; L=np.linalg.norm(v)
                if L>1e-9: vars_.append((ci,ni,k,v/L,L))
    x0=np.array([v[4] for v in vars_])
    def aplicar(x):
        for (ci,ni,k,u,L0),L in zip(vars_,x): C[ci][ni][k]=C[ci][ni]['p']+u*L
        if post: post(C)
    def res(x,lam):
        aplicar(x); r=[]
        for N in C:
            for i in range(len(N)):
                r.append(1e4*(curv_end(seg(N,i-1),1)-curv_end(seg(N,i),0)))
        Lg=np.array([np.linalg.norm(C[ci][ni][k]-C[ci][ni]['p']) for (ci,ni,k,u,L0) in vars_])
        r+= list(lam*(Lg-x0)/x0)
        return np.array(r)
    for l in (lam,lam*1e-3,lam*1e-5):
        sol=least_squares(res,x0 if l==lam else sol.x,args=(l,),bounds=(np.minimum(0.2*x0,1.0),np.inf),xtol=1e-15,ftol=1e-15,gtol=1e-15,max_nfev=20000)
    aplicar(sol.x)
    return g2(C)

def mover(N,i,dx=0,dy=0):
    for k in ('p','hin','hout'): N[i][k]=N[i][k]+np.array([dx,dy])

def dir_handles(N,i,ang_deg):
    """fija la dirección de la tangente en el nodo i (manteniendo longitudes)"""
    a=math.radians(ang_deg); u=np.array([math.cos(a),math.sin(a)])
    Lo=np.linalg.norm(N[i]['hout']-N[i]['p']); Li=np.linalg.norm(N[i]['hin']-N[i]['p'])
    N[i]['hout']=N[i]['p']+u*Lo; N[i]['hin']=N[i]['p']-u*Li

def set_node(N,i,p,ang,Lin=None,Lout=None):
    p=np.array(p,float); u=np.array([math.cos(math.radians(ang)),math.sin(math.radians(ang))])
    if Lin is None: Lin=np.linalg.norm(N[i]['hin']-N[i]['p'])
    if Lout is None: Lout=np.linalg.norm(N[i]['hout']-N[i]['p'])
    N[i]['p']=p; N[i]['hin']=p-u*Lin; N[i]['hout']=p+u*Lout
def asim(C,eje):
    """máxima asimetría espejo horizontal alrededor de x=eje (comparando conjuntos de puntos)"""
    P=np.array([q for N in C for nd in N for q in (nd['p'],nd['hin'],nd['hout'])])
    M=P.copy(); M[:,0]=2*eje-M[:,0]
    from scipy.spatial import cKDTree
    return cKDTree(P).query(M)[0].max()

def simetrizar(C,eje,pares):
    """pares: lista de (ci,i_izq,i_der): el derecho se vuelve espejo exacto del izquierdo (hin<->hout intercambian)"""
    for ci,a,b in pares:
        A=C[ci][a]; B=C[ci][b]
        f=lambda q: np.array([2*eje-q[0],q[1]])
        B['p']=f(A['p']); B['hin']=f(A['hout']); B['hout']=f(A['hin'])

def sim_post(eje,pares,axis_nodes):
    """devuelve callback: espeja pares y deja nodos sobre el eje con manijas iguales (usa la del lado izquierdo)"""
    def f(C):
        simetrizar(C,eje,pares)
        for ci,i in axis_nodes:
            nd=C[ci][i]
            # lado izquierdo = la manija con x menor
            a,b=nd['hin'],nd['hout']
            izq=a if a[0]<b[0] else b
            der=np.array([2*eje-izq[0],izq[1]])
            if a[0]<b[0]: nd['hout']=der
            else: nd['hin']=der
    return f

def espejo(C,pares,eje,horiz=False):
    """horiz=False: espejo x=eje; True: espejo y=eje. B = espejo(A) con hin/hout intercambiados"""
    f=(lambda q: np.array([2*eje-q[0],q[1]])) if not horiz else (lambda q: np.array([q[0],2*eje-q[1]]))
    for ci,a,b in pares:
        A=C[ci][a]; B=C[ci][b]; B['p']=f(A['p']); B['hin']=f(A['hout']); B['hout']=f(A['hin'])
def eje_nodo(C,ci,i,eje,horiz=False):
    nd=C[ci][i]; k=1 if horiz else 0
    a,b=nd['hin'],nd['hout']
    if horiz: # manija de arriba manda
        ref,name = (a,'hout') if a[1]>b[1] else (b,'hin')
        nd[name]=np.array([ref[0],2*eje-ref[1]])
    else:
        ref,name = (a,'hout') if a[0]<b[0] else (b,'hin')
        nd[name]=np.array([2*eje-ref[0],ref[1]])

def rot180(C,pares,cx,cy):
    f=lambda q: np.array([2*cx-q[0],2*cy-q[1]])
    for ci,a,b in pares:
        A=C[ci][a]; B=C[ci][b]; B['p']=f(A['p']); B['hin']=f(A['hin']); B['hout']=f(A['hout'])
