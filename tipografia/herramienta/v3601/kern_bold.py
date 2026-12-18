import sys,json,time; sys.path.insert(0,'/tmp/r36'); sys.path.insert(0,'/tmp/r34w/h')
from kern36 import *
OLD=Motor('/home/claude/prenzao-marca/tipografia/fuentes/Prenzao-Bold.otf'); NEW=Motor(sys.argv[1])
K0=kerns(OLD.F.f); go=[g for g in NEW.F.f.getGlyphOrder() if g not in('.notdef','space') and NEW.extent(g)]
camb={g for g in go if not iguales(OLD.F.f,NEW.F.f,g)}
print('glifos cambiados o nuevos',len(camb),sorted(camb))
def an(g): return g if g in OLD.F.f.getGlyphOrder() and g not in ANALOGO else ANALOGO.get(g)
res={}; t=time.time(); log=[]
for A in go:
    for B in go:
        if A not in camb and B not in camb:
            v=K0.get((A,B),0)
            if v: res[(A,B)]=v
            continue
        a,b=an(A),an(B)
        minimo=MIN_D
        if a is None or b is None: base=0; d=0
        else:
            dold=OLD.blanco(a,b,K0.get((a,b),0))[1]
            if np.isfinite(dold): minimo=min(MIN_D,dold)
            base=K0.get((a,b),0); bd=NEW.banda(A,B)
            d=NEW.crudo(A,B,bd)-OLD.crudo(a,b,bd)
        k=redondo(base+d) if (base or abs(d)>=0.1) else 0
        k,nota=chequeo(NEW,A,B,k,minimo)
        if k: res[(A,B)]=k
        if k!=K0.get((A,B),0) or nota: log.append(dict(par=[A,B],analogo=[a,b],aprobado=K0.get((A,B)),base=base,delta=round(d,1),kern=k,nota=nota))
print('pares',len(res),'cambios',len(log),'%.0fs'%(time.time()-t))
json.dump({'pares':[[a,b,v] for (a,b),v in res.items()],'cambios':log},open(sys.argv[2],'w'),ensure_ascii=False)
