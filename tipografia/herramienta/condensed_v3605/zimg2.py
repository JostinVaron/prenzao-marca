from PIL import Image,ImageDraw,ImageFont
W,H=3000,1000; im=Image.new('RGB',(W,H),'#F7F0E2'); d=ImageDraw.Draw(im)
lab=ImageFont.truetype('/home/claude/prenzao-marca/tipografia/fuentes/PrenzaoSans-Bold.otf',38)
for i,(t,fn) in enumerate([('Antes',"out/PrenzaoCondensed-Regular.otf"),('+18 (92 u)',"Z18.otf"),('+22 (99 u)',"Z22.otf")]):
    x=60+i*990
    d.text((x,40),t,font=lab,fill='#E35205')
    d.text((x,90),'ZHz',font=ImageFont.truetype(fn,400),fill='#382F2D')
    d.text((x,640),'ZONA AZUL',font=ImageFont.truetype(fn,110),fill='#382F2D',features=['kern'])
    d.text((x,800),'Zipaquirá',font=ImageFont.truetype(fn,110),fill='#382F2D',features=['kern'])
    if i: d.line((x-30,40,x-30,960),fill='#E35205',width=3)
im.save('Z_opciones.png')
