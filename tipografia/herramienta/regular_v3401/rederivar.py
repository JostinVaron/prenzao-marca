import sys,json,numpy as np
sys.path.insert(0,'/tmp/r34w/h')
import derivar as D, lib
from fontTools.ttLib import TTFont
from shapely import affinity
from shapely.geometry import Polygon
R='/home/claude/prenzao-marca/tipografia/'
B200=TTFont(R+'historico/fuentes_v2.200/Prenzao-Bold.otf'); B201=TTFont(R+'fuentes/Prenzao-Bold.otf')
K=json.load(open('/tmp/reg3400.h2Eh/fuente_flotante_regular_v3400.json'))
SYM={'v':'X','x':'X','w':'X','z':'180','e':None}
PAR={'v':(30.5,15.5),'x':(31.5,15.5),'z':(37.5,15.5),'e':(37.5,15.5)}
def derive(font,g,ix,iy,adv,M=None):
    c=D.comps(font,g)[0]; bx0,by0,bx1,by1=c.bounds; cxb=(bx0+bx1)/2; cy=230.665
    sym=SYM.get(g)
    if sym=='X': c=D.symmetrize(c,'X',cxb,cy)
    t=D.thin(c,ix,iy)
    if sym=='180': t=D.symmetrize(t,'180',(t.bounds[0]+t.bounds[2])/2,(t.bounds[1]+t.bounds[3])/2) if False else t
    rx0,ry0,rx1,ry1=t.bounds
    t=affinity.translate(t,cxb-(rx0+rx1)/2,0); t=affinity.scale(t,1,(by1-by0)/(ry1-ry0),origin=(cxb,ry0)); t=affinity.translate(t,0,by0-t.bounds[1])
    tx0,_,tx1,_=t.bounds; t=affinity.translate(t,adv/2-(tx0+tx1)/2,0)
    n=M or max(20,min(42,int(round(t.exterior.length/78)))); n+=n%2
    segs=D.fit_sym(t.exterior.coords,n,sym,adv/2,(t.bounds[1]+t.bounds[3])/2 if sym=='180' else cy)
    segs=D.snap_y(segs,by0,by1)
    out=[D.orient(segs,False)]
    for h in t.interiors:
        hn=max(12,min(20,int(round(Polygon(h).exterior.length/55))))
        out.append(D.orient(D.fit_sym(h.coords,hn,None,0,0),True))
    return out
def poly(cs):
    from shapely.geometry import Polygon
    P=None
    for segs in cs:
        pts=[]
        for p0,p1,p2,p3 in segs:
            for t in np.linspace(0,1,12,endpoint=False):
                u=1-t; pts.append(tuple(u**3*p0[k]+3*u*u*t*p1[k]+3*u*t*t*p2[k]+t**3*p3[k] for k in (0,1)))
        q=Polygon(pts).buffer(0); P=q if P is None else P.symmetric_difference(q)
    return P
def json_cs(g): return [[s[1:] for s in c['segs']] for c in lib.parse(K['glyphs'][g]['d'])]
if __name__=='__main__':
    for g in 'vxz':
        ix,iy=PAR[g]; adv=K['glyphs'][g]['adv']
        a=poly(json_cs(g)); b=poly(derive(B200,g,ix,iy,adv))
        print(g,'reproducción desde v2.200: área json',round(a.area),'mía',round(b.area),'xor',round(a.symmetric_difference(b).area), round(a.symmetric_difference(b).area/a.area*100,2),'%')
