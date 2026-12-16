import json,sys,math,numpy as np;sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from motor import *
K=json.load(open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'..','minusculas_bold_v2.200','fuente_flotante_kit.json')))['glyphs']
CX,CY=280,230.665
def post(C): rot180(C,[(0,i,i+5) for i in range(5)],CX,CY)
def build_z(x2,ang2=None,L2in=None,dx3=0):
    C=to_nodes(K['z']['d']); N=C[0]
    a=math.degrees(math.atan2(-102.5,12.1))+180 if ang2 is None else ang2  # dirección de viaje en 2 (hacia abajo)
    t=N[2]['hout']-N[2]['p']; a0=math.degrees(math.atan2(t[1],t[0]))
    set_node(N,2,(x2,166.67),a0 if ang2 is None else ang2,L2in,None)
    mover(N,3,dx3,0)
    post(C); resolver_g2(C,post=post); return C,g2(C)
if __name__=='__main__':
    from med import med
    out={'z':K['z']}; print('orig',med(K['z']['d']))
    for k,(x2,d3) in {'z1':(352,12),'z2':(362,22),'z3':(370,30),'z4':(380,40)}.items():
        C,r=build_z(x2,dx3=d3); out[k]={'d':from_nodes(C),'adv':560}; print(k,x2,med(out[k]['d']),'G2 %.1e'%r[0])
    json.dump({'glyphs':out},open('cand_z.json','w'))
