// ===== BOHATER (własny: niebieski, żółta bluza). Origin = stopy, wysokość ~610 =====
const SK='#2b86d9',SKD='#1c62ac',HD='#f4b31a',HDD='#cf8a10',HR='#1a2a6b';
function hero(x,y,s,t,o={}){X.save();X.translate(x,y);if(!o.nosh)shadow(0,2,95*s);X.scale(s*(o.flip?-1:1),s);X.rotate(o.rot||0);const br=Math.sin(t*2.6)*3,rim=10,sit=o.sit||0;
 const st=o.step,bob=st!=null?-Math.abs(Math.sin(st))*12:0,hipY=-230+sit*150+bob,lean=o.lean||0,sh=[lean*60,-440+br+sit*150+bob];
 if(!o.nolegs)[[-26,-30],[30,34]].forEach(([hx,fx],i)=>{let F=[fx,-22];if(st!=null){const p=st+i*3.1416;F=[fx*.3+Math.sin(p)*78,-22-Math.max(0,Math.cos(p))*44]}if(sit)F=[fx+sit*(120+i*22),-22];if(o.ft)F=o.ft[i];
  limb([hx,hipY],F,125,125,(st!=null||sit||o.ft)?-1:(i?-.2:.2),62,50,{f:i?'#efe6cf':'#d5c8ac',w:0,rim,s:7+i,h:{c:'#c9b991',g:16,w:5,from:.72,to:1}});const q=F[0],w=F[1]+22;shape([[q-30,w-30],[q+22,w-30],[q+52,w-12],[q+54,w],[q-32,w]],{sm:1,f:'#d8412f',w:0,rim,s:9});shape(rect(q-32,w-7,87,8),{f:'#7b1d18',w:0,s:3})});
 X.save();if(lean)X.transform(1,0,-lean*.12,1,0,0);
 const armB=o.hb||[-105,-250],armF=o.hf||[120,-250],dy=sit*150+bob,ab0=[armB[0],armB[1]+dy],af0=[armF[0],armF[1]+dy];
 const ab=limb([sh[0]-62,sh[1]+34],ab0,115,115,o.bb??(ab0[1]<-430?-1:1),56,44,{f:o.robe?SKD:HDD,w:0,rim,s:12});if(o.propB)o.propB(ab.e);hand(ab.e[0],ab.e[1],Math.atan2(ab.e[1]-ab.j[1],ab.e[0]-ab.j[0])+(o.rb||0),SKD,{w:0,k:.95,c:'#123f75',rim:9});
 const T=[[sh[0]-78,sh[1]+22],[sh[0]-40,sh[1]],[sh[0]+42,sh[1]],[sh[0]+78,sh[1]+24],[78,hipY-20],[70,hipY+30],[-70,hipY+30],[-80,hipY-20]];
 shape(T,{sm:2,f:o.robe||HD,w:0,rim,s:14,h:{c:o.robe?'#c9b991':HDD,g:15,w:7,from:.62,to:1}});
 if(!o.robe){shape([[-46,hipY-62],[46,hipY-62],[58,hipY],[-58,hipY]],{f:HDD,w:0,s:15});stroke([[sh[0]-14,sh[1]+18],[sh[0]-16,sh[1]+80]],5,'#fff6df');stroke([[sh[0]+16,sh[1]+18],[sh[0]+19,sh[1]+70]],5,'#fff6df');
 for(let i=0;i<16;i++){X.fillStyle='#ffe9a8';X.globalAlpha=.8;X.fillRect(-66+rnd(i,2)*128,sh[1]+30+rnd(i,3)*170,3,3);X.globalAlpha=1}}else if(o.collar)shape(ell(sh[0],sh[1]+22,92,40),{f:'#2f8f8a',w:5,s:4,h:{r:1.57,g:15,w:7,from:0,to:1.2,c:'#f4c23c'}});
 if(o.vest)at(sh[0],sh[1]+440,1,()=>vest(1.02));if(o.coat)o.coat(sh);
 heroHead(sh[0]+4,sh[1]-6,t,o);
 if(o.prop)o.prop(af0);
 const af=limb([sh[0]+58,sh[1]+36],af0,115,115,o.bf??(af0[1]<-430?1:-1),58,46,{f:o.robe?SK:HD,w:0,rim,s:13,h:{c:o.robe?SKD:HDD,g:12,w:5,from:.7,to:1}});hand(af.e[0],af.e[1],Math.atan2(af.e[1]-af.j[1],af.e[0]-af.j[0])+(o.rf||0),SK,{w:0,c:'#123f75',rim:9});if(o.over)o.over(af.e);
 X.restore();X.restore();return af}
function heroHead(x,y,t,o={}){X.save();X.translate(x,y);if(!o.noneck)shape(rect(-24,-34,48,60),{f:SKD,w:0,s:16});X.rotate((o.tilt||0)+Math.sin(t*1.7)*.015);X.translate(0,-104);const rim=11;
 if(!o.robe)shape(ell(-6,30,86,36),{f:HDD,w:0,s:19});
 const F=[[-70,-52],[-40,-86],[30,-88],[66,-56],[72,0],[60,52],[24,80],[-18,80],[-56,54],[-72,6]];
 shape(F,{sm:2,f:SK,w:0,rim,s:17,h:{c:SKD,g:12,w:5,from:.72,to:1}});shape(ell(-74,8,17,22),{f:SK,w:0,s:18});
 shape([[-84,-6],[-88,-70],[-52,-112],[-8,-122],[20,-150],[54,-146],[34,-122],[74,-104],[82,-58],[58,-34],[36,-58],[-10,-50],[-46,-62],[-60,-16]],{sm:1,f:HR,w:0,rim:9,s:20});stroke([[-60,-74],[-20,-98],[26,-100]],5,'#4a63c8');stroke([[-66,-52],[-40,-74]],4,'#4a63c8');
 if(o.crown)at(0,-92,1,()=>shape([[-70,20],[-78,-60],[-40,-20],[0,-80],[40,-20],[78,-60],[70,20]],{f:'#f4c23c',s:3,w:6}));
 const e=o.eye||{};const lk=(e.lx||0)*7;eyes(18+lk,-4,24,{hero:1,w:0,skin:SK,...e});const bl=e.brow||0,an=e.ang||0;stroke([[-28+lk,-40-bl*12-an*8],[-4+lk,-45-bl*14+an*8]],8,'#10194a');stroke([[34+lk,-45-bl*14+an*8],[60+lk,-38-bl*10-an*8]],8,'#10194a');
 stroke([[24+lk,14],[38+lk,30],[25+lk,34]],5,SKD);const m=o.mouth||'smirk',M='#0d2a52',mx=lk*.6;X.translate(mx,0);
 if(m=='o')shape(ell(26,56,11,13),{f:M,w:0});else if(m=='O')shape(ell(26,54,18,24),{f:M,w:0,s:2});else if(m=='talk'){const k=.35+.65*Math.abs(Math.sin(t*11)*Math.sin(t*4.3+1));shape(ell(26,54,20,4+18*k),{f:M,w:0,s:2});if(k>.4)fill(ell(26,54+12*k,11,6*k),'#d8412f')}else if(m=='flat')stroke([[4,56],[46,56]],7,M);else if(m=='sad')stroke([[4,62],[24,52],[46,60]],7,M);else if(m=='wavy')stroke([[0,56],[12,50],[24,58],[36,50],[50,56]],6,M);else if(m=='grin'){shape([[-4,44],[56,40],[44,66],[12,68]],{f:'#fffaf0',w:4,c:M,s:3});stroke([[-2,54],[52,51]],3,M)}else if(m=='grit'){shape(rrect(0,42,52,24,8),{f:'#fffaf0',w:4,c:M,s:3});[13,26,39].forEach(q=>stroke([[q,43],[q,65]],3,M))}else stroke([[2,50],[24,60],[50,46]],7,M);
 if(o.face)o.face(lk);
 if(o.sweat)for(let i=0;i<3;i++){const u=fr(t*.8+i*.37);fill(ell([-60,74,60][i],-40+u*90,6,10),'#bfe8ff',1-u)}
 X.restore()}
const EY={smug:{lid:.3,lx:.5,ly:-.1,brow:.8},wow:{lid:0,brow:1.2,ps:.75},worry:{lid:.05,ang:1,brow:.6},dead:{lid:.42,lx:.1,brow:-.5},sleep:{lid:1},happy:{lid:.12,brow:.9},mad:{lid:.25,ang:-1,brow:-.6}};
const blink=t=>fr(t*.37+.2)>.955?1:0,EB=(k,t,x={})=>{const e={...EY[k],...x};if(blink(t))e.lid=1;return e};
function phone(w,h,o={}){shape(rrect(-w/2,-h/2,w,h,w*.13),{f:'#23263f',w:o.w??6,s:5,rim:o.rim});const on=o.on??1;shape(rrect(-w*.41,-h*.42,w*.82,h*.84,w*.06),{f:on?(o.c||'#c9f2e4'):'#14162b',w:0,s:6,a:.8});if(!on)fill([[-w*.3,h*.3],[w*.1,-h*.36],[w*.22,-h*.36],[-w*.18,h*.3]],'#3b4068',.5)}
const hph=(on,scr,o={})=>f=>at(f[0]+(o.dx??16),f[1]+(o.dy??-44),o.k||1,()=>{phone(104,176,{w:0,rim:9,on,c:o.c});if(scr)scr()},o.r??.08);
// ===== EGIPCJANIE =====
const MM='#c67c4b',MD='#9d5836',WM='#e3ad63',LIN='#fffaf0',HK='#20213f',PAL=['#2f8f8a','#c23b2f','#d9a32b','#7a4f86','#3f6fb0','#5d8a3c'];
const POSE={hips:[[-62,-285],[62,-285]],up:[[-140,-590],[140,-590]],down:[[-92,-215],[92,-215]],cross:[[44,-352],[-44,-340]],point:[[-62,-285],[205,-445]],over:[[-66,-650],[66,-650]],hold:[[-34,-330],[40,-330]],face:[[-58,-520],[60,-520]],shrug:[[-150,-400],[150,-400]],pray:[[8,-400],[-8,-400]],wave:[[-62,-285],[130,-570]],belly:[[-40,-300],[48,-300]],drink:[[-62,-285],[44,-500]]};
function person(x,y,s,t,o={}){const q=o.id||1,sex=o.sex||(q%3==2?'f':'m'),sk=o.sk||(sex=='f'?WM:MM),col=o.col||PAL[q%6],w0=o.wow||0,kn=o.kneel||0;
 X.save();X.translate(x,y);if(!o.nosh)shadow(0,2,88*s);X.scale(s*(o.flip?-1:1)*(o.wide||1),s);const st=o.step,bob=st!=null?-Math.abs(Math.sin(st))*10:0,br=Math.sin(t*2.2+q)*3+bob,be=o.belly||0,cower=o.cower||0;
 X.translate(0,kn*145+cower*60);X.rotate((o.rot||0)+kn*(o.bow||0));
 if(kn<.55)[-26,26].forEach((d,i)=>{let F=[d*1.1,-14];if(st!=null){const p=st+i*3.1416;F=[d*.3+Math.sin(p)*66,-14-Math.max(0,Math.cos(p))*36]}F[1]-=cower*60;limb([d,-230],F,112,112,st!=null?-1:i?-.15:.15,40,30,{f:sk,s:q+i,w:6,tick:INK});shape([[F[0]-22,F[1]-2],[F[0]+30,F[1]-2],[F[0]+40,F[1]+14],[F[0]-24,F[1]+14]],{sm:1,f:sk,s:q,w:5})});
 if(kn>=.55)shape([[-92,-150],[92,-150],[100,-125],[-100,-125]],{f:sk,s:q,w:5});
 let U=POSE[o.pose||'hips'].map(a=>[...a]);if(o.hl)U[0]=o.hl;if(o.hr)U[1]=o.hr;if(o.pose=='up'||o.pose=='wave'){U[1][1]+=Math.sin(t*9+q)*14;if(o.pose=='up')U[0][1]-=Math.sin(t*9+q)*14}
 const arm=(d,i)=>{const up=U[i][1]<-470,a=limb([d*64,-430+br],[U[i][0],U[i][1]+br],112,108,(o.bend?.[i])??(o.pose=='face'?d*.8:up?-d*.7:-d),38,28,{f:sk,s:q+5+i,w:6,tick:INK});hand(a.e[0],a.e[1],up?-1.57:Math.atan2(a.e[1]-a.j[1],a.e[0]-a.j[0]),sk,{k:.72,s:q+4,w:6});if(o.rich)shape(ell(mix(a.j[0],a.e[0],.75),mix(a.j[1],a.e[1],.75),17,13),{f:col,s:q,w:5})};
 if(o.behind)[-1,1].forEach(arm);
 // tułów
 const bw=be*40;
 if(sex=='f'){shape([[-60,-446+br],[60,-446+br],[52,-320],[70,-240],[84,-60-kn*70],[-84,-60-kn*70],[-70,-240],[-52,-320]],{sm:1,f:o.dress||LIN,s:q+1,h:{r:1.57,g:19,w:7,from:.1,to:1.1}});shape([[-60,-450+br],[-30,-450+br],[-20,-400],[-46,-390]],{f:sk,w:0});shape([[60,-450+br],[30,-450+br],[20,-400],[46,-390]],{f:sk,w:0});shape(rect(-62,-300,124,18),{f:col,s:q+4,w:5})}
 else if(o.shirt){[-28,28].forEach((d,i)=>shape([[d-32,-262],[d+32,-262],[d+24,-14],[d-24,-14]],{f:o.kilt,s:q+i,h:{g:18,w:6,from:.65,to:1}}));shape([[-72,-446+br],[72,-446+br],[66,-250],[-66,-250]],{sm:1,f:o.shirt,s:q+1,h:{g:16,w:6,from:.62,to:1}});[-1,1].forEach(d=>stroke([[0,-404],[d*26,-446+br]],5,INK));for(let i=0;i<3;i++)fill(ell(0,-380+i*42,5),INK)}
 else{shape([[-72,-446+br],[72,-446+br],[60+bw,-320],[60+bw,-250],[-60-bw,-250],[-60-bw,-320]],{sm:1,f:sk,s:q+1,h:{g:14,w:6,from:.62,to:1}});stroke([[-34,-392],[-8,-384]],4,INK);stroke([[12,-384],[38,-392]],4,INK);if(be)fill(ell(6,-285,4,6),INK);
 shape([[-64-bw,-268],[64+bw,-268],[92+bw*.6,-128-kn*8],[-92-bw*.6,-128-kn*8]],{f:o.kilt||LIN,s:q+2,h:{r:1.57,g:18,w:7,from:.1,to:1}});shape([[-16,-268],[18,-268],[26,-146],[2,-124],[-22,-146]],{f:o.rich?col:'#efe2c4',s:q+3,w:5});shape(rect(-66-bw,-280,132+bw*2,22),{f:col,s:q+4})}
 if(o.leop){shape([[-70,-446],[-20,-446],[62,-280],[40,-250],[-30,-260]],{f:'#e8b64c',s:q,w:5});for(let i=0;i<9;i++)fill(ell(-40+i*9+rnd(i,2)*14,-420+i*17+rnd(i,1)*14,6,5),'#5b3414')}
 if(o.rich||o.collar)shape(ell(0,-436+br,82,31),{f:col,s:q+6,h:{r:1.57,g:15,w:6,from:0,to:1,c:'#f4d58a'}});
 if(o.prop&&!o.propFront)o.prop(U);
 if(!o.headLast)pHead(0,-452+br,t,{...o,sk,sex,q,w0,col});
 if(!o.behind)[-1,1].forEach(arm);
 if(o.prop&&o.propFront)o.prop(U);X.restore()}
function pHead(x,y,t,o){const {q,sk,sex,w0,col}=o,H=o.hair||(sex=='f'?'long':['bob','wrap','band','bald','curly'][q%5]);X.save();X.translate(x,y);X.rotate((o.tilt||0)+Math.sin(t*1.3+q)*.02);
 shape(rect(-22,-30,44,44),{f:sk,s:q});if(o.headFn){o.headFn();X.restore();return}
 if(H=='bob')shape([[-80,-150],[-50,-196],[50,-196],[80,-150],[86,-26],[-86,-26]],{f:HK,s:q+7});if(H=='long')shape([[-78,-150],[-44,-198],[44,-198],[78,-150],[92,30],[60,44],[-60,44],[-92,30]],{sm:1,f:HK,s:q+7,h:{r:1.57,g:15,w:4,from:0,to:1,c:'#4a4d86'}});
 if(H=='nemes')shape([[-62,-190],[62,-190],[88,-120],[100,-4],[54,12],[50,-60],[-50,-60],[-54,12],[-100,-4],[-88,-120]],{f:'#2d55a5',s:q+7,h:{g:17,w:11,from:-.2,to:1.5,c:'#f4c23c'}});
 if(H=='curly')shape(ell(0,-120,76,74),{f:HK,s:q+7,a:7});
 shape([[-56,-150],[-30,-172],[30,-172],[56,-150],[58,-60],[34,-16],[-34,-16],[-58,-60]],{sm:1,f:sk,s:q+8,h:{g:13,w:6,from:.64,to:1}});[-60,60].forEach(e=>H!='bob'&&H!='long'&&H!='nemes'&&shape(ell(e,-92,12,17),{f:sk,s:q,w:5}));
 if(H=='bob'||H=='long'){shape([[-72,-190],[72,-190],[62,-138],[-62,-138]],{f:HK,s:q+9});if(o.rich||q%2)shape(rect(-70,-160,140,16),{f:col,s:q,w:4})}
 if(H=='nemes'){shape([[-64,-182],[64,-182],[62,-150],[-62,-150]],{f:'#f4c23c',s:q+9});at(0,-176,1,()=>{stroke([[0,4],[-6,-14],[8,-26],[0,-44]],11,INK,2);stroke([[0,4],[-6,-14],[8,-26],[0,-44]],6,'#f4c23c',2);fill(ell(2,-46,8,7),'#c23b2f')})}
 if(H=='wrap')shape([[-64,-146],[-54,-192],[0,-206],[54,-192],[64,-146],[84,-96],[66,-100],[58,-138],[-58,-138],[-66,-100],[-84,-96]],{f:LIN,s:q+9,h:{g:15,w:5,from:.5,to:1}});
 if(H=='band'){shape([[-60,-120],[-62,-160],[-30,-190],[30,-190],[62,-160],[60,-120],[40,-150],[-40,-150]],{sm:1,f:HK,s:q+9});shape(rect(-62,-152,124,17),{f:col,s:q,w:4})}
 if(H=='curly')shape([[-56,-120],[-60,-160],[-20,-180],[20,-180],[60,-160],[56,-120],[20,-146],[-20,-146]],{f:HK,s:q,a:6});
 if(H=='lock'){stroke([[-54,-150],[-80,-110],[-70,-60],[-84,-40]],22,INK,4);stroke([[-54,-150],[-80,-110],[-70,-60],[-84,-40]],12,HK,4)}
 if(H=='white'){[-58,58].forEach(e=>shape(ell(e,-120,20,30),{f:'#f4f1ea',s:q,w:5,a:5}))}
 const e=o.eye||{},lk=(e.lx||0)*6;eyes(3+lk,-104,21,{skin:sk,...e});if(o.kohl!==0)[-1,1].forEach(d=>stroke([[3+lk+d*42,-102],[3+lk+d*56,-99]],5,INK));
 const an=e.ang||0,bt=o.brow||6;stroke([[-34+lk,-134-w0*10-an*7],[-6+lk,-138-w0*12+an*7]],bt,INK);stroke([[12+lk,-138-w0*12+an*7],[40+lk,-134-w0*10-an*7]],bt,INK);
 stroke([[5+lk,-86],[17+lk,-66],[4+lk,-62]],5,INK);X.translate(lk*.6,0);
 if(o.must)shape([[-34,-44],[-8,-58],[4,-52],[16,-58],[42,-44],[20,-42],[4,-46],[-14,-42]],{sm:1,f:HK,s:q,w:3});
 const m=o.mouth;const my=o.must?-34:-42;if(w0)shape(ell(4,my+2,8+8*w0,5+11*w0),{f:'#3a1730',s:3,w:5});else if(m=='smile')stroke([[-18,my-2],[4,my+7],[26,my-4]],6,INK);else if(m=='grin')shape([[-22,my-6],[30,my-8],[20,my+12],[-10,my+12]],{f:'#fffaf0',s:2,w:5});else if(m=='talk')shape(ell(4,my+2,13,3+9*Math.abs(Math.sin(t*12+q))),{f:'#3a1730',s:3,w:4});else if(m=='frown')stroke([[-16,my+4],[4,my-3],[24,my+4]],6,INK);else stroke([[-16,my],[22,my-2]],6,INK);
 if(o.beard=='false')shape([[-9,-16],[13,-16],[10,40],[-5,44]],{f:'#2d55a5',s:4,w:5,h:{g:9,w:4,from:0,to:1.2,c:'#f4c23c'}});if(o.beard=='white')shape([[-44,-56],[-30,-26],[-30,20],[4,64],[36,20],[36,-26],[50,-56],[24,-30],[-18,-30]],{sm:1,f:'#f4f1ea',s:4,w:5,h:{r:1.57,g:13,w:4,from:.3,to:1}});if(o.beard=='full')shape([[-54,-66],[-40,-14],[4,8],[46,-14],[60,-66],[30,-26],[-20,-26]],{sm:1,f:HK,s:4,w:4});
 X.restore()}
// postać z profilu, jak na reliefie
function profile(x,y,s,t,o={}){const q=o.id||1,sex=o.sex||(q%3==2?'f':'m'),sk=o.sk||(sex=='f'?WM:MM),col=PAL[q%6];X.save();X.translate(x,y);if(!o.nosh)shadow(0,2,84*s);X.scale(s*(o.flip?-1:1),s);const br=Math.sin(t*2+q)*2;
 [[-14,-62],[14,58]].forEach(([h,f],i)=>{limb([h,-230],[f,-14],112,112,-.12,40,30,{f:sk,s:q+i,w:6,tick:INK});shape([[f-18,-18],[f+16,-18],[f+56,-4],[f+56,2],[f-20,2]],{sm:1,f:sk,s:q,w:5})});
 const a1=limb([-60,-425+br],[-72,-215],108,106,.12,38,28,{f:sk,s:q+5,w:6,tick:INK});hand(a1.e[0],a1.e[1],1.57,sk,{k:.7,w:6});
 if(sex=='f')shape([[-66,-446+br],[66,-446+br],[34,-330],[52,-240],[66,-60],[-58,-60],[-46,-240],[-34,-330]],{sm:1,f:LIN,s:q,h:{r:1.57,g:18,w:6,from:.1,to:1}});else{shape([[-76,-446+br],[76,-446+br],[42,-320],[44,-250],[-44,-250],[-42,-320]],{sm:1,f:sk,s:q,h:{g:14,w:6,from:.6,to:1}});shape([[-48,-270],[48,-270],[104,-136],[-66,-126]],{f:LIN,s:q+2,h:{r:1.5,g:16,w:6,from:.1,to:1}});shape(rect(-50,-282,100,22),{f:col,s:q})}
 shape(ell(0,-438+br,78,26),{f:col,s:q+6,w:5,h:{r:1.57,g:15,w:6,from:0,to:1,c:'#f4d58a'}});
 const a2=limb([60,-425+br],o.hand||[176,-380],108,100,o.b2??1,38,28,{f:sk,s:q+8,w:6,tick:INK});hand(a2.e[0],a2.e[1],-.2,sk,{k:.7,w:6});if(o.prop)o.prop(a2.e);
 X.translate(0,-452+br);shape(rect(-20,-30,42,44),{f:sk,s:q});
 shape([[-52,-150],[0,-172],[46,-150],[54,-118],[76,-84],[56,-72],[60,-50],[46,-20],[-10,-18],[-50,-60]],{sm:1,f:sk,s:q+8,h:{r:0,g:13,w:6,from:.35,to:0}});
 if(q%4==3)shape(ell(-10,-92,12,17),{f:sk,s:q,w:5});else shape([[-72,-60],[-74,-150],[-30,-196],[30,-190],[52,-150],[4,-142],[0,-60],[-10,-6],[-76,-6]],{sm:1,f:HK,s:q+7});if(q%2)stroke([[-70,-146],[48,-152]],13,col,3);
 shape([[6,-104],[24,-118],[44,-106],[24,-94]],{sm:1,f:'#fffaf0',w:5,s:3});fill(ell(27+(o.look||0),-106,7,8),INK);stroke([[4,-104],[-16,-100]],5,INK);stroke([[4,-132],[44,-134]],6,INK);stroke([[38,-44],[54,-46]],5,INK);X.restore()}
// ===== ZWIERZĘTA =====
function cat(x,y,s,t,o={}){X.save();X.translate(x,y);if(!o.nosh)shadow(0,0,60*s);X.scale(s*(o.flip?-1:1),s);const tw=Math.sin(t*3)*20,C=o.c||'#17182c';const tl=[[36,-14],[84,-6],[108,-40+tw*.4],[96+tw*.6,-88]];curve(tl,17,C,3);
 if(o.walk!=null){const w=o.walk;[[-46,0],[-26,3.14],[30,1.6],[48,4.7]].forEach(([a,p])=>limb([a,-50],[a+Math.sin(w+p)*22,-6],28,28,-1,17,13,{f:C,w:0,s:2}));shape([[-66,-60],[-40,-92],[40,-90],[64,-60],[50,-34],[-50,-34]],{sm:2,f:C,w:3,s:2});X.translate(-46,38)}
 else shape([[-44,0],[-50,-50],[-22,-104],[30,-84],[62,-30],[58,0]],{sm:2,f:C,w:3,s:2});
 X.save();X.translate(-22,-134);X.rotate((o.tilt||0)+Math.sin(t*1.1)*.03);shape([[-42,-14],[-36,-54],[-14,-30],[14,-30],[34,-56],[42,-14],[32,24],[0,36],[-32,24]],{sm:1,f:C,w:3,s:4});const bl=fr(t*.31)>.95||o.sleep;[-17,16].forEach(q=>{if(bl)stroke([[q-10,0],[q,4],[q+10,0]],4,'#f2c230');else{fill(ell(q,0,11,o.half?6:10),'#f2c230');fill(ell(q+(o.lx||0)*4,(o.ly||0)*3,3.2,o.half?5:8.5),'#111')}});fill([[-4,12],[4,12],[0,17]],'#e88f8f');[-1,1].forEach(d=>[0,1].forEach(i=>stroke([[d*14,14+i*5],[d*48,10+i*9]],2,'#8d90b8')));X.restore();X.restore()}
function donkey(x,y,s,t,o={}){X.save();X.translate(x,y);shadow(20*s,2,190*s);X.scale(s*(o.flip?-1:1),s);const G='#9b8f8a',D='#6f6470',st=o.step,w=o.bob??(st!=null?Math.abs(Math.sin(st))*8:0);
 [[-120,0],[-90,3.14],[120,1.7],[150,4.8]].forEach(([a,p],i)=>{const F=st!=null?[a+Math.sin(st+p)*46,-12-Math.max(0,Math.cos(st+p))*30]:[a,-12];limb([a,-170],F,82,82,i<2?.5:-.5,44,30,{f:i%2?G:D,s:50+i,w:6,tick:INK});shape([[F[0]-18,F[1]-12],[F[0]+18,F[1]-12],[F[0]+22,F[1]+12],[F[0]-22,F[1]+12]],{f:HK,w:4,s:3})});
 curve([[170,-250],[206,-190],[200,-130]],10,INK,3);shape(ell(200,-116,12,24),{f:HK,w:3,s:4});X.translate(0,-w);
 shape([[-160,-270],[-60,-286],[60,-280],[170,-276],[184,-200],[130,-150],[-110,-150],[-168,-190]],{sm:2,f:G,s:52,w:7,h:{g:17,w:7,from:.66,to:1}});
 if(o.sack)shape([[-40,-300],[70,-300],[86,-200],[-56,-200]],{sm:1,f:'#c23b2f',s:5,w:6,h:{g:18,w:7,from:-.1,to:1.2,c:'#f4c23c'}});
 shape([[-110,-190],[-90,-300],[-150,-420],[-210,-400],[-190,-280],[-168,-200]],{sm:1,f:G,s:53,w:7,h:{g:16,w:7,from:.6,to:1}});stroke([[-96,-300],[-140,-420]],18,HK,6);
 X.translate(-180,-420);X.rotate((o.n||0)+Math.sin(t*1.5)*.03);[[-2,-30,-.25],[34,-26,.25]].forEach(([a,b,r],i)=>at(a,b,1,()=>{shape(ell(0,-58,19,64),{f:i?G:D,s:55+i,w:6});fill(ell(0,-52,8,42),'#d7a9a0')},r+Math.sin(t*2.3+i)*.08+(o.ear||0)));
 shape([[-10,-60],[40,-54],[58,-10],[36,40],[-40,70],[-118,96],[-150,70],[-142,34],[-60,-20]],{sm:2,f:G,s:54,w:7,h:{g:14,w:6,from:.7,to:1}});shape([[-150,70],[-142,34],[-104,20],[-80,60],[-96,94],[-126,98]],{sm:2,f:'#e9dcd0',s:56,w:5});fill(ell(-128,52,6,8),INK);if(o.tongue)shape(ell(-136,112+Math.sin(t*10)*8,14,28),{f:'#e87f86',s:3,w:5});stroke([[-138,78],[-104,84]],5,INK);eyes(-22,-8,19,{gp:1,skin:G,lid:o.lid??.4,lx:o.lx??-.7,ly:o.ly??.2,...o.eye});X.restore()}
function goose(x,y,s,t,o={}){X.save();X.translate(x,y);shadow(0,2,70*s);X.scale(s*(o.flip?-1:1),s);[-14,20].forEach(a=>{stroke([[a,-60],[a,-6]],8,INK);stroke([[a,-6],[a-26,-2],[a+4,0]],8,'#e08a2c')});shape([[-60,-120],[0,-150],[70,-130],[120,-160],[100,-80],[40,-46],[-40,-56]],{sm:2,f:'#f7f1e2',s:61,w:6,h:{g:14,w:5,from:.6,to:1}});stroke([[0,-110],[50,-100],[88,-116]],5,INK);
 const nk=o.cut?1:0;if(nk){shape(ell(-46,-150,17,8),{f:'#f3a7a0',w:5,s:3})}const hx=o.hx??-52,hy=o.hy??-250;if(!nk)limb([-44,-120],[hx,hy+16],80,80,-.3,40,30,{f:'#f7f1e2',s:62,w:6});at(hx,hy,1,()=>{if(o.back)X.scale(-1,1);shape(ell(0,0,34,28),{f:'#f7f1e2',s:63,w:6});shape([[-26,-8],[-78,4],[-28,16]],{f:'#e08a2c',s:64,w:5});if(o.honk)shape([[-26,8],[-70,30],[-26,20]],{f:'#e08a2c',s:65,w:5});fill(ell(-8,-7,5,6),INK)},o.hr||0);X.restore()}
function goat(x,y,s,t,o={}){X.save();X.translate(x,y);shadow(0,2,110*s);X.scale(s*(o.flip?-1:1),s);[-70,-50,56,76].forEach((a,i)=>limb([a,-120],[a+(o.step!=null?Math.sin(o.step+i*1.6)*24:0),-6],62,62,.3,24,18,{f:i%2?'#efe6d6':'#cbbfae',s:70+i,w:5}));shape([[-100,-200],[90,-196],[110,-130],[60,-96],[-80,-96],[-112,-140]],{sm:2,f:'#efe6d6',s:71,w:6,h:{g:15,w:6,from:.6,to:1}});limb([-78,-160],[-104,-218],40,40,.1,50,40,{f:'#efe6d6',s:73,w:6});at(-118,-232,1,()=>{stroke([[10,-30],[30,-76],[56,-84]],13,INK,2);stroke([[10,-30],[30,-76],[56,-84]],7,'#a88a62',2);shape([[28,-32],[36,18],[-8,44],[-62,46],[-70,20],[-30,-20]],{sm:2,f:'#efe6d6',s:72,w:6});shape([[20,-18],[62,-6],[30,8]],{sm:1,f:'#cbbfae',s:4,w:5});[[-22,-2],[4,-8]].forEach(([a,b],i)=>{fill(ell(a,b,10,10),'#f2c230');stroke([[a-7,b+(i?2:-2)],[a+7,b]],4,INK)});const c=Math.sin(t*8)*5;stroke([[-66,34],[-34,36+c]],5,INK);shape([[-40,46],[-18,44],[-30,86]],{f:'#cbbfae',s:3,w:4})},Math.sin(t*2)*.04);X.restore()}
