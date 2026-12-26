// node render.js <outdir> <fps|lista,czasów> [workers]
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
(async()=>{const[,,out,m,w=4]=process.argv;fs.mkdirSync(out,{recursive:true});const b=await chromium.launch({args:['--allow-file-access-from-files']});
const T=m.includes(',')?m.split(',').map(Number):Array.from({length:Math.round(15*m)},(_,i)=>i/m);let k=0;
await Promise.all(Array.from({length:+w},async()=>{const p=await b.newPage({viewport:{width:1920,height:1080}});p.on('pageerror',e=>console.log('ERR',e.message));await p.goto('file://'+path.resolve(__dirname,'page.html'));await p.evaluate(async()=>{await document.fonts.load('40px Hand');init(document.getElementById('c'))});
while(k<T.length){const i=k++;const d=await p.evaluate(t=>{draw(t);return document.getElementById('c').toDataURL('image/jpeg',.94)},T[i]);fs.writeFileSync(`${out}/f${String(i).padStart(5,'0')}.jpg`,Buffer.from(d.split(',')[1],'base64'))}}));await b.close()})()
