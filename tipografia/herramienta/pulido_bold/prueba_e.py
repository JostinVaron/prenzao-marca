import json,sys,math,numpy as np;sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from motor import *
K=json.load(open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'..','minusculas_bold_v2.200','fuente_flotante_kit.json')))['glyphs']
def build_e(t,s):
    C=to_nodes(K['e']['d']); N=C[1]; yc=332-s
    for i in (1,2): mover(N,i,0,t-s)
    for i in (4,5): mover(N,i,0,-t-s)
    for i in (0,3): mover(N,i,0,-s)
    def post(C):
        espejo(C,[(1,1,5),(1,2,4)],yc,True); eje_nodo(C,1,0,yc,True); eje_nodo(C,1,3,yc,True)
    post(C); fijos={(0,i) for i in range(len(C[0]))}
    resolver_g2(C,fijos=fijos,post=post); return C,g2(C)
if __name__=='__main__':
    from med import med; from cortes import corte_v
    out={'e':K['e']}
    for k,p in {'e1':(10,4),'e2':(12,5),'e3':(14,6)}.items():
        C,r=build_e(*p); out[k]={'d':from_nodes(C),'adv':616}; print(k,p,'G2 %.1e'%r[0],corte_v(out[k]['d'],308))
    json.dump({'glyphs':out},open('cand_e.json','w'))
