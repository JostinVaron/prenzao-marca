"""Pulido de las 27 minúsculas de Prenzao Bold v2.200 sobre la fuente flotante del kit.
Salida: pulido.json (mismo formato del kit) + informe."""
import json,sys,math,numpy as np;sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from motor import *; from simetria import *; from snap import limpiar, fuera, desviacion
from tangente import fijar_tangentes
from prueba_v import build_v; from prueba_x import build_x; from prueba_z import build_z; from prueba_e import build_e
KIT=__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'..','minusculas_bold_v2.200','fuente_flotante_kit.json')
K=json.load(open(KIT))['glyphs']
LC=list('abcdefghijklmnopqrstuvwxyz')+['ñ']
R={g:to_nodes(K[g]['d']) for g in LC}
notas={g:[] for g in LC}
def copia(C): return [[{k:v.copy() for k,v in nd.items()} for nd in N] for N in C]
def simetrizar_g(g,sym):
    C=R[g]; e0=err_sim(C,sym); post=post_sim(C,sym); post(C); resolver_g2(C,post=post); R[g]=C
    notas[g].append('simetría exacta (antes %.3f u)'%e0)
def snapg(g):
    C,h,q=limpiar(R[g])
    if h: R[g]=C; notas[g].append('%d nodo(s) llevados a guía: '%len(h)+', '.join('(%g,%g)→y %g'%(p[0],p[1],gy) for p,gy,dv in h))
def tang(g,sym=None):
    C,h=fijar_tangentes(R[g],sym=sym)
    if h: R[g]=C; notas[g].append('%d nodo(s) con tangente exacta H/V: '%len(h)+', '.join('(%g,%g)'%p for p,a,dv in h))
# 1) grosor
R['v'],_=build_v(235,80,32); notas['v'].append('muesca angosta con punta en TERCIO1 230.67 (profundidad 49%, como la V); brazos más gruesos; nodos internos sobre CENTRO 348; laterales con tangente vertical; simetría exacta')
R['x'],_=build_x(326,30,140,55); notas['x'].append('muescas más cerradas (arriba/abajo 326/135.33, laterales x 140/436); brazos más gruesos; laterales con tangente vertical; simetría doble exacta')
R['z'],_=build_z(362,dx3=22); notas['z'].append('diagonal más gruesa (esquinas internas 22 u hacia afuera); giro 180° exacto')
R['e'],_=build_e(10,4); notas['e'].append('ojo 20 u más bajo de alto y 4 u más abajo: trazo de arriba 107→121, barra 93→99')
# 2) simetrías exactas
for g,sym in [('c',('y',230.665)),('s',('r',282,230.665)),('w',('x',430)),('n',('x',320))]: simetrizar_g(g,sym)
# 3) nodos a la regla
for g in 'bhfjkre': snapg(g)
for g,sym in [('f',None),('g',None),('c',('y',230.665)),('s',('r',282,230.665))]: tang(g,sym)
# 4) derivados exactos
def tr(C,f,rev):
    out=[]
    for N in C:
        M=[]
        for nd in N:
            M.append({'p':f(nd['p']),'hin':f(nd['hout'] if rev else nd['hin']),'hout':f(nd['hin'] if rev else nd['hout'])})
        if rev: M=M[::-1]
        out.append(M)
    return out
fx=lambda q: np.array([640-q[0],q[1]]); fy=lambda q: np.array([q[0],461.33-q[1]]); fr=lambda q: np.array([640-q[0],461.33-q[1]])
b=R['b']
R['d']=[tr([b[0]],fx,True)[0],to_nodes(K['d']['d'])[1]]; notas['d'].append('= b en espejo (exacto), contraforma gota intacta')
R['p']=[tr([b[0]],fy,True)[0],to_nodes(K['p']['d'])[1]]; notas['p'].append('= b en espejo vertical (exacto), gota intacta')
R['q']=[tr([b[0]],fr,False)[0],to_nodes(K['q']['d'])[1]]; notas['q'].append('= b girada 180° (exacto), gota intacta')
R['u']=tr(R['n'],fr,False); notas['u'].append('= n girada 180° (exacto)')
ñ=to_nodes(K['ñ']['d']); 
# contorno base de ñ = el de n; el resto (virgulilla) se queda
nb=[i for i,N in enumerate(ñ) if len(N)==len(R['n'][0])]
R['ñ']=[copia(R['n'])[0] if i==nb[0] else N for i,N in enumerate(ñ)]; notas['ñ'].append('= n pulida + virgulilla de Ñ sin cambios')
out={}
for g in LC:
    d=from_nodes(R[g]); C=R[g]
    gg=g2(C); dev=desviacion(to_nodes(K[g]['d']),C)
    nf0=sum(fuera(N,i) for N in to_nodes(K[g]['d']) for i in range(len(N))); nf1=sum(fuera(N,i) for N in C for i in range(len(N)))
    out[g]={'d':d,'adv':K[g]['adv'],'g2':gg[0],'g1':gg[1],'desv':dev,'fuera':[nf0,nf1],'notas':notas[g]}
json.dump({'glyphs':out},open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'pulido.json'),'w'),indent=0)
for g in LC: o=out[g]; print(g,'G2 %.1e G1 %.4f desv %.2f nodos fuera %d→%d'%(o['g2'],o['g1'],o['desv'],*o['fuera']),'|','; '.join(o['notas']))
