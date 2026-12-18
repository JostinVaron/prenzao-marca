from fontTools.ttLib import TTFont
from fontTools.pens.basePen import BasePen
from shapely.geometry import Polygon, box
from shapely.ops import unary_union
class P(BasePen):
    def __init__(s,gs): super().__init__(gs); s.c=[]; s.cur=[]
    def _moveTo(s,p): s.cur=[p]
    def _lineTo(s,p): s.cur.append(p)
    def _curveToOne(s,a,b,c):
        p0=s.cur[-1]
        for i in range(1,9):
            t=i/8; u=1-t
            s.cur.append((u**3*p0[0]+3*u*u*t*a[0]+3*u*t*t*b[0]+t**3*c[0],u**3*p0[1]+3*u*u*t*a[1]+3*u*t*t*b[1]+t**3*c[1]))
    def _qCurveToOne(s,a,b):
        p0=s.cur[-1]
        for i in range(1,9):
            t=i/8;u=1-t; s.cur.append((u*u*p0[0]+2*u*t*a[0]+t*t*b[0],u*u*p0[1]+2*u*t*a[1]+t*t*b[1]))
    def _closePath(s):
        if len(s.cur)>2: s.c.append(s.cur)
        s.cur=[]
    _endPath=_closePath
class Font:
    def __init__(s,fn):
        s.f=TTFont(fn); s.gs=s.f.getGlyphSet(); s.cm=s.f.getBestCmap(); s.hm=s.f['hmtx']; s._g={}
    def shape(s,g):
        if g not in s._g:
            p=P(s.gs); s.gs[g].draw(p)
            polys=[Polygon(c).buffer(0) for c in p.c]
            # even-odd via symmetric difference
            r=None
            for q in polys: r=q if r is None else r.symmetric_difference(q)
            s._g[g]=r
        return s._g[g]
    def kern(s):
        k={}
        if 'GPOS' not in s.f: return k
        for lk in s.f['GPOS'].table.LookupList.Lookup:
            for st in lk.SubTable:
                if getattr(st,'Format',None)==1 and hasattr(st,'PairSet'):
                    for a,ps in zip(st.Coverage.glyphs,st.PairSet):
                        for pv in ps.PairValueRecord:
                            v=pv.Value1.XAdvance if pv.Value1 else 0
                            k.setdefault((a,pv.SecondGlyph),v)
        return k
    def gap(s,a,b,k=0,band=(-300,900)):
        A=s.shape(a); B=s.shape(b)
        from shapely import affinity
        B=affinity.translate(B,s.hm[a][0]+k)
        bb=box(-2000,band[0],4000,band[1])
        return A.intersection(bb).distance(B.intersection(bb))
