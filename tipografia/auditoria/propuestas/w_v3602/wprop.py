"""Borradores de W: A pico central más bajo, B muescas más hondas, C las dos. Uso: wprop.py FUENTE_OTF SALIDA_PREFIJO PARAMS_JSON"""
import sys,json
from fontTools.ttLib import TTFont
from fontTools.pens.recordingPen import RecordingPen
from fontTools.pens.t2CharStringPen import T2CharStringPen
src,out,pj=sys.argv[1:4]; P=json.load(open(pj))
def tA(x,y):
    a=P['A']
    if a['x0']<x<a['x1'] and y>a['y0']: y=a['y0']+(y-a['y0'])*(a['top']-a['y0'])/(700-a['y0'])
    return x,y
def tB(x,y):
    b=P['B']
    if any(z0<x<z1 for z0,z1 in b['zonas']) and b['ybajo']-30<y<b['yfijo']:
        y=b['yfijo']-(b['yfijo']-y)*(b['yfijo']-b['nuevo'])/(b['yfijo']-b['ybajo'])
    return x,y
for tag,fs in [('A',[tA]),('B',[tB]),('C',[tB,tA])]:
    f=TTFont(src); gs=f.getGlyphSet(); rp=RecordingPen(); gs['W'].draw(rp)
    def T(pt):
        x,y=pt
        for fn in fs: x,y=fn(x,y)
        return (x,y)
    top=f['CFF '].cff.topDictIndex[0]
    pen=T2CharStringPen(gs['W'].width,None)
    for op,args in rp.value:
        getattr(pen,op)(*[T(a) for a in args])
    top.CharStrings['W']=pen.getCharString(private=top.Private,globalSubrs=f['CFF '].cff.GlobalSubrs)
    f.save(f'{out}_{tag}.otf')
print('ok')
