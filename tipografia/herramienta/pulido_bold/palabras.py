"""Auditoría por palabras: en cada palabra, cuánto se aparta el blanco de cada par de su meta (CV = desvío/promedio)."""
import sys,json,numpy as np
sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from kerning import K
from gposlee import kerns
from fontTools.ttLib import TTFont
PAL=['Prenzao','hamburguesa','salchipapa','perro caliente','papas fritas','gaseosa','jugo natural','domicilios','picada','arepa','chorizo','queso','tocineta','pollo','combo','Tunal','Bonavista','Bogotá','menú','Pídelo ya','ají','limonada','mazorca','costilla','Ciudad Bolívar']
def auditar(ruta):
    k=K(ruta); kv=kerns(TTFont(ruta)); cm=k.F.cmap; out={}
    for w in PAL:
        rs=[]
        for A,B in zip(w,w[1:]):
            if ' ' in (A,B) or B.isupper(): continue
            kk=kv.get((cm[ord(A)],cm[ord(B)]),0)
            rs.append(k.blanco(A,B,kk)[0]/k.meta(A,B)[0])
        rs=np.array(rs); out[w]=(float(np.abs(rs-1).mean()),float(rs.std()/rs.mean()))
    return out
if __name__=='__main__':
    a=auditar(sys.argv[1]); b=auditar(sys.argv[2])
    for w in PAL: print('%-16s desvío %4.1f%% → %4.1f%%   CV %4.1f%% → %4.1f%%'%(w,100*a[w][0],100*b[w][0],100*a[w][1],100*b[w][1]))
    print('PROMEDIO desvío %.1f%% → %.1f%%  CV %.1f%% → %.1f%%'%(100*np.mean([a[w][0] for w in PAL]),100*np.mean([b[w][0] for w in PAL]),100*np.mean([a[w][1] for w in PAL]),100*np.mean([b[w][1] for w in PAL])))
