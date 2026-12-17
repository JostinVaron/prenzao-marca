import sys,json; sys.path.insert(0,'/tmp/r34w/h')
from resto import *
from fontTools.ttLib import TTFont
from PIL import Image,ImageDraw
B=TTFont('/home/claude/prenzao-marca/tipografia/fuentes/Prenzao-Bold.otf')
SIMB=['zero','one','two','three','four','five','six','seven','eight','nine','exclam','question','exclamdown','questiondown','period','comma','colon','semicolon','hyphen','endash','emdash','parenleft','parenright','bracketleft','bracketright','braceleft','braceright','slash','backslash','bar','underscore','quotesingle','quotedbl','quoteleft','quoteright','quotedblleft','quotedblright','periodcentered','ellipsis','ampersand','dollar','percent','plus','equal','less','greater','divide','numbersign','at','asterisk','asciicircum','asciitilde','degree','copyright','registered','trademark','euro','cent','guillemotleft','guillemotright','guilsinglleft','guilsinglright','ordfeminine','ordmasculine']
res={}
for g in SIMB:
    o,i=derivar_glifo(B,g); res[g]=(o,i); print(g,i)
json.dump({g:{'cs':[[list(map(list,s)) for s in c] for c in o],'info':i} for g,(o,i) in res.items()},open('/tmp/r34w/resto.json','w'))
