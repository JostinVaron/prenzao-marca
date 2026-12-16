# Mueve nodos fuera de regla a la guía más cercana que cruza la curva, sin cambiar la forma (refit + G2)
import json,sys,math,numpy as np;sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from motor import *
from lib import bez, GUIDES
from scipy.optimize import least_squares
from scipy.spatial import cKDTree
GY=sorted(set(GUIDES.values()))
def fuera(N,i):
    nd=N[i]; t=nd['hout']-nd['p']
    if np.linalg.norm(t)<1e-9: t=nd['p']-nd['hin']
    a=math.atan2(t[1],t[0])%math.pi
    hv=min(abs(a),abs(a-math.pi/2),abs(a-math.pi))<1e-3
    gu=min(abs(nd['p'][1]-y) for y in GY)<0.02
    return not(hv or gu)
def muestras(C,n=60):
    P=[]
    for N in C:
        for i in range(len(N)):
            s=seg(N,i); P+=[bez(s,t) for t in np.linspace(0,1,n)]
    return np.array(P)
def desviacion(C0,C1):
    A=muestras(C0,200);B=muestras(C1,200)
    return max(cKDTree(B).query(A)[0].max(),cKDTree(A).query(B)[0].max())
def intentar(C,ci,i,maxdev=1.5,maxdist=40):
    N=C[ci]; n=len(N); sA=seg(N,i-1); sB=seg(N,i)
    T=np.linspace(0,1,400); PA=np.array([bez(sA,t) for t in T]); PB=np.array([bez(sB,t) for t in T])
    poly=np.vstack([PA,PB[1:]])
    y0=N[i]['p'][1]
    # cruces con guías
    cands=[]
    for gy in GY:
        if abs(gy-y0)>maxdist: continue
        s=poly[:,1]-gy
        for k in range(len(poly)-1):
            if s[k]==0 or s[k]*s[k+1]<0:
                f=0 if s[k]==s[k+1] else s[k]/(s[k]-s[k+1]); q=poly[k]+f*(poly[k+1]-poly[k])
                tdir=poly[min(k+1,len(poly)-1)]-poly[max(k-1,0)]
                cands.append((abs(gy-y0),q,tdir,gy,k))
    cands.sort(key=lambda c:c[0])
    for dist,q,tdir,gy,k in cands:
        Cn=[[{kk:v.copy() for kk,v in nd.items()} for nd in M] for M in C]; M=Cn[ci]
        u=tdir/np.linalg.norm(tdir); q=np.array([q[0],gy])
        # tramo que va de nodo i-1 a Q (sub-poly) y Q a nodo i+1
        P1=poly[:k+1]; P2=poly[k+1:]
        if len(P1)<20 or len(P2)<20: continue
        a=M[i-1]; b=M[(i+1)%n]
        ua=(a['hout']-a['p']); ua/=np.linalg.norm(ua); ub=(b['hin']-b['p']); ub/=np.linalg.norm(ub)
        def curva(L,p0,d0,p3,d3,m=80):
            s=('C',tuple(p0),tuple(p0+d0*L[0]),tuple(p3+d3*L[1]),tuple(p3)); return np.array([bez(s,t) for t in np.linspace(0,1,m)])
        def fit(p0,d0,p3,d3,pts):
            tr=cKDTree(pts)
            def r(L):
                c=curva(L,p0,d0,p3,d3); return np.concatenate([cKDTree(c).query(pts)[0],tr.query(c)[0]])
            L0=np.maximum(np.array([np.linalg.norm(p3-p0)/3]*2),2.0); return least_squares(r,L0,bounds=(1,1e4)).x
        L1=fit(a['p'],ua,q,-u,P1); L2=fit(q,u,b['p'],ub,P2)
        a['hout']=a['p']+ua*L1[0]; b['hin']=b['p']+ub*L2[1]
        M[i]={'p':q,'hin':q-u*L1[1],'hout':q+u*L2[0]}
        resolver_g2(Cn,fijos=set())
        dev=desviacion(C,Cn); gg=g2(Cn)
        if dev<=maxdev and gg[0]<1e-9 and gg[1]<1e-3: return Cn,(tuple(N[i]['p'].round(1)),gy,round(dev,2))
    return None,None
def limpiar(d,maxdev=1.5):
    C=to_nodes(d) if isinstance(d,str) else d
    hechos=[]; quedan=[]
    for ci in range(len(C)):
        P=np.array([nd['p'] for nd in C[ci]]); w,h=P.max(0)-P.min(0)
        if abs(w-116)<0.5 and abs(h-164)<0.5: continue  # gota: molde aprobado, no se toca
        for i in range(len(C[ci])):
            if fuera(C[ci],i):
                Cn,info=intentar(C,ci,i,maxdev)
                if Cn: C=Cn; hechos.append(info)
                else: quedan.append(tuple(C[ci][i]['p'].round(1)))
    return C,hechos,quedan
if __name__=='__main__':
    K=json.load(open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'..','minusculas_bold_v2.200','fuente_flotante_kit.json')))['glyphs']
    for g in sys.argv[1]:
        C,h,q=limpiar(K[g]['d']); print(g,'movidos',h,'quedan',q)
