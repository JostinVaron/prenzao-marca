import json,sys,math,numpy as np;sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from motor import *; from snap import fuera, desviacion
def pares_espejo(C,eje):
    pares=[];ejes=[]
    for ci,N in enumerate(C):
        P=np.array([nd['p'] for nd in N])
        for i,nd in enumerate(N):
            m=np.array([2*eje-nd['p'][0],nd['p'][1]]); j=int(np.argmin(np.linalg.norm(P-m,axis=1)))
            if np.linalg.norm(P[j]-m)>0.05: return None
            if j==i: ejes.append((ci,i))
            elif nd['p'][0]<eje: pares.append((ci,i,j))
    return pares,ejes
def fijar_tangentes(C,eje=None,umbral=6,maxdev=1.5,sym=None):
    hechos=[]
    for ci,N in enumerate(C):
        for i in range(len(N)):
            if not fuera(N,i): continue
            t=N[i]['hout']-N[i]['p']; a=math.degrees(math.atan2(t[1],t[0]))
            obj=round(a/90)*90
            if abs(a-obj)>umbral: continue
            if eje is not None and N[i]['p'][0]>eje: continue
            Cn=[[{k:v.copy() for k,v in nd.items()} for nd in M] for M in C]
            set_node(Cn[ci],i,Cn[ci][i]['p'],obj)
            post=None
            if sym is not None:
                from simetria import post_sim, mapa
                Mp=mapa(C,sym,tol=5)
                if Mp and Mp[(ci,i)]!=(ci,i) and (ci,i)>Mp[(ci,i)]: continue
                post=post_sim(C,sym); post(Cn)
            if eje is not None:
                pe=pares_espejo(C,eje); pares,ejes=pe
                def post(X,pares=pares,ejes=ejes):
                    espejo(X,pares,eje)
                    for c,k in ejes: eje_nodo(X,c,k,eje)
                post(Cn)
            resolver_g2(Cn,post=post); dev=desviacion(C,Cn); gg=g2(Cn)
            if dev<=maxdev and gg[0]<1e-9:
                C=Cn; hechos.append((tuple(N[i]['p'].round(1)),obj,round(dev,2)))
    return C,hechos
if __name__=='__main__':
    K=json.load(open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'..','minusculas_bold_v2.200','fuente_flotante_kit.json')))['glyphs']
    for g,eje in [('w',430),('y',None),('t',None),('f',None),('l',None),('g',None),('c',None),('k',None),('r',None),('s',None),('j',None)]:
        C,h=fijar_tangentes(to_nodes(K[g]['d']),eje); print(g,h)
