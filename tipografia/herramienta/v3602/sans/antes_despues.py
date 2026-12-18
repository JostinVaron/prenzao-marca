from PIL import Image, ImageDraw, ImageFont
import sys
A='/tmp/r38/final/PrenzaoSans-'; B='/tmp/r40/final/PrenzaoSans-'
txt=['¡Hola! ¿Qué tal? i j ü ö : ; …','Pre-venta 10–12 · precio—fijo _2 − 3 ÷ 4']
W,H=2000,1500; im=Image.new('RGB',(W,H),'#F7F1E8'); d=ImageDraw.Draw(im)
lab=ImageFont.truetype(B+'Bold.ttf',34); small=ImageFont.truetype(B+'Regular.ttf',26)
y=30
for st in ['Regular','Bold']:
    for tag,base,col in [('Antes v3.601',A,'#8A8380'),('Ahora v3.602',B,'#382F2D')]:
        d.text((40,y),f'{st} · {tag}',font=lab,fill='#E35205'); y+=50
        f=ImageFont.truetype(base+st+'.ttf',78)
        for t in txt:
            d.text((40,y),t,font=f,fill=col,features=['kern']); y+=95
        y+=15
im.save('/tmp/r40/img/Antes_y_ahora_puntos_guiones.png')
# especimen
im=Image.new('RGB',(2000,1400),'#F7F1E8'); d=ImageDraw.Draw(im); y=40
for st in ['Regular','Italic','Bold','BoldItalic']:
    d.text((40,y),'Prenzao Sans '+st+' v3.602',font=lab,fill='#E35205'); y+=50
    f=ImageFont.truetype(B+st+'.ttf',70)
    for t in ['Hamburguesas, perros y salchipapas','¡Pide ya! Domicilios 7–10 p. m. — El Tunal']:
        d.text((40,y),t,font=f,fill='#382F2D',features=['kern']); y+=85
    y+=30
im.save('/tmp/r40/img/Especimen_Sans_v3602.png')
