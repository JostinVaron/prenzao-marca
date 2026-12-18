from fontTools.ttLib import TTFont
from shapely.geometry import Polygon
from shapely import affinity
exec(open('/tmp/r37/geo.py').read().split('F=sys.argv[1]')[0].replace('import sys,glob,os',''))
F='/tmp/r40/final'
def shp(gs,g):
    pen=Flat(gs); gs[g].draw(pen); r=None
    for c in pen.cs:
        P=Polygon(c).buffer(0); r=P if r is None else r.symmetric_difference(P)
    return r
for p in ['x/PrenzaoSans-Regular','x/PrenzaoSans-Bold','x/PrenzaoSans-Italic','x/PrenzaoSans-BoldItalic']:
    f=TTFont(f'{F}/{p.split('/')[1]}.otf'); gs=f.getGlyphSet(); S={}
    K={}
    for L in f['GPOS'].table.LookupList.Lookup:
        for s in L.SubTable:
            for g,ps in zip(s.Coverage.glyphs,s.PairSet):
                for r in ps.PairValueRecord: K[(g,r.SecondGlyph)]=r.Value1.XAdvance
    def get(g):
        if g not in S: S[g]=shp(gs,g)
        return S[g]
    coll=[];close=[]
    for (a,b),k in K.items():
        A=get(a);B=get(b)
        if A is None or B is None or A.is_empty or B.is_empty: continue
        Bs=affinity.translate(B,gs[a].width+k,0)
        if A.intersects(Bs) and A.intersection(Bs).area>1: coll.append((a,b,k))
        else:
            d=A.distance(Bs)
            if d<12: close.append((a,b,k,round(d)))
    print(p.split('/')[1],'pares',len(K),'se tocan/montan:',len(coll),coll[:8],'| a menos de 15 u:',len(close),close[:5])
