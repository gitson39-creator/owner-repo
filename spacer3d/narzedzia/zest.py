from PIL import Image,ImageDraw,ImageFont
F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',30)
D='/home/user/owner-repo/spacer3d/'
ims=[]
for k,b in (('kuchnia','przed_kuchnia.png'),('salon','przed_salon.png'),('lazienka','przed_lazienka.png')):
  A=Image.open(b).convert('RGB').resize((1600,900),3);B=Image.open(f'f_{k}.png').convert('RGB');B.save(D+k+'_po.jpg',quality=94)
  im=Image.new('RGB',(1600,1810),'white')
  for i,(t,x) in enumerate((('TERAZ NA STRONIE',A),('TEN SAM MODEL, RENDER CYCLES',B))):
    im.paste(x,(0,910*i));d=ImageDraw.Draw(im);w=d.textlength(t,font=F);d.rectangle((20,910*i+20,48+w,910*i+72),fill=(15,15,15));d.text((34,910*i+28),t,font=F,fill='white')
  im.save(D+k+'_przed_po.jpg',quality=92);ims.append(im.resize((640,724)))
s=Image.new('RGB',(1920,724))
for i,x in enumerate(ims): s.paste(x,(640*i,0))
s.save('zest.jpg')
