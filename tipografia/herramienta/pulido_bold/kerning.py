"""Kerning objetivo de las minúsculas de Prenzao Bold (método IBO).
1) Blanco de un par: fila por fila en la banda de la x (0..465.33), distancia real entre las dos letras,
   sin contar más de (acercamiento mínimo del par + 2 profundidades de 70 u). Lo que sobra es blanco
   que el ojo no ve como "entre letras" (dentro de una c, por ejemplo).
2) Techo: lo que una letra tiene por encima de la x (barra de T, brazos de V/Y, gancho de f) da sombra:
   el blanco debajo de ese techo cuenta la mitad.
3) Meta de cada par: el blanco del par de referencia (nn, no, on, oo; Hn, Ho, On, Oo para mayúscula+minúscula)
   más lo que cada lado pide de más o de menos según su forma, con la misma ley de las mayúsculas.
4) Kerning = lo que hay que mover para llegar a la meta, redondeado a 5, si pasa de 10 u.
   Límites: -150..+50 y nunca menos de 30 u de tinta a tinta en toda la altura (acentos incluidos)."""
import sys,json,numpy as np
from ibo import Fuente,lado,PROF,X,CAP
from espaciar import ley
SOMBRA=0.5; BANDA=0.08; MIN_D=30
LC=list('abcdefghijklmnopqrstuvwxyz')+['ñ','á','é','í','ó','ú','ü']
UC=list('ABCDEFGHIJKLMNOPQRSTUVWXYZ')+['Ñ','Á','É','Í','Ó','Ú','Ü']
class K:
    def __init__(s,ruta):
        s.F=Fuente(ruta); s.a,s.b=ley(s.F); s.cS={}; s.ef={}
    def g(s,ch): return s.F.g(ch)
    def efectivo(s,ch):
        """bordes efectivos en la banda x, con la sombra de lo que hay encima"""
        if ch in s.ef: return s.ef[ch]
        g=s.g(ch); ys,izq,der,_=s.F.perfil(g); adv=s.F.adv(g)
        sel=(ys>=0)&(ys<X); arr=ys>=X
        d=der[sel].copy(); i=izq[sel].copy()
        if np.isfinite(der[arr]).any():
            R=np.nanmax(der[arr]); m=np.isfinite(d)&(R>d); d[m]=d[m]+SOMBRA*(R-d[m])
        if np.isfinite(izq[arr]).any():
            L=np.nanmin(izq[arr]); m=np.isfinite(i)&(L<i); i[m]=i[m]-SOMBRA*(i[m]-L)
        s.ef[ch]=(adv,i,d,ys,izq,der); return s.ef[ch]
    def blanco(s,A,B,k=0):
        advA,_,dA,ysA,_,derA=s.efectivo(A); _,iB,_,_,izqB,_=s.efectivo(B)
        raw=(advA-dA)+iB+k
        dmin_b=np.nanmin(raw) if np.isfinite(raw).any() else 2*PROF
        gap=np.where(np.isfinite(raw),np.minimum(raw,dmin_b+2*PROF),dmin_b+2*PROF)
        real=(advA-derA)+izqB+k
        return gap.mean(), (np.nanmin(real) if np.isfinite(real).any() else np.inf)
    def S(s,ch,lado_):
        key=(ch,lado_)
        if key not in s.cS:
            up=ch.isupper(); r=lado(s.F,ch,lado_,(0,CAP) if up else (0,X)); s.cS[key]=r
        return s.cS[key]
    def ref(s,ch,lado_):
        h=s.S(ch,lado_)[2]; up=ch.isupper()
        if up: return 'H' if h<20 else 'O'
        return 'n' if h<20 else 'o'
    def meta(s,A,B):
        rA=s.ref(A,'der'); rB=s.ref(B,'izq')
        return s.blanco(rA,rB)[0]+(s.S(A,'der')[0]-s.S(rA,'der')[0])+(s.S(B,'izq')[0]-s.S(rB,'izq')[0]), rA+rB
    def resolver(s,A,B):
        E,r=s.meta(A,B); b0,d0=s.blanco(A,B)
        lo,hi=-300.0,200.0
        for _ in range(40):
            m=(lo+hi)/2
            if s.blanco(A,B,m)[0]<E: lo=m
            else: hi=m
        k=(lo+hi)/2; nota=''
        kr=int(5*round(k/5))
        if abs(kr)<10: kr=0
        if kr<-150: kr=-150; nota='tope -150'
        if kr>50: kr=50; nota='tope +50'
        # choque: nunca menos de MIN_D de tinta a tinta
        while s.blanco(A,B,kr)[1]<MIN_D: kr+=5; nota='limitado por choque'
        b1,d1=s.blanco(A,B,kr)
        return dict(par=A+B,ref=r,meta=round(E,1),antes=round(b0,1),r0=round(b0/E,3),kern=kr,despues=round(b1,1),r1=round(b1/E,3),dmin0=round(d0),dmin1=round(d1),nota=nota)
def correr(ruta,izq=UC+LC,der=LC):
    k=K(ruta); return [k.resolver(A,B) for A in izq for B in der],k
if __name__=='__main__':
    res,k=correr(sys.argv[1])
    json.dump(res,open(sys.argv[2],'w'),ensure_ascii=False,indent=0)
    fuera0=[r for r in res if abs(r['r0']-1)>BANDA]; fuera1=[r for r in res if abs(r['r1']-1)>BANDA]
    print('pares',len(res),'fuera antes',len(fuera0),'fuera después',len(fuera1),'con kern',sum(1 for r in res if r['kern']))
    for r in fuera1: print('QUEDA',r)
