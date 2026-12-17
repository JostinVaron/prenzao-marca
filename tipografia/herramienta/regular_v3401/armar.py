"""Arma el juego completo de la Regular v3.401 (propuesta) en un JSON de contornos cúbicos.
Fuentes: 54 letras aprobadas de la v3.400 (JSON), v x z rehechas desde la Bold oficial v2.201,
cifras y signos derivados (resto.json), tildes con la gota pequeña de la Regular."""
import sys,json,math
sys.path.insert(0,'/tmp/r34w/h')
import numpy as np, derivar as D, lib, rederivar as RD
from fontTools.ttLib import TTFont
R='/home/claude/prenzao-marca/tipografia/'
B=TTFont(R+'fuentes/Prenzao-Bold.otf'); hmB=B['hmtx']
K=RD.K
GUIAS=[700,529.33,473.33,465.33,348,230.67,166.67,113.33,582.67,0,-4,-12,-238.67]
def C(seg):  # todo a cúbica
    if len(seg)==4: return tuple(map(tuple,seg))
    a,b=map(np.array,seg); return (tuple(a),tuple(a+(b-a)/3),tuple(a+2*(b-a)/3),tuple(b))
G={}
# 1) letras aprobadas
for g,v in K['glyphs'].items():
    G[g]={'cs':[[C(s) for s in c] for c in RD.json_cs(g)],'adv':float(v['adv']),'origen':'v3.400 aprobada'}
# 2) v x z desde la Bold oficial, con el grosor parejado al de la n
for g,(ix,iy) in {'v':(33.5,15.5),'x':(36.0,15.5),'z':(35.0,15.5)}.items():
    adv=hmB[g][0]-44
    G[g]={'cs':[[C(s) for s in c] for c in RD.derive(B,g,ix,iy,adv)],'adv':float(adv),'origen':'rehecha desde Bold v2.201 (%s, %s)'%(ix,iy)}
# 2b) gris parejo en texto: Z, Y, s, z con el adelgazamiento que iguala su gris a la mediana (ajuste_peso.py)
RD.SYM.update({'Z':'180','s':'180','Y':'X'})
for g,(ix,iy) in json.load(open('/tmp/r34w/ajuste_peso.json')).items():
    adv=hmB[g][0]-(46 if g.isupper() else 44)
    G[g]={'cs':[[C(s) for s in c] for c in RD.derive(B,g,ix,iy,adv)],'adv':float(adv),'origen':'gris parejado, desde Bold v2.201 (%s, %s)'%(ix,iy)}
# 2c) panzas de B, P y R más delgadas (decisión de Jostin 17-dic): el hueco es la misma gota pequeña ×1.15
#     (gota_panza_regular, 156.4 × 216.2), con el mismo giro y la pared izquierda donde termina el asta.
import panza_gota as PG
ESC_PANZA=1.15
for g in 'BPR':
    G[g]['cs']=PG.panzas(g,G[g]['cs'],ESC_PANZA); G[g]['origen']+=' + panzas con gota_panza_regular (×%.2f)'%ESC_PANZA
# 3) cifras y signos
Rs=json.load(open('/tmp/r34w/resto.json'))
for g,v in Rs.items():
    G[g]={'cs':[[C(s) for s in c] for c in v['cs']],'adv':float(hmB[g][0]),'origen':'derivado de Bold v2.201 '+str(v['info'])}
# 4) tildes: gota pequeña de la Regular, escalada entera a la altura del punto de la i (134)
m=K['moldes']['gota_pequena_regular']; import os
TILDE_ALTO=float(os.environ.get('TILDE_ALTO','188')); S=TILDE_ALTO/188   # tilde B aprobada 17-dic: gota pequeña entera, sin escalar
gota=[[C(s[1:]) for s in c['segs']] for c in lib.parse(m['d'])]
gota=[[tuple((x*S,y*S) for x,y in s) for s in c] for c in gota]   # centrada en (0,0), punta arriba
def rot(cs,a):
    ca,sa=math.cos(math.radians(a)),math.sin(math.radians(a))
    return [[tuple((x*ca-y*sa,x*sa+y*ca) for x,y in s) for s in c] for c in cs]
def esp(cs): return [[tuple((-x,y) for x,y in s) for s in c] for c in cs]
def bbox(cs):
    xs=[D.ext(c,0) for c in cs]; ys=[D.ext(c,1) for c in cs]
    return min(a for a,_ in xs),min(a for a,_ in ys),max(b for _,b in xs),max(b for _,b in ys)
def mover(cs,dx,dy): return [[tuple((x+dx,y+dy) for x,y in s) for s in c] for c in cs]
def poner(cs,cx,y0):
    x0,yb,x1,_=bbox(cs); return mover(cs,cx-(x0+x1)/2,y0-yb)
AGUDO=rot(gota,146.0)          # el mismo giro que la tilde de la Bold (medido: 146°, diferencia 0.25 %)
GRAVE=esp(AGUDO)
SEP=float(sys.argv[1]) if len(sys.argv)>1 else 56.3   # mitad de la distancia entre gotas de la diéresis
Y_MAY=float(os.environ.get('TILDE_Y_MAY',734)); Y_MIN=float(os.environ.get('TILDE_Y_MIN',536.33))      # como en la Bold: 34 u sobre el techo; minúscula con base en 536.33 (71 u sobre la x)
G['dotlessi']={'cs':[c for c in G['i']['cs'] if bbox([c])[3]<480],'adv':G['i']['adv'],'origen':'palo de la i'}
def compuesto(base,marca,nombre):
    b=G[base]; x0,_,x1,_=bbox(b['cs']); cx=(x0+x1)/2; y=Y_MAY if base[0].isupper() else Y_MIN
    if marca=='agudo': ms=poner(AGUDO,cx,y)
    else: ms=poner(gota,cx-SEP,y)+poner(gota,cx+SEP,y)
    G[nombre]={'cs':b['cs']+ms,'adv':b['adv'],'origen':'%s + tilde'%base}
for L in 'AEIOU': compuesto(L,'agudo',L+'acute')
for L in 'aeou': compuesto(L,'agudo',L+'acute')
compuesto('dotlessi','agudo','iacute'); compuesto('U','dier','Udieresis'); compuesto('u','dier','udieresis')
G['acute']={'cs':poner(AGUDO,150,Y_MIN),'adv':300.0,'origen':'tilde suelta'}
G['grave']={'cs':poner(GRAVE,150,Y_MIN),'adv':300.0,'origen':'tilde suelta'}
G['dieresis']={'cs':poner(gota,150-SEP,Y_MIN)+poner(gota,150+SEP,Y_MIN),'adv':300.0,'origen':'tilde suelta'}
G['space']={'cs':[],'adv':float(hmB['space'][0]),'origen':'espacio'}
# 5) pulido: altura exacta en las guías y nodos en todos los extremos H/V (la silueta no cambia)
def casteljau(s,t):
    p=[np.array(q) for q in s]
    a=p[0]+(p[1]-p[0])*t; b=p[1]+(p[2]-p[1])*t; c=p[2]+(p[3]-p[2])*t
    d=a+(b-a)*t; e=b+(c-b)*t; f=d+(e-d)*t
    return (tuple(p[0]),tuple(a),tuple(d),tuple(f)),(tuple(f),tuple(e),tuple(c),tuple(p[3]))
def raices(s,k):
    p0,p1,p2,p3=[q[k] for q in s]
    a=-p0+3*p1-3*p2+p3; b=2*(p0-2*p1+p2); c=p1-p0; ts=[]
    if abs(a)>1e-9:
        d=b*b-4*a*c
        if d>=0: ts=[(-b+r*math.sqrt(d))/(2*a) for r in (1,-1)]
    elif abs(b)>1e-9: ts=[-c/b]
    return [t for t in ts if 0.001<t<0.999]
def con_extremos(segs):
    out=[]
    for s in segs:
        ts=sorted(set(round(t,6) for k in (0,1) for t in raices(s,k)))
        # un extremo a menos de 3 u de un nodo que ya existe no se parte (quedaría un tramo diminuto; la diferencia es invisible)
        def pt(t):
            u=1-t; return np.array([u**3*s[0][k]+3*u*u*t*s[1][k]+3*u*t*t*s[2][k]+t**3*s[3][k] for k in (0,1)])
        ts=[t for t in ts if np.linalg.norm(pt(t)-np.array(s[0]))>=3 and np.linalg.norm(pt(t)-np.array(s[3]))>=3]
        ts=[t for i,t in enumerate(ts) if i==0 or np.linalg.norm(pt(t)-pt(ts[i-1]))>=3]
        rest=s; t0=0
        for t in ts:
            a,rest=casteljau(rest,(t-t0)/(1-t0)); t0=t; out.append(a)
        out.append(rest)
    # tangentes exactas: en un extremo vertical/horizontal los tiradores quedan a plomo
    n=len(out)
    for i in range(n):
        s=out[i]; nx=out[(i+1)%n]; P=s[3]
        din=np.array(P)-np.array(s[2]); dout=np.array(nx[1])-np.array(P)
        for k in (0,1):
            if abs(din[k])<1e-6*max(1e-9,abs(din[1-k])) and abs(dout[k])<1e-6*max(1e-9,abs(dout[1-k])):
                s=(s[0],s[1],tuple(P[j] if j==k else s[2][j] for j in (0,1)),P)
                nx=(P,tuple(P[j] if j==k else nx[1][j] for j in (0,1)),nx[2],nx[3])
        out[i]=s; out[(i+1)%n]=nx
    return out
def a_guia(v):
    g=min(GUIAS,key=lambda q:abs(q-v)); return g if abs(g-v)<6 else v
for g,v in G.items():
    if not v['cs']: continue
    _,y0,_,y1=bbox(v['cs']); t0,t1=a_guia(y0),a_guia(y1)
    if (t0,t1)!=(y0,y1) and y1>y0:
        f=lambda y:t0+(y-y0)*(t1-t0)/(y1-y0); v['cs']=[D.map_y(c,f) for c in v['cs']]
    v['cs']=[con_extremos(c) for c in v['cs']]
    # sentido PostScript: exterior antihorario, huecos horario (por anidamiento)
    from shapely.geometry import Polygon
    polys=[Polygon(RD.poly([c]).exterior) if not RD.poly([c]).is_empty else None for c in v['cs']]
    nuevos=[]
    for i,c in enumerate(v['cs']):
        prof=sum(1 for j,q in enumerate(polys) if j!=i and q is not None and polys[i] is not None and q.contains(polys[i].representative_point()))
        nuevos.append(D.orient(c,prof%2==0))
    v['cs']=nuevos
json.dump({g:{'cs':v['cs'],'adv':v['adv'],'origen':v['origen']} for g,v in G.items()},open(os.environ.get('SALIDA','/tmp/r34w/reg_glifos.json'),'w'))
print(len(G),'glifos;', sum(len(s) for v in G.values() for s in v['cs']),'nodos')
falt=[g for g in B.getGlyphOrder() if g not in G]; print('faltan',falt)
