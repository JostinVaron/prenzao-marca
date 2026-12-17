"""Espaciado de la Regular con el ritmo de la Bold v2.201.
Para cada lado de cada glifo se mide el blanco visible S (margen mínimo + profundidad 15 % de x, como el IBO).
Objetivo: S_reg = S_bold + Δ (como al interpolar pesos, el blanco crece lo que se adelgaza el trazo). Δ sale de la H de la v3.400 (su H ya respeta el ritmo de la H Bold) y se usa uno solo
para mayúsculas, cifras y signos; las minúsculas usan r_min (argumento) para poder comparar.
Uso: python3 -I espaciar_reg.py REG_OTF GLIFOS_JSON r_min SALIDA_JSON"""
import sys,json,numpy as np
sys.path.insert(0,'/tmp/r34w/h')
from ibo import Fuente,lado,CAP,X
B=Fuente('/home/claude/prenzao-marca/tipografia/fuentes/Prenzao-Bold.otf'); Rg=Fuente(sys.argv[1])
G=json.load(open(sys.argv[2])); rmin=sys.argv[3]; out=sys.argv[4]
inv={v:k for k,v in Rg.cmap.items()}
def S(F,g,s,banda): return lado(F,g,s,banda)[0]
def margen(F,g,s,banda): return lado(F,g,s,banda)[1]
SH=lambda F:np.mean([S(F,'H',s,(0,CAP)) for s in ('izq','der')])
rUC=SH(Rg)-SH(B)   # ahora es una suma: cada blanco de la Bold + Δ
Sn=lambda F:np.mean([S(F,'n',s,(0,X)) for s in ('izq','der')])
rLC=Sn(Rg)-Sn(B) if rmin=='v3400' else (rUC if rmin=='uno' else float(rmin))
print('Δ mayúsculas %.1f  Δ minúsculas %.1f'%(rUC,rLC))
BASES={}
for g in G:
    for suf in ('acute','dieresis'):
        if g.endswith(suf) and len(g)>len(suf): BASES[g]=g[:-len(suf)]
BASES['iacute']='dotlessi'
M={}
def tinta_y(F,g):
    ys,izq,_,_=F.perfil(g); v=ys[np.isfinite(izq)]; return v.min(),v.max()+1
for g in G:
    if g in BASES or g in('space','.notdef') or not G[g]['cs']: continue
    u=inv.get(g); ch=chr(u) if u else ''
    if ch.isalpha() and ch.isupper(): banda,r=(0,CAP),rUC
    elif ch.isdigit(): banda,r=(0,CAP),rUC
    elif ch.isalpha() or g=='dotlessi': banda,r=(0,X),rLC
    else:
        y0,y1=tinta_y(Rg,g); banda,r=(y0,y1),rLC
    lr=[]
    for s in ('izq','der'):
        bb=banda if not (banda[0]>=0 and banda[1]<=CAP and g in B.hm.metrics and not (ch.isalnum() or g=='dotlessi')) else tinta_y(B,g)
        obj=S(B,g,s,bb)+r; act=S(Rg,g,s,banda); m=margen(Rg,g,s,banda)
        lr.append(m+(obj-act))
    M[g]=lr
# reglas de familia (las mismas piezas, el mismo blanco)
def prom(*pares):
    v=np.mean([M[g][i] for g,i in pares])
    for g,i in pares: M[g][i]=v
for g in 'AHIMNOTUVWXYovwxzilo':
    if g in M and abs(B.hm[g][0]-0)>0:
        _,lb,_=lado(B,g,'izq',(0,CAP if g.isupper() else X)); _,rb,_=lado(B,g,'der',(0,CAP if g.isupper() else X))
        if abs(lb-rb)<=3: prom((g,0),(g,1))
prom(('b',1),('d',0),('p',1),('q',0))        # panza de b = d = p = q
prom(('b',0),('p',0),('h',0),('n',0),('m',0),('r',0))  # palo izquierdo
prom(('d',1),('q',1))                        # palo derecho de d y q
prom(('n',1),('u',0)); prom(('n',0),('u',1)) # u es la n girada 180°
prom(('M',0),('W',1)); prom(('M',1),('W',0)) # W es la M girada 180°
M['ntilde']=list(M['n']); M['Ntilde']=list(M['N'])
M={g:[int(round(a)),int(round(b))] for g,(a,b) in M.items()}
# acentuadas: mismo avance y misma posición que su base
def caja(cs):
    xs=[p[0] for c in cs for s in c for p in s]; return min(xs),max(xs)   # aproximada a nodos; la base manda
from fontTools.pens.boundsPen import BoundsPen
def bx(cs):
    bp=BoundsPen(None)
    for c in cs:
        bp.moveTo(c[0][0]);[bp.curveTo(*s[1:]) for s in c]; bp.closePath()
    return bp.bounds[0],bp.bounds[2]
for g,b in BASES.items():
    x0b,x1b=bx(G[b]['cs']); x0,x1=bx(G[g]['cs']); l,r=M[b]
    M[g]=[l+(x0-x0b),r+(x1b-x1)]
# tildes sueltas: blanco igual al de la o a cada lado medido en la gota
for g in ('acute','grave','dieresis'): M[g]=[M['o'][0],M['o'][0]]
xn0,xn1=bx(G['n']['cs']); adv_n=M['n'][0]+(xn1-xn0)+M['n'][1]
M['space']=[0,int(round(B.hm['space'][0]*adv_n/B.hm['n'][0]))]  # el espacio guarda su proporción con la n de la Bold
json.dump(M,open(out,'w'),indent=0)
for g in ['H','O','n','o','A','V','period','comma','zero','one','hyphen','space']: print(g,M.get(g))
