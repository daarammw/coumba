from PIL import Image, ImageDraw, ImageFont, ImageFilter
src='/root/.claude/uploads/d146a927-b3c6-5a51-affd-53c87019f2bd/168bd6c5-image.png'
F='/tmp/claude-0/s/142597793776/scratchpad/font/Anton.ttf'
im=Image.open(src).convert('RGB')
W,H=1080,1920
s=max(W/im.width,H/im.height); im=im.resize((round(im.width*s),round(im.height*s)),Image.LANCZOS)
x=(im.width-W)//2; im=im.crop((x,0,x+W,H))
# darken top gradient for legibility
g=Image.new('L',(1,H))
for y in range(H): g.putpixel((0,y), int(190*max(0,(y-1150)/770)))
shade=Image.new('RGB',(W,H),(0,0,0)); im=Image.composite(shade,im,g.resize((W,H)))
d=ImageDraw.Draw(im)
def text(t,y,size,fill,stroke=10):
    f=ImageFont.truetype(F,size); w=d.textlength(t,font=f)
    d.text(((W-w)/2,y),t,font=f,fill=fill,stroke_width=stroke,stroke_fill=(0,0,0))
text('1 SEMAINE…',1290,170,(255,255,255),12)
text('INSHALLAH',1480,220,(255,204,51),14)
# episode pill
f=ImageFont.truetype(F,70); t='ÉPISODE 1'; w=d.textlength(t,font=f)
bx=(W-w)/2-36; d.rounded_rectangle((bx,40,bx+w+72,150),radius=30,fill=(200,20,60))
d.text(((W-w)/2,38),t,font=f,fill=(255,255,255))
im.save('/home/user/miniatures/Episode1_miniature.jpg',quality=92)
