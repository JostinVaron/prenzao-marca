import sys,math,json
from fontTools.ttLib import TTFont
from fontTools.pens.recordingPen import DecomposingRecordingPen
from fontTools.pens.boundsPen import BoundsPen
def contornos(gs,g):
    rp=DecomposingRecordingPen(gs); gs[g].draw(rp); cs=[];cur=None
    for op,a in rp.value:
        if op=='moveTo': cur={'p0':a[0],'segs':[]}
        elif op=='curveTo': cur['segs'].append(('c',)+tuple(a))
        elif op=='lineTo': cur['segs'].append(('l',)+tuple(a))
        elif op=='qCurveTo': cur['segs'].append(('q',)+tuple(a))
        elif op in('closePath','endPath'): cs.append(cur)
    return cs
def ang(v): return math.atan2(v[1],v[0])
def sub(a,b): return (a[0]-b[0],a[1]-b[1])
def curv(p0,p1,p2,p3,t):
    d1=[3*((1-t)**2*(p1[k]-p0[k])+2*(1-t)*t*(p2[k]-p1[k])+t*t*(p3[k]-p2[k])) for k in range(2)]
    d2=[6*((1-t)*(p2[k]-2*p1[k]+p0[k])+t*(p3[k]-2*p2[k]+p1[k])) for k in range(2)]
    n=math.hypot(*d1); return (d1[0]*d2[1]-d1[1]*d2[0])/n**3 if n>1e-9 else None
def audit(fn):
    f=TTFont(fn); gs=f.getGlyphSet(); R={'G1':[],'G2':[],'extremos':[],'rectas':[],'nodos':0}
    for g in f.getGlyphOrder():
        for c in contornos(gs,g):
            segs=[];p=c['p0']
            for s in c['segs']:
                if s[0]=='c': segs.append((p,)+s[1:]); p=s[-1]
                elif s[0]=='l':
                    if s[1]!=p: R['rectas'].append(g); segs.append((p,p,s[1],s[1]))
                    p=s[1]
                else: R['rectas'].append(g+'(q)'); p=s[-1]
            if p!=c['p0']: segs.append((p,p,c['p0'],c['p0'])); R['rectas'].append(g)
            R['nodos']+=len(segs)
            for i,s in enumerate(segs):
                n=segs[(i+1)%len(segs)]
                tin=sub(s[3],s[2]) if s[3]!=s[2] else sub(s[3],s[1]); tout=sub(n[1],n[0]) if n[1]!=n[0] else sub(n[2],n[0])
                if math.hypot(*tin)<1e-6 or math.hypot(*tout)<1e-6: continue
                d=abs((ang(tout)-ang(tin)+math.pi)%(2*math.pi)-math.pi)*180/math.pi
                tol=(math.degrees(math.asin(min(1,0.75/math.hypot(*tin))))+math.degrees(math.asin(min(1,0.75/math.hypot(*tout)))))+0.5
                if d>tol: R['G1'].append((g,round(d,1))); continue
                k1=curv(*s,1.0);k2=curv(*n,0.0)
                if k1 is not None and k2 is not None and max(abs(k1),abs(k2))>1e-4:
                    if abs(k1-k2)/max(abs(k1),abs(k2))>0.25: R['G2'].append(g)
                # extremos interiores
                p0,p1,p2,p3=s
                for k in range(2):
                    a=-p0[k]+3*p1[k]-3*p2[k]+p3[k]; b=2*(p0[k]-2*p1[k]+p2[k]); cc=p1[k]-p0[k]
                    roots=[]
                    if abs(a)>1e-9:
                        D=b*b-4*a*cc
                        if D>=0: roots=[(-b+math.sqrt(D))/(2*a),(-b-math.sqrt(D))/(2*a)]
                    elif abs(b)>1e-9: roots=[-cc/b]
                    for t in roots:
                        if 0.02<t<0.98:
                            # tamaño del rebase
                            def B(t):return (1-t)**3*p0[k]+3*(1-t)**2*t*p1[k]+3*(1-t)*t*t*p2[k]+t**3*p3[k]
                            if abs(B(t)-max(p0[k],p3[k]) if B(t)>max(p0[k],p3[k]) else min(p0[k],p3[k])-B(t))>0.5: R['extremos'].append(g)
    out={k:(v if k=='nodos' else (len(v),sorted(set(x if isinstance(x,str) else x[0] for x in v))[:40])) for k,v in R.items()}
    return out
for fn in sys.argv[1:]:
    print(fn.split('/')[-1],json.dumps(audit(fn),ensure_ascii=False))
