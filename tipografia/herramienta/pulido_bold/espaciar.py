"""Espaciado objetivo de las minúsculas: misma ley que siguen las mayúsculas actuales.
Para cada lado: S (blanco medio visible) y hondo (cuánto blanco hay más allá del margen mínimo).
En las mayúsculas: S/S_H = a + b*hondo. Se aplica a las minúsculas escalando para que la n quede igual."""
import sys,json,numpy as np
from ibo import *
LC='abcdefghijklmnopqrstuvwxyz'
def ley(F):
    U='ABCDEFGHIJKLMNOPQRSTUVWXYZ';H=[];S=[]
    for c in U:
        for s in ('izq','der'):
            a=lado(F,c,s,(0,CAP)); H.append(a[2]); S.append(a[0])
    H=np.array(H);S=np.array(S)
    SH=(lado(F,'H','izq',(0,CAP))[0]+lado(F,'H','der',(0,CAP))[0])/2
    A=np.vstack([np.ones_like(H),H]).T; c,_,_,_=np.linalg.lstsq(A,S/SH,rcond=None)
    return c
def propuesta(F,umbral=4,fijas='n'):
    a,b=ley(F)
    Sn=(lado(F,'n','izq')[0]+lado(F,'n','der')[0])/2
    hn=(lado(F,'n','izq')[2]+lado(F,'n','der')[2])/2
    esc=Sn/(a+b*hn)
    out={}
    for ch in LC:
        r={}
        for s in ('izq','der'):
            S,m,h=lado(F,ch,s); obj=esc*(a+b*h); d=obj-S
            r[s]=dict(S=round(S,1),hondo=round(h,1),obj=round(obj,1),delta=round(d,1),sb=round(m,1))
        out[ch]=r
    return out,(a,b,esc)
if __name__=='__main__':
    F=Fuente(sys.argv[1]); out,(a,b,esc)=propuesta(F)
    print('ley a=%.4f b=%.5f esc=%.2f'%(a,b,esc))
    for ch,r in out.items():
        print(ch,'  izq S %5.1f h %4.1f obj %5.1f Δ %+5.1f | der S %5.1f h %4.1f obj %5.1f Δ %+5.1f'%(
            r['izq']['S'],r['izq']['hondo'],r['izq']['obj'],r['izq']['delta'],r['der']['S'],r['der']['hondo'],r['der']['obj'],r['der']['delta']))
