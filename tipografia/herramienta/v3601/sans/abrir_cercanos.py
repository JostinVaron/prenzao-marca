"""Abre de a 5 u los pares cuya distancia real de tinta (forma completa) quede bajo 12 u en el recto o en su cursiva.
Uso: abrir_cercanos.py KERN_JSON FUENTE_RECTA FUENTE_CURSIVA"""
import sys,json
from fontTools.ttLib import TTFont
from shapely.geometry import Polygon
from shapely import affinity
exec(open('/tmp/r34w/h/orient_check.py').read().split('for fn in sys.argv')[0])
kj,*fs=sys.argv[1:]
J=json.load(open(kj))
def shp(gs,g):
    pen=Flat(gs); gs[g].draw(pen); r=None
    for c in pen.cs:
        if len(c)<3: continue
        P=Polygon(c).buffer(0); r=P if r is None else r.symmetric_difference(P)
    return r
F=[]
for p in fs:
    f=TTFont(p); F.append((f.getGlyphSet(),{}))
def get(i,g):
    gs,S=F[i]
    if g not in S: S[g]=shp(gs,g)
    return S[g]
cambios=[]
for p in J['pares']:
    a,b,k=p; k0=k
    while True:
        ok=True
        for i,(gs,_) in enumerate(F):
            A=get(i,a);B=get(i,b)
            if A is None or B is None or A.is_empty or B.is_empty: continue
            if A.distance(affinity.translate(B,gs[a].width+k,0))<11.99: ok=False;break
        if ok or k>=50: break
        k+=5
    if k!=k0: p[2]=k; cambios.append((a,b,k0,k))
J['pares']=[p for p in J['pares'] if p[2]!=0]
J['abiertos_forma']=cambios
json.dump(J,open(kj,'w'))
print(kj,len(cambios),cambios)
