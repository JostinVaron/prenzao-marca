import json,sys,math,numpy as np;sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from motor import *; from banda import banda
K=json.load(open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'..','minusculas_bold_v2.200','fuente_flotante_kit.json')))['glyphs']
MX=288; MY=230.665
def post(C):
    espejo(C,[(0,0,2),(0,11,3),(0,10,4),(0,9,5),(0,8,6)],MX)
    eje_nodo(C,0,1,MX); eje_nodo(C,0,7,MX)
    espejo(C,[(0,0,8),(0,11,9),(0,2,6),(0,3,5),(0,1,7)],MY,True)
    eje_nodo(C,0,10,MY,True); eje_nodo(C,0,4,MY,True)
def build_x(ytip,Lt,xs,Ls):
    C=to_nodes(K['x']['d']); N=C[0]
    for i,a in ((3,-90),(5,-90),(9,90),(11,90)): set_node(N,i,N[i]['p'],a)
    set_node(N,1,(MX,ytip),0,Lt,Lt)
    set_node(N,10,(xs,MY),90,Ls,Ls)
    post(C); resolver_g2(C,post=post); return C,g2(C)
if __name__=='__main__':
    for p in [(312,42,162,68),(320,34,150,60),(326,30,140,55),(330,28,132,50),(336,26,124,48)]:
        C,r=build_x(*p); d=from_nodes(C)
        print(p,'G2 %.1e G1 %.4f'%r,'asim %.1e'%asim(C,MX),[ '%d/%d'%banda(d,a,b) for a,b in [(260,330),(330,420)]])
