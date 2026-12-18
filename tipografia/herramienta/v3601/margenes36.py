import sys,json,numpy as np
sys.path.insert(0,'/tmp/r34w/h')
from ibo import Fuente,lado
B=Fuente('/tmp/v3600.n2HD/Prenzao-Bold.otf'); R=Fuente('/tmp/v3600.n2HD/Prenzao-Regular.otf')
DELTA=21
NUEVOS=['minus','multiply','bullet','brokenbar','plusminus','notequal','lessequal','greaterequal','logicalnot','fraction','onesuperior','twosuperior','threesuperior','onequarter','onehalf','threequarters','perthousand','yen','sterling','section','paragraph','dagger','daggerdbl']
# signos rehechos o corregidos por la v3.600 también
REHECHOS=['numbersign','cent','hyphen','plus','divide','equal','percent','less','greater']
def tinta_y(F,g):
    ys,izq,_,_=F.perfil(g); v=ys[np.isfinite(izq)]; return v.min(),v.max()+1
res={}
for g in NUEVOS+REHECHOS:
    bdB=tinta_y(B,g); bdR=tinta_y(R,g); lr=[];cur=[]
    for s in ('izq','der'):
        obj=lado(B,g,s,bdB)[0]+DELTA; Sa,m,_=lado(R,g,s,bdR)
        lr.append(m+(obj-Sa)); cur.append(m)
    res[g]=dict(actual=[round(x) for x in cur],ley=[round(x,1) for x in lr],adv=R.adv(g))
for g,v in res.items(): print(g,v)
json.dump(res,open('/tmp/r36/margenes_ley.json','w'))
