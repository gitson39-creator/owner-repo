const DUR=15;
function sky(c1,c2,c3,sx,sy,R,t){const g=X.createLinearGradient(0,-300,0,760);g.addColorStop(0,c1);g.addColorStop(1,c2);X.fillStyle=g;X.fillRect(-1200,-900,4400,1700);X.globalAlpha=.35;for(let i=0;i<46;i++){X.fillStyle=c3;X.fillRect(-1200+rnd(i,4)*2600,-600+i*29,500+rnd(i,6)*1900,3+rnd(i,5)*3)}X.globalAlpha=1;X.fillStyle='#fff1bf';X.globalAlpha=.35;path(ell(sx,sy,R*1.5));X.fill();X.globalAlpha=1;shape(ell(sx,sy,R),{f:'#fff1bf',w:0,s:2});
 for(let i=0;i<22;i++){const a=i/22*6.283+t*.05,l=i%2?40:80;stroke([[sx+Math.cos(a)*R*1.65,sy+Math.sin(a)*R*1.65],[sx+Math.cos(a)*(R*1.65+l),sy+Math.sin(a)*(R*1.65+l)]],7,'#fff1bf',i)}}
function pyr(x,y,w,h,s,o={}){const top=o.top??1;const p=top<1?[[x-w/2,y],[x-w/2*(1-top),y-h*top],[x+w/2*(1-top),y-h*top],[x+w/2,y]]:[[x-w/2,y],[x,y-h],[x+w/2,y]];const q=shape(p,{f:o.f||'#e9b264',s,w:7,a:2.6});X.save();path(q);X.clip();X.fillStyle=o.d||'#b9713c';X.globalAlpha=.9;path([[x+w*.09,y],[x+(top<1?w*.09:0),y-h],[x+w,y-h],[x+w,y]]);X.fill();X.globalAlpha=1;const n=Math.round(h/34);for(let r=0;r<n;r++){const yy=y-r*34;stroke([[x-w/2,yy],[x+w/2,yy]],3,'#7d4726',s+r,1.5);for(let c=0;c<w/74;c++)if(rnd(c,r+s)>.25)stroke([[x-w/2+c*74+(r%2)*37,yy],[x-w/2+c*74+(r%2)*37,yy-34]],3,'#7d4726',c)}X.restore()}
function palm(x,y,h,s,t){const sw=Math.sin(t*1.4+s)*14;const p=[];for(let i=0;i<=8;i++)p.push([x+Math.sin(i/8*1.4)*50+sw*i/8,y-h*i/8]);const L=p.map((q,i)=>[q[0]-19+i,q[1]]),R=p.map((q,i)=>[q[0]+19-i,q[1]]).reverse();shape(L.concat(R),{f:'#a8693a',s,h:{g:20,w:8,from:.2,to:1}});const[a,b]=p[8];for(let i=0;i<8;i++){const q=-3.5+i*.57,l=150+rnd(i,s)*40,ex=a+Math.cos(q)*l,ey=b+Math.sin(q)*l*.6+66+Math.sin(t*2+i)*7,mx=a+Math.cos(q)*l*.55,my=b+Math.sin(q)*l*.75-26;shape([[a,b-8],[mx,my-18],[ex,ey],[mx,my+20]],{f:i%2?'#4f9a6b':'#2f7d60',s:s+i,w:5})}}
function cat(x,y,s,t,o={}){X.save();X.translate(x,y);X.scale(s,s);const tw=Math.sin(t*3)*20;stroke([[40,-14],[92,-8],[112,-46+tw*.4],[98+tw*.6,-88]],15,'#17182c',3);shape([[-40,0],[-46,-50],[-18,-96],[30,-70],[54,0]],{sm:2,f:'#17182c',w:4,s:2});shape([[-62,-150],[-56,-184],[-34,-160],[-10,-160],[8,-186],[16,-146],[8,-104],[-22,-92],[-54,-106]],{f:'#17182c',w:4,s:4});const bl=fr(t*.31)>.95?1:0;[-38,-6].forEach(q=>{X.fillStyle='#f2c230';path(ell(q,-134,10,bl?1.5:9));X.fill();X.fillStyle='#111';path(ell(q+(o.lx||0)*4,-134,3,bl?1:8));X.fill()});X.restore()}
function camel(x,y,s,t,o={}){X.save();X.translate(x,y);X.scale(s,s);const n=o.n||0;const G='#cf9350';shape([[260,520],[180,200],[250,90],[360,-10],[480,120],[700,150],[700,520]],{f:G,sm:2,s:41,h:{g:18,w:8,from:.7,to:1}});shape([[150,60],[240,30],[290,140],[330,330],[250,430],[190,330],[170,180]],{f:G,sm:2,s:42,w:8,h:{g:16,w:8,from:.55,to:1}});X.translate(200,70);X.rotate(n);shape([[-10,-70],[30,-124],[56,-70]],{f:'#a06a35',s:43,w:7});shape([[70,-60],[40,-88],[-30,-86],[-100,-50],[-190,-30],[-214,10],[-196,46],[-130,58],[-50,50],[40,52],[86,10]],{f:G,sm:2,s:44,w:8,h:{g:15,w:6,from:.7,to:1.1}});const ch=Math.sin(t*9)*8;shape([[-196,30],[-120,46],[-70,60+ch],[-130,82+ch],[-190,66+ch]],{f:'#bb7f41',sm:2,s:45,w:7});stroke([[-196,-2],[-184,6]],8,INK);eyes(-34,-38,21,{gp:1,skin:G,lid:.38,lx:-.8,ly:.5});stroke([[-140,-44],[-120,56]],10,'#b3322c',4);stroke([[60,-60],[52,50]],10,'#b3322c',5);X.restore()}
function sand(y,c,d,s){shape([[-1200,y+10],[-300,y-26],[500,y+14],[1300,y-22],[2200,y+18],[3200,y],[3200,1900],[-1200,1900]],{f:c,s,w:7});for(let i=0;i<70;i++){const a=-900+rnd(i,s)*3700,b=y+40+rnd(i,s+1)*rnd(i,s+7)*620;stroke([[a,b],[a+70+rnd(i,s+2)*170,b+4]],4+b/300,d,i)}}
function bg(t,o={}){sky('#5fc0c4','#fbe3a6','#fff',1480,170,95,t);X.save();X.translate((o.px||0)*.35,0);pyr(330,640,900,520,51);pyr(1240,640,760,430,52,{top:.62});
 // robotnicy i blok na rampie
 shape([[860,642],[1100,372],[1140,372],[1010,642]],{f:'#c98d4d',s:53});for(let i=0;i<9;i++){const u=fr(i/9+t*.05),x=mix(900,1108,u),y=mix(620,372,u);X.fillStyle=INK;path(ell(x,y-26,6));X.fill();stroke([[x,y-20],[x+3,y]],8,i%3?'#c23b2f':INK,i)}shape(rect(1160,336,70,36),{f:'#f0c37e',s:54,w:5});pyr(1790,640,460,250,55);X.restore();sand(636,'#f1cf8c','#c99755',56)}
function hud(t,txtv,y,o={}){X.save();X.translate(300,mix(-260,0,y));X.rotate(Math.sin(t*3)*.01*(2-y));stroke([[-110,-60],[-110,70]],5,INK);stroke([[110,-60],[110,70]],5,INK);shape([[-190,70],[-120,70],[-90,40],[90,40],[120,70],[190,70],[200,210],[-200,210]],{f:'#e2a83a',s:71,w:8});txt('BATTERY',0,74,38);shape(rect(-165,102,330,84),{f:o.dead?'#2a2338':'#fdf3da',s:72,w:7});X.save();X.beginPath();X.rect(-165,102,330,84);X.clip();txt(txtv,0,o.ny??146,70,o.dead?'#ff6a4d':INK);X.restore();shape(rect(-90,214,180,42),{f:'#1b1f3a',w:0,s:73});txt('2500 BC',0,237,34,'#fff6df');X.restore()}
function rays(x,y,c,al,t){X.save();X.globalAlpha=al;X.fillStyle=c;for(let i=0;i<18;i++){const a=i/18*6.283+t*.12;path([[x,y],[x+Math.cos(a)*2600,y+Math.sin(a)*2600],[x+Math.cos(a+.17)*2600,y+Math.sin(a+.17)*2600]]);X.fill()}X.restore()}
const heroPhone=(on,scr)=>f=>{X.save();X.translate(f[0]+16,f[1]-44);X.rotate(.08);phone(104,176,{w:0,rim:9,on});if(scr)scr();X.restore()};
const blink=t=>fr(t*.37+.2)>.955?1:0;
function cam(x,y,z){X.translate(960,540);X.scale(z,z);X.translate(-x,-y)}
const BL=(x,y,w,h,s)=>shape(rect(x,y,w,h),{f:'#e6b56c',s,w:7,h:{g:20,w:8,from:.75,to:1,c:'#8a5128'}});
function crowd(t,k){[[250,985,.92,1],[470,1040,1.0,2],[1450,1040,1.0,4],[1680,985,.92,7],[70,1050,1.02,3],[1880,1050,1.02,5]].forEach(([x,y,s,id],i)=>{const q=back(P(t,k.at+i*.09,.35));const kn=k.kneel?q:0;man(x,y,s,t,{id,kneel:kn,up:kn>.55&&fr(id*.37)>.3,wow:k.wow?P(t,k.wow,.2):0,tilt:0,eye:{lx:x<960?.9:-.9,ly:-.5,lid:Math.max(blink(t+id*.61),k.lid||0)}})})}
const A2=3.5,A3=7.02,A4=11.0;
function draw(t){X.fillStyle='#000';X.fillRect(0,0,1920,1080);X.save();
 if(t<A2){ // 1: wielbłąd budzi bohatera, odjazd, tablica
  const z=t<1.05?mix(2.05,1.95,eio(t/1.05)):mix(1.95,1,eio(P(t,1.05,1.0)))+.0,cx=mix(700,960,eio(P(t,1.05,1))),cy=mix(820,540,eio(P(t,1.05,1)));cam(cx+Math.sin(t)*4,cy,z*(1+t*.006));bg(t);palm(1700,760,430,61,t);palm(1840,800,330,62,t+2);
  const up=back(P(t,.95,.42));
  sign(1110,mix(1500,720,back(P(t,1.5,.45))),430,190,['ANCIENT EGYPT','2500 BC'],64,{r:-.03+Math.sin(t*5)*.012*(1-P(t,1.9,.6))});
  if(P(t,1.5,.45)>0)stroke([[1110,mix(1600,816,back(P(t,1.5,.45)))],[1112,1000]],20,'#8a5128',6);
  hero(700,1010+(1-up)*330,.86,t,{rot:(1-up)*-.12,hb:up>.5?[-150,-330]:[-105,-280],hf:up>.5?[mix(110,130,up),mix(-300,-470,P(t,2.0,.3))]:[120,-280],bf:t>1.95?1:-1,prop:t>2.0?heroPhone(1,()=>{txt('3%',2,-44,56,'#1c4f4a')}):null,eye:{lid:t<.72?1:(t<.82?.4:blink(t)),lx:t<1.7?-.9:.5,ly:t<1.7?-.2:-.4,brow:t>.8?.9:0},mouth:t<.72?'flat':t<1.6?'o':'smirk',tilt:t<.72?-.1:.04*Math.sin(t*4)});
  shape([[430,1130],[470,940],[560,902],[700,926],[830,896],[930,944],[980,1130]],{f:'#f1cf8c',sm:2,s:57,w:7,h:{g:18,w:5,from:.7,to:1,c:'#c99755'}});
  if(up>0&&up<1.2&&t<1.7)for(let i=0;i<16;i++){const u=P(t,.95,.7),a=-3+rnd(i,8)*2.9;X.globalAlpha=1-u;shape(ell(700+Math.cos(a)*u*330,900+Math.sin(a)*u*330+u*u*200,14+rnd(i,9)*16),{f:'#fff0c4',s:i,w:0});X.globalAlpha=1}
  const lk=Math.sin(t*8)*.5+.5;camel(mix(960,1400,eio(P(t,.95,.6))),mix(640,560,eio(P(t,.95,.6))),.62,t,{n:t<.95?-.22+lk*.12:.1-.05*Math.sin(t*2)});
  cat(210,1010,.95,t,{lx:1});X.restore();hud(t,t<2.34?'100%':'3%',eo(P(t,1.9,.4)),{});if(t>2.3&&t<2.42){X.fillStyle='#fff';X.globalAlpha=.25;X.fillRect(0,0,1920,1080);X.globalAlpha=1}
 }else if(t<A3){ // 2: podniesiony telefon, klękanie
  const u=t-A2;cam(960,540-u*6,1.0+eio(u/3.5)*.13);bg(t,{px:-60-u*10});X.fillStyle='#fff3cf';X.globalAlpha=.34;X.fillRect(-300,-300,2600,1700);X.globalAlpha=1;const pw=eo(P(t,4.45,.4));rays(1120,330,'#fff8dc',.62*pw,t);
  crowd(t,{at:4.68,kneel:1,wow:4.5});BL(720,900,480,180,63);BL(690,1030,540,120,64);
  const r=back(P(t,4.3,.4));hero(950,905,.9,t,{bf:1,hf:[mix(150,170,r),mix(-420,-610,r)],hb:[-96,-262],prop:heroPhone(1,()=>{X.fillStyle='#ffe04a';X.translate(0,-36);path(ell(0,0,26));X.fill();for(let i=0;i<8;i++){const a=i*.785+t*2;stroke([[Math.cos(a)*34,Math.sin(a)*34],[Math.cos(a)*44,Math.sin(a)*44]],6,'#ffb300')}}),eye:{lid:Math.max(.3,blink(t)),lx:t>5.75?-.1:.7,ly:t>5.75?0:-.6,brow:t>5.6?1:.2},mouth:t>5.5?'grin':'smirk',tilt:-.06});
  if(t>4.7)for(let i=0;i<22;i++){const u2=fr(t*.4+rnd(i,3)),x=rnd(i,4)*1900;X.save();X.translate(x+Math.sin(t*3+i)*30,-100+u2*1000);X.rotate(t*3+i);shape(ell(0,0,17,8,0,14),{f:['#e8604c','#f7a8a0','#fff6df'][i%3],w:4,s:i});X.restore()}
  X.restore();hud(t,'3%',1)
 }else if(t<A4){ // 3: ekran telefonu
  X.fillStyle='#e6a94f';X.fillRect(0,0,1920,1080);cam(960,540,1+P(t,A3,4)*.07);rays(960,560,'#f3c776',.8,t*.6);for(let i=0;i<40;i++)stroke([[-100,i*32],[2100,i*32+4]],3,'#d4923c',i);
  const dy=mix(900,0,back(P(t,A3,.35)));X.save();X.translate(960,560+dy);X.rotate(-.03+Math.sin(t*1.6)*.008);phone(560,900,{w:0,rim:16});
  X.fillStyle='#1c4f4a';txt('2500 BC',-130,-335,46,'#1c4f4a');shape(rect(150,-356,60,34),{f:'#c9f2e4',w:5,s:3});X.fillStyle='#e0442e';X.fillRect(154,-352,9,26);
  for(let i=0;i<4;i++){const on=t<8.6&&Math.floor(t*5)%5>i;shape(rect(-150+i*78,-40-i*46-40,56,40+i*46),{f:on?'#4fae8c':'#a5d6c6',w:6,s:80+i})}
  if(t<8.55)txt('SEARCHING'+'.'.repeat(Math.floor(t*4)%4),0,70,70,'#1c4f4a');
  const k=back(P(t,8.6,.25));if(k>0){X.save();X.translate(0,-120);X.scale(k,k);stroke([[-170,-120],[170,130]],34,'#e0442e',2,3);stroke([[170,-120],[-170,130]],34,'#e0442e',3,3);X.restore()}
  if(t>9.55){const k2=back(P(t,9.6,.25));X.save();X.translate(0,80);X.scale(k2,k2);txt('NO SIGNAL',0,0,100,'#b92c1c');X.restore()}
  if(t>10.45){const k3=back(P(t,10.5,.3)),yr=Math.round(4479*eo(P(t,10.55,.5)));X.save();X.translate(0,232);X.scale(1,k3);sign(0,0,440,170,['NEXT TOWER IN',yr.toLocaleString('en-US')+' YEARS'],56,{f:'#ffdf5e'});X.restore()}
  X.restore();
  // palec i ogon kota
  const tp=Math.max(0,Math.sin(t*7))*(t<8.5&&t>7.5?1:0);limb([1980,1240],[1290-tp*60,790-tp*90+dy],420,420,1,150,110,{f:HD,w:0,rim:14,s:90,h:{c:HDD,g:18,w:9,from:.7,to:1}});hand(1290-tp*60,790-tp*90+dy,-2.55,SK,{w:0,k:2.5,rim:6,c:'#123f75'});X.restore();
 }else{ // 4: puenta
  const u=t-A4,dead=t>12.2;cam(960,548,1.1-eio(u/3.5)*.08);bg(t,{px:30});const dk=dead?eo(P(t,12.2,.3)):0;
  crowd(t,{at:99,lid:.42});BL(720,900,480,180,63);BL(690,1030,540,120,64);
  hero(950,905,.9,t,{bf:1,hf:[mix(150,104,dk),mix(-430,-300,dk)],hb:[-96,-262],prop:heroPhone(dead?0:1,()=>{if(!dead)txt('1%',2,-44,58,'#b92c1c')}),eye:{lid:Math.max(dead?.35:0,blink(t)),lx:t>12.9?0:.8,ly:t>12.9?0:.35,brow:dead?-.6:.7},mouth:dead?'flat':'o',tilt:dead?.05:-.03});
  const s4=back(P(t,13.05,.35));if(s4>0){X.save();X.translate(1450,mix(1300,560,s4));stroke([[0,60],[0,460]],20,'#8a5128',8);sign(0,0,330,170,'NEXT!',120,{r:.06+Math.sin(t*6)*.02,c:'#c22f22'});X.restore();hand(1450,mix(1500,770,s4),-1.57,CREAM,{k:1,s:4,w:6})}
  cat(610,1040,1.05,t,{lx:.8});X.restore();hud(t,dead?'0%':'1%',1,{dead});
  // iris na kota
  if(t>13.95){const R=t<14.6?mix(1600,190,eo(P(t,13.95,.5))):mix(190,0,eio(P(t,14.6,.25)));X.save();X.beginPath();X.rect(0,0,1920,1080);X.moveTo(585+R,925);X.arc(585,925,Math.max(R,.01),0,6.2832,true);X.fillStyle='#14162b';X.fill();X.restore()}
 }
 // faktura: ziarno, winieta
 const v=X.createRadialGradient(960,540,520,960,540,1180);v.addColorStop(0,'rgba(60,20,10,0)');v.addColorStop(1,'rgba(50,16,20,.42)');X.fillStyle=v;X.fillRect(0,0,1920,1080);X.globalCompositeOperation='multiply';X.globalAlpha=.5;X.drawImage(GR,0,0);X.globalAlpha=1;X.globalCompositeOperation='source-over';
}
let GR;function init(c){X=c.getContext('2d');GR=document.createElement('canvas');GR.width=1920;GR.height=1080;const g=GR.getContext('2d'),d=g.createImageData(1920,1080);for(let i=0;i<d.data.length;i+=4){const n=235+rnd(i*.013,1)*20;d.data[i]=n;d.data[i+1]=n-1;d.data[i+2]=n-5;d.data[i+3]=255}g.putImageData(d,0,0)}
