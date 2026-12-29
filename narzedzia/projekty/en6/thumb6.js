// miniatury en6: node thumb6.js <katalog> [A,B,C] -> 1920x1080 PNG. Zasada: akcja na całym kadrze + napis, z którego wiadomo o czym film
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
const LIB=()=>{
 const W=window;
 W.B1=(x,y,w,r,sx=1,c)=>at(x,y,[sx,1],()=>bill(w,{t:'$100',w:Math.max(4,w*.03),c}),r);
 W.CN=(x,y,r,q=1)=>at(x,y,[q,1],()=>{shape(ell(0,0,r,r),{f:'#ffc928',w:Math.max(4,r*.12)});shape(ell(0,0,r*.72,r*.72),{f:'#ffe27a',w:Math.max(2,r*.05),c:'#c4831a'});txt('$',0,r*.05,r*1.15,'#b06a10')});
 W.SHARD=(x,y,s,r,k)=>at(x,y,s,()=>{poly([[-40,-60],[30,-34],[54,40],[-10,66]].map(([a,b],i)=>[a*(.6+rnd(k,i)*.9),b*(.6+rnd(k,i+5)*.9)]),{f:'#d9f4ff',w:6});stroke([[-10,-20],[14,24]],6,'#ffffff',k,.4)},r);
 // napis: gruby kontur + biała obwódka, czytelny przy 168 px
 W.HL=(t,x,y,z,o={})=>at(x,y,1,()=>{X.font=z+'px Slab';X.textAlign=o.al||'left';X.textBaseline='middle';X.lineJoin='round';
  X.strokeStyle='#120c26';for(let i=12;i>=0;i--){X.lineWidth=z*.17;X.strokeText(t,i*z*.008,i*z*.012)}
  const g=X.createLinearGradient(0,-z*.42,0,z*.42);(o.g||['#fff6a8','#ffd21f','#ff9d0a']).forEach((c,i,a)=>g.addColorStop(i/(a.length-1),c));X.fillStyle=g;X.fillText(t,0,0)},o.r||0);
 W.SPD=(x,y,n,r0,r1,c='#fff',w=16,al=.8,sd=3)=>{for(let i=0;i<n;i++){const a=i/n*6.283+rnd(i,sd)*.2,R=r0*(1+rnd(i,sd+1)*.35),q=r1*(.7+rnd(i,sd+2)*.5);wedge(x+Math.cos(a)*q,y+Math.sin(a)*q,Math.cos(a)*(R-q),Math.sin(a)*(R-q),w*(.5+rnd(i,sd+4)),c)}};
 W.SOLE=(x,y,s,r)=>at(x,y,s,()=>rimmed(()=>{blob([[-34,120],[-46,60],[-40,0],[-66,-60],[-62,-104],[-20,-122],[30,-118],[64,-92],[62,-40],[44,10],[44,70],[34,120],[0,136]],{f:SK,w:0});[[-46,-146,25,31],[-6,-158,17,23],[26,-152,15,20],[53,-138,13,18],[74,-114,12,16]].forEach(([a,b,p,q])=>{shape(ell(a,b,p+4,q+4),{f:SK,w:0});fill(ell(a-2,b-4,p*.55,q*.55),SKL)});blob([[-44,-70],[0,-90],[44,-66],[38,-36],[0,-26],[-36,-40]],{f:SKL,w:0});blob([[-22,84],[0,74],[24,84],[20,114],[0,122],[-20,112]],{f:SKL,w:0});curve([[-30,10],[-10,24],[12,20]],6,SKD,3);curve([[-28,34],[-8,46],[14,42]],6,SKD,4)},6),r);
 W.STAR=(x,y,R,c1='#fff',c2='#ffe23a',n=17)=>{const p=(k,s)=>Array.from({length:n*2},(_,i)=>{const a=i/n*3.1416,r=(i%2?k*.68:k)*(1+rnd(i,s)*.18);return[x+Math.cos(a)*r*1.18,y+Math.sin(a)*r]});poly(p(R,3),{f:c2,w:10});fill(p(R*.8,3),c1)};
};
const D={
A:()=>{const t=1.2;cam(960,540,1);Rf(-100,-100,2200,1300,'#d8261c');rays(1270,560,'#ff5a26',1,.4,15);glow(1270,560,1000,'rgba(255,214,70,.95)');
 // sklep z rozbitą witryną po prawej
 at(1500,0,1,()=>{Rf(-60,-60,700,1300,'#6a2a4a');for(let r=0;r<16;r++)for(let i=0;i<6;i++)Rf(-60+i*120+(r%2)*50,-50+r*76,108,64,(i*3+r)%4?'#7f3557':'#90406a');});
 STAR(1330,620,520,'#fffbe0','#ffe23a',15);
 for(let i=0;i<8;i++){const x=1520+i*64;poly([[x,150],[x+64,150],[x+50,268],[x-14,268]],{f:i%2?'#fffaf0':'#e63a2c',w:7,s:i+1})}
 SPD(1300,600,44,560,1500,'#fff7c0',26,1);
 // fala pieniędzy z okna w dół w lewo
 blob([[1990,560],[1700,640],[1450,800],[1150,860],[800,850],[430,790],[170,820],[60,930],[-80,960],[-80,1200],[2000,1200]],{f:'#2c8f4a',w:14});blob([[1990,680],[1500,890],[1100,950],[700,930],[380,880],[120,960],[-80,1040],[-80,1200],[2000,1200]],{f:'#3fb35e',w:0});
 for(let i=0;i<92;i++){const x=-20+rnd(i,3)*1980,b=x>1450?640+(1990-x)*.3:x>400?850:830+(400-x)*.35,y=b+30+rnd(i,4)*(1130-b);B1(x,y,150+(y-700)*.17,rnd(i,5)*2.4-1.2,.75+rnd(i,6)*.3,i%3?'#b9ec9a':'#dcf7b8')}
 // przechodnie porwani przez falę
 [[90,850,.5,600],[760,470,.0001,604],[1820,760,.6,607]].forEach(([x,y,s,id],i)=>guy(x,y+190,s*1.25,t+i,{id,fem:i==1,hat:['bowler','cloche','fedora'][i],pose:'up',mouth:'O',nosh:1,nolegs:1,eye:{lid:0,lx:.9,ly:-.8}}));
 // łóżko-rakieta
 at(1075,1075,1.5,()=>{X.scale(-1,1);BED(0,0,1,t,1925,{st:'sit',price:'$0',pz:74,foot:0,H:{hf:[215,-560],hb:[-185,-560],mouth:'laugh',eye:{lid:0,lx:.5,ly:0,brow:1.5,ps:.8},rim:9}})},.12);
 SOLE(505,640,1.35,-.14);
 at(255,555,1.15,()=>{curve([[185,-90],[120,-84],[60,-30]],9,'#fffaf0',3);poly([[80,-64],[40,-104],[-190,-84],[-180,84],[50,70],[84,20]],{f:'#fff0b8',w:11});shape(ell(48,-20,13,13),{f:'#d8261c',w:5});txt('$0',-74,4,150,'#d8261c')},.1);
 for(let i=0;i<42;i++){const x=20+rnd(i,3)*1880,y=745+rnd(i,4)*330;if(y<900&&x>640&&x<1650)continue;if(x<640&&y<900)continue;B1(x,y,190+rnd(i,7)*80,rnd(i,5)*2.6-1.3,.7+rnd(i,6)*.4,i%3?'#b9ec9a':'#dcf7b8')}
 [[830,620,120,.5,.8],[1845,420,170,-.4,.9],[930,400,130,.3,.7],[1760,130,150,.5,1],[1700,700,210,-.5,.9],[70,330,150,.6,1],[620,330,120,-.5,.8],[1575,60,120,-.7,.7]].forEach(q=>B1(...q));
 [[900,520,40,.7],[1640,480,54,.8],[700,730,60,1],[1790,600,66,.6],[1210,950,62,1],[260,985,76,.9],[940,1010,60,.7],[1500,985,82,1],[300,770,46,.7]].forEach(q=>CN(...q));
 [[1735,520,1.4,.5],[1130,790,1.0,2],[1860,250,1.2,1],[1840,790,1.5,.4],[850,735,.9,1],[1000,370,.7,2.2]].forEach((q,i)=>SHARD(...q,i));
 HL('STUCK IN 1925',44,142,143,{r:-.035,g:['#ffffff','#ffffff','#ffe9c0']});HL('MAKE $1 BILLION',44,968,158,{r:-.02})},
B:()=>{const t=1.2;cam(960,540,1);const zz=[[1010,-60],[860,250],[960,300],[800,620],[905,665],[730,1140]];
 // lewo: 1925, bieda
 Rf(-100,-100,1200,1300,'#3f5f8c');rays(400,620,'#4f73a4',1,.2,16);skyline(-40,250,1100,560,'#2e4873',5);Rf(-100,800,1200,400,'#dfe8f0');for(let i=0;i<46;i++)fill(ell(rnd(i,2)*950,rnd(i,3)*1080,5+rnd(i,4)*9),'#fff',.95);
 at(395,1330,1.62,()=>hero(0,0,1,t,{nosh:1,nolegs:1,slv:'#8a7a68',slvD:'#6a5a4c',hb:[-150,-250],hf:[168,-250],mouth:'sad',eye:{lid:0,lx:.7,ly:-.2,ang:1.3,brow:.8,ps:.85},rim:9,last:()=>{[-1,1].forEach(q=>blob([[q*70,-228],[q*122,-212],[q*134,-128],[q*92,-120]],{f:'#fffaf0',w:6}))}}));
 // prawo: miliard
 X.save();path([...zz,[2100,1200],[2100,-100]]);X.clip();Rf(600,-100,1500,1300,'#ff8a00');rays(1400,560,'#ffc81f',1,.3,17);glow(1400,560,820,'rgba(255,250,190,1)');SPD(1400,560,40,600,1500,'#fff6b0',28,1);
 blob([[600,980],[900,860],[1150,800],[1420,780],[1700,810],[2000,740],[2050,1200],[600,1200]],{f:'#1f8f49',w:14});for(let i=0;i<70;i++){const x=700+rnd(i,3)*1260,y=830+rnd(i,4)*270;B1(x,y,170+rnd(i,7)*50,rnd(i,5)*2.4-1.2,.75+rnd(i,6)*.3,i%3?'#b9ec9a':'#dcf7b8')}
 at(1410,1235,1.42,()=>hero(0,0,1,t,{nosh:1,nolegs:1,hb:[-190,-520],hf:[205,-540],mouth:'laugh',rim:9,hat:'top',hatc:'#241a3a',band:'#ffc928',eye:{lid:0,lx:.2},face:lk=>{poly(rrect(-50+lk,-40,70,62,18),{f:'#0d0a1c',w:6});poly(rrect(20+lk,-40,66,62,18),{f:'#0d0a1c',w:6});stroke([[-78,-24],[-46+lk,-24]],9,INK);[-36,34].forEach(q=>stroke([[q+lk,4],[q+24+lk,-26]],8,'#fff',2,.3))},bowt:1,prop:e=>{for(let i=0;i<5;i++)at(e[0]+8,e[1]-40,1,()=>at(0,-46,1,()=>bill(150,{t:'$100',w:5}),1.57),-.75+i*.36)},propB:e=>{for(let i=0;i<5;i++)at(e[0]-8,e[1]-40,1,()=>at(0,-46,1,()=>bill(150,{t:'$100',w:5}),1.57),-.75+i*.36)}}));
 [[1040,560,150,.5,.8],[1840,330,170,-.5,.9],[1820,640,190,.6,1],[960,820,200,-.4,1],[1760,960,240,.3,1],[1080,1000,250,-.3,1]].forEach(q=>B1(...q));[[1010,690,56,.8],[1890,480,60,.7],[1690,840,80,1],[1120,690,60,.9],[1880,820,64,.6],[1700,1010,92,1],[1590,330,44,.7]].forEach(q=>CN(...q));X.restore();
 stroke(zz,44,INK,3,0);stroke(zz,24,'#ffffff',3,0);
 at(700,890,1,()=>{poly([[80,-50],[40,-100],[-170,-84],[-160,84],[50,76],[84,20]],{f:'#fff0b8',w:11});shape(ell(48,-14,13,13),{f:'#3f5f8c',w:5});txt('$0',-62,4,150,'#d8261c')},-.12);
 HL('1925',60,125,210,{r:-.03,g:['#ffffff','#ffffff','#c9dcf4']});HL('2026',1410,120,190,{al:'center',r:.02,g:['#ffffff','#ffffff','#fff0a0']});HL('$1 BILLION',985,905,142,{r:-.02});},
C:()=>{const t=1.2;cam(960,540,1);Rf(-100,-100,2200,1300,'#3a0d3f');rays(1050,560,'#5a1550',1,.2,17);glow(1050,600,1000,'rgba(255,90,40,.85)');skyline(-60,430,1000,700,'#260a30',3);skyline(980,480,1000,640,'#260a30',8);
 // wykres: w górę, potem krach
 const p=[[-60,770],[200,735],[330,755],[560,690],[700,715],[930,640],[1160,655],[1480,470]];const c=p;fill([...c,[1480,1200],[-60,1200]],'#1f9f55',.95);for(let i=0;i<30;i++){const k=i/29*1480;Rf(k,300,5,900,'#fff',.06)}stroke(c,58,INK,3,0);stroke(c,34,'#5dff8f',3,0);
 const q=[[1480,470],[1620,700],[1580,735],[1720,1000]];stroke(q,86,INK,3,0);poly([[1580,960],[1880,900],[1790,1150]],{f:'#ff2f2a',w:16});stroke(q,56,'#ff2f2a',3,0);
 at(1560,300,1,()=>{STAR(0,0,300,'#fff','#ffe23a',15);HL('1929',0,-22,128,{al:'center',r:-.06,g:['#ff5a4a','#e8201c','#b80f18']});HL('CRASH',0,86,84,{al:'center',r:-.06,g:['#ffffff','#ffffff']})});
 at(1000,708,1.0,()=>hero(0,0,1,t,{nosh:1,step:1.35,run:1,pose:'hips',rot:-.16,hf:[215,-430],hb:[-215,-330],mouth:'O',eye:{lid:0,lx:.9,ly:-.1,brow:1.5,ps:.7},rim:10,propB:e=>{}}),0);
 at(575,545,1.65,()=>bag(0,0,1,'$'),.9);
 for(let i=0;i<20;i++){const k=i/19;B1(640-k*640+(rnd(i,2)-.5)*150,170+(rnd(i,3)-.5)*230,130+rnd(i,4)*70,rnd(i,5)*2.4-1.2,.7+rnd(i,6)*.4,i%3?'#b9ec9a':'#dcf7b8')}
 at(95,750,1.28,()=>bull(0,0,1,t,{step:2.1,nosh:1,eye:{lid:.12,lx:1,ly:0,ps:.8},face:()=>{poly([[-18,-66],[22,-40],[20,-26],[-20,-50]],{f:'#2a0f1a',w:4});poly([[80,-66],[34,-40],[36,-26],[82,-50]],{f:'#2a0f1a',w:4})},c:'#c2361f'}),-.1);
 [[1230,140,50,1],[780,170,50,.9],[1330,560,46,.7],[1770,620,56,.8],[1850,790,64,.7]].forEach(z=>CN(...z));
 HL('100 YEARS TO MAKE',50,790,100,{r:-.02,g:['#ffffff','#ffffff','#d8ffe4']});HL('$1 BILLION',44,968,200,{r:-.02})}
};
(async()=>{const out=process.argv[2],pick=(process.argv[3]||'A,B,C').split(',');fs.mkdirSync(out,{recursive:true});const b=await chromium.launch({args:['--allow-file-access-from-files']});const p=await b.newPage({viewport:{width:1920,height:1080}});p.on('pageerror',e=>console.log('BŁĄD',e.message));p.on('console',m=>m.type()=='error'&&console.log(m.text()));await p.goto('file://'+path.resolve(__dirname,'page.html'));
await p.evaluate(async()=>{await document.fonts.load('40px Hand');await document.fonts.load('40px Slab');init(document.getElementById('c'))});await p.evaluate('('+LIB.toString()+')()');
for(const k of pick){const d=await p.evaluate(f=>{X.setTransform(1,0,0,1,0,0);X.globalAlpha=1;X.save();eval('('+f+')()');X.restore();return document.getElementById('c').toDataURL('image/png')},D[k].toString()).catch(e=>console.log(k,e.message));if(d)fs.writeFileSync(`${out}/${k}.png`,Buffer.from(d.split(',')[1],'base64'))}await b.close()})()
