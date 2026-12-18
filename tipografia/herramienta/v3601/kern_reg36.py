import sys,json,time; sys.path.insert(0,'/tmp/r36'); sys.path.insert(0,'/tmp/r34w/h')
from kern36 import *
BO_old=Motor('/home/claude/prenzao-marca/tipografia/fuentes/Prenzao-Bold.otf'); BO=Motor(sys.argv[1])
RE_old=Motor('/tmp/r34w/out/Prenzao-Regular-v3401.otf'); RE=Motor(sys.argv[2])
KB={(a,b):v for a,b,v in json.load(open(sys.argv[3]))['pares']}
K0=kerns(BO_old.F.f); KR0=kerns(RE_old.F.f)
go=[g for g in RE.F.f.getGlyphOrder() if g not in('.notdef','space') and RE.extent(g)]
camb={g for g in go if not iguales(RE_old.F.f,RE.F.f,g)}
print('Regular: glifos cambiados o nuevos',len(camb))
old_go=set(RE_old.F.f.getGlyphOrder())
def an(g): return g if g in old_go and g not in ANALOGO else ANALOGO.get(g)
def dom(A,B):
    a,b=RE.cat[A],RE.cat[B]
    return (a=='UC' and b in('UC','LC')) or (a=='LC' and b=='LC') or (a in('UC','LC') and B in('period','comma'))
res={}; info=[]; t=time.time()
for A in go:
    for B in go:
        kb=KB.get((A,B),0); bd=RE.banda(A,B)
        if dom(A,B):
            a,b=an(A),an(B)
            if A not in camb and B not in camb and kb==K0.get((A,B),0):
                k=KR0.get((A,B),0); modo='aprobado'
            else:
                d=(kb-K0.get((a,b),0))+(RE.crudo(A,B,bd)-RE_old.crudo(a,b,bd))-(BO.crudo(A,B,bd)-BO_old.crudo(a,b,bd))
                k=redondo(KR0.get((a,b),0)+d); modo='aprobado+cambio'
        else:
            d=RE.crudo(A,B,bd)-BO.crudo(A,B,bd); k=redondo(kb+d); modo='bold+peso'
        db=BO.blanco(A,B,kb)[1]; minimo=min(MIN_D,db) if np.isfinite(db) else MIN_D
        k,nota=chequeo(RE,A,B,k,minimo)
        if k: res[(A,B)]=k
        b1=RE.blanco(A,B,k)
        info.append(dict(par=[A,B],modo=modo,bold=kb,antes=KR0.get((A,B)),kern=k,dmin=round(float(b1[1]),1) if np.isfinite(b1[1]) else None,nota=nota))
print('pares',len(res),'%.0fs'%(time.time()-t))
json.dump({'pares':[[a,b,v] for (a,b),v in res.items()],'info':info},open(sys.argv[4],'w'),ensure_ascii=False)
