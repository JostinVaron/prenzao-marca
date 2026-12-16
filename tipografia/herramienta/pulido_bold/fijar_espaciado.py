"""Convierte la propuesta de la ley en cambios enteros de margen, con estas reglas:
- solo se mueve un lado si |Δ| >= 4 u (por debajo es ruido de la ley, desvío típico 2.4 u)
- letras simétricas (o c s v w x z n u m i) reciben el mismo cambio a los dos lados (promedio)
- familias que comparten pieza reciben el mismo cambio: panza de b=d=p=q, entrada de a=g=d=q (lado de la panza)
"""
import sys,json,numpy as np
from ibo import Fuente
from espaciar import propuesta
F=Fuente(sys.argv[1]); out,_=propuesta(F)
D={c:[out[c]['izq']['delta'],out[c]['der']['delta']] for c in out}
SIM='ocsvwxznumi'
for c in SIM: m=(D[c][0]+D[c][1])/2; D[c]=[m,m]
panza=np.mean([D['b'][1],D['d'][0],D['p'][1],D['q'][0]])
for c,s in (('b',1),('d',0),('p',1),('q',0)): D[c][s]=panza
fam=np.mean([D['a'][0],D['g'][0]])
D['a'][0]=D['g'][0]=fam
E={}
for c,(a,b) in D.items():
    ra=int(round(a)) if abs(a)>=4 else 0; rb=int(round(b)) if abs(b)>=4 else 0
    if ra or rb: E[c]=[ra,rb]
E['ñ']=E.get('n',[0,0])
json.dump(E,open(sys.argv[2],'w'),ensure_ascii=False,indent=1)
for c,v in E.items(): print(c,v)
