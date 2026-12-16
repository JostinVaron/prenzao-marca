import numpy as np, sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from motor import *
def f_of(sym):
    k=sym[0]
    if k=='x': e=sym[1]; return lambda q: np.array([2*e-q[0],q[1]])
    if k=='y': e=sym[1]; return lambda q: np.array([q[0],2*e-q[1]])
    cx,cy=sym[1],sym[2]; return lambda q: np.array([2*cx-q[0],2*cy-q[1]])
def mapa(C,sym,tol=0.05):
    f=f_of(sym); M={}
    for ci,N in enumerate(C):
        P=np.array([nd['p'] for nd in N])
        for i,nd in enumerate(N):
            j=int(np.argmin(np.linalg.norm(P-f(nd['p']),axis=1)))
            if np.linalg.norm(P[j]-f(nd['p']))>tol: return None
            M[(ci,i)]=(ci,j)
    return M
def err_sim(C,sym):
    """máximo error de simetría incluyendo manijas"""
    f=f_of(sym); M=mapa(C,sym,tol=5)
    if M is None: return 1e9
    e=0; rev = sym[0] in 'xy'
    for (ci,i),(cj,j) in M.items():
        A=C[ci][i];B=C[cj][j]
        e=max(e,np.linalg.norm(f(A['p'])-B['p']))
        hi,ho=('hout','hin') if rev else ('hin','hout')
        e=max(e,np.linalg.norm(f(A['hin'])-B[hi]),np.linalg.norm(f(A['hout'])-B[ho]))
    return e
def post_sim(C,sym):
    """devuelve post que impone simetría exacta (la mitad 'referencia' manda)"""
    M=mapa(C,sym,tol=5); f=f_of(sym); rev=sym[0] in 'xy'
    ref=set()
    for a,b in M.items():
        if b not in ref and a!=b: ref.add(a)
    fijos=[a for a,b in M.items() if a==b]
    def post(X):
        for a in ref:
            b=M[a]; A=X[a[0]][a[1]]; B=X[b[0]][b[1]]
            B['p']=f(A['p'])
            if rev: B['hin']=f(A['hout']); B['hout']=f(A['hin'])
            else: B['hin']=f(A['hin']); B['hout']=f(A['hout'])
        for a in fijos:
            A=X[a[0]][a[1]]
            if rev:
                # nodo sobre el eje: la manija de salida es el reflejo vectorial de la de entrada
                vin=A['hin']-A['p']; q=(A['p']+f(A['p']))/2  # proyecta el nodo sobre el eje
                A['p']=q; A['hin']=q+vin; A['hout']=q+(f(A['hin'])-f(q))
            # en rotación ningún nodo cae en el centro
    return post
