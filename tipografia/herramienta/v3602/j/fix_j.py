"""Pone la j a la misma distancia que la i: mueve la j a la izquierda DX (sin cambiar su forma ni su margen derecho)
y da a cada par (L, j) el kerning de (L, i); abre de a 5 u donde la cola de la j quede a menos de T u de la letra anterior.
Uso: fix_j.py KERN_IN KERN_OUT T DX FUENTE [FUENTE_CURSIVA]  (fuentes ya con la j movida)"""
import sys,json
from fontTools.ttLib import TTFont
from shapely.geometry import Polygon
from shapely import affinity
exec(open('/tmp/r34w/h/orient_check.py').read().split('for fn in sys.argv')[0])
kin,kout,T,dx,*fs=sys.argv[1:]; T=float(T)
import os; KMAX=int(os.environ.get("KMAX","60"))
J=json.load(open(kin)); P=J['pares']
F=[TTFont(p) for p in fs]; GS=[f.getGlyphSet() for f in F]; C={}
def shp(i,g):
    if (i,g) in C: return C[i,g]
    pen=Flat(GS[i]); GS[i][g].draw(pen); r=None
    for c in pen.cs:
        if len(c)<3: continue
        q=Polygon(c).buffer(0); r=q if r is None else r.symmetric_difference(q)
    C[i,g]=r; return r
ki={a:v for a,b,v in P if b=='i'}
viejo={a:v for a,b,v in P if b=='j'}
P=[p for p in P if p[1]!='j']
cm=F[0].getBestCmap(); lefts=sorted(set(cm.values()))
import unicodedata
rev={}
for u,g in cm.items(): rev.setdefault(g,u)
TP=float(os.environ.get('TP',T))
def tl(L): return T if unicodedata.category(chr(rev[L]))[0]=='L' else TP
nuevo={}
for L in lefts:
    if shp(0,L) is None or shp(0,L).is_empty: 
        b=(viejo if int(dx)==0 else ki)
        if L in b: nuevo[L]=b[L]
        continue
    k=(viejo.get(L,0) if int(dx)==0 else ki.get(L,0)); 
    while True:
        d=min(shp(i,L).distance(affinity.translate(shp(i,'j'),GS[i][L].width+k,0)) for i in range(len(F)))
        if d>=tl(L)-0.01 or k>=KMAX: break
        k+=5
    if int(dx)!=0:
        ko=viejo.get(L,0)+int(dx); ko=5*round(ko/5)
        do=min(shp(i,L).distance(affinity.translate(shp(i,'j'),GS[i][L].width+ko,0)) for i in range(len(F)))
        if do>=tl(L)-0.01 and abs(ko-ki.get(L,0))<abs(k-ki.get(L,0)): k=ko
    if k: nuevo[L]=k
for L,k in nuevo.items(): P.append([L,'j',k])
J['pares']=P
J['j_movida']={'dx':int(dx),'antes':viejo,'ahora':nuevo}
json.dump(J,open(kout,'w'),ensure_ascii=False)
base=(viejo if int(dx)==0 else ki)
abiertos={L:(base.get(L,0),k) for L,k in nuevo.items() if k!=base.get(L,0)}
print(kout,'pares',len(P),'(L,j) antes',len(viejo),'ahora',len(nuevo),'abiertos por la cola:',abiertos)
