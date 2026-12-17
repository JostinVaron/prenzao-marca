import sys;sys.path.insert(0,'/home/claude/reg2')
from opciones import K,contornos,area,bbox,fuente,MAY,MIN,MAYP
from gotaC import gotaC
def rec(cx,cy,segs,sentido):
    r=[('moveTo',((cx+segs[0][0][0],cy+segs[0][0][1]),))]
    for s in segs:r.append(('curveTo',tuple((cx+x,cy+y) for x,y in s[1:])))
    r.append(('closePath',()))
    if (area(r)>0)!=(sentido>0):
        r=[('moveTo',((cx+segs[0][0][0],cy+segs[0][0][1]),))]
        for s in reversed(segs):r.append(('curveTo',tuple((cx+x,cy+y) for x,y in (s[2],s[1],s[0]))))
        r.append(('closePath',()))
    return r
def variante(k,peq=None,tam=None):
    G={}
    for g,v in K['glyphs'].items():
        cs=contornos(v['d'])
        if len(cs)>1 and (g in MAY or g in MIN or (g in MAYP and peq)):
            n=[cs[0]]
            for c in cs[1:]:
                x0,x1,y0,y1=bbox(c);cx,cy=(x0+x1)/2,(y0+y1)/2;W,H=x1-x0,y1-y0
                cual='min' if g in MIN else 'may'
                if g in MAYP and peq: W,H=peq; cual='min'
                if tam and cual in tam and g not in MAYP: W,H=tam[cual]
                n.append(rec(cx,cy,gotaC(W,H,k),area(c)))
            G[g]=n
        else:G[g]=cs
    return G
if __name__=='__main__':
    fuente(variante(1.0),'RB_k1.otf')
    fuente(variante(2.0),'RB_k2.otf')
    fuente(variante(1.0,peq=(136,192.4)),'RB_k1_peq.otf')
    fuente(variante(2.0,peq=(136,192.4)),'RB_k2_peq.otf')
    print('ok')
    fuente(variante(0.5),'RB_k05.otf')
    fuente(variante(0.5,peq=(136,192.4)),'RB_k05_peq.otf')
