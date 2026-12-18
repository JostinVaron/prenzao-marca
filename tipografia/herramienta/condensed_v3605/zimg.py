from PIL import Image,ImageDraw,ImageFont
W,H=2400,1000; im=Image.new('RGB',(W,H),'#F7F0E2'); d=ImageDraw.Draw(im)
lab=ImageFont.truetype('/home/claude/prenzao-marca/tipografia/fuentes/PrenzaoSans-Bold.otf',38)
for i,(t,fn) in enumerate([('Antes',"/tmp/r46/zantes_raw.otf"),('Ahora',"/tmp/r46/out/PrenzaoCondensed-Regular.otf")]):
    x=80+i*1180
    d.text((x,40),t,font=lab,fill='#E35205')
    d.text((x,90),'zn',font=ImageFont.truetype(fn,420),fill='#382F2D')
    d.text((x,640),'pizza zanahoria',font=ImageFont.truetype(fn,120),fill='#382F2D',features=['kern'])
    d.text((x,800),'ZONA AZUL',font=ImageFont.truetype(fn,120),fill='#382F2D',features=['kern'])
d.line((1200,40,1200,960),fill='#E35205',width=3)
im.save('/tmp/r46/zZ_antes_ahora.png')
