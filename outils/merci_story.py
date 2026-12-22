from PIL import Image, ImageDraw, ImageFont, ImageFilter
src='/home/user/personnages/Coumba_cicatrice.png'
F='font/Anton.ttf'; M='font/Montserrat.ttf'
W,H=1080,1920
im=Image.open(src).convert('RGB')
s=W/im.width; im=im.resize((W,int(im.height*s)),Image.LANCZOS)
im=im.crop((0,0,W,H))
g=Image.new('L',(1,H))
for y in range(H): g.putpixel((0,y),int(255*max(0,(y-H*0.45)/(H*0.55))**1.3))
dark=Image.new('RGB',(W,H),(0,0,0)); im=Image.composite(dark,im,g.resize((W,H)))
d=ImageDraw.Draw(im)
def text(t,y,size,fill,font=F,stroke=10):
    f=ImageFont.truetype(font,size); w=d.textlength(t,font=f)
    d.text(((W-w)/2,y),t,font=f,fill=fill,stroke_width=stroke,stroke_fill=(0,0,0))
text('1 000',1270,230,(255,204,51),stroke=12)
text('MERCI À VOUS',1530,110,(255,255,255))
f=ImageFont.truetype(M,44); f.set_variation_by_name('Bold')
t='Jërëjëf ci yéen yépp'; w=d.textlength(t,font=f)
d.text(((W-w)/2,1680),t,font=f,fill=(255,204,51),stroke_width=4,stroke_fill=(0,0,0))
im.save('/home/user/miniatures/Merci_1000_story.jpg',quality=93)
