import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
src,out=sys.argv[1],sys.argv[2]
W,H=1080,1350; PH=700
A=lambda s: ImageFont.truetype('/home/user/nethermind-pipeline/shorts-template/fonts/Anton-Regular.ttf',s)
D=lambda s: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',s)
im=Image.open(src).convert('RGB')
bg=Image.new('RGB',(W,H),'#0c1424')
s=PH/im.height; p=im.resize((round(im.width*s),PH),Image.LANCZOS)
x=(p.width-W)//2+20; bg.paste(p.crop((x,0,x+W,PH)),(0,0))
# fade picture into the card colour
fade=Image.new('L',(W,160)); 
for y in range(160): ImageDraw.Draw(fade).line([(0,y),(W,y)],fill=int(255*(y/159)**1.6))
bg.paste(Image.new('RGB',(W,160),'#0c1424'),(0,PH-160),fade)
d=ImageDraw.Draw(bg)
CX,CY,CW,CH=40,PH-70,W-80,H-(PH-70)-40
d.rounded_rectangle([CX,CY,CX+CW,CY+CH],radius=28,fill='#0c1424',outline='#8a2be2',width=6)
d.rounded_rectangle([CX+34,CY+30,CX+98,CY+94],radius=32,fill='#8a2be2')
d.text((CX+66,CY+62),'N',font=A(40),fill='#ffffff',anchor='mm')
d.text((CX+118,CY+62),'@nnethermind',font=D(30),fill='#9fb4d8',anchor='lm')
d.text((CX+CW-34,CY+62),'60 SUBS',font=A(44),fill='#b98cff',anchor='rm')
y=CY+118
for line,f,c in [('LUFFY WANTED',A(104),'#f4e8d8'),('A CREW OF 10.',A(104),'#f4e8d8'),('I GOT 60.',A(134),'#b98cff')]:
    d.text((W//2,y),line,font=f,fill=c,anchor='ma'); y+=f.size+14
y+=44
d.text((W//2,y),'Suck it, Luffy.',font=D(40),fill='#f4e8d8',anchor='ma'); y+=62
d.text((W//2,y),'Thank you, legends. Now someone find us a ship.',font=D(32),fill='#9fb4d8',anchor='ma')
print('text bottom',y+40,'card bottom',CY+CH)
bg.save(out,quality=95)
