// miniatury: node thumb.js <katalog>  -> A.png B.png C.png (1920x1080)
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
(async()=>{const out=process.argv[2];const b=await chromium.launch({args:['--allow-file-access-from-files']});const p=await b.newPage({viewport:{width:1920,height:1080}});p.on('pageerror',e=>console.log(e.message));await p.goto('file://'+path.resolve(__dirname,'page.html'));
await p.evaluate(async()=>{await document.fonts.load('40px Hand');await document.fonts.load('40px Slab');init(document.getElementById('c'))});
const D={
A:()=>{const t=1.0;X.setTransform(1,0,0,1,0,0);cam(960,540,1);giza('day');X.fillStyle='rgba(255,190,60,.25)';X.fillRect(-100,-100,2200,1300);rays(850,330,'#fff3c0',.45,0,16);
 [[1130,.9,3],[1305,.95,2],[1490,.92,1],[1690,.98,5],[1880,.95,2]].forEach(([x,s,id],i)=>person(x,1000+i%2*30,s*.92,t+i,{id,pose:'up',wow:1,flip:1,lx:-.9,mouth:'O'}));
 at(370,1500,2.05,()=>hero(0,0,1,t,{nosh:1,nolegs:1,hf:[222,-470],bf:1,hb:[-150,-300],eye:{lid:.12,brow:1,lx:.8,ly:-.2},mouth:'grin',prop:f=>at(f[0]+12,f[1]-92,1.2,()=>{phone(118,190,{w:0,rim:10,on:1,c:'#fffaf0'});txt('3%',0,-26,78,'#d8281c')},.1)}));
 slab('GOD?',1470,235,290,{r:-.05,c:'#ffd23c'})},
B:()=>{const t=1.0;cam(960,540,1);X.fillStyle='#0d1033';X.fillRect(-100,-100,2200,1300);rays(1440,330,'#27307a',.8,0,20);glow(1440,330,620,'rgba(255,245,200,.85)');for(let i=0;i<22;i++){const a=i/22*6.283,l=i%2?330:400;fill([[1440+Math.cos(a-.05)*240,330+Math.sin(a-.05)*240],[1440+Math.cos(a)*l,330+Math.sin(a)*l],[1440+Math.cos(a+.05)*240,330+Math.sin(a+.05)*240]],'#fff6d8')}shape(ell(1440,330,232),{f:'#05060f',w:0,rim:12});
 [[1070,3],[1240,2],[1410,1],[1580,5],[1750,2],[1900,3]].forEach(([x,id],i)=>person(x,1140+i%2*30,.92,t+i,{id,pose:'up',wow:1,flip:x>1440,ly:-1,mouth:'O'}));
 at(370,1500,2.05,()=>hero(0,0,1,t,{nosh:1,nolegs:1,hf:[222,-470],bf:1,hb:[-150,-300],eye:{lid:0,brow:1.3,lx:.9,ly:-.3,ps:.7},mouth:'wavy',prop:f=>at(f[0]+12,f[1]-92,1.2,()=>{phone(118,190,{w:0,rim:10,on:1,c:'#fffaf0'});txt('3%',0,-26,78,'#d8281c')},.1)}));
 slab('GOD?',1440,345,250,{c:'#ffd23c'})},
C:()=>{const t=1.0;cam(960,540,1);X.fillStyle='#c8352b';X.fillRect(-100,-100,2200,1300);rays(1400,560,'#e5523f',1,0,18);
 at(1400,560,1,()=>{glow(0,0,560,'rgba(255,240,190,.7)');phone(600,880,{w:0,rim:18,on:1,c:'#fffaf0'});txt('3%',0,-130,330,'#d8281c');slab('GOD?',0,170,170,{c:'#ffd23c'})},.07);
 at(520,1590,2.05,()=>hero(0,0,1,t,{nosh:1,nolegs:1,hf:[150,-250],hb:[-150,-250],crown:1,eye:{lid:.05,brow:1.2,lx:.9,ly:-.1,ps:.8},mouth:'grit'}))}};
for(const k in D){const d=await p.evaluate(f=>{X.setTransform(1,0,0,1,0,0);eval('('+f+')()');return document.getElementById('c').toDataURL('image/png')},D[k].toString());fs.writeFileSync(`${out}/${k}.png`,Buffer.from(d.split(',')[1],'base64'))}await b.close()})()
