// ===== BAR DOTTIE: ten sam układ w każdej epoce. Lada y=664, podłoga y=960 =====
const ERA={1926:{w:'#f0c78c',w2:'#e6b674',til:'#6fae9f',til2:'#f7ecd0',c:'#8c3f3a',top:'#f0dcb0',fl:'#b9744a',menu:['COFFEE  5¢','SOUP  10¢','PIE  10¢'],out:'day'},
1933:{w:'#cbb596',w2:'#bda687',til:'#7f9d98',til2:'#e2dac6',c:'#7a4742',top:'#d9cbaa',fl:'#96745c',menu:['COFFEE  5¢','SOUP  5¢','SIT  FREE'],out:'snow'},
1936:{w:'#e8c48e',w2:'#dcb27a',til:'#6fa69f',til2:'#f2e8cd',c:'#8c3f3a',top:'#ecd8ac',fl:'#ad7150',menu:['COFFEE  5¢','SOUP  10¢','COOKIE  2¢'],out:'day'},
1964:{w:'#9fd4cc',w2:'#8cc6be',til:'#e0604a',til2:'#fdf5e2',c:'#c8443a',top:'#e8f0ee',fl:'#8a9aa6',menu:['COFFEE  10¢','SOUP  30¢','COOKIE  5¢'],out:'c64'},
1972:{w:'#e0b65a',w2:'#d6a646',til:'#a8642c',til2:'#f7e4b4',c:'#a85a2c',top:'#f0e0c0',fl:'#8a6a4a',menu:['COFFEE  15¢','SOUP  45¢','COOKIE  10¢'],out:'arch'},
1987:{w:'#e6a9a0',w2:'#dc988f',til:'#5a8a9a',til2:'#f7ece4',c:'#4f6f8a',top:'#f0e8e0',fl:'#7a6a72',menu:['COFFEE  50¢','SOUP  $1.50','COOKIE  35¢'],out:'arch'},
2026:{w:'#f4efe4',w2:'#e9e2d2',til:'#2f7f86',til2:'#ffffff',c:'#c98f55',top:'#fbf6ea',fl:'#b9a58a',menu:['COFFEE  $6.50','SOUP  $14','COOKIE  $5'],out:'now'}};
function outside(m){// widok za oknem, 0,0 = lewy górny róg, 420x470
 const d={day:['#9ad4d8','#fbe9c0'],snow:['#a9b6c2','#e6e8ea'],c64:['#8fcbe0','#fdf0cc'],arch:['#7f8fc0','#f6b98a'],now:['#8fc8ea','#eef6fa']}[m];const g=X.createLinearGradient(0,0,0,400);g.addColorStop(0,d[0]);g.addColorStop(1,d[1]);X.fillStyle=g;X.fillRect(0,0,420,480);
 [['#c98a6a',0,130,150],['#a9849c',128,60,130],['#7f94ae',256,170,164]].forEach(([c,x,y,w],i)=>{c=m=='now'?mc(c,'#8fb4cc',.5):m=='snow'?mc(c,'#9aa4ae',.5):c;Rf(x,y,w,420,c);for(let r=0;r<5;r++)for(let k=0;k<3;k++)Rf(x+14+k*42,y+18+r*52,26,34,m=='arch'&&rnd(k+r*3,i)>.5?'#ffd67a':mc(c,'#26305e',.45))});
 Rf(0,380,420,100,m=='snow'?'#f2f5f7':'#d8bd92');if(m=='arch'){Rf(60,250,300,140,'#f6f0e4');for(let i=0;i<8;i++)Rf(60+i*38,250,19,30,'#c8372f');Rf(90,300,240,90,'#8fd0d8');[130,290].forEach(x=>{X.lineWidth=20;X.strokeStyle='#f7b81c';path(crv([[x-58,390],[x-46,240],[x,170],[x+46,240],[x+58,390]]),false);X.stroke()})}}
function diner(t,yr,o={}){const E=ERA[yr];cached('din'+yr+(o.lamp?1:0),()=>{grad(E.w,mc(E.w,'#a85a3a',.18),-410,800);for(let i=0;i<30;i++)Rf(-490+i*100,-410,50,900,E.w2,.55);
 // kafle
 for(let r=0;r<5;r++)for(let i=0;i<50;i++)Rf(-490+i*60,470+r*60,57,57,(i+r)%2?E.til2:mc(E.til2,E.til,.22));Rf(-490,452,2900,18,E.til);
 // okno na ulicę + szyba z napisem
 Rf(-262,-70,464,524,mc(E.c,'#2a1838',.25));X.save();X.translate(-240,-48);X.beginPath();X.rect(0,0,420,480);X.clip();outside(E.out);F([[60,480],[260,0],[320,0],[120,480]],'#fff',.2);X.restore();X.save();X.translate(-30,120);X.scale(-1,1);txt("DOTTIE'S",0,0,70,'#c8372f',{raw:1,ol:'#fff4d6',ow:12});X.restore();Rf(-280,448,500,22,mc(E.c,'#fff',.2));
 // zasłonka
 for(let i=0;i<7;i++)fill(spl([[-244+i*62,-52],[-182+i*62,-52],[-186+i*62,26],[-213+i*62,38],[-240+i*62,26]]),i%2?'#fffaf0':E.til);
 // półki z kubkami i słojami
 [60,210].forEach((y,r)=>{Rf(770,y+108,620,16,mc(E.c,'#fff',.12));Rf(770,y+124,620,10,'#2a1838',.18);[790,1350].forEach(x=>F([[x,y+124],[x+22,y+124],[x+22,y+154]],mc(E.c,'#2a1838',.3)))});
 for(let i=0;i<6;i++)at(810+i*46,166,.62,()=>cup(0,0,1,0,{sc:0,c:['#fffaf0','#f0d9a0','#e88d6a','#8fc0b8'][i%4]}));
 [[1120,'BEANS','#a8643a'],[1206,'SUGAR','#fffaf0'],[1292,'FLOUR','#f0e2c4']].forEach(([x,l,c])=>{poly(rrect(x-34,84,68,82,10),{f:'#d6eeea',w:4.5});fill(rrect(x-28,110,56,52,6),c);poly(rect(x-38,70,76,18),{f:'#c8443a',w:4.5});poly(rect(x-30,118,60,26),{f:'#fff6dc',w:3});txt(l,x,132,17)});
 plates(850,314,7,.9);plates(1010,314,5,.9);plates(1290,314,8,.9);at(1150,314,.8,()=>{poly(rrect(-56,-96,112,96,12),{f:'#e6f2f2',w:5});fill(ell(0,-18,40,16),'#d79a4e');fill(ell(0,-30,34,12),'#c98142');txt('PIE',0,-70,28,'#8c3f3a')});
 // menu
 Rf(1450,-30,420,300,'#2a1838',.18);poly(rect(1440,-44,420,300),{f:yr==2026?'#24343a':'#2f4a44',w:9,c:mc(E.c,'#2a1838',.2)});E.menu.forEach((l,i)=>txt(l,1650,42+i*76,50,'#f6f0de'));
 // ekspres/bojler
 at(1560,452,1,()=>{poly(rrect(-78,-150,156,150,20),{f:'#c3ccd2',w:6,h:{from:.75,to:1,g:14,w:6}});blob([[-70,-148],[-50,-184],[0,-196],[50,-184],[70,-148]],{f:'#dfe6ea',w:6});poly(rect(-14,-60,28,40),{f:'#3a2a30',w:4});txt('COFFEE',0,-104,30,'#3a2a30')});
 // szafka pod półką (blat tylny)
 Rf(560,452,1500,18,mc(E.top,'#2a1838',.12));
 // drzwi do kuchni
 Rf(1950,0,300,960,mc(E.c,'#2a1838',.2));Rf(1970,20,260,940,mc(E.c,'#fff',.08));fill(ell(2100,240,74,74),mc(E.c,'#2a1838',.3));fill(ell(2100,240,60,60),'#ffd67a');txt('KITCHEN',2100,130,44,'#ffe9b0');
 // drzwi wejściowe
 Rf(-470,-40,190,1000,mc(E.c,'#2a1838',.15));Rf(-450,-20,150,560,E.out=='snow'?'#dfe6ea':'#bfe0e4');
 // podłoga w szachownicę
 Rf(-490,900,2900,600,E.fl);for(let r=0;r<4;r++)for(let i=0;i<40;i++)if((i+r)%2){const y0=900+r*r*22+r*30,y1=900+(r+1)*(r+1)*22+(r+1)*30,k0=1+r*.22,k1=1+(r+1)*.22;F([[960+(i-20)*130*k0,y0],[960+(i-19)*130*k0,y0],[960+(i-19)*130*k1,y1],[960+(i-20)*130*k1,y1]],mc(E.fl,'#fff',.28))}
 shaft([[-240,-48],[180,-48],[900,1490],[0,1490]],'#fff2b8',yr==1933?.06:.15);for(let i=0;i<4;i++){const x=420+i*480;Rf(x-3,-410,6,310,'#3a2a30');F([[x-70,-60],[x-24,-110],[x+24,-110],[x+70,-60]],E.til);fill(ell(x,-60,70,12),'#fff0b0');glow(x,-20,260,'rgba(255,230,150,.35)')}});
 // kalendarz z rokiem: zegar całego filmu
 if(o.cal!==0)at(470,330,1,()=>{Rf(-62,-72,136,160,'#2a1838',.2);poly(rect(-68,-80,136,160),{f:'#fffaf0',w:5});poly(rect(-68,-80,136,44),{f:'#c23b33',w:5});txt(o.mon||'',0,-57,30,'#fffaf0');txt(''+(o.yr||yr),0,20,62,'#2a2238')},wob(t,1.1,.012));
 // dolar na ścianie
 // życie: przechodnie za szybą
 X.save();X.beginPath();X.rect(-240,30,420,402);X.clip();for(let i=0;i<4;i++){const d=i%2?1:-1,x=-330+fr(rnd(i,yr%50)+t*(.075+.02*rnd(i,8))*d+9)*620;guy(x,520+i*8,.62,t,{id:140+i+yr%40,step:t*6.5+i,flip:d<0,nosh:1,hat:yr>1965?'none':undefined})}X.globalAlpha=.3;Rf(-240,30,420,402,E.out=='snow'?'#e6e8ea':'#fbe9c0');X.restore();
 if(o.dollar)dollarW(662,120,1.15*(o.dollar===true?1:back(cl(o.dollar))));
 if(yr<1950)radioB(1770,452,.85,t,o.radio);
 if(yr==1964||yr==1972||yr==1987||o.tv)tv(1790,470,.62,o.tvf||(()=>{fill(rect(-160,-140,320,280),'#7fa0b0');lines(-150,150,-110,110,16,'#fff',5,.3,Math.floor(t*8))}),{c:'#8a5a34'});
 if(yr==2026){at(1790,452,1,()=>{poly(rrect(-54,-90,108,74,8),{f:'#1b1f3a',w:5});fill(rrect(-46,-82,92,58,4),'#8fe0c0');txt('PAY',0,-53,30,'#1b1f3a');poly([[-20,-16],[20,-16],[30,0],[-30,0]],{f:'#c3ccd2',w:4})})}
}
// lada (przed Dottie), stołki rysowane osobno
function lada(yr,x0=360,x1=1900){const E=ERA[yr];cached('lad'+yr+x0+x1,()=>{poly([[x0,690],[x1,690],[x1,940],[x0,940]],{f:E.c,w:7,s:3});const n=Math.round((x1-x0)/170);for(let i=0;i<n;i++){const x=x0+(i+.1)*(x1-x0)/n;poly(rect(x,722,(x1-x0)/n*.8,180),{f:mc(E.c,'#fff',.13),w:4.5,s:i+4,h:{from:.82,to:1,g:14,w:6}})}Rf(x0,912,x1-x0,28,mc(E.c,'#1b1230',.45));poly(rrect(x0-30,652,x1-x0+60,42,14),{f:E.top,w:7,s:8});stroke([[x0,668],[x1,670]],3,'#fff',3,.4);Rf(x0+4,694,x1-x0-8,14,'#1b1230',.22)})}
const stool=(x,y=960,c='#c8443a')=>at(x,y,1,()=>{shadow(0,2,70);stroke([[0,-190],[0,-14]],22,INK,3,.3);stroke([[0,-190],[0,-14]],13,'#c3ccd2',3,.3);blob([[-56,0],[-40,-18],[40,-18],[56,0]],{f:'#c3ccd2',w:5.5});path(ell(0,-92,46,10));X.lineWidth=9;X.strokeStyle=INK;X.stroke();X.lineWidth=4;X.strokeStyle='#dfe6ea';X.stroke();poly(rrect(-64,-216,128,32,14),{f:c,w:6})});
const SEAT={y:836,sit:1,nosh:1};// osoba na stołku (podłoga 960)
