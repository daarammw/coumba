from PIL import Image, ImageDraw, ImageFilter, ImageChops
src='/root/.claude/uploads/d146a927-b3c6-5a51-affd-53c87019f2bd/672f6f5d-image.png'
im=Image.open(src).convert('RGB')
W,H=im.size
# skin sample above brow
px=[im.getpixel((x,y)) for x in range(535,560) for y in range(296,302)]
skin=tuple(sum(c[i] for c in px)//len(px) for i in range(3))
def seg(draw,pts,w,fill): draw.line(pts,fill=fill,width=w,joint='curve')
segs=[[(540,298),(542.5,309),(543.5,318),(546,329),(547,340),(550,352)],[(553,384),(554.5,391),(555.5,399),(558,412)]]
# 1. brow gap: paint skin over brow along the line
gap=Image.new('L',(W,H),0); g=ImageDraw.Draw(gap)
seg(g,[(543,312),(546,328),(549,345)],9,255)
gap=gap.filter(ImageFilter.GaussianBlur(2))
im=Image.composite(Image.new('RGB',(W,H),skin),im,gap)
# 2. scar line: lighter pinkish tone
sc=(int(skin[0]*1.35+22),int(skin[1]*1.35+20),int(skin[2]*1.4+22))
m=Image.new('L',(W,H),0); d=ImageDraw.Draw(m)
for s in segs: seg(d,s,4,185)
m=m.filter(ImageFilter.GaussianBlur(1.3))
im=Image.composite(Image.new('RGB',(W,H),sc),im,m)
# 3. subtle dark edge
e=Image.new('L',(W,H),0); de=ImageDraw.Draw(e)
for s in segs: seg(de,[(x+2.5,y) for x,y in s],1,90)
e=e.filter(ImageFilter.GaussianBlur(0.8))
im=Image.composite(Image.new('RGB',(W,H),tuple(int(c*0.7) for c in skin)),im,e)
im.save('/home/user/personnages/Coumba_cicatrice.png')
im.crop((380,260,660,520)).resize((560,520)).save('crop2.png')
print(skin,sc)
# --- red left iris + stronger scar (second pass)
im=Image.open('/home/user/personnages/Coumba_cicatrice.png').convert('RGB')
cx,cy,r=544.4,373.7,11.5
px=im.load()
for y in range(int(cy-r),int(cy+r)+1):
    for x in range(int(cx-r),int(cx+r)+1):
        d=((x-cx)**2+(y-cy)**2)**.5
        if d>r: continue
        R,G,B=px[x,y]; L=(R*299+G*587+B*114)//1000
        if L>125: continue  # sclera / catchlight
        k=1 if d<r-1.5 else 0.5
        if L<28: nr=(int(L*1.3+10),int(L*0.4),int(L*0.4))  # pupil
        else: nr=(min(255,int(L*1.7+38)),int(L*0.3+6),int(L*0.3+8))
        px[x,y]=tuple(int(a*(1-k)+b*k) for a,b in zip((R,G,B),nr))
# stronger scar: re-draw on top
m=Image.new('L',(W,H),0); d=ImageDraw.Draw(m)
for s in segs: seg(d,s,5,215)
m=m.filter(ImageFilter.GaussianBlur(1.1))
im=Image.composite(Image.new('RGB',(W,H),(172,104,76)),im,m)
e=Image.new('L',(W,H),0); de=ImageDraw.Draw(e)
for s in segs:
    seg(de,[(x+3.5,y) for x,y in s],2,150); seg(de,[(x-3.5,y) for x,y in s],2,110)
e=e.filter(ImageFilter.GaussianBlur(0.9))
im=Image.composite(Image.new('RGB',(W,H),(70,32,14)),im,e)
h=Image.new('L',(W,H),0); dh=ImageDraw.Draw(h)
for s in segs: seg(dh,[(x-0.8,y) for x,y in s],1,60)
h=h.filter(ImageFilter.GaussianBlur(0.6))
im=Image.composite(Image.new('RGB',(W,H),(205,140,110)),im,h)
im.save('/home/user/personnages/Coumba_cicatrice.png')
im.crop((380,260,660,520)).resize((560,520)).save('crop2.png')
