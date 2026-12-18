import sys; sys.path.insert(0,'/tmp/r45')
from geo import Font
from shapely.geometry import LineString,Point
def grosor(S,fs,k=0):
    mn,mnY,mx,mxY=S.bounds; res=[]; B=S.boundary
    for f in fs:
        y=mnY+f*(mxY-mnY); i=S.intersection(LineString([(-500,y),(3000,y)]))
        segs=sorted([q.bounds for q in getattr(i,'geoms',[i]) if q.length>0.5])
        a,b=segs[k][0],segs[k][2]
        res.append(round(2*max(B.distance(Point(a+(b-a)*t/40,y)) for t in range(41))))
    return res
for fn in sys.argv[2:]:
    F=Font(fn)
    print(fn.split('/')[-1][:24],' | '.join(f"{g} {grosor(F.shape(g),(0.3,0.4,0.5,0.6,0.7))}" for g in sys.argv[1].split(',')), '| n asta',grosor(F.shape('n'),(0.5,))[0],'| H asta',grosor(F.shape('H'),(0.25,))[0])
