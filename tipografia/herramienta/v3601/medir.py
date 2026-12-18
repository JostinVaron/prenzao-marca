import sys,numpy as np
from fontTools.ttLib import TTFont
from fontTools.pens.basePen import BasePen
from PIL import Image,ImageDraw
from scipy import ndimage
from skimage.morphology import skeletonize
from shapely.geometry import Polygon
from shapely import affinity
class Flat(BasePen):
    def __init__(s,gs): super().__init__(gs); s.cs=[];s.c=[]
    def _moveTo(s,p): s.c=[p]
    def _lineTo(s,p): s.c.append(p)
    def _curveToOne(s,a,b,c):
        p0=s.c[-1]
        for i in range(1,13):
            t=i/12; s.c.append(tuple((1-t)**3*p0[k]+3*(1-t)**2*t*a[k]+3*(1-t)*t*t*b[k]+t**3*c[k] for k in range(2)))
    def _qCurveToOne(s,a,b):
        p0=s.c[-1]
        for i in range(1,13):
            t=i/12; s.c.append(tuple((1-t)**2*p0[k]+2*(1-t)*t*a[k]+t*t*b[k] for k in range(2)))
    def _closePath(s): s.cs.append(s.c); s.c=[]
    _endPath=_closePath
def shape(f,g):
    gs=f.getGlyphSet(); p=Flat(gs); gs[g].draw(p); u=None
    from shapely.ops import unary_union
    polys=[Polygon(c).buffer(0) for c in p.cs if len(c)>2]
    # even-odd
    res=None
    for pg in polys: res=pg if res is None else res.symmetric_difference(pg)
    return res
def grosor(f,g):
    s=shape(f,g); x0,y0,x1,y1=s.bounds; W=int(x1-x0)+20;H=int(y1-y0)+20
    im=Image.new('L',(W,H),0); d=ImageDraw.Draw(im)
    geoms=getattr(s,'geoms',[s])
    for pg in geoms:
        d.polygon([(x-x0+10,y1-y+10) for x,y in pg.exterior.coords],fill=255)
        for r in pg.interiors: d.polygon([(x-x0+10,y1-y+10) for x,y in r.coords],fill=0)
    a=np.array(im)>127; dt=ndimage.distance_transform_edt(a); sk=skeletonize(a)
    v=2*dt[sk]; return round(float(np.median(v)),1)
if __name__=='__main__':
    for fn in sys.argv[2:]:
        f=TTFont(fn); print(fn.split('/')[-1],{g:grosor(f,g) for g in sys.argv[1].split(',')})
