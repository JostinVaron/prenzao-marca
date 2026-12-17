import sys
from fontTools.ttLib import TTFont
from fontTools.pens.basePen import BasePen
from shapely.geometry import Polygon,Point
class Flat(BasePen):
    def __init__(s,gs): super().__init__(gs); s.cs=[];s.c=[]
    def _moveTo(s,p): s.c=[p]
    def _lineTo(s,p): s.c.append(p)
    def _curveToOne(s,a,b,c):
        p0=s.c[-1]
        for i in range(1,9):
            t=i/8; s.c.append(tuple((1-t)**3*p0[k]+3*(1-t)**2*t*a[k]+3*(1-t)*t*t*b[k]+t**3*c[k] for k in range(2)))
    def _qCurveToOne(s,a,b):
        p0=s.c[-1]
        for i in range(1,9):
            t=i/8; s.c.append(tuple((1-t)**2*p0[k]+2*(1-t)*t*a[k]+t*t*b[k] for k in range(2)))
    def _closePath(s): s.cs.append(s.c); s.c=[]
    _endPath=_closePath
def area(P): return 0.5*sum(P[k-1][0]*P[k][1]-P[k][0]*P[k-1][1] for k in range(len(P)))
for fn in sys.argv[1:]:
    f=TTFont(fn); gs=f.getGlyphSet(); bad=[]; outer_pos=('CFF ' in f)
    for g in f.getGlyphOrder():
        p=Flat(gs); gs[g].draw(p); cs=[c for c in p.cs if len(c)>2]
        polys=[Polygon(c).buffer(0) for c in cs]
        for i,c in enumerate(cs):
            d=sum(1 for j,pg in enumerate(polys) if j!=i and pg.area>polys[i].area and pg.contains(Point(c[0])))
            if (area(c)>0)!=((d%2==0)==outer_pos): bad.append(g);break
    print(fn.split('/')[-1],'glifos con sentido mal:',len(bad),bad[:12])
