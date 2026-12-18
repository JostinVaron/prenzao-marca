from PIL import Image,ImageDraw,ImageFont
C='/tmp/fam.4AiA/fonts/condensed/'
rows=[('Condensed Bold de la otra IA (sale de la v3.600)',C+'PrenzaoCondensed-Bold.otf'),
      ('Condensed Bold nueva (sale de la v3.605)','out/PrenzaoCondensed-Bold.otf'),
      ('Condensed Regular de la otra IA (sale de la v3.600)',C+'PrenzaoCondensed-Regular.otf'),
      ('Condensed Regular nueva (sale de la v3.605)','out/PrenzaoCondensed-Regular.otf')]
W,H=2576,1880; im=Image.new('RGB',(W,H),'#F7F0E2'); d=ImageDraw.Draw(im)
lab=ImageFont.truetype('/home/claude/prenzao-marca/tipografia/fuentes/PrenzaoSans-Bold.otf',34)
y=40
for i,(name,f) in enumerate(rows):
    d.text((70,y),name,font=lab,fill='#E35205')
    F=ImageFont.truetype(f,118); G=ImageFont.truetype(f,60); Z=ImageFont.truetype(f,230)
    d.text((70,y+45),'HAMBURGUESA PRENZAO',font=F,fill='#382F2D',features=['kern'])
    d.text((70,y+185),'ABCDEFGHIJKLMNÑOPQRSTUVWXYZ abcdefghijklmnñopqrstuvwxyz',font=G,fill='#382F2D',features=['kern'])
    d.text((70,y+265),'0123456789 ¿Qué tal? “Jugoso” · Ñandú · Pingüino',font=G,fill='#382F2D',features=['kern'])
    d.text((1700,y+45),'MWjä',font=Z,fill='#382F2D',features=['kern'])
    y+=520 if i%2 else 470
    if i==1: d.line((70,y-40,W-70,y-40),fill='#E35205',width=3)
im.save('Condensed_nueva_vs_otra.png')
