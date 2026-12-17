import sys,json,numpy as np
sys.path.insert(0,'/tmp/r34w/h')
import rederivar as RD, lib
from shapely import affinity
K=RD.K
def molde(nombre):
    m=K['moldes'][nombre]; return [[tuple(map(tuple,s[1:])) for s in c['segs']] for c in lib.parse(m['d'])]
def transf(P,rot,mir):
    if mir: P=affinity.scale(P,-1,1,origin=(0,0))
    return affinity.rotate(P,rot,origin=(0,0))
def ajuste(hueco_cs,nombre='gota_pequena_regular'):
    H=RD.poly([hueco_cs]); M=RD.poly(molde(nombre)); best=None
    for rot in (0,90,180,270):
        for mir in (0,1):
            T=transf(M,rot,mir); T=affinity.translate(T,H.centroid.x-T.centroid.x,H.centroid.y-T.centroid.y)
            x=H.symmetric_difference(T).area
            if best is None or x<best[0]: best=(x,rot,mir,H.centroid.x-transf(M,rot,mir).centroid.x,H.centroid.y-transf(M,rot,mir).centroid.y)
    return best
if __name__=='__main__':
    for g in 'BPR':
        for c in RD.json_cs(g)[1:]:
            x,rot,mir,dx,dy=ajuste(c); print(g,'xor %.1f'%x,'giro',rot,'espejo',mir,'centro del molde en (%.2f, %.2f)'%(dx,dy), 'bbox hueco',[round(v,1) for v in RD.poly([c]).bounds])
