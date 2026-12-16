import json,sys,copy,math,numpy as np;sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from motor import *; from banda import banda
K=json.load(open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'..','minusculas_bold_v2.200','fuente_flotante_kit.json')))['glyphs']
PV=[(0,1,7),(0,2,6),(0,3,5)]
def build_v(xin,th,Ltip,ytip=230.67,yin=348):
    C=to_nodes(K['v']['d']); N=C[0]; m=292
    set_node(N,1,N[1]['p'],90); set_node(N,7,N[7]['p'],-90)
    set_node(N,3,(xin,yin),-th,60,60); set_node(N,5,(2*m-xin,yin),th,60,60)
    set_node(N,4,(m,ytip),0,Ltip,Ltip)
    resolver_g2(C,post=sim_post(m,PV,[(0,0),(0,4)])); r=g2(C); return C,r
if __name__=='__main__':
    for xin,th,L,yt in [(214,77,55,166.67),(225,75,40,230.67),(230,78,35,230.67),(235,80,32,230.67),(240,82,28,230.67)]:
        C,r=build_v(xin,th,L,yt); d=from_nodes(C)
        print(xin,th,L,yt,'G2 %.1e G1 %.4f'%r,'asim %.1e'%asim(C,292),[ '%d/%d'%banda(d,a,b) for a,b in [(250,330),(300,400),(330,430)]])
