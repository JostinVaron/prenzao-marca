import sys,math; sys.path.insert(0,'/tmp/r45')
from geo import Font
from shapely.geometry import LineString
from fontTools.pens.recordingPen import RecordingPen
def segs(F,g,y):
    i=F.shape(g).intersection(LineString([(-500,y),(3000,y)]))
    if i.is_empty: return []
    return sorted([(q.bounds[0],q.bounds[2]) for q in getattr(i,'geoms',[i]) if q.length>0.5])
def asta(F,g,y,k=0):
    s=segs(F,g,y); return round(s[k][1]-s[k][0]) if len(s)>k else None
def hueco(F,g,y):
    s=segs(F,g,y); return min(round(s[i+1][0]-s[i][1]) for i in range(len(s)-1)) if len(s)>1 else None
def nodos_y_quiebres(F):
    n=0;q=0
    for g in F.f.getGlyphOrder():
        rp=RecordingPen(); F.gs[g].draw(rp); prev=None; first=None
        pts=[]
        for op,a in rp.value:
            if op=='moveTo': cur=[a[0]]; pts.append(cur)
            elif a: cur.extend(a)
        for c in pts:
            pass
        # quiebres: en cada nodo de curva comparar dirección de manija entrante y saliente
        v=rp.value
        for i,(op,a) in enumerate(v):
            if op=='curveTo':
                n+=1
                nxt=v[i+1] if i+1<len(v) else None
                if nxt and nxt[0]=='curveTo':
                    p=a[2]; h1=a[1]; h2=nxt[1][0]
                    u=(p[0]-h1[0],p[1]-h1[1]); w=(h2[0]-p[0],h2[1]-p[1])
                    lu,lw=math.hypot(*u),math.hypot(*w)
                    if lu>2 and lw>2:
                        ang=math.degrees(math.acos(max(-1,min(1,(u[0]*w[0]+u[1]*w[1])/(lu*lw)))))
                        if 5<ang<150: q+=1
    return n,q
for fn in sys.argv[1:]:
    F=Font(fn)
    print('==',fn.split('/')[-1])
    print(' astas: H',asta(F,'H',350),'n',asta(F,'n',250),'o',asta(F,'o',250),'B',asta(F,'B',350),'P',asta(F,'P',200),'a',asta(F,'a',250,1) ,'e',asta(F,'e',150),'d',asta(F,'d',250,1),'I',asta(F,'I',350),'l',asta(F,'l',350))
    print(' huecos: O',hueco(F,'O',350),'B',hueco(F,'B',520),'8',hueco(F,'eight',520),'e',hueco(F,'e',330),'a',hueco(F,'a',150),'g',hueco(F,'g',250),'o',hueco(F,'o',250),'n',hueco(F,'n',250),'H',hueco(F,'H',600),'M',hueco(F,'M',150))
    print(' anchos: H',F.hm['H'][0],'O',F.hm['O'][0],'n',F.hm['n'][0],'segmentos curvos, quiebres>5°',nodos_y_quiebres(F))
