"""Kerning v3.600 (método IBO por diferencias, el mismo de la Regular v3.401):
  Bold:    K = K_aprobado_v2.201(par análogo) + IBO_v3.600(par) − IBO_v2.201(par análogo)   [solo si el par toca un glifo cambiado o nuevo; si no, queda el aprobado tal cual]
  Regular: K = K_Bold_v3.600(par) + IBO_Regular(par) − IBO_Bold(par)
IBO de un par = kern que iguala su blanco medio (fila por fila, cada lado limitado a margen mínimo + 15 % de x) al de su par de referencia (HH HO OO / nn no oo / H. o.).
Kern redondeado a 5, cero si |k|<10, tope −150..+50 en los calculados, y nunca menos de 30 u de tinta a tinta en toda la altura (tildes incluidas)."""
import sys,json,unicodedata,numpy as np
sys.path.insert(0,'/tmp/r34w/h')
from ibo import Fuente,PROF,X,CAP
from texto import kerns
SOMBRA=0.5; MIN_D=30
PUNB={'period','comma','ellipsis'}
ANALOGO={'minus':'hyphen','multiply':'plus','plusminus':'plus','notequal':'equal','lessequal':'less','greaterequal':'greater',
 'logicalnot':'hyphen','fraction':'slash','onesuperior':'quotedbl','twosuperior':'quotedbl','threesuperior':'quotedbl',
 'onequarter':'percent','onehalf':'percent','threequarters':'percent','perthousand':'percent','sterling':'dollar','yen':'dollar',
 'section':'dollar','bullet':'periodcentered','brokenbar':'bar','Ccedilla':'C','ccedilla':'c'}
for b in 'AEIOU':
    for s in ('grave','circumflex','dieresis','tilde'): ANALOGO[b+s]=b+'acute'; ANALOGO[b.lower()+s]=b.lower()+'acute'
class Motor:
    def __init__(s,ruta):
        s.F=Fuente(ruta); s.cat={}; s.cache={}; s.ext={}
        inv={}
        for u,g in s.F.cmap.items(): inv.setdefault(g,u)
        for g in s.F.f.getGlyphOrder():
            u=inv.get(g); c=unicodedata.category(chr(u)) if u else ''
            s.cat[g]='UC' if c=='Lu' else 'LC' if (c=='Ll' or g=='dotlessi') else 'DIG' if c=='Nd' else 'PUN' if g in PUNB else 'SYM'
    def extent(s,g):
        if g not in s.ext:
            ys,izq,_,_=s.F.perfil(g); v=ys[np.isfinite(izq)]; s.ext[g]=(float(v.min()),float(v.max()+1)) if len(v) else None
        return s.ext[g]
    def banda(s,A,B):
        cA,cB=s.cat[A],s.cat[B]
        if 'PUN' in (cA,cB): return (-12.0,230.67)
        if cA in('UC','DIG') and cB in('UC','DIG'): return (0.0,CAP)
        if cA in('UC','DIG','LC') and cB in('UC','DIG','LC'): return (0.0,X)
        ea,eb=s.extent(A),s.extent(B)
        lo,hi=max(ea[0],eb[0]),min(ea[1],eb[1])
        if hi-lo<40: lo,hi=min(ea[0],eb[0]),max(ea[1],eb[1])
        return (round(lo),round(hi))
    def efectivo(s,g,bd):
        key=(g,bd)
        if key in s.cache: return s.cache[key]
        ys,izq,der,_=s.F.perfil(g); adv=s.F.adv(g)
        sel=(ys>=bd[0])&(ys<bd[1]); arr=ys>=bd[1]
        d=der[sel].copy(); i=izq[sel].copy()
        if bd[1]<CAP:
            top=arr&(ys<=CAP)
            if np.isfinite(der[top]).any():
                R=np.nanmax(der[top]); m=np.isfinite(d)&(R>d); d[m]=d[m]+SOMBRA*(R-d[m])
            if np.isfinite(izq[top]).any():
                L=np.nanmin(izq[top]); m=np.isfinite(i)&(L<i); i[m]=i[m]-SOMBRA*(i[m]-L)
        s.cache[key]=(adv,i,d,izq,der); return s.cache[key]
    def blanco(s,A,B,k=0,bd=None):
        bd=bd or s.banda(A,B)
        advA,_,dA,_,derA=s.efectivo(A,bd); _,iB,_,izqB,_=s.efectivo(B,bd)
        raw=(advA-dA)+iB+k
        dmin_b=np.nanmin(raw) if np.isfinite(raw).any() else 2*PROF
        gap=np.where(np.isfinite(raw),np.minimum(raw,dmin_b+2*PROF),dmin_b+2*PROF)
        real=(advA-derA)+izqB+k
        return gap.mean(),(np.nanmin(real) if np.isfinite(real).any() else np.inf)
    def lado(s,g,lad,bd):
        adv,i,d,_,_=s.efectivo(g,bd); w=i if lad=='izq' else adv-d
        if not np.isfinite(w).any(): return PROF,0
        m=np.nanmin(w); wc=np.where(np.isfinite(w),np.minimum(w,m+PROF),m+PROF); return wc.mean(),(wc-m).mean()
    def ref(s,g,lad,bd):
        if s.cat[g]=='PUN': return g
        h=s.lado(g,lad,bd)[1]; alto=bd[1]>X+60
        return ('H' if h<20 else 'O') if alto else ('n' if h<20 else 'o')
    def crudo(s,A,B,bd=None):
        bd=bd or s.banda(A,B)
        rA=s.ref(A,'der',bd); rB=s.ref(B,'izq',bd)
        E=s.blanco(rA,rB,bd=bd)[0]+(s.lado(A,'der',bd)[0]-s.lado(rA,'der',bd)[0])+(s.lado(B,'izq',bd)[0]-s.lado(rB,'izq',bd)[0])
        lo,hi=-300.0,200.0
        for _ in range(30):
            m=(lo+hi)/2
            if s.blanco(A,B,m,bd)[0]<E: lo=m
            else: hi=m
        return (lo+hi)/2
def redondo(k):
    kr=int(5*round(k/5))
    if abs(kr)<10: kr=0
    return max(-150,min(50,kr))
def chequeo(M,A,B,k,minimo=MIN_D):
    nota=''
    while M.blanco(A,B,k)[1]<minimo-0.5: k+=5; nota='abierto por choque'
    return k,nota
def iguales(f0,f1,g):
    from fontTools.pens.recordingPen import DecomposingRecordingPen
    if g not in f0.getGlyphOrder(): return False
    def pts(f):
        p=DecomposingRecordingPen(f.getGlyphSet()); f.getGlyphSet()[g].draw(p)
        return sorted((round(x),round(y)) for op,a in p.value for (x,y) in a)
    return pts(f0)==pts(f1) and f0['hmtx'][g][0]==f1['hmtx'][g][0]
