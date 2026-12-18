"""Condensed desde Prenzao v3.605 trabajando sobre las curvas (sin pasar a polígono).
1) x * SX  2) engrosado horizontal: cada nodo y sus manijas se corren D*nx (nx = componente x de la normal hacia afuera)
3) puntos redondos (contornos sueltos casi circulares y chicos) se escalan parejo por K para seguir redondos
4) márgenes = SX * márgenes originales; kerning * SX.
Uso: condensar.py IN_OTF OUT_OTF D"""
import sys,math
from fontTools.ttLib import TTFont
from fontTools.pens.recordingPen import RecordingPen
from fontTools.pens.t2CharStringPen import T2CharStringPen
SX=0.80
io,oo,D=sys.argv[1],sys.argv[2],float(sys.argv[3])
f=TTFont(io); gs=f.getGlyphSet(); top=f['CFF '].cff.topDictIndex[0]; hm=f['hmtx']
def contornos(rec):
    cs=[];cur=None
    for op,a in rec:
        if op=='moveTo': cur={'start':a[0],'segs':[]}; cs.append(cur)
        elif op in('lineTo','curveTo'): cur['segs'].append((op,list(a)))
        elif op in ('closePath','endPath'): pass
        else: raise Exception(op)
    return cs
def area(c):
    pts=[c['start']]+[s[1][-1] for s in c['segs']]
    return 0.5*sum(pts[i][0]*pts[i+1][1]-pts[i+1][0]*pts[i][1] for i in range(len(pts)-1))+0.5*(pts[-1][0]*pts[0][1]-pts[0][0]*pts[-1][1])
def bbox(c):
    pts=[c['start']]+[p for s in c['segs'] for p in s[1]]
    xs=[p[0] for p in pts]; ys=[p[1] for p in pts]; return min(xs),min(ys),max(xs),max(ys)
def unit(v):
    l=math.hypot(*v); return (v[0]/l,v[1]/l) if l>1e-6 else None
def engrosar(c,d,signo):
    # nodos: start y fin de cada segmento (el último = start si cierra)
    segs=c['segs']; n=len(segs)
    nodos=[c['start']]+[s[1][-1] for s in segs]
    cerrado=math.dist(nodos[0],nodos[-1])<0.01
    if not cerrado: segs=segs+[('lineTo',[c['start']])]; n+=1; nodos.append(c['start'])
    # para nodo i (inicio del seg i): entrada = seg i-1, salida = seg i
    def t_sal(i):
        p=nodos[i]
        for k in range(n):
            op,a=segs[(i+k)%n]
            for q in a:
                u=unit((q[0]-p[0],q[1]-p[1]))
                if u: return u
    def t_ent(i):
        p=nodos[i]
        for k in range(1,n+1):
            j=(i-k)%n; op,a=segs[j]
            for q in reversed([nodos[j]]+a[:-1]) if op=='curveTo' else [nodos[j]]:
                u=unit((p[0]-q[0],p[1]-q[1]))
                if u: return u
    sh=[]
    for i in range(n):
        a,b=t_ent(i),t_sal(i); t=unit((a[0]+b[0],a[1]+b[1])) or b
        nx=signo*t[1]; m=(d*nx,0.0)
        if a[0]*b[0]+a[1]*b[1]<0.95:
            # esquina: cada lado se corre en x su propio d*nx; el nodo va al cruce de los dos lados corridos
            ea,eb=d*signo*a[1],d*signo*b[1]
            cr=a[0]*b[1]-a[1]*b[0]
            if abs(cr)>0.05:
                tt=(eb-ea)*b[1]/cr; m=(ea+tt*a[0],tt*a[1])
                if math.hypot(*m)>3*abs(d): m=(ea if abs(ea)>abs(eb) else eb,0.0)
            else: m=(ea if abs(ea)>abs(eb) else eb,0.0)
        sh.append(m)
    # esquinas hechas de tramitos (filetes partidos en muchos segmentos cortos): todo el filete se corre junto con el cruce de los dos lados largos
    corto=[math.dist(nodos[k],nodos[k+1])<CORTO for k in range(n)]
    if not all(corto) and any(corto):
        k0=corto.index(False); k=0
        while k<n:
            i=(k0+k)%n
            if corto[i]:
                j=i; L=0
                while corto[(j+1)%n] and L<n: j=(j+1)%n; L+=1
                a,b=t_ent(i),t_sal((j+1)%n)
                dot=max(-1,min(1,a[0]*b[0]+a[1]*b[1])); giro=math.degrees(math.acos(dot))
                if 30<giro<150:
                    ea,eb=d*signo*a[1],d*signo*b[1]; cr=a[0]*b[1]-a[1]*b[0]
                    tt=(eb-ea)*b[1]/cr; m=(ea+tt*a[0],tt*a[1])
                    if math.hypot(*m)<=3*abs(d):
                        q=i
                        while True:
                            sh[q]=m
                            if q==(j+1)%n: break
                            q=(q+1)%n
                k+=L+2
            else: k+=1
    mv=lambda p,k:(p[0]+sh[k][0],p[1]+sh[k][1])
    out={'start':mv(c['start'],0),'segs':[]}
    for i,(op,a) in enumerate(segs):
        j=(i+1)%n
        if op=='curveTo': out['segs'].append(('curveTo',[mv(a[0],i),mv(a[1],j),mv(a[2],j)]))
        else: out['segs'].append(('lineTo',[mv(a[0],j)]))
    return out

def redondear(c):
    """Redondea a enteros cuidando que en nodos lisos las dos manijas sigan alineadas."""
    R=lambda p:(round(p[0]),round(p[1]))
    segs=[(op,[list(p) for p in a]) for op,a in c['segs']]
    st=c['start']
    nodos=[st]+[a[-1] for op,a in segs]
    rs=[(op,[R(p) for p in a]) for op,a in segs]; rst=R(st)
    n=len(segs)
    def ang(u,w):
        lu,lw=math.hypot(*u),math.hypot(*w)
        if lu<1e-6 or lw<1e-6: return 0
        return math.acos(max(-1,min(1,(u[0]*w[0]+u[1]*w[1])/(lu*lw))))
    cand=[(dx,dy) for dx in (-1,0,1) for dy in (-1,0,1)]
    for i in range(n):
        # nodo al final del seg i; seg siguiente j
        j=(i+1)%n
        if i==n-1 and math.dist(nodos[-1],st)>0.01: continue
        op1,a1=segs[i]; op2,a2=segs[j]
        p=a1[-1]
        h1=a1[1] if op1=='curveTo' else (nodos[i])
        h2=a2[0] if op2=='curveTo' else a2[-1]
        if op1!='curveTo' and op2!='curveTo': continue
        u=(p[0]-h1[0],p[1]-h1[1]); w=(h2[0]-p[0],h2[1]-p[1])
        if math.hypot(*u)<1 or math.hypot(*w)<1 or math.degrees(ang(u,w))>3: continue
        rp=rs[i][1][-1]
        H1=rs[i][1][1] if op1=='curveTo' else (rs[i-1][1][-1] if i>0 else rst)
        H2=rs[j][1][0] if op2=='curveTo' else rs[j][1][-1]
        best=None
        for d1 in (cand if op1=='curveTo' else [(0,0)]):
            q1=(H1[0]+d1[0],H1[1]+d1[1])
            for d2 in (cand if op2=='curveTo' else [(0,0)]):
                q2=(H2[0]+d2[0],H2[1]+d2[1])
                e=ang((rp[0]-q1[0],rp[1]-q1[1]),(q2[0]-rp[0],q2[1]-rp[1]))+0.002*(abs(d1[0])+abs(d1[1])+abs(d2[0])+abs(d2[1]))
                if best is None or e<best[0]: best=(e,q1,q2)
        if op1=='curveTo': rs[i][1][1]=best[1]
        if op2=='curveTo': rs[j][1][0]=best[2]
    return rst,rs

CORTO=12
ABRIR=1.0
FACS=[1,0.8,0.6,0.45,0.3,0.15,0]
def plano(c,N=10):
    pts=[c['start']]
    for op,a in c['segs']:
        p0=pts[-1]
        if op=='curveTo':
            for i in range(1,N+1):
                t=i/N; pts.append(tuple((1-t)**3*p0[k]+3*(1-t)**2*t*a[0][k]+3*(1-t)*t*t*a[1][k]+t**3*a[2][k] for k in range(2)))
        else: pts.append(a[0])
    return pts
def gap_cont(cs):
    from shapely.geometry import Polygon
    ps=[Polygon(plano(c)) for c in cs]
    ps=[p for p in ps if p.area>1]
    if len(ps)<2: return None
    m=1e9
    for i in range(len(ps)):
        for j in range(i+1,len(ps)):
            if ps[i].exterior.intersects(ps[j].exterior): return -1
            m=min(m,ps[i].exterior.distance(ps[j].exterior))
    return m
def validos(cs):
    from shapely.geometry import Polygon
    return all(Polygon(plano(c)).is_valid for c in cs if len(plano(c))>3)
# convención de giro: contorno exterior grande de la O
o=contornos(RecordingPen() or None) if False else None
rp=RecordingPen(); gs['O'].draw(rp); cO=contornos(rp.value); big=max(cO,key=lambda c:abs(area(c)))
SIG=1 if area(big)>0 else -1   # n=(ty,-tx) es hacia afuera si exterior va antihorario
# grosor de asta de referencia (I) para el factor de los puntos
rp=RecordingPen(); gs['I'].draw(rp); bI=bbox(contornos(rp.value)[0]); astaI=bI[2]-bI[0]
K=(SX*astaI+2*D)/astaI
import json; info={'SIG':SIG,'astaI':astaI,'K':K,'puntos':{}}
for gn in f.getGlyphOrder():
    if gn=='.notdef': continue
    adv,lsb=hm[gn]
    rp=RecordingPen(); gs[gn].draw(rp); cs=contornos(rp.value)
    if not cs:
        hm[gn]=(round(adv*SX),0); top.CharStrings[gn]=None; 
        pen=T2CharStringPen(round(adv*SX),None); top.CharStrings[gn]=pen.getCharString(private=top.Private,globalSubrs=f['CFF '].cff.GlobalSubrs); continue
    import shapely; from shapely.geometry import Polygon
    orig_gap=gap_cont(cs); orig_ok=validos(cs)
    facc={}
    for fac in FACS:
        nuevos=[]
        bbs=[bbox(c) for c in cs]
        PUNT={'period','comma','colon','semicolon','ellipsis','periodcentered','bullet','dieresis','divide','acute','grave'}
        NO={'quotedbl','quotesingle','quotedblleft','quotedblright','quoteleft','quoteright','quotesinglbase','quotedblbase','trademark','registered','copyright','asterisk','degree','percent','perthousand'}
        sueltos=[k for k in range(len(cs)) if not any(i!=k and ((bbs[i][0]<=bbs[k][0] and bbs[i][1]<=bbs[k][1] and bbs[i][2]>=bbs[k][2] and bbs[i][3]>=bbs[k][3]) or (bbs[k][0]<=bbs[i][0] and bbs[k][1]<=bbs[i][1] and bbs[k][2]>=bbs[i][2] and bbs[k][3]>=bbs[i][3])) for i in range(len(cs)))]
        mayor=max(range(len(cs)),key=lambda k:abs(area(cs[k])))
        amax=abs(area(cs[mayor]))
        def es_redondo(k):
            c=cs[k]; b=bbs[k]; w=b[2]-b[0]; h=b[3]-b[1]
            return gn not in NO and k in sueltos and (abs(area(c))<0.67*amax or gn in PUNT) and max(w,h)<300 and 0.6<=w/max(h,1)<=1.45 and abs(area(c))>=0.45*w*h
        RD=[es_redondo(k) for k in range(len(cs))]
        # puntos lado a lado (diéresis): se escala también su separación por K
        centro={}
        idx=[k for k in range(len(cs)) if RD[k]]
        for k in idx:
            grupo=[q for q in idx if not (bbs[q][3]<bbs[k][1] or bbs[q][1]>bbs[k][3])]
            gx0=min(bbs[q][0] for q in grupo); gx1=max(bbs[q][2] for q in grupo)
            cx=(bbs[k][0]+bbs[k][2])/2
            if len(grupo)>1 and gx1-gx0<350:
                gx=(gx0+gx1)/2; centro[k]=(cx, gx*SX+D+(cx-gx)*K)
            else: centro[k]=(cx, cx*SX+D)
        # piezas separadas en x (comillas, «», ™): se abren D a cada lado para no perder el aire entre ellas
        top_=[k for k in range(len(cs)) if not RD[k] and not any(i!=k and bbs[i][0]<=bbs[k][0] and bbs[i][1]<=bbs[k][1] and bbs[i][2]>=bbs[k][2] and bbs[i][3]>=bbs[k][3] for i in range(len(cs)))]
        top_.sort(key=lambda k:bbs[k][0]); desp={k:0.0 for k in range(len(cs))}; extra=0.0
        if len(top_)>=2 and all(bbs[top_[r]][2]<bbs[top_[r+1]][0] for r in range(len(top_)-1)):
            nt=len(top_); extra=D*(nt-1)*ABRIR
            for r,kk in enumerate(top_):
                s_=D*(2*r-(nt-1))*ABRIR
                for q in range(len(cs)):
                    if q==kk or (not RD[q] and bbs[kk][0]<=bbs[q][0] and bbs[kk][2]>=bbs[q][2] and bbs[kk][1]<=bbs[q][1] and bbs[kk][3]>=bbs[q][3]): desp[q]=s_
            info.setdefault('abiertos',set()).add(gn)
        for k,c in enumerate(cs):
            b=bbs[k]; w=b[2]-b[0]; h=b[3]-b[1]
            redondo=RD[k]
            if redondo:
                cx,ncx=centro[k]
                if b[1]<=0: ay=b[1]
                elif b[1]>=690: ay=b[1]
                elif b[3]>=690: ay=b[3]
                else: ay=(b[1]+b[3])/2
                T=lambda p,cx=cx,ncx=ncx,ay=ay:(ncx+(p[0]-cx)*K, ay+(p[1]-ay)*K)
                nuevos.append({'start':T(c['start']),'segs':[(op,[T(p) for p in a]) for op,a in c['segs']]})
                info['puntos'].setdefault(gn,0); info['puntos'][gn]+=1
            else:
                Sx=lambda p:(p[0]*SX,p[1])
                cc={'start':Sx(c['start']),'segs':[(op,[Sx(p) for p in a]) for op,a in c['segs']]}
                if k not in facc:
                    facc[k]=0
                    okc=validos([c])
                    for fc in FACS:
                        t=engrosar(cc,D*fc,SIG)
                        t2={'start':(round(t['start'][0]+D),round(t['start'][1])),'segs':[(op,[(round(p[0]+D),round(p[1])) for p in a]) for op,a in t['segs']]}
                        orient_ok=(area(t)>0)==(area(cc)>0) and abs(area(t))>=0.35*abs(area(cc))
                        if (validos([t]) and validos([t2]) and orient_ok) or not okc:
                            facc[k]=fc if (fc==1 or not okc) else FACS[min(FACS.index(fc)+1,len(FACS)-1)]; break
                    if facc[k]<1: info.setdefault('contorno_reducido',{}).setdefault(gn,[]).append(facc[k])
                cc=engrosar(cc,D*fac*facc[k],SIG); 
                dd=D+desp[k]+extra; cc={'start':(cc['start'][0]+dd,cc['start'][1]),'segs':[(op,[(p[0]+dd,p[1]) for p in a]) for op,a in cc['segs']]}
                nuevos.append(cc)
        gp=gap_cont(nuevos)
        okgap = gp is None or orig_gap is None or (gp>=0 and gp>=min(0.6*orig_gap,orig_gap-4))
        import os
        if fac==1 and gn in os.environ.get('DBG','').split(','):
            from shapely.validation import explain_validity
            for c in nuevos:
                P=Polygon(plano(c)); print(gn, facc, explain_validity(P), len(plano(c)), file=sys.stderr)
        if fac==1 and not (okgap and (validos(nuevos) or not orig_ok)): info.setdefault('motivo',{})[gn]=(round(gp,1) if gp is not None else None, round(orig_gap,1) if orig_gap else None, validos(nuevos), orig_ok)
        if okgap and (validos(nuevos) or not orig_ok): break
    if fac<1: info.setdefault("reducidos",{})[gn]=fac
    nadv=round(adv*SX+2*D+2*extra)
    pen=T2CharStringPen(nadv,None)
    for c in nuevos:
        rst,rs=redondear(c)
        pen.moveTo(rst)
        for op,pts in rs:
            if op=='curveTo': pen.curveTo(*pts)
            else: pen.lineTo(*pts)
        pen.closePath()
    top.CharStrings[gn]=pen.getCharString(private=top.Private,globalSubrs=f['CFF '].cff.GlobalSubrs)
    xs=[p[0] for c in nuevos for s in c['segs'] for p in s[1]]+[c['start'][0] for c in nuevos]
    hm[gn]=(nadv,round(min(xs)))
# kerning * SX
for l in f['GPOS'].table.LookupList.Lookup:
    for st in l.SubTable:
        for ps in st.PairSet:
            for r in ps.PairValueRecord:
                for vr in (r.Value1,r.Value2):
                    if vr is not None and hasattr(vr,'XAdvance'): vr.XAdvance=round(vr.XAdvance*SX)
f.save(oo); info['abiertos']=sorted(info.get('abiertos',[])); print(json.dumps({k:info.get(k) for k in ('reducidos','motivo','contorno_reducido','abiertos')}))
