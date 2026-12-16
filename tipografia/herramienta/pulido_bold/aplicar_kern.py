"""Escribe el kerning de minúsculas (kern_res.json) en una copia de la fuente, conservando los pares que ya tenía.
Uso: python3 -I aplicar_kern.py IN.otf IN.ttf kern_res.json OUT.otf OUT.ttf"""
import sys,json
sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from fontTools.ttLib import TTFont
from fontTools.feaLib.builder import addOpenTypeFeaturesFromString
from gposlee import kerns
a,b,j,oa,ob=sys.argv[1:6]
R=json.load(open(j))
for ent,sal in ((a,oa),(b,ob)):
    f=TTFont(ent); cm=f.getBestCmap(); viejos=kerns(f)
    nuevos={(cm[ord(r['par'][0])],cm[ord(r['par'][1])]):r['kern'] for r in R if r['kern']}
    choque=set(viejos)&set(nuevos); assert not choque, choque
    todos={**viejos,**nuevos}
    fea='languagesystem DFLT dflt;\nlanguagesystem latn dflt;\nfeature kern {\n'+''.join(f'  pos {x} {y} {v};\n' for (x,y),v in sorted(todos.items()))+'} kern;\n'
    del f['GPOS']; addOpenTypeFeaturesFromString(f,fea); f.save(sal)
    print(sal,'pares viejos',len(viejos),'nuevos',len(nuevos),'total',len(kerns(TTFont(sal))))
