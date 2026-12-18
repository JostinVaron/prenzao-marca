"""Kerning Prenzao Sans v3.601 (IBO por diferencias, igual que Display v3.601):
K_estilo(A,B) = K_v2.100(par análogo) + IBO_estilo(A,B) − IBO_v2.100(par análogo).
Banda de x = 500 (altura x de la Sans). Cifras tabulares sin kerning (como en la v2.100).
Solo se kernean pares entre letras y puntuación de texto (signos matemáticos, monedas, cifras, fracciones, *, %, # y similares no llevan kerning: la Sans es de texto y precios, y la v2.100 tenía pares de -140 a -150 en signos que hacían chocar letras).
Italic y Bold Italic son Regular y Bold inclinadas 10° con los mismos avances; inclinar mueve igual las dos letras en cada fila, así que el blanco fila por fila es idéntico y llevan el kerning de su recta.
Redondeo a 5, cero si |k|<10, tope −150..+50; tinta a tinta nunca por debajo de min(30, lo que ya tenía el par v2.100) ni de 12 u."""
import sys,json,time; sys.path.insert(0,'/tmp/r36'); sys.path.insert(0,'/tmp/r34w/h')
import ibo, kern36
for m in (ibo,kern36): m.X=500.0; m.PROF=75.0
from kern36 import Motor,ANALOGO,redondo,np
from texto import kerns
class MotorSans(Motor):
    def banda(s,A,B):
        bd=Motor.banda(s,A,B)
        return (-12.0,248.0) if bd==(-12.0,230.67) else bd
def chequeo(M,A,B,k,minimo):
    nota=''
    while M.blanco(A,B,k)[1]<minimo-0.5: k+=5; nota='abierto por choque'
    return k,nota
OLD=MotorSans('/home/claude/prenzao-marca/tipografia/historico/fuentes_v2.201/PrenzaoSans-Regular.otf'); NEW=MotorSans(sys.argv[1])
K0=kerns(OLD.F.f); og=set(OLD.F.f.getGlyphOrder())
DIG={'zero','one','two','three','four','five','six','seven','eight','nine'}
import unicodedata
PUNT={'period','comma','colon','semicolon','exclam','exclamdown','question','questiondown','quotesingle','quotedbl','quoteright','quoteleft','quotedblright','quotedblleft','hyphen','endash','emdash','slash','backslash','parenleft','parenright','bracketleft','bracketright','braceleft','braceright','guillemotleft','guillemotright','guilsinglleft','guilsinglright','ellipsis','periodcentered','ampersand'}
inv={g:u for u,g in NEW.F.cmap.items()}
def dominio(g): return g in PUNT or g=='dotlessi' or (g in inv and unicodedata.category(chr(inv[g])) in ('Lu','Ll'))
go=[g for g in NEW.F.f.getGlyphOrder() if dominio(g) and NEW.extent(g)]
fuera=[(a,b) for (a,b) in K0 if not (dominio(a) and dominio(b))]
print('pares v2.100 fuera del dominio (se quitan):',len(fuera),flush=True)
def an(g): return g if g in og and g not in ANALOGO else (ANALOGO.get(g) if ANALOGO.get(g) in og else None)
res={}; log=[]; t=time.time(); oc={}
for A in go:
    for B in go:
        a,b=an(A),an(B)
        minimo=30.0
        if a is None or b is None: base=0; d=0.0
        else:
            base=K0.get((a,b),0)
            dold=OLD.blanco(a,b,base)[1]
            if np.isfinite(dold): minimo=min(30.0,dold)
            bd=NEW.banda(A,B)
            if (a,b,bd) not in oc: oc[(a,b,bd)]=OLD.crudo(a,b,bd)
            d=NEW.crudo(A,B,bd)-oc[(a,b,bd)]
        minimo=max(minimo,12.0)
        k=redondo(base+d) if (base or abs(d)>=0.1) else 0
        k,nota=chequeo(NEW,A,B,k,minimo)
        if k: res[(A,B)]=k
        if nota or (a and b and k!=K0.get((a,b),0)): log.append(dict(par=[A,B],analogo=[a,b],v2100=K0.get((a,b)),delta=round(d,1),kern=k,nota=nota))
print(sys.argv[1].split('/')[-1],'pares',len(res),'cambios',len(log),'abiertos por choque',sum(1 for l in log if l['nota']),'%.0fs'%(time.time()-t),flush=True)
json.dump({'pares':[[a,b,v] for (a,b),v in res.items()],'cambios':log},open(sys.argv[2],'w'),ensure_ascii=False)
