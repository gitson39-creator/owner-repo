// ===== 7. MAKLER, WALL STREET 1928-29 =====
const BRO=(x,y,s,t,o)=>guy(x,y,s,t,{id:140,fem:false,b:'barrel',sk:SKN[0],coat:'#7a3f4a',hat:'none',hair:'#3a2a22',must:1,head:'round',nose:'bulb',bow:1,tie:'#f2c23c',...o});
const COATF=(top,hip)=>{poly([[-92,top+8],[-40,top-14],[-20,top+60],[-26,hip+110],[-100,hip+110]],{f:'#6a4a36',w:0});poly([[92,top+8],[40,top-14],[24,top+60],[30,hip+110],[100,hip+110]],{f:'#7d5a42',w:0});[[-60,top+40],[62,top+40]].forEach(([x,y],i)=>poly([[x-22,y-50],[x+20,y-46],[x+(i?-26:30),y+40]],{f:'#5a3a2a',w:0}));[0,1,2].forEach(i=>fill(ell(44,top+110+i*46,6,6,0,8),'#e6cf9a'))};
const COAT={slv:'#7d5a42',slvD:'#6a4a36',coatF:COATF};
const rcaP=(e,s=1)=>at(e[0]+20,e[1]-30,s,()=>{for(let i=2;i>=0;i--)poly(rect(-80+i*8,-56-i*8,160,108),{f:'#e6f0ec',w:5});txt('RCA',0,-18,50,'#1d3a34');txt('SHARES',0,26,28,'#1d3a34')},-.08);
SC('g1',(u,d,t)=>{const pu=W('g1','put'),ra=W('g1','radio'),ca=W('g1','cash'),bo=W('g1','borrowing'),kn=W('g1','know'),n28=T('g2'),fo=W('g2','four'),ea=W('g2','earl'),es=W('g2','earl',1),fi=W('g2','fine'),g3=T('g3'),da=W('g3','date'),oc=W('g3','october'),g4=T('g4'),se=W('g4','sell'),tx=W('g4','taxes'),wa=W('g4','walk'),few=W('g4','few'),fa=W('g4','falls');NWT.g2=[n28+.6,fo+1];NWT.g4=[tx-.2,tx+1];
 camK(t,[[T('g1'),960,540,1.0],[pu,960,560,1.16],[ra,900,470,1.12],[ca-.3,1000,560,1.24],[bo-.6,960,520,1.06],[n28,880,430,1.22],[ea-.3,700,520,1.16],[g3,980,520,1.04],[da,800,500,1.2],[g4,980,540,1.14],[tx-.3,1000,540,1.2],[wa-.2,900,540,1.02],[fa,960,520,1.0]]);
 broker(t,1929);const crash=t>few-.2;
 const v=t<n28+.3?85:Math.round(mix(85,420,eio((t-n28-.3)/(fo-n28+.5))));
 if(t>ra-.4)priceB(930,310,'RCA',crash?'CRASH':'$'+(t>g3?Math.round(mix(420,505,cl((t-g3)/4))):v),crash?'#ff8a7a':'#9fe0a8');
 // makler za biurkiem
 GA(BRO,t,[[T('g1'),{x:1330,y:930,s:.94,pose:'hips',flip:1,mouth:'smile',eye:{lx:.7,lid:.2},nolegs:1,nosh:1}],[ca,{pose:'give',mouth:'O',eye:{lid:0,lx:.8}}],[bo,{pose:'shrug',mouth:'laugh'}],[n28,{pose:'up',mouth:'laugh'}],[ea,{pose:'hips',mouth:'smile'}],[g3,{pose:'up',mouth:'talk'}],[g4,{pose:'hold',mouth:'o',eye:{lid:0,lx:.8}}],[tx+.4,{pose:'hips',mouth:'flat'}],[few,{pose:'face',mouth:'O',eye:{lid:0,lx:.2,ang:1}}]]);
 bdesk(1080,1620);tickerM(1520,692,.9,t,{sp:crash?40:9});if(t>pu&&t<g4)cashP(1230,690,.8,t<n28?6:2);
 // Earl
 if(on(t,ea-1.2,g3+.4))GA(EA,t,[[ea-1.2,{x:-260,y:980,s:.92,eye:{lid:.3,lx:.8}}],[ea-1.19,{x:250,v:560}],[ea+.6,{pose:'hold',prop:e=>cookie(e[0]+10,e[1]-26,28)}],[es,{mouth:'smile',pose:'hips',prop:null}],[fi,{pose:'hat',mouth:'smile'}],[fi+.7,{x:-400,v:700,pose:null}]]);
 if(on(t,fi-.1,g3))sayB(330,330,260,110,()=>txt("I'M FINE.",0,3,54,'#2a2238'),{u:t-fi+.1,tx:-20});
 // inwestorzy: HOLD!
 if(on(t,g3-.2,se+.3))[[1010,31],[1210,45],[1820,58]].forEach(([x,i],k)=>GA((a,b,c,q,o)=>guy(a,b,c,q,{id:150+k,fem:k==1,b:['norm','dame','stick'][k],coat:['#3f6a6a','#8a4a35','#3f4f78'][k],hat:['fedora','cloche','boater'][k],...o}),t,[[g3-.2,{x:2300+k*200,y:985+k*10,s:.92}],[g3-.1+k*.1,{x,v:1300}],[g3+1.2+k*.2,{pose:k%2?'point':'up',flip:1,mouth:'laugh',eye:{lx:.8,lid:.1}}],[se-.6,{x:2400,v:900,pose:null}]]));
 if(on(t,g3+.7,da))[[1270,330],[1490,250],[1740,330]].forEach(([x,y],i)=>sayB(x,y,220,104,()=>txt('HOLD!',0,3,58,'#c8372f'),{u:t-g3-.7-i*.25,tx:0}));
 if(on(t,oc-1,g4+.4))think(1060,330,420,380,()=>cal(0,0,.8,'OCTOBER','1929',{z:140}),{u:t-oc+1,hx:660,hy:430});
 if(crash)papers(t,34,{v:2.4});
 HA(t,[[T('g1'),{x:180,y:985,s:.95,pose:'hold',mouth:'grin',eye:EB('happy',t),prop:e=>suitc(e[0]-10,e[1]+150,.8)}],[T('g1')+.1,{x:580,v:300}],[pu,{pose:'give',mouth:'talk',prop:e=>suitc(e[0]+30,e[1]+60,.85)}],[ra,{pose:'point',prop:null,hf:[150,-560],eye:EB('up',t),mouth:'grin'}],[ca,{pose:'cross',hf:null,mouth:'smirk',eye:EB('smug',t)}],[kn,{pose:'hips',mouth:'flat',eye:EB('side',t)}],[n28,{pose:'chin',eye:EB('up',t),mouth:'o'}],[fo,{pose:'up',mouth:'laugh',eye:EB('happy',t)}],[ea,{flip:1,pose:'point',mouth:'talk',eye:EB('happy',t)}],[es,{pose:'hips',mouth:'flat',eye:EB('side',t)}],[g3,{flip:0,pose:'shrug',eye:EB('wow',t),mouth:'o'}],[da,{pose:'chin',eye:EB('up',t),mouth:'flat'}],[g4,{pose:'give',prop:e=>rcaP(e),mouth:'talk',eye:EB('smug',t)}],[se+.8,{pose:'hold',prop:e=>{suitc(e[0]-6,e[1]+140,.95)},mouth:'grin'}],[tx,{pose:'give',prop:e=>stack(e[0]+30,e[1],.7,4),mouth:'flat',eye:EB('dead',t)}],[wa,{x:200,v:230,prop:e=>suitc(e[0]-10,e[1]+150,.95),pose:'hold',mouth:'smirk',eye:EB('smug',t)}],[few+.9,{flip:1,mouth:'smirk',eye:EB('smug',t)}]])});
// ===== 8. BANK OF UNITED STATES =====
const TEL=(x,y,s,t,o)=>guy(x,y,s,t,{id:160,fem:false,b:'stick',sk:SKN[0],coat:'#5a6a4a',hat:'none',head:'egg',must:2,glass:'#2a2238',nolegs:1,nosh:1,...o});
const QUE=(t,xs,o={})=>xs.forEach((x,k)=>GA_(170+k,x,960+(k%2)*22,.9,t,{b:['norm','dame','barrel','stick','pear','dame'][k%6],fem:[0,1,0,0,1,1][k%6]==1,flip:0,mouth:o.m||'sad',eye:o.e||{lid:.1,lx:.9,ang:.8},pose:['hips','chin','cross','hold','hold','hips'][k%6],...o.p}));
SC('h1',(u,d,t)=>{const h2=T('h2'),h3=T('h3'),ad=W('h2','adorable');
 if(t<h3-.1){const st=W('h1','straight'),cd=W('h1','called'),sf=W('h1','safe'),cn=W('h2','coffee');
 camK(t,[[T('h1'),960,540,1.0],[st,960,540,1.12],[cd-.2,970,420,1.2],[sf-.6,900,540,1.16],[h2,760,540,1.14],[cn,640,540,1.24],[ad-.4,800,530,1.2]]);bankIn(t);
 X.save();X.beginPath();X.rect(832,192,256,328);X.clip();TEL(960,760,.86,t,{pose:t>cd?'hold':'give',mouth:'smile',eye:{lx:-.2,lid:.2}});for(let i=0;i<8;i++)Rf(844+i*32,192,7,328,'#e0b84a');Rf(832,250,256,8,'#e0b84a');X.restore();
 if(t>st+.7){cashP(1230,520,.8,7);if(t>st+1.4)at(1230,360,1,()=>{})}
 QUE(t,[1500,1720],{m:'flat',e:{lid:.35,lx:-.8}});
 GA(DO,t,[[h2-.9,{x:-200,y:985,s:.94,age:.2}],[h2-.89,{x:440,v:620}],[h2+.6,{pose:'hold',mouth:'talk',eye:{lid:.3,lx:.8},prop:e=>can(e[0]-6,e[1]+46,.9)}],[ad,{mouth:'flat',eye:{lid:.5,lx:.9}}]]);
 HA(t,[[T('h1'),{x:200,y:985,s:.95,pose:'hold',mouth:'smirk',eye:EB('smug',t),prop:e=>suitc(e[0]-6,e[1]+150,.95)}],[T('h1')+.1,{x:820,v:330}],[st+.3,{pose:'give',hf:[190,-420],prop:t<st+.8?e=>suitc(e[0]+20,e[1]+70,.9):null}],[cd,{pose:'point',hf:[210,-560],mouth:'talk',prop:null,eye:EB('up',t)}],[sf,{pose:'cross',hf:null,mouth:'smirk',eye:EB('smug',t)}],[h2,{flip:1,pose:'hips',mouth:'flat',eye:EB('side',t)}],[ad-.6,{pose:'belly',mouth:'laugh',eye:EB('happy',t)}]]);}
 else{const ln=W('h3','line'),fr_=W('h3','front'),lk=W('h3','locked'),h4=T('h4'),cr=W('h4','crash'),nb=W('h4','nobody'),h5=T('h5'),four=W('h5','four'),yr=W('h5','years'),ct=W('h5','coat');NWT.h3=[h5,h5];NWT.h4=[nb,nb+1.6];
 camK(t,[[h3,760,540,1.0],[ln-.2,420,540,1.2],[fr_-.3,1150,520,1.02],[lk-.4,1430,540,1.34],[h4,1080,500,1.08],[h5,900,520,1.0],[yr-1,1060,540,1.12],[ct-.6,1180,560,1.42]]);bankOut(t);
 const m=t>lk?'O':'sad';QUE(t,[-90,60,200,680,840,1000],{m,p:t>lk+.4&&t<h4+2?{pose:'up'}:{}});
 if(t>lk-.6)poly([[1370,470],[1520,462],[1524,556],[1374,564]],{f:'#fff6dc',w:6}),txt('CLOSED',1447,514,46,'#c8372f',{r:-.05});
 GA(COP,t,[[h3,{x:1660,y:900,s:.94,pose:'cross',flip:1,mouth:'flat',eye:{lid:.3,lx:.8}}],[h5,{pose:'hips'}],[h5+.1,{x:1740}]]);
 HA(t,[[h3,{x:0,y:1000,s:.95,...COAT,age:.4,mouth:'smirk',eye:EB('happy',t)}],[h3+.1,{x:390,v:140}],[ln,{pose:'chin',mouth:'flat',eye:EB('side',t)}],[fr_-.2,{x:1180,v:560,pose:null,mouth:'wavy',eye:EB('worry',t)}],[lk-.3,{pose:'give',hf:[210,-430],mouth:'O',eye:EB('wow',t)}],[h4,{pose:'chin',hf:null,flip:1,mouth:'flat',eye:EB('dead',t)}],[nb,{pose:'shrug',mouth:'wavy',eye:EB('worry',t),flip:0}],[h5,{pose:'hips',mouth:'sad',eye:EB('dead',t)}],[yr,{pose:'face',mouth:'sad',eye:EB('worry',t)}],[ct-1,{pose:'hips',mouth:'flat',eye:EB('down',t,{lx:0})}],[ct+.1,{pose:'shrug',mouth:'wavy',eye:EB('dead',t)}]]);
 if(on(t,h4+.2,h5+.2))think(870,250,560,330,()=>{poly([[-190,-100],[0,-84],[190,-100],[190,96],[0,112],[-190,96]],{f:'#fffaf0',w:7});stroke([[0,-84],[0,112]],5,INK);txt('HISTORY',-96,-52,36,'#8c3f3a');txt('1929',-96,0,52,'#c8372f');txt('CRASH',-96,48,44,'#c8372f');if(t>nb-.2){txt('BANKS',96,-46,38,'#8c3f3a');txt('?',96,30,110,'#8a7f94')}},{u:t-h4-.2,hx:1150,hy:400});
 if(on(t,four-.3,W('h5','insurance')-.4))tagS(760,240,64,'400,000 CUSTOMERS',t-four+.3,{f:'#ffe3a0'});
 if(on(t,W('h5','insurance')-.4,yr-1.4))tagS(1250,240,58,['INSURANCE:','NOT INVENTED YET'],t-W('h5','insurance')+.4,{f:'#f7c8b0'});
 if(on(t,yr-1.3,ct-.4))think(880,260,420,320,()=>cal(0,0,.66,'YEAR',String(1931+Math.min(4,Math.floor((t-yr+1.3)*1.6))),{z:130}),{u:t-yr+1.3,hx:1140,hy:410});
 snow(t,80,.9)}});
const can=(x,y,s)=>at(x,y,s,()=>{poly(rrect(-56,-130,112,130,8),{f:'#a8442f',w:6,h:{from:.78,to:1,g:14,w:6}});shape(ell(0,-130,56,14),{f:'#6a2f26',w:5});[-22,8,26].forEach((q,i)=>at(q,-138,1,()=>bill(60,{t:'$'}),-1.2+i*.5));poly(rect(-46,-96,92,46),{f:'#fff6dc',w:4});txt('COFFEE',0,-71,28,'#5a3018')});
// ===== 9. BAR 1930-34 =====
const BORED=[[455,180,'fedora'],[1070,184,'cloche'],[1450,187,'flatcap']];
const patr=(t,i,x,o={})=>{stool(x);guy(x,836,.86,t,{id:180+i,sit:1,nosh:1,b:['norm','dame','barrel'][i%3],fem:i%3==1,hat:['fedora','cloche','boater'][i%3],...o})};
SC('i1',(u,d,t)=>{const mi=W('i1','minute'),mo=W('i1','moves'),i2=T('i2'),wa=W('i2','warm'),bo=W('i2','bored'),i3=T('i3'),fl=W('i3','flip'),dr=W('i3','draw'),st=W('i3','streets'),re=W('i3','rent'),ho=W('i3','houses'),ja=W('i3','jail'),cu=W('i3','cut'),mn=W('i3','money'),i4=T('i4'),dj=W('i4','jail');
 const A=t<i2-.1;camK(t,[[T('i1'),900,560,.98],[W('i1','laughs'),1080,520,1.2],[mo-.2,1560,500,1.16],[i2-.1,960,560,.98,0],[W('i2','sit'),960,540,1.1],[bo-.8,1100,520,1.2],[i3,860,520,1.2],[dr,860,500,1.42],[cu-.2,960,520,1.2],[i4,960,540,1.02],[dj-1,1000,520,1.14]]);
 const ngt=t>i3;diner(t,1933,{mon:A?'DEC':'',yr:A?1930:1933,dollar:true,cal:1});
 const L=[wob(t,2,8),0];
 if(A){dotB(t,[[T('i1'),{x:960,pose:'hips',mouth:'flat',eye:{lid:.2,lx:-.8},age:.3}],[W('i1','laughs')-.1,{pose:'belly',mouth:'laugh',eye:{lid:.6}}],[W('i1','laughs')+1.6,{pose:'up'}],[mi+.3,{pose:'belly'}],[mo-.3,{x:1740,flip:0,pose:null,mouth:'smile',eye:{lid:.3}}],[mo+.9,{pose:'hold',flip:1,hf:[90+wob(t,9,24),-300],mouth:'smile',eye:{lid:.3,lx:.8}}]]);
  if(t>mo+.4)heroB(t,[[mo+.4,{x:1300,age:.4,...COAT}],[mo+.41,{x:1470,v:300}],[mo+1,{pose:'hold',hb:[-60,-300],hf:[wob(t,9,34)+20,-300],mouth:'flat',eye:EB('dead',t,{lx:.8})}],[mo+2.2,{mouth:'smirk',eye:EB('side',t)}]])}
 else{dotB(t,[[i2-.1,{x:610,pose:'chin',mouth:'flat',eye:{lid:.5,lx:.6},age:.5}],[i3,{eye:{lid:.2,lx:.9}}],[mn,{pose:'hold',mouth:'smile',prop:e=>recp(e)}],[i4+.2,{x:640,pose:'hold',v:200,hb:[-60,-330],hf:[60,-330],prop:null,mouth:'sad',eye:{lid:.3,lx:.8}}]]);
  const K=[[i2-.1,{x:860,age:.5,pose:'chin',mouth:'flat',eye:EB('dead',t)}],[W('i2','sit'),{eye:EB('side',t)}],[bo,{pose:'face',mouth:'wavy'}],[i3,{pose:'hold',mouth:'o',eye:EB('up',t)}],[fl,{pose:'give',hf:[120,-420],mouth:'smirk',eye:EB('smug',t,{ly:.6}),prop:e=>menuF(e,cl((t-fl)/.6))}],[dr,{pose:'hold',prop:null,hb:[-90,-340],hf:[60+wob(t,8,60),-350+wob(t,11,18)],eye:EB('down',t),mouth:'smirk'}],[cu,{hf:null,hb:null,pose:'hold',prop:e=>recp(e,1,t)}],[i4,{pose:'up',prop:null,mouth:'laugh',eye:EB('happy',t)}],[i4+2.4,{pose:'point',mouth:'grin'}]];heroB(t,K)}
 lada(1933);
 if(A){basin(1610,654,1.1,t);plates(1850,650,8);earlS(t,[[T('i1'),{pose:'hips',flip:1,mouth:'flat',eye:{lx:.6},age:.3}],[W('i1','laughs')+.4,{pose:'belly',mouth:'laugh',eye:{lid:.6}}],[mo,{flip:0,pose:'chin',mouth:'smile',eye:{lx:.8}}]]);cup(1090,652,.9,t);
  stool(HX);if(t<mo-.2)HA(t,[[T('i1'),{x:140,y:990,s:.93,...COAT,age:.4,eye:EB('dead',t),mouth:'sad'}],[T('i1')+.1,{x:760,v:360,}],[W('i1','laughs'),{pose:'hips',mouth:'flat',eye:EB('dead',t,{lx:.8})}],[mi+.2,{pose:'shrug',mouth:'wavy'}]]);else if(t<mo+.6)HA(t,[[mo-.2,{x:760,y:990,s:.93,...COAT,age:.4,mouth:'flat',eye:EB('dead',t)}],[mo-.19,{x:-300,v:1300}]])}
 else{
  const bd=cl((t-dr)/(ja+1-dr));if(t>dr)board(880,598,1.1,bd,{l:t>re-.2?'RENT!':''});if(t>ho){house_(1010,560,.9);house_(1050,576,.9,'#c8372f');house_(740,562,.9)}
  const pl=t>i4,B0={mouth:'flat',eye:{lid:.6,lx:.2},pose:'chin'},ev={mouth:'laugh',eye:{lid:.1,lx:.6},pose:'up'};
  [[430,0],[1510,1],[1720,2]].forEach(([x,i])=>{cup(x+(x<900?80:-90),652,.85,0);patr(t,i,x,{flip:x>880,...(t<i3?B0:t<i4?{mouth:'o',eye:{lid:.05,lx:.8},pose:'hold'}:{...ev,pose:i==1?'point':'up'})})});
  if(t<i3)zzz(1750,360,t);
  earlS(t,[[i2-.1,{pose:'chin',mouth:'flat',eye:{lid:.5,lx:.4},flip:1,age:.5}],[i3,{eye:{lid:.1,lx:.9},mouth:'o'}],[mn,{pose:'hold',prop:e=>recp(e),mouth:'smile'}],[i4,{pose:'up',prop:null,mouth:'laugh',eye:{lid:.2,lx:.6}}]],1300);
  if(t>i4+.3){for(let i=0;i<7;i++)if(t>i4+.3+i*.16)house_(1190+(i%4)*50,650-Math.floor(i/4)*46,1.05,i%2?'#c8372f':'#3f9a5a');tagS(1300,250,54,"EARL'S CITY",t-i4-.6,{f:'#ffe3a0'})}
  if(t>dj-.5){const k=back(P(t,dj-.5,.35));at(640,652,[1,k],()=>{for(let i=0;i<7;i++){stroke([[-120+i*40,0],[-120+i*40,-330]],15,INK,3,.2);stroke([[-120+i*40,0],[-120+i*40,-330]],8,'#a9b3bd',3,.2)}poly(rect(-140,-350,280,34),{f:'#8a93a0',w:6});poly(rect(-140,-14,280,20),{f:'#8a93a0',w:5})});tagS(640,250,54,'IN JAIL',t-dj+.2,{f:'#f7c8b0'})}}});
const recp=(e,c,t)=>at(e[0],e[1]-26,1,()=>{for(let i=0;i<3;i++)at(-20+i*22,-6,1,()=>{poly(rect(-26,-40,52,64),{f:'#fff6dc',w:4});txt('$'+[1,5,20][i],0,-8,24,'#2f7a46')},-.2+i*.2);if(c){const a=.25+.25*Math.abs(Math.sin(t*6));[-1,1].forEach(d=>at(64,-20,1,()=>{stroke([[0,0],[-50,0]],9,'#8a93a0',3,.3);shape(ell(20,0,13,10),{f:'#c8372f',w:4})},d*a))}});
const menuF=(e,k)=>at(e[0]+10,e[1]-60,[Math.cos(k*3.14)||.05,1],()=>{poly(rect(-90,-110,180,220),{f:k<.5?'#8c3f3a':'#fff6dc',w:6});if(k<.5)txt('MENU',0,-50,60,'#ffe3a0')});
// ===== 10. DOM LIZZIE MAGIE =====
const LIZ=(x,y,s,t,o)=>guy(x,y,s,t,{id:190,fem:true,b:'dame',sk:SKN[0],hat:'none',hair:'#b9b4bf',brc:'#b9b4bf',head:'round',nose:'tip',coat:'#5f4a7a',dk:'#3a2a50',pearl:1,pt:0,glass:'#c9932f',...o});
SC('i5',(u,d,t)=>{const da=W('i5','darrow'),mi=W('i5','millionaire'),li=W('i5','lizzie'),pa=W('i5','patented'),fh=W('i5','five'),i6=T('i6'),bu=W('i6','bus'),kn=W('i6','knock'),dr=W('i6','door'),sp=W('i6','split');
 if(t<kn+1.5){camK(t,[[T('i5'),900,540,1.0],[da-.4,900,500,1.1],[li-.4,960,500,1.14],[i6,900,540,1.0],[kn-.6,1160,540,1.22]]);magie(t);
  // autobus przyjechał i odjeżdża
  const bx=kf(t,[[T('i5')-.2,260],[T('i5')+1,260],[T('i5')+1.01,-1100,2.4]]);if(bx>-1000)at(bx,1040,1,()=>{poly(rrect(-460,-330,760,290,40),{f:'#3e6f9c',w:8});for(let i=0;i<5;i++)poly(rect(-420+i*140,-290,110,100),{f:'#cfe6ee',w:5});txt('NEW YORK – VIRGINIA',-80,-130,54,'#fff6dc');[-290,130].forEach(q=>shape(ell(q,-40,56,56),{f:'#23263f',w:7}))});
  const op=P(t,dr+.1,.4);if(op<1)poly(rect(1190,360,190*(1-op)+10,440),{f:'#3f7a6a',w:6});if(op>0)LIZ(1290,800,.76*Math.min(1,op+.4),t,{pose:'hips',flip:1,mouth:'o',eye:{lid:.05,lx:.7},nosh:1});Rf(1376,356,10,448,'#fff3dc');
  HA(t,[[T('i5'),{x:560,y:960,s:.92,age:.6,pose:'hold',mouth:'smirk',eye:EB('happy',t),prop:e=>board(e[0]-10,e[1]-40,.42,1,{l:0})}],[da-.3,{pose:'chin',prop:null,eye:EB('up',t),mouth:'flat'}],[li-.2,{pose:'point',hf:[190,-500],mouth:'talk',eye:EB('happy',t)}],[fh-.2,{pose:'shrug',hf:null,mouth:'sad',eye:EB('worry',t)}],[bu-.4,{pose:'hold',mouth:'smirk',eye:EB('smug',t),prop:e=>board(e[0]-10,e[1]-40,.42,1,{l:0})}],[bu+.3,{x:1080,v:330}],[kn-.15,{y:900,s:.84,pose:'give',prop:null,hf:[140,-430+Math.abs(Math.sin((t-kn)*14))*30],eye:EB('happy',t)}],[dr+.5,{pose:'hold',hf:null,mouth:'grin',prop:e=>board(e[0]-10,e[1]-40,.42,1,{l:0})}]]);
  if(on(t,kn,kn+.7))txt('KNOCK',1190+wob(t,30,4),440,50,'#fff6dc',{ol:INK,ow:11});
  if(on(t,da-.4,i6))think(1020,290,860,430,()=>{const m=t>li-.3;
   at(-215,190,.44,()=>guy(0,0,1,t,{id:201,fem:false,b:'pear',sk:SKN[0],coat:'#3f5a7a',hat:'fedora',hatc:'#3a4058',must:0,nosh:1,nolegs:0,pose:t>mi-.2?'up':'hips',mouth:t>mi-.2?'laugh':'smile'}));txt('DARROW',-215,-126,40,'#3f5a7a');
   if(m){Rf(-4,-150,6,300,'#cbbfae');at(200,190,.44,()=>LIZ(0,0,1,t,{pose:t>fh-.2?'shrug':'hold',mouth:t>fh-.2?'sad':'smile',nosh:1}));txt('LIZZIE MAGIE',165,-126,40,'#5f4a7a');if(t>pa-.2){poly(rect(60,-70,86,100),{f:'#fdf3d4',w:4});txt('PATENT',103,-40,22,'#5f4a7a');txt('1904',103,-4,32,'#8c3f3a')}if(t>fh-.2)tagS(165,130,50,'$500',t-fh+.2,{f:'#ffe3a0'})}if(t>mi-.2)tagS(-190,130,50,'$1,000,000',t-mi+.2,{f:'#cfe6c0'})},{u:t-da+.4,hx:640,hy:420});
 }else{camK(t,[[kn,960,560,1.14]]);magieIn(t);
  const k=P(t,sp-.1,.5);LIZ(1290,880,.94,t,{pose:'give',flip:1,mouth:'laugh',eye:{lid:.1,lx:.7},nosh:1});HA(t,[[kn,{x:630,y:880,s:.95,age:.6,nosh:1,pose:'give',mouth:'grin',eye:EB('happy',t)}]]);
  table(420,1500,690,'#8c5a3a',{});clipTo(rect(300,400,660-k*70,400),()=>board(960-k*70,676,1.35,1,{}));clipTo(rect(960+k*70,400,700,400),()=>board(960+k*70,676,1.35,1,{}));if(k>.6){tagS(690,640,64,'50%',t-sp-.3,{f:'#cfe6c0'});tagS(1230,640,64,'50%',t-sp-.45,{f:'#cfe6c0'})}}});
// ===== 11. BAR 1934: 5000 gier =====
SC('i7',(u,d,t)=>{const no=W('i7','no'),cp=W('i7','complicated'),lo=W('i7','long'),yo=W('i7','so'),ha=W('i7','hand');
 camK(t,[[T('i7'),900,520,1.18],[yo-.2,980,560,1.0],[ha,980,540,1.1]]);diner(t,1933,{mon:'DEC',yr:1934,dollar:true});const wk=t>yo-.1,s=Math.sin(t*9);
 dotB(t,[[T('i7'),{x:1000,pose:'chin',mouth:'flat',eye:{lid:.3,lx:-.7},age:.5}],[no,{mouth:'o',eye:{lid:.05,lx:-.7}}],[yo,{x:1000,pose:'write',hf:[60+s*30,-320],mouth:'smile',eye:{lid:.4,ly:.6}}]]);
 heroB(t,[[T('i7'),{x:760,age:.6,pose:'hold',mouth:'o',eye:EB('down',t),prop:e=>letter(e,t>no-.1)}],[no+.2,{mouth:'flat',eye:EB('dead',t)}],[lo,{pose:'shrug',prop:null,mouth:'talk',eye:EB('mad',t)}],[yo,{pose:'hold',hb:[-50,-320],hf:[60-s*40,-330],mouth:'grit',eye:EB('mad',t,{ly:.8})}]]);
 lada(1933);if(wk){const n=Math.floor((t-yo)*9)+3;board(760,628,.55,1,{l:0});board(1000,628,.55,cl(fr(t*.7)*1.2),{l:0});for(let i=0;i<Math.min(n,54);i++){const c=i%6,r=Math.floor(i/6);gamebox(c<3?430+c*0+ (c%3)*0:0,0,.0001)}for(let i=0;i<Math.min(n,60);i++){const c=i%5,r=Math.floor(i/5);gamebox(1490+c*118,652-r*36,.64,{c:['#c8372f','#2f7f86','#c9932f'][(c+r)%3],r:(rnd(i,3)-.5)*.05})}}else cup(1100,652,.9,t);
 stool(HX);earlS(t,[[T('i7'),{pose:'hips',flip:1,mouth:'flat',eye:{lx:.7},age:.5}],[yo,{flip:0,pose:'give',mouth:'talk',hf:[150+s*20,-390],prop:e=>gamebox(e[0]+20,e[1]+6,.6)}]]);
 if(wk)tagS(1200,340,64,'× '+Math.min(5000,Math.round(5000*eo((t-yo)/(ha-yo+.4)))).toLocaleString('en-US'),t-yo,{f:'#ffe3a0'})});
const letter=(e,no)=>at(e[0]-6,e[1]-70,1,()=>{poly(rect(-110,-90,220,170),{f:'#fffaf0',w:6});txt('GAME COMPANY',0,-62,28,'#3e6f9c');for(let i=0;i<3;i++)Rf(-84,-34+i*16,168,5,'#b9ac98');if(no)at(0,40,1,()=>txt('NO.',0,0,76,'#c8372f'),-.1)});
