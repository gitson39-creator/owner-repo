# pierwsza klatka po każdym cięciu (sceny + cięcia wewnętrzne) i klatka tuż przed
import sys,json,subprocess
from PIL import Image
o=sys.argv[1]
js="const{chromium}=require('playwright');(async()=>{const b=await chromium.launch(),p=await b.newPage();await p.goto('file://'+process.cwd()+'/page.html');await p.waitForTimeout(500);console.log(JSON.stringify(await p.evaluate(()=>SH.map(s=>[s[0],s[2].id]))));await b.close()})()"
SH=json.loads(subprocess.run(['node','-e',js],capture_output=True,text=True).stdout);print(SH)
open('/tmp/claude-0/s/020109963714/scratchpad/en5/sh.json','w').write(json.dumps(SH))
