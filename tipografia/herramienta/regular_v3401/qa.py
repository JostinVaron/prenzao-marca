"""Control de calidad de la Regular v3.401."""
import sys,json,math,numpy as np
sys.path.insert(0,'/tmp/r34w/h')
import rederivar as RD, derivar as D
from shapely import affinity
G=json.load(open('/tmp/r34w/reg_glifos.json')); M=json.load(open('/tmp/r34w/m_uno.json'))
GUIAS=[700,529.33,473.33,465.33,348,230.67,166.67,113.33,582.67,0,-4,-12,-238.67]
def curv(p0,p1,p2,t):
    pass
def k_ini(s):  # curvatura firmada al inicio de una cúbica
    p0,p1,p2,p3=[np.array(q) for q in s]; d1=3*(p1-p0); d2=6*(p0-2*p1+p2)
    n=np.linalg.norm(d1); return (d1[0]*d2[1]-d1[1]*d2[0])/n**3 if n>1e-9 else np.nan
def k_fin(s):
    p0,p1,p2,p3=[np.array(q) for q in s]; d1=3*(p3-p2); d2=6*(p1-2*p2+p3)
    n=np.linalg.norm(d1); return (d1[0]*d2[1]-d1[1]*d2[0])/n**3 if n>1e-9 else np.nan
def ang(s,fin):
    p0,p1,p2,p3=[np.array(q) for q in s]; d=(p3-p2) if fin else (p1-p0); return math.degrees(math.atan2(d[1],d[0]))
res={'g1':[],'g2':[],'guias':[],'nodos':{},'extremos_sin_nodo':0}
for g,v in G.items():
    n=0
    for c in v['cs']:
        for i,s in enumerate(c):
            nx=c[(i+1)%len(c)]; n+=1
            da=abs((ang(s,True)-ang(nx,False)+180)%360-180)
            if da>0.5: res['g1'].append((g,round(da,2)))
            a,b=k_fin(s),k_ini(nx)
            if np.isfinite(a) and np.isfinite(b):
                r=abs(a-b)/max(abs(a),abs(b),1/2000)
                if r>0.05 and max(abs(a),abs(b))>1/2000: res['g2'].append((g,round(r,3)))
    res['nodos'][g]=n
    if v['cs']:
        ys=[D.ext(c,1) for c in v['cs']]; y0=min(a for a,_ in ys); y1=max(b for _,b in ys)
        for y in (y0,y1):
            if min(abs(y-q) for q in GUIAS)>0.01: res['guias'].append((g,round(y,2)))
# copias exactas
def xor(a,b): return a.symmetric_difference(b).area/a.area
def rot180(cs,cx,cy): return affinity.rotate(RD.poly(cs),180,origin=(cx,cy))
P=lambda g:RD.poly(G[g]['cs'])
def alinear(p,q): return affinity.translate(p,q.bounds[0]-p.bounds[0],q.bounds[1]-p.bounds[1])
cop={}
cop['u = n girada']=xor(P('u'),alinear(affinity.rotate(P('n'),180,origin='center'),P('u')))
cop['W = M girada']=xor(P('W'),alinear(affinity.rotate(P('M'),180,origin='center'),P('W')))
b=P('b')
cop['d = b reflejada']=xor(P('d'),alinear(affinity.scale(b,-1,1,origin='center'),P('d')))
cop['p = b reflejada vertical']=xor(P('p'),alinear(affinity.scale(b,1,-1,origin='center'),P('p')))
cop['q = b girada']=xor(P('q'),alinear(affinity.rotate(b,180,origin='center'),P('q')))
res['copias']={k:round(v*100,4) for k,v in cop.items()}
print('nodos totales',sum(res['nodos'].values()),'| por glifo: min',min(res['nodos'].values()),'max',max(res['nodos'].values()), max(res['nodos'],key=res['nodos'].get))
print('esquinas (G1 > 0.5°):',len(res['g1']),res['g1'][:12])
print('saltos de curvatura >5 % (G2):',len(res['g2']),sorted(set(g for g,_ in res['g2'])))
print('alturas fuera de guía:',res['guias'])
print('copias (diferencia %):',res['copias'])
json.dump(res,open('/tmp/r34w/qa.json','w'))
