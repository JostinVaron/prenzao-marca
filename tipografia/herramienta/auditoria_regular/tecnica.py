import json, math
from fontTools.svgLib.path import parse_path
from fontTools.pens.recordingPen import RecordingPen
K=json.load(open('/tmp/reg2/fuente_flotante_regular.json'))
GUIAS=[700,529.33,465.33,473.33,348,230.67,230.665,166.67,0,-4,-12,-238.67,113.33,582.67]
def contornos(d):
    p=RecordingPen();parse_path(d,p);cs=[];cur=[];st=None
    for op,a in p.value:
        if op=='moveTo':st=a[0];cur=[];last=st
        elif op=='curveTo':cur.append((last,)+tuple(a));last=a[-1]
        elif op=='lineTo':cur.append(('L',last,a[0]));last=a[0]
        elif op=='closePath':
            if last!=st: cur.append(('L',last,st))
            cs.append(cur)
    return cs
def curv(p0,p1,p2,p3,t):
    d1=[3*((1-t)**2*(p1[k]-p0[k])+2*(1-t)*t*(p2[k]-p1[k])+t*t*(p3[k]-p2[k])) for k in (0,1)]
    d2=[6*((1-t)*(p2[k]-2*p1[k]+p0[k])+t*(p3[k]-2*p2[k]+p1[k])) for k in (0,1)]
    n=math.hypot(*d1);return (d1[0]*d2[1]-d1[1]*d2[0])/n**3 if n>1e-9 else float('nan'),math.atan2(d1[1],d1[0]) if n>1e-9 else None
res={}
for g,v in K['glyphs'].items():
    cs=contornos(v['d']);maxg2=0;maxang=0;rect=0;libres=[]
    for c in cs:
        for i,s in enumerate(c):
            if s[0]=='L':rect+=1;continue
            n=c[(i+1)%len(c)]
            if n[0]=='L':continue
            k0,a0=curv(*s,1.0);k1,a1=curv(*n,0.0)
            if a0 is None or a1 is None: continue
            da=abs((a1-a0+math.pi)%(2*math.pi)-math.pi);maxang=max(maxang,math.degrees(da))
            maxg2=max(maxg2,abs(k1-k0)*1000)
            x,y=s[3];tx=math.cos(a0);ty=math.sin(a0)
            ext=abs(tx)<1e-6 or abs(ty)<1e-6
            guia=any(abs(y-gy)<0.02 for gy in GUIAS)
            if not ext and not guia: libres.append((round(x,1),round(y,1)))
    res[g]=dict(contornos=len(cs),rectas=rect,g2=maxg2,ang=maxang,nodos_libres=libres)
for g,r in res.items():
    if r['g2']>0.001 or r['ang']>0.01 or r['rectas'] or r['nodos_libres']:
        print(g,r)
json.dump(res,open('tecnica.json','w'))
