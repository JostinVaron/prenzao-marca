import sys; sys.path.insert(0,'/tmp/r45')
from geo import Font
from shapely.geometry import LineString
B=Font('/tmp/r44/v/Prenzao-Bold.ttf'); R=Font('/tmp/r44/v/Prenzao-Regular.ttf'); N=Font(sys.argv[1])
def gaps(F,ch,y):
    s=F.shape(F.cm[ord(ch)]); i=s.intersection(LineString([(-100,y),(2000,y)]))
    seg=sorted([g.bounds for g in getattr(i,'geoms',[i])],key=lambda b:b[0])
    return [round(seg[k+1][0]-seg[k][2]) for k in range(len(seg)-1)], [round(g[2]-g[0]) for g in seg]
F={'H':[80,600,360],'N':[80,600,360],'U':[400,560,120],'K':[80,600,360],'X':[80,600,320],'Y':[600,480,160],'M':[80,600,360],'W':[80,500,360]}
for ch,ys in F.items():
    for y in ys:
        print(ch,y,'B',gaps(B,ch,y),'R',gaps(R,ch,y),'N',gaps(N,ch,y))
