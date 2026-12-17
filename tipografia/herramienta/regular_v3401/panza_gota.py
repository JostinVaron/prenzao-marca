"""Panzas de B, P y R con una gota más grande (misma construcción que la gota pequeña, misma posición y giro)."""
import sys,json,math,numpy as np
sys.path.insert(0,'/tmp/r34w/h')
import rederivar as RD, molde_hueco as MH, derivar as D
from shapely import affinity
M0=MH.molde('gota_pequena_regular')[0]
# colocación medida en la v3.400 (copias exactas, xor 0): giro, espejo y dónde cae el origen del molde
COLOC={'P':[(0,1,None)],'R':[(0,1,None)],'B':[(102,0,None),(78,0,None)]}
def origen(g,i,rot,mir):
    H=RD.poly([RD.json_cs(g)[1+i]]); T=MH.transf(RD.poly([M0]),rot,mir)
    return H.centroid.x-T.centroid.x, H.centroid.y-T.centroid.y
def gota(s,rot,mir,ox,oy):
    ca,sa=math.cos(math.radians(rot)),math.sin(math.radians(rot))
    def f(p):
        x,y=p[0]*s,p[1]*s
        if mir: x=-x
        return (x*ca-y*sa+ox, x*sa+y*ca+oy)
    return D.orient([tuple(f(p) for p in seg) for seg in M0],True)
ASTA={'P':158.0,'R':167.0,'B':None}   # ancho del asta propia (P y R: medida bajo la panza; B: la que ya tiene)
def panzas(g,cs,s,asta=None):
    """La pared izquierda del hueco queda donde termina el asta, así el asta no cambia de grosor."""
    from shapely.geometry import LineString
    A=RD.poly(cs); out=[cs[0]]
    for i,(rot,mir,_) in enumerate(COLOC[g]):
        ox,oy=origen(g,i,rot,mir); viejo=RD.poly([RD.json_cs(g)[1+i]]); nuevo=RD.poly([gota(s,rot,mir,ox,oy)])
        yc=viejo.centroid.y; borde=A.exterior.intersection(LineString([(-50,yc),(viejo.bounds[0],yc)]))
        xl=min(p.x for p in getattr(borde,'geoms',[borde]))      # borde izquierdo de la letra a esa altura
        a=ASTA[g] if ASTA[g] else viejo.bounds[0]-xl
        dx=(xl+a)-nuevo.bounds[0]
        out.append(gota(s,rot,mir,ox+dx,oy))
    return out
