"""Copia la W de un OTF borrador a la fuente oficial OTF y TTF. Uso: poner_w.py BORRADOR_OTF OFICIAL_OTF OFICIAL_TTF SALIDA_DIR"""
import sys,os
from fontTools.ttLib import TTFont
from fontTools.pens.recordingPen import RecordingPen
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.pens.cu2quPen import Cu2QuPen
b,o,t,out=sys.argv[1:5]
B=TTFont(b); gb=B.getGlyphSet(); rp=RecordingPen(); gb['W'].draw(rp)
O=TTFont(o); top=O['CFF '].cff.topDictIndex[0]
top.CharStrings['W']=B['CFF '].cff.topDictIndex[0].CharStrings['W']
O.save(os.path.join(out,os.path.basename(o)))
T=TTFont(t); pen=TTGlyphPen(T.getGlyphSet()); rp.replay(Cu2QuPen(pen,0.5,reverse_direction=True))
g=pen.glyph(); T['glyf']['W']=g; g.recalcBounds(T['glyf']); T['hmtx']['W']=(T['hmtx']['W'][0],g.xMin)
T.save(os.path.join(out,os.path.basename(t))); print('ok',o)
