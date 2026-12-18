from PIL import Image, ImageDraw, ImageFont
import sys
F='/tmp/r42/final/'
def hoja(bg,fg,acc,out):
    W,H=2576,1449; im=Image.new('RGB',(W,H),bg); d=ImageDraw.Draw(im)
    rows=[('Títulos',['Prenzao','Bold'],'Prenzao-Bold.ttf',84),
          ('Subtítulos',['Prenzao','Regular'],'Prenzao-Regular.ttf',84),
          ('Texto',['Prenzao','Sans'],'PrenzaoSans-Regular.ttf',84)]
    lines=['ABCDEFGHIJKLMNÑOPQRSTUVWXYZ','abcdefghijklmnñopqrstuvwxyz','0123456789!@#$%^&*()[]?+¡¿']
    small=ImageFont.truetype(F+'PrenzaoSans-Regular.ttf',22)
    y0=88
    for lab,name,fn,_ in rows:
        f=ImageFont.truetype(F+fn,112); fl=ImageFont.truetype(F+fn,64)
        d.text((83,y0),lab,font=small,fill=acc)
        for i,n in enumerate(name): d.text((83,y0+30+i*82),n,font=fl,fill=fg,features=['kern'])
        for i,t in enumerate(lines):
            d.text((500,y0-8+i*124),t,font=f,fill=fg,features=['kern'])
        y0+=448
    # comprobar que nada se sale
    bb=Image.new('L',(W,H),0); im.save(out); return im
hoja('#E35205','#F7F0E2','#F7F0E2','/tmp/r42/Familia_Prenzao_naranja.png')
hoja('#F7F0E2','#382F2D','#E35205','/tmp/r42/Familia_Prenzao_crema.png')
# medir anchos
d=ImageDraw.Draw(Image.new('RGB',(10,10)))
for fn in ['Prenzao-Bold.ttf','Prenzao-Regular.ttf','PrenzaoSans-Regular.ttf']:
    f=ImageFont.truetype(F+fn,100)
    print(fn,[d.textlength(t,font=f,features=['kern']) for t in ['ABCDEFGHIJKLMNÑOPQRSTUVWXYZ','abcdefghijklmnñopqrstuvwxyz','0123456789!@#$%^&*()[]?+¡¿']])
