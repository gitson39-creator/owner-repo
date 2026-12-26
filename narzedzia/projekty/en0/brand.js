const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
(async()=>{const out=process.argv[2];fs.mkdirSync(out,{recursive:true});const b=await chromium.launch({args:['--allow-file-access-from-files']});const p=await b.newPage();p.on('pageerror',e=>console.log('ERR',e.message));await p.goto('file://'+path.resolve(__dirname,'page.html'));
const r=await p.evaluate(async()=>{await document.fonts.load('40px Hand');const c=document.getElementById('c');init(c);const o={};
 // profilowe: sama twarz, czytelna przy 98 px
 c.width=c.height=1024;X.save();X.fillStyle='#f6a823';X.fillRect(0,0,1024,1024);rays(512,560,'#ffc552',1,.3);X.save();X.translate(512,512);
 hero(-6,1985,3.45,1.2,{nolegs:1,hb:[-105,-250],hf:[120,-250],eye:{lid:.3,lx:.6,ly:-.1,brow:.9},mouth:'grin',tilt:-.05});X.restore();X.restore();o.avatar=c.toDataURL('image/png');
 // baner 2560x1440, srodek 1544x423 bezpieczny
 c.width=2560;c.height=1440;X.save();X.scale(1.3334,1.3334);bg(2.2);palm(1700,800,470,61,1);palm(150,800,430,62,2);
 [[210,1000,.85,2],[1690,1000,.85,7],[60,1060,.95,3],[1850,1060,.95,4]].forEach(([x,y,s,id])=>man(x,y,s,1.3,{id,eye:{lx:x<960?.9:-.9,ly:-.1,lid:.42}}));
 cat(1432,690,.8,1,{lx:-.8});
 hero(478,1010,.86,1.2,{bf:1,hf:[150,-450],prop:heroPhone(1,()=>txt('3%',2,-44,56,'#b92c1c')),eye:{lid:.3,lx:.6,ly:-.2,brow:.9},mouth:'grin'});
 sign(1050,520,650,180,'TOTALLY SOLID PLAN',80,{r:-.015});sign(1050,646,540,66,'WHAT COULD GO WRONG?',42,{f:'#ffdf5e',r:.01,s:33});X.restore();
 o.banner=c.toDataURL('image/jpeg',.93);X.strokeStyle='red';X.lineWidth=4;X.strokeRect(1280-772,720-211,1544,423);o.chk=c.toDataURL('image/jpeg',.8);return o});
const w=(n,d)=>fs.writeFileSync(path.join(out,n),Buffer.from(d.split(',')[1],'base64'));w('profilowe.png',r.avatar);w('baner.jpg',r.banner);w('chk.jpg',r.chk);await b.close()})()
