"""Deriva en peso Regular, desde Prenzao Bold v2.201, los glifos que no son las 54 letras:
cifras, signos, símbolos y marcas sueltas. Mismo método de la v3.400 (adelgazamiento elíptico +
re-anclaje vertical + B-spline C2). El adelgazamiento de cada pieza sale de su propio grosor de trazo
en la Bold, con el mismo factor que llevó la H de 228 a ~148 (tope: el de las mayúsculas, 40.5 × 20).
Los puntos (punto, dos puntos, !, ?...) se adelgazan como el punto de la i (22 × 12) y quedan con la
misma proporción de alto que el punto de la i de la Regular."""
import sys,json,math,numpy as np
sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
import derivar as D
from shapely import affinity
from shapely.geometry import Polygon
from PIL import Image,ImageDraw
from scipy import ndimage as ndi
from skimage.morphology import skeletonize
GUIAS_ABAJO=[-4,0,-12,-238.67]; GUIAS_ARRIBA=[700,465.33,465,473.33,473,529.33,529,582.67]
def trazo(p):
    x0,y0,x1,y1=p.bounds; W=int(x1-x0)+20; H=int(y1-y0)+20
    m=np.zeros((H,W),bool)
    for ring,inside in [(p.exterior,True)]+[(h,False) for h in p.interiors]:
        z=Image.new('1',(W,H)); ImageDraw.Draw(z).polygon([(x-x0+10,y1-y+10) for x,y in ring.coords],fill=1); m^=np.array(z,bool)
    dt=ndi.distance_transform_edt(m); sk=skeletonize(m); w=2*dt[sk]
    if not len(w): return 2*dt.max()
    return float(np.median(w[w>0.45*np.median(w)]))
def trazo75(p):
    x0,y0,x1,y1=p.bounds; W=int(x1-x0)+20; H=int(y1-y0)+20
    m=np.zeros((H,W),bool)
    for ring in [p.exterior]+list(p.interiors):
        z=Image.new('1',(W,H)); ImageDraw.Draw(z).polygon([(x-x0+10,y1-y+10) for x,y in ring.coords],fill=1); m^=np.array(z,bool)
    dt=ndi.distance_transform_edt(m); sk=skeletonize(m); w=2*dt[sk]; w=w[w>0.45*np.median(w)]
    return float(np.percentile(w,75))
def es_punto(p):
    x0,y0,x1,y1=p.bounds; w,h=x1-x0,y1-y0
    return len(p.interiors)==0 and w<300 and h<300 and 0.6<w/h<1.6 and p.area/(w*h)>0.7
F_PUNTO=134/156  # el punto de la i: 156 u tras adelgazar, la v3.400 lo dejó en 134
def derivar_glifo(font,g,cap=(40.5,20.0),k=0.178):
    # k: la H pasa de 228 a ~148 u: se quita 0.178 del grosor por lado
    cs=D.comps(font,g); out=[]; info=[]
    bys=[c.bounds for c in cs]; by0=min(b[1] for b in bys); by1=max(b[3] for b in bys)
    piezas=[]
    from shapely.geometry import Polygon as _P
    # huecos de área ~0 son restos de uniones mal hechas en la Bold (p. ej. ¢): se descartan
    cs=[_P(c.exterior.coords,[i.coords for i in c.interiors if _P(i).area>50]) for c in cs]
    for c in cs:
        if es_punto(c):
            t=D.thin(c,22,12,0.10); cy=(t.bounds[1]+t.bounds[3])/2
            # mismo achatado que el punto de la i, con la base del punto quieta si está sobre la línea base
            oy=t.bounds[1] if c.bounds[1]<=1 else cy
            t=affinity.scale(t,1,F_PUNTO,origin=(0,oy)); tipo='punto'; par=(22,12)
        else:
            # el mismo adelgazamiento de las mayúsculas; si la pieza se rompe o pierde un hueco, se afloja
            w=trazo75(c); ix=min(cap[0],k*w); iy=ix*cap[1]/cap[0]
            while True:
                t=D.thin(c,ix,iy)
                ok=t.area>0.30*c.area and len(t.interiors)==len(c.interiors)
                if ok or ix<8: break
                ix*=0.85; iy*=0.85
            tipo='trazo'; par=(round(ix,1),round(iy,1))
        piezas.append((c,t,tipo,par))
    # re-anclaje vertical del glifo entero, como en las letras
    ty0=min(t.bounds[1] for _,t,_,_ in piezas); ty1=max(t.bounds[3] for _,t,_,_ in piezas)
    abajo=any(abs(by0-gy)<1.5 for gy in GUIAS_ABAJO); arriba=any(abs(by1-gy)<1.5 for gy in GUIAS_ARRIBA)
    if abajo and arriba: f=lambda y:by0+(y-ty0)*(by1-by0)/(ty1-ty0); modo='estirado a la Bold'
    elif abajo: f=lambda y:y+(by0-ty0); modo='base quieta'
    elif arriba: f=lambda y:y+(by1-ty1); modo='techo quieto'
    else: f=lambda y:y; modo='centro quieto'
    for c,t,tipo,par in piezas:
        M=max(12 if tipo=='punto' else 16,min(42,int(round(t.exterior.length/78)))); M+=M%2
        segs=D.fit_sym(t.exterior.coords,M,None,0,0); segs=D.map_y(segs,f)
        out.append(D.orient(segs,False))
        for h in t.interiors:
            hn=max(12,min(24,int(round(Polygon(h).exterior.length/55)))); hs=D.map_y(D.fit_sym(h.coords,hn,None,0,0),f)
            out.append(D.orient(hs,True))
        info.append((tipo,par))
    # cotas exactas: lo que toca guía en la Bold queda exacto en la guía
    if abajo or arriba:
        lo=min(D.ext(s,1)[0] for s in out); hi=max(D.ext(s,1)[1] for s in out)
        if abajo and arriba: out=[D.map_y(s,lambda y:by0+(y-lo)*(by1-by0)/(hi-lo)) for s in out]
        elif abajo: out=[D.map_y(s,lambda y:y+by0-lo) for s in out]
        else: out=[D.map_y(s,lambda y:y+by1-hi) for s in out]
    return out,dict(piezas=info,modo=modo)
