"""Kerning de la Regular v3.401: kerning aprobado de la Bold + (IBO Regular − IBO Bold). Método IBO de la Bold (kerning.py), extendido a mayúscula+mayúscula y a punto/coma.
Cada par se mide fila por fila en su banda: x (0..465.33) si hay minúscula, techo (0..700) si son dos mayúsculas,
tercio bajo (−12..230.67) con punto y coma. El blanco del par tiene que igualar al de su par de referencia
(nn no on oo / HH HO OH OO / H. O. n. o.) más lo que cada lado pide por su forma. Kern redondeado a 5, si pasa de 10;
tope −150..+50; nunca menos de 30 u de tinta a tinta en toda la altura (tildes incluidas).
Uso: python3 -I kern_reg.py REG_OTF SALIDA_JSON SALIDA_FEA"""
import sys,json,numpy as np
sys.path.insert(0,'/tmp/r34w/h')
from ibo import Fuente,lado,PROF,X,CAP
SOMBRA=0.5; MIN_D=30
LC=list('abcdefghijklmnopqrstuvwxyz')+['ñ','á','é','í','ó','ú','ü']
UC=list('ABCDEFGHIJKLMNOPQRSTUVWXYZ')+['Ñ','Á','É','Í','Ó','Ú','Ü']
PUN=['.',',']
def motor(ruta):
    F=Fuente(ruta); cache={}
    def banda(A,B):
        if A in PUN or B in PUN: return (-12,230.67)
        if A in UC and B in UC: return (0,CAP)
        return (0,X)
    def efectivo(ch,bd):
        key=(ch,bd)
        if key in cache: return cache[key]
        g=F.g(ch); ys,izq,der,_=F.perfil(g); adv=F.adv(g)
        sel=(ys>=bd[0])&(ys<bd[1]); arr=ys>=bd[1]
        d=der[sel].copy(); i=izq[sel].copy()
        if bd[1]<CAP:   # sombra de lo que cuelga encima de la banda (barra de T, brazos de V, gancho de f)
            if np.isfinite(der[arr&(ys<=CAP)]).any():
                R=np.nanmax(der[arr&(ys<=CAP)]); m=np.isfinite(d)&(R>d); d[m]=d[m]+SOMBRA*(R-d[m])
            if np.isfinite(izq[arr&(ys<=CAP)]).any():
                L=np.nanmin(izq[arr&(ys<=CAP)]); m=np.isfinite(i)&(L<i); i[m]=i[m]-SOMBRA*(i[m]-L)
        cache[key]=(adv,i,d,izq,der); return cache[key]
    def blanco(A,B,k=0,bd=None):
        bd=bd or banda(A,B)
        advA,_,dA,_,derA=efectivo(A,bd); _,iB,_,izqB,_=efectivo(B,bd)
        raw=(advA-dA)+iB+k
        dmin_b=np.nanmin(raw) if np.isfinite(raw).any() else 2*PROF
        gap=np.where(np.isfinite(raw),np.minimum(raw,dmin_b+2*PROF),dmin_b+2*PROF)
        real=(advA-derA)+izqB+k
        return gap.mean(),(np.nanmin(real) if np.isfinite(real).any() else np.inf)
    cS={}
    def S(ch,lad,bd=None):
        bd=bd or ((0,CAP) if ch in UC else (0,X))
        if (ch,lad,bd) not in cS: cS[(ch,lad,bd)]=lado(F,ch,lad,bd)
        return cS[(ch,lad,bd)]
    def ref(ch,lad,bd=None):
        if ch in PUN: return ch
        h=S(ch,lad,bd)[2]
        if ch in UC: return 'H' if h<20 else 'O'
        return 'n' if h<20 else 'o'
    def meta(A,B):
        bd=banda(A,B); bs=bd if (A in PUN or B in PUN) else None
        rA=ref(A,'der',bs); rB=ref(B,'izq',bs)
        E=blanco(rA,rB,bd=bd)[0]
        if A not in PUN: E+=S(A,'der',bs)[0]-S(rA,'der',bs)[0]
        if B not in PUN: E+=S(B,'izq',bs)[0]-S(rB,'izq',bs)[0]
        return E,rA+rB
    def crudo(A,B):
        E,r=meta(A,B); lo,hi=-300.0,200.0
        for _ in range(40):
            m=(lo+hi)/2
            if blanco(A,B,m)[0]<E: lo=m
            else: hi=m
        return (lo+hi)/2,E,r

    return F,crudo,blanco
FR,crudoR,blancoR=motor(sys.argv[1]); FB,crudoB,_=motor('/home/claude/prenzao-marca/tipografia/fuentes/Prenzao-Bold.otf')
sys.path.insert(0,'/tmp/r34w/h'); from texto import kerns
KB=kerns(FB.f); cmB=FB.cmap
def resolver(A,B):
    kR,E,r=crudoR(A,B); kBi,_,_=crudoB(A,B); kBa=KB.get((cmB[ord(A)],cmB[ord(B)]),0)
    k=kBa+(kR-kBi)      # el kerning aprobado de la Bold + lo que cambia por el peso
    b0,d0=blancoR(A,B); nota=''; kr=int(5*round(k/5))
    if abs(kr)<10: kr=0
    if kr<-150: kr=-150; nota='tope -150'
    if kr>50: kr=50; nota='tope +50'
    while blancoR(A,B,kr)[1]<MIN_D: kr+=5; nota='limitado por choque'
    b1,d1=blancoR(A,B,kr)
    return dict(par=A+B,ref=r,meta=round(E,1),bold=kBa,ibo_bold=round(kBi,1),ibo_reg=round(kR,1),antes=round(b0,1),r0=round(b0/E,3),kern=kr,despues=round(b1,1),r1=round(b1/E,3),dmin0=round(d0),dmin1=round(d1),nota=nota)
F=FR
pares=[(a,b) for a in UC for b in UC+LC]+[(a,b) for a in LC for b in LC]+[(a,p) for a in UC+LC for p in PUN]
res=[resolver(a,b) for a,b in pares]
json.dump(res,open(sys.argv[2],'w'),ensure_ascii=False,indent=0)
cm=F.cmap; kk=[(cm[ord(r['par'][0])],cm[ord(r['par'][1])],r['kern']) for r in res if r['kern']]
open(sys.argv[3],'w').write('languagesystem DFLT dflt;\nlanguagesystem latn dflt;\nfeature kern {\n'+''.join(f'  pos {a} {b} {v};\n' for a,b,v in kk)+'} kern;\n')
fuera0=sum(abs(r['r0']-1)>0.08 for r in res); fuera1=sum(abs(r['r1']-1)>0.08 for r in res)
print('pares',len(res),'con kern',len(kk),'fuera de ±8 % antes',fuera0,'después',fuera1)
for p in ['AV','AT','LT','TA','PA','VA','To','Ta','Te','Vo','Ya','ry','F.','T.','V.','P,','r.','y.','LV','AY','Av','fo','ko','OA','AO']:
    r=next((x for x in res if x['par']==p),None); print(p,r['kern'] if r else '-',r['nota'] if r else '')
