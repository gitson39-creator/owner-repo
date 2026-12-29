# python3 ujecia.py out.jpg od:do [kolumny] [na ujęcie]: po 1-2 kadry z każdego ujęcia (render równolegle)
import sys,subprocess,json,tempfile,glob,os,shutil
from PIL import Image,ImageDraw
o,r=sys.argv[1:3];K=int(sys.argv[3]) if len(sys.argv)>3 else 6;N=int(sys.argv[4]) if len(sys.argv)>4 else 1
a,b=map(float,r.split(':'))
js="const{chromium}=require('playwright');(async()=>{const b=await chromium.launch({args:['--allow-file-access-from-files']});const p=await b.newPage();p.on('console',m=>m.type()=='error'&&console.error(m.text()));p.on('pageerror',e=>console.error('ERR',e.message));await p.goto('file://%s/page.html');console.log(JSON.stringify(await p.evaluate(()=>[SH.map(s=>[s[0],s[2].id]),TM.dur])));await b.close()})()"%os.path.abspath('.')
q=subprocess.run(['node','-e',js],capture_output=True,text=True);print(q.stderr[-2500:]);S,D=json.loads(q.stdout)
S=[(t,i,(S[k+1][0] if k+1<len(S) else D)-t) for k,(t,i) in enumerate(S)]
kr=[(i,round(l,2)) for t,i,l in S if l<.8 or l>7];print(len(S),'ujęć; krótkie/długie:',kr)
T=[(t+l*f,i,l) for t,i,l in S if a<=t<b for f in ([.55] if N==1 else [.035,.95])]
d=tempfile.mkdtemp();print(subprocess.run(['node','render.js',d,','.join('%.2f'%x[0] for x in T)+',','4'],capture_output=True,text=True).stdout[-3000:])
W=2000//K;H=W*9//16;L=sorted(glob.glob(d+'/*.jpg'));im=Image.new('RGB',(W*K,H*((len(T)+K-1)//K)))
for p in L:
    i=int(os.path.basename(p)[1:-4]);x=Image.open(p).resize((W,H));ImageDraw.Draw(x).text((4,H-13),'%s %.0f %.1fs'%(T[i][1],T[i][0],T[i][2]),fill='white',stroke_width=2,stroke_fill='black');im.paste(x,(i%K*W,i//K*H))
im.save(o,quality=88);shutil.rmtree(d)
