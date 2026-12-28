const {chromium}=require('playwright'),cp=require('child_process');
(async()=>{const sh=JSON.parse(cp.execSync('node '+__dirname+'/shots.js',{maxBuffer:1e8}));const b=await chromium.launch({args:['--allow-file-access-from-files']});const p=await b.newPage({viewport:{width:1920,height:1080}});p.on('pageerror',e=>console.log('ERR',e.message));
await p.goto('file:///home/user/owner-repo/narzedzia/projekty/en4/page.html');
await p.evaluate(async()=>{await document.fonts.load('40px Hand');await document.fonts.load('40px Slab');init(document.getElementById('c'));window.LOG=[];window.REF=new Map();const org=cached;
window.cached=function(key,f,k){const c=document.createElement('canvas');c.width=290;c.height=190;const o=X;X=c.getContext('2d',{willReadFrequently:true});X.scale(.1,.1);X.translate(490,410);try{f()}finally{X.setTransform(1,0,0,1,0,0);var d=X.getImageData(0,0,290,190).data;X=o}
const r=REF.get(key);if(!r)REF.set(key,[d,CUR]);else{let m=0,n=0;for(let i=0;i<d.length;i+=4){const v=Math.abs(d[i]-r[0][i])+Math.abs(d[i+1]-r[0][i+1])+Math.abs(d[i+2]-r[0][i+2])+Math.abs(d[i+3]-r[0][i+3]);if(v>12)n++}if(n)LOG.push(key+' '+CUR+' vs '+r[1]+' : '+n+' px')}
return org(key,f,k)}});
for(let i=0;i<sh.length;i++){const a=sh[i][0],z=i+1<sh.length?sh[i+1][0]:837;for(const q of [.35,.85]){await p.evaluate(([t,n])=>{window.CUR=n;draw(t)},[a+(z-a)*q,sh[i][1]])}}
console.log((await p.evaluate(()=>[...new Set(LOG),'kluczy: '+REF.size])).join('\n'));await b.close()})()
