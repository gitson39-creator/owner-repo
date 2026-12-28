# arkusz z klatek: python3 arkusz.py out.jpg od:do:fps  (render równolegle na 4 procesach)
import sys,subprocess,glob,os,shutil,tempfile
from PIL import Image,ImageDraw
o,r=sys.argv[1:3];K=int(sys.argv[3]) if len(sys.argv)>3 else 5;T=[]
if "," in r: T=[float(x) for x in r.split(",") if x];a=b=0;f=1
else: a,b,f=map(float,r.split(":"))
t=a
while t<b:T.append(round(t,2));t+=1/f
d=tempfile.mkdtemp();print(subprocess.run(['node','render.js',d,','.join(map(str,T))+',','4'],capture_output=True,text=True).stdout[-3000:])
W=1920//K;H=W*9//16;L=sorted(glob.glob(d+'/*.jpg'));im=Image.new('RGB',(W*K,H*((len(T)+K-1)//K)))
for p in L:
    i=int(os.path.basename(p)[1:-4]);x=Image.open(p).resize((W,H));ImageDraw.Draw(x).text((W-46,H-14),str(T[i]),fill='white',stroke_width=2,stroke_fill='black');im.paste(x,(i%K*W,i//K*H))
im.save(o,quality=88);shutil.rmtree(d)
