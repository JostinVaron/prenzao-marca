"""Derivación Regular desde Prenzao Bold v2.201, con el mismo método de la v3.400:
adelgazamiento elíptico (buffer redondo sobre la letra estirada), re-anclaje vertical a los
bordes de la Bold, ajuste B-spline cúbico periódico (C2) convertido a Bézier.
Escrito aparte para poder derivar con la Bold oficial v2.201 (la v3.400 salió de la v2.200)."""
import math, numpy as np
from fontTools.pens.recordingPen import DecomposingRecordingPen
from shapely.geometry import Polygon, MultiPolygon, box
from shapely import affinity

def comps(font, g, n_sub=40):
    gs=font.getGlyphSet(); p=DecomposingRecordingPen(gs); gs[g].draw(p)
    rings=[];cur=[];p0=None
    for op,a in p.value:
        if op=='moveTo':
            if cur: rings.append(cur)
            p0=a[0];cur=[p0]
        elif op=='lineTo':
            p1=a[0]
            for t in np.linspace(0,1,12)[1:]: cur.append((p0[0]*(1-t)+p1[0]*t,p0[1]*(1-t)+p1[1]*t))
            p0=p1
        elif op=='curveTo':
            c1,c2,p3=a
            for t in np.linspace(0,1,n_sub)[1:]:
                u=1-t; cur.append(tuple(u**3*p0[k]+3*u*u*t*c1[k]+3*u*t*t*c2[k]+t**3*p3[k] for k in (0,1)))
            p0=p3
        elif op in('closePath','endPath'):
            if cur: rings.append(cur)
            cur=[]
    if cur: rings.append(cur)
    polys=sorted([Polygon(r).buffer(0) for r in rings if len(r)>=3],key=lambda q:q.area,reverse=True)
    out=[]
    for q in polys:
        for i,c in enumerate(out):
            if c.contains(q.representative_point()): out[i]=c.difference(q); break
        else: out.append(q)
    return out

def thin(comp, ix, iy, smooth=0.14):
    sp=affinity.scale(comp,1/ix,1/iy,origin=(0,0))
    e=sp.buffer(-1.0,resolution=28,join_style=1)
    if smooth>0: e=e.buffer(smooth,resolution=16).buffer(-smooth,resolution=16)
    e=affinity.scale(e,ix,iy,origin=(0,0))
    if isinstance(e,MultiPolygon): e=max(e.geoms,key=lambda q:q.area)
    return e

def symmetrize(poly,sym,cx,cy):
    if sym=='X':
        m=affinity.scale(poly,-1,1,origin=(cx,cy)); return poly.intersection(m).union(poly.union(m).difference(poly.symmetric_difference(m))).buffer(0) if False else _avg(poly,m)
    if sym=='180':
        x0,y0,x1,y1=poly.bounds
        top=poly.intersection(box(x0-50,cy,x1+50,y1+50))
        return top.union(affinity.rotate(top,180,origin=(cx,cy))).buffer(0)
    return poly
def _avg(a,b):
    # forma media de dos polígonos casi iguales: unión e intersección, y luego la media por buffer
    u=a.union(b); i=a.intersection(b)
    return i.buffer(0.5*(u.area-i.area)/max(i.length,1),join_style=1).intersection(u).buffer(0)

def resample(coords,n=480):
    P=np.array(coords,float)
    if np.allclose(P[0],P[-1]): P=P[:-1]
    d=np.hypot(*(np.roll(P,-1,0)-P).T); cum=np.concatenate([[0],np.cumsum(d)])
    s=np.linspace(0,cum[-1],n,endpoint=False); Pc=np.vstack([P,P[0]])
    return np.column_stack([np.interp(s,cum,Pc[:,0]),np.interp(s,cum,Pc[:,1])])

def fit(P,M,lam=0.015):
    N=len(P); u=np.linspace(0,M,N,endpoint=False); idx=np.floor(u).astype(int)%M; t=u-np.floor(u)
    B=[(1-t)**3/6,(3*t**3-6*t**2+4)/6,(-3*t**3+3*t**2+3*t+1)/6,t**3/6]
    A=np.zeros((N,M)); r=np.arange(N)
    for j,b in zip((-1,0,1,2),B): A[r,(idx+j)%M]+=b
    D=np.zeros((M,M))
    for i in range(M): D[i,(i-1)%M]=1;D[i,i]=-2;D[i,(i+1)%M]=1
    K=A.T@A+lam*D.T@D; Q=np.column_stack([np.linalg.solve(K,A.T@P[:,0]),np.linalg.solve(K,A.T@P[:,1])])
    segs=[]
    for i in range(M):
        a,b,c,d=Q[(i-1)%M],Q[i],Q[(i+1)%M],Q[(i+2)%M]
        segs.append((tuple((a+4*b+c)/6),tuple((4*b+2*c)/6),tuple((2*b+4*c)/6),tuple((b+4*c+d)/6)))
    return segs

def fit_sym(coords,M,sym,cx,cy):
    P=resample(coords)
    if signed(P)<0: P=P[::-1]
    N=len(P)
    if sym=='X':
        dx=np.abs(P[:,0]-cx); c=np.where(dx<=max(8,dx.min()+6))[0]; P=np.roll(P,-c[np.argmax(P[c,1])],0)
        Q=P.copy(); Q[0,0]=cx; Q[N//2,0]=cx
        for k in range(1,N//2):
            mx=(P[k,0]+2*cx-P[N-k,0])/2; my=(P[k,1]+P[N-k,1])/2; Q[k]=[mx,my]; Q[N-k]=[2*cx-mx,my]
        P=Q; M+=M%2
    elif sym=='Y':
        c=np.where(P[:,0]<=cx)[0]; P=np.roll(P,-c[np.argmin(np.abs(P[c,1]-cy))],0)
        Q=P.copy(); Q[0,1]=cy; Q[N//2,1]=cy
        for k in range(1,N//2):
            mx=(P[k,0]+P[N-k,0])/2; my=(P[k,1]+2*cy-P[N-k,1])/2; Q[k]=[mx,my]; Q[N-k]=[mx,2*cy-my]
        P=Q; M+=M%2
    elif sym=='180':
        P=np.roll(P,-int(np.argmax(P[:,1])),0); h=N//2; Q=P.copy()
        for k in range(h):
            mx=(P[k,0]+2*cx-P[k+h,0])/2; my=(P[k,1]+2*cy-P[k+h,1])/2; Q[k]=[mx,my]; Q[k+h]=[2*cx-mx,2*cy-my]
        P=Q; M+=M%2
    return fit(P,M)

def signed(P):
    return 0.5*np.sum(P[:,0]*np.roll(P[:,1],-1)-np.roll(P[:,0],-1)*P[:,1])

def ext(segs,k):
    """extremos exactos en el eje k (0 x, 1 y) de una lista de cúbicas"""
    lo,hi=math.inf,-math.inf
    for p0,p1,p2,p3 in segs:
        a=-p0[k]+3*p1[k]-3*p2[k]+p3[k]; b=2*(p0[k]-2*p1[k]+p2[k]); c=p1[k]-p0[k]
        ts=[0,1]
        if abs(a)>1e-12:
            disc=b*b-4*a*c
            if disc>=0: ts+=[(-b+s*math.sqrt(disc))/(2*a) for s in (1,-1)]
        elif abs(b)>1e-12: ts.append(-c/b)
        for t in ts:
            if 0<=t<=1:
                u=1-t; v=u**3*p0[k]+3*u*u*t*p1[k]+3*u*t*t*p2[k]+t**3*p3[k]; lo=min(lo,v); hi=max(hi,v)
    return lo,hi

def map_y(segs,f): return [tuple((p[0],f(p[1])) for p in s) for s in segs]
def map_xy(segs,f): return [tuple(f(p) for p in s) for s in segs]
def snap_y(segs,y0,y1):
    lo,hi=ext(segs,1); s=(y1-y0)/(hi-lo); return map_y(segs,lambda y:y0+(y-lo)*s)
def reverse(segs): return [(s[3],s[2],s[1],s[0]) for s in segs[::-1]]
def area(segs,n=16):
    P=[]
    for p0,p1,p2,p3 in segs:
        for t in np.linspace(0,1,n,endpoint=False):
            u=1-t; P.append(tuple(u**3*p0[k]+3*u*u*t*p1[k]+3*u*t*t*p2[k]+t**3*p3[k] for k in (0,1)))
    return signed(np.array(P))  # positivo = antihorario
def orient(segs,ccw=True):
    return segs if (area(segs)>0)==ccw else reverse(segs)
