import re, json, math
import numpy as np
GUIDES={'techo':700.0,'azul_sup':529.33,'x':465.33,'centro':348.0,'tercio1':230.67,'azul_inf':166.67,'base':0.0,'piso':-4.0,'desc':-238.67,'x_os':473.33,'piso_os':-12.0}
def parse(d):
    toks=re.findall(r'[MLCZHVQmlcz]|-?\d+(?:\.\d+)?(?:e-?\d+)?',d)
    cs=[];cur=None;i=0;cmd=None;pt=None
    while i<len(toks):
        t=toks[i]
        if t in 'MLCZHVQ': cmd=t;i+=1
        if cmd=='M':
            pt=(float(toks[i]),float(toks[i+1]));i+=2;cur={'start':pt,'segs':[]};cs.append(cur);cmd='L'
        elif cmd=='L':
            p=(float(toks[i]),float(toks[i+1]));i+=2;cur['segs'].append(('L',pt,p));pt=p
        elif cmd=='C':
            v=[float(x) for x in toks[i:i+6]];i+=6
            p1,p2,p3=(v[0],v[1]),(v[2],v[3]),(v[4],v[5]);cur['segs'].append(('C',pt,p1,p2,p3));pt=p3
        elif cmd=='H':
            p=(float(toks[i]),pt[1]);i+=1;cur['segs'].append(('L',pt,p));pt=p
        elif cmd=='V':
            p=(pt[0],float(toks[i]));i+=1;cur['segs'].append(('L',pt,p));pt=p
        elif cmd=='Q':
            v=[float(x) for x in toks[i:i+4]];i+=4
            q1=(v[0],v[1]);q2=(v[2],v[3])
            p1=(pt[0]+2/3*(q1[0]-pt[0]),pt[1]+2/3*(q1[1]-pt[1]));p2=(q2[0]+2/3*(q1[0]-q2[0]),q2[1]+2/3*(q1[1]-q2[1]))
            cur['segs'].append(('C',pt,p1,p2,q2));pt=q2
        elif cmd=='Z':
            if pt!=cur['start']: cur['segs'].append(('L',pt,cur['start']))
            pt=cur['start'];cmd=None
    return cs
def tod(cs):
    out=[]
    for c in cs:
        out.append('M%s %s'%tuple(map(fmt,c['start'])))
        for s in c['segs']:
            if s[0]=='C': out.append('C'+' '.join(fmt(v) for p in s[2:] for v in p))
            else: out.append('L%s %s'%tuple(map(fmt,s[2])))
        out.append('Z')
    return ''.join(out)
def fmt(v):
    s=('%.4f'%v).rstrip('0').rstrip('.'); return s if s not in('-0','') else '0'
def bez(s,t):
    _,p0,p1,p2,p3=s;u=1-t
    return tuple(u**3*p0[k]+3*u*u*t*p1[k]+3*u*t*t*p2[k]+t**3*p3[k] for k in (0,1))
def curv_end(s,end):
    # curvatura con signo en t=0 (end=0) o t=1 (end=1)
    _,p0,p1,p2,p3=s
    if end==0: a,b,c=p0,p1,p2
    else: a,b,c=p3,p2,p1
    d1=(b[0]-a[0],b[1]-a[1]); d2=(c[0]-2*b[0]+a[0],c[1]-2*b[1]+a[1])
    n=math.hypot(*d1)
    if n<1e-9: return float('nan')
    k=(2/3)*(d1[0]*d2[1]-d1[1]*d2[0])/n**3
    return k if end==0 else -k
def tang(s,end):
    _,p0,p1,p2,p3=s
    if end==0: v=(p1[0]-p0[0],p1[1]-p0[1])
    else: v=(p3[0]-p2[0],p3[1]-p2[1])
    return math.atan2(v[1],v[0])
def flatten(cs,n=24):
    polys=[]
    for c in cs:
        P=[c['start']]
        for s in c['segs']:
            if s[0]=='C': P+=[bez(s,t) for t in np.linspace(1/n,1,n)]
            else: P.append(s[2])
        polys.append(P)
    return polys
