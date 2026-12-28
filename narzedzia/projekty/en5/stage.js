// ===== SCENA: jedno miejsce = jedno ujęcie z ciągłą grą (en5) =====
// SC(id linii, f) – scena trwa do następnego SC. f(u,d,t)
const SC=(id,f,o={})=>SH.push([Math.max(0,T(id)-.12),f,{...o,id}]);
const W=(id,w,n=0)=>T(id,w,n);
// klucze liczbowe: [[czas,wartość|tablica,trwanie]]
function kf(t,K){let v=K[0][1];for(let i=1;i<K.length;i++){const[a,b,d=.6]=K[i];if(t<a)break;const k=d<=0?1:eio((t-a)/d);v=Array.isArray(b)?b.map((q,j)=>mix(v[j],q,k)):mix(v,b,k)}return v}
// kamera: [[czas,x,y,zoom,trwanie]], trwanie 0 = cięcie w tym samym miejscu; lekki oddech
function camK(t,K){const v=kf(t,K.map(k=>[k[0],[k[1],k[2],k[3]],k[4]??1.1]));const A=43/v[2];cam(v[0]+wob(t,.82,A)+wob(t,.31,8),v[1]+wob(t,.67,A*.4,1),v[2]*(1.012+wob(t,.53,.012,2)))}
// aktor: [[czas,{x,y,s,pose,...}]] – własności się kumulują, x = marsz, dłonie płynnie między pozami
const NUM=['y','s','sit','r','tilt','hx','hy','age'];
function actS(t,K,H){let o={},x=null,mv=0,dir=0,arr=-9,pv=null,pt=-9;
 for(let i=0;i<K.length;i++){const[a,q]=K[i];if(i&&t<a)break;const nx=K[i+1]?Math.min(t,K[i+1][0]):t,p=o;const c={...o,...q};
  c._n={};NUM.forEach(k=>{const w=c[k];if(w!=null){const f=i&&p._n&&p._n[k]!=null?p._n[k]:w;c._n[k]=mix(f,w,i?eio((nx-a)/(q.nd||.35)):1)}});
  if(q.pose!==undefined&&q.hf===undefined){delete c.hf}if(q.pose!==undefined&&q.hb===undefined){delete c.hb}
  if(q.eye===undefined&&q.mouth!==undefined&&!i)c.eye=c.eye;
  const x0=x==null?c.x:x;if(i==0||x==null){x=c.x;mv=0}
  if(q.x!=null&&i){const v=(q.v||(c.run?900:470)),D=Math.abs(q.x-x0)/v;const e=cl((nx-a)/Math.max(D,.001));x=mix(x0,q.x,e);if(e<1&&D>.05){mv=1;dir=Math.sign(q.x-x0)}else mv=0}else if(i&&mv&&o.x!=null){const v=(o.v||(o.run?900:470)),D=Math.abs(o.x-x0)/v,e=cl((nx-a)/Math.max(D,.001));x=mix(x0,o.x,e);if(e>=1)mv=0}
  if(q.pose!==undefined||q.hf||q.hb){pv=o;pt=a}o=c;if(!q.v)delete o.v}
 const R={...o,...o._n,x};R.step=mv?t*9.5:undefined;if(mv)R.flip=dir<0;
 // przenikanie dłoni
 if(H&&pv&&t-pt<.3&&!mv){const g=q=>[q.hb||HP[q.pose||'down'][0],q.hf||HP[q.pose||'down'][1]],A=g(pv),B=g(o),k=eo((t-pt)/.3);R.hb=lerpP(A[0],B[0],k);R.hf=lerpP(A[1],B[1],k)}
 else if(!H&&pv&&t-pt<.3&&!mv){const b=BLD[o.b||'norm'],S=-b.l-b.t+26,L=b.t*.56+8,g=q=>{const z=NP[q.pose||'hips'](b,S,L);return[q.hb||z[0],q.hf||z[1]]},A=g(pv),B=g(o),k=eo((t-pt)/.3);R.hb=lerpP(A[0],B[0],k);R.hf=lerpP(A[1],B[1],k)}
 delete R._n;return R}
const HA=(t,K)=>{const o=actS(t,K,1);if(o.hide)return o;hero(o.x,o.y,o.s||.9,t,o);return o};
const GA=(F,t,K)=>{const o=actS(t,K,0);if(o.hide)return o;F(o.x,o.y,o.s||.9,t,o);return o};
const on=(t,a,b=1e9)=>t>=a&&t<b;
// ===== OBSADA en5 =====
const ageC=(c,a)=>a<1?c:mc(c,'#eceaf0',cl(a/4));
// Dottie: turkusowa sukienka, biały fartuch, czerwona chusta we włosach
const DO=(x,y,s,t,o={})=>{const a=o.age||0,hr=ageC('#2b1c28',a);guy(x,y,s,t,{id:77,fem:true,b:'dame',sk:SKN[3],coat:'#2f7f86',dk:'#17474e',pt:0,pearl:0,hair:hr,brc:hr,hat:'none',head:'egg',nose:'tip',mouth:'flat',pose:'hips',eye:{lid:.28,lx:.4},nocol:1,bw:5.5,...o,
 front:(top,b,hip,hem)=>{poly([[-44,top+58],[44,top+58],[50,hip-8],[-50,hip-8]],{f:'#fffaf0',w:4.5,s:3});stroke([[-42,top+60],[-52,top+12]],8,INK,3,.3);stroke([[42,top+60],[52,top+12]],8,INK,3,.3);stroke([[-42,top+60],[-52,top+12]],4.5,'#fffaf0',3,.3);stroke([[42,top+60],[52,top+12]],4.5,'#fffaf0',3,.3);poly([[-b.h-2,hip-6],[b.h+2,hip-6],[b.h+8,hem-16],[-b.h-8,hem-16]],{f:'#fffaf0',w:4.5,s:4});poly(rect(-34,hip+24,60,44),{f:'#f0e2c4',w:3.5,s:5})},
 face:lk=>{const C='#c8372f';// loki
  [[-58,-112,30],[-40,-146,32],[-4,-164,34],[34,-152,31],[58,-122,27]].forEach(([x,y,r],i)=>blob(ell(x,y,r,r*.95,0,9),{f:hr,w:5,s:i+3,a:2}));
  poly([[-68,-112],[-30,-134],[20,-136],[64,-112],[62,-92],[18,-114],[-30,-112],[-66,-90]],{f:C,w:5,s:4});[-46,-14,20,48].forEach((q,i)=>fill(ell(q,-117+Math.abs(q)*.13,4.5,4.5,0,8),'#fff'));
  blob([[-62,-108],[-96,-136],[-104,-112],[-84,-98]],{f:C,w:4.5,s:5});blob([[-64,-100],[-102,-92],[-92,-72],[-72,-86]],{f:C,w:4.5,s:6});
  if(a>=2)[-1,1].forEach(d=>curve([[8+lk+d*19-10,-62],[8+lk+d*19,-57],[8+lk+d*19+10,-62]],3,'#5a3020',4));if(a>=3){curve([[-8+lk,-36],[-14+lk,-20]],3.5,'#5a3020',3);curve([[46+lk*.5,-38],[50+lk*.5,-22]],3.5,'#5a3020',3)}
  if(a>=2.5){[-1,1].forEach(d=>{path(ell(8+lk+d*20,-86,24,23));X.lineWidth=4.5;X.strokeStyle='#f2c23c';X.stroke()});stroke([[-60,-90],[-34+lk,-88]],4,'#f2c23c',2,.2)}if(o.face)o.face(lk)}})};
// Earl: tyczka, zielony melonik z żółtą wstążką, brązowa krata, podkręcone wąsy
const EHAT={hat:'bowler',hatc:'#2f8a5a',band:'#f2c23c'};
const EA=(x,y,s,t,o={})=>{const a=o.age||0,hr=ageC('#7a3f22',a);guy(x,y,s,t,{id:52,fem:false,b:'stick',sk:SKN[1],coat:'#9a5f3a',lp:'#7f4b2c',pant:'#6a4a3a',pt:2,dk:'#3a2018',head:'long',nose:'hook',must:3,hair:hr,brc:hr,...EHAT,bow:1,tie:'#c8372f',mouth:'flat',pose:'hips',eye:{lid:.3,lx:.4},bw:7,...o,
 face:lk=>{if(a>=2)[-1,1].forEach(d=>curve([[8+lk+d*19-11,-62],[8+lk+d*19,-57],[8+lk+d*19+11,-62]],3,'#a8764a',4));if(a>=3){curve([[-10+lk,-40],[-18+lk,-22]],3.5,'#a8764a',3);path(ell(8+lk+20,-86,24,24));X.lineWidth=5;X.strokeStyle='#e0b040';X.stroke()}if(o.face)o.face(lk)}})};
// ===== REKWIZYTY en5 =====
const cup=(x,y,s=1,t=0,o={})=>at(x,y,s,()=>{if(o.sc!==0)shape(ell(0,0,52,9),{f:'#fffaf0',w:4.5});poly([[-34,-46],[34,-46],[26,-4],[-26,-4]],{f:o.c||'#fffaf0',w:5});curve([[32,-38],[54,-34],[50,-14],[28,-14]],6,INK,3);fill(ell(0,-46,30,6),'#5a3018');if(t)for(let i=0;i<2;i++){const u=fr(t*.5+i*.5);X.save();X.globalAlpha=.55*(1-u);curve([[-10+i*20,-56-u*30],[-2+i*20,-72-u*34],[-12+i*20,-90-u*38]],5,'#fffaf0',3);X.restore()}});
const cookie=(x,y,r,o={})=>at(x,y,1,()=>{blob(ell(0,0,r,r*(o.k||.94),0,10),{f:o.b?'#3a2a26':'#d79a4e',w:o.w??r*.13,s:4,a:2});if(!o.b)[[-.4,-.3],[.3,-.42],[.1,.1],[-.35,.35],[.5,.25],[.05,.58],[-.62,.05]].forEach(([a,b],i)=>blob(ell(a*r,b*r*.9,r*.15,r*.13,0,6),{f:'#4a2818',w:0,s:i}))},o.r||0);
const tray=(x,y,s,n=8,o={})=>at(x,y,s,()=>{poly([[-150,0],[150,0],[132,22],[-132,22]],{f:'#b9c0c8',w:6});for(let i=0;i<n;i++)cookie(-118+(i%8)*34,-10-Math.floor(i/8)*22,21,{k:.7,b:o.b,w:4})},o.r||0);
const cig=(x,y,s,t,o={})=>at(x,y,s,()=>{poly(rect(0,-5,46,10),{f:'#fffaf0',w:3.5});poly(rect(44,-5,10,10),{f:'#e8643a',w:3});if(!o.off)for(let i=0;i<3;i++){const u=fr(t*.35+i/3);X.save();X.globalAlpha=.5*(1-u);curve([[52,-10-u*60],[60+wob(t,2,8,i),-36-u*70],[50,-60-u*80]],6,'#fff',3);X.restore()}},o.r||0);
// walizka Earla z próbkami papierosów (stoi na ladzie w każdej epoce)
const pmcase=(x,y,s,o={})=>at(x,y,s,()=>{poly(rrect(-112,-96,224,96,12),{f:'#6a2f3a',w:6,h:{from:.78,to:1,g:14,w:6}});poly(rect(-88,-74,176,50),{f:'#fbf1d8',w:4});txt('PHILIP',-40,-49,24,'#6a2f3a');txt('MORRIS',44,-49,24,'#6a2f3a');curve([[-26,-98],[-22,-118],[22,-118],[26,-98]],8,INK,4)});
const stockP=(e,s=1,r=-.1)=>at(e[0],e[1],s,()=>{poly(rect(-90,-62,180,124),{f:'#fdf3d4',w:5});X.strokeStyle='#8a5a2c';X.lineWidth=4;X.strokeRect(-78,-50,156,100);txt('PHILIP MORRIS',0,-26,20,'#6a2f3a');txt('STOCK',0,4,34,'#2a2238');txt('$400',0,33,24,'#2f5a36')},r);
const plate=(x,y,s=1)=>at(x,y,s,()=>{shape(ell(0,0,54,54),{f:'#fffaf0',w:5});path(ell(0,0,34,34));X.lineWidth=4;X.strokeStyle='#4fa0a8';X.stroke()});
const plates=(x,y,n,s=1)=>{for(let i=0;i<n;i++)at(x+(rnd(i,4)-.5)*10*s,y-i*13*s,s,()=>shape(ell(0,0,62,10),{f:i%3?'#fffaf0':'#e6f0ee',w:4.5,s:i}))};
const suds=(x,y,w,t,n=9)=>{for(let i=0;i<n;i++)shape(ell(x-w/2+i*w/(n-1),y-6-Math.abs(Math.sin(i*2.1+t*1.3))*14,17+rnd(i,3)*12,15+rnd(i,4)*9,0,14),{f:'#fffdf6',w:3.5,c:'#7fa8b4',s:i});for(let i=0;i<4;i++){const u=fr(t*.35+i*.25);path(ell(x-w*.3+i*w*.2+wob(t,2,14,i),y-20-u*150,7+i*2,7+i*2,0,14));X.lineWidth=3;X.strokeStyle='#ffffff';X.globalAlpha=(1-u)*.8;X.stroke();X.globalAlpha=1}};
const basin=(x,y,s,t)=>at(x,y,s,()=>{suds(0,-78,230,t);poly([[-140,-80],[140,-80],[112,0],[-112,0]],{f:'#9fb6be',w:6,h:{from:.78,to:1,g:14,w:6}});stroke([[-146,-80],[146,-80]],11,INK,3,.4);stroke([[-144,-81],[144,-81]],5,'#dfeaec',3,.4)});
const dollarW=(x,y,s,o={})=>at(x,y,s,()=>{Rf(-58,-22,124,60,'#2a1838',.2);bill(124,{t:'$1',w:4.5});shape(ell(0,-24,8,8),{f:'#d8392c',w:3.5})},(o.r??-.05));
const cashP=(x,y,s,n)=>{for(let i=0;i<n;i++)stack(x+(i%4)*70*s-105*s,y-Math.floor(i/4)*68*s,s*.55,3,{sd:i+2})};
const NWT={};// okna czasowe zmiany licznika: id -> [od, do]
// ===== UKŁAD BARU =====
const HX=600,EX=1260;// stałe miejsca: bohater, Earl
const reg=(x,y,open=0,o={})=>at(x,y,1,()=>{if(open>0){poly(rect(-78,-44,156+0,34),{f:'#5a3a2a',w:5});at(0,open*22,1,()=>{poly(rect(-84,-30,168,34),{f:'#c9a25a',w:5});if(o.coins)for(let i=0;i<o.coins;i++)fill(ell(-50+i*22,-14,8,7),'#8a5a14')})}poly([[-80,-40],[-66,-150],[66,-150],[80,-40]],{f:'#a8702f',w:6,h:{from:.78,to:1,g:14,w:6}});poly(rect(-60,-196,120,50),{f:'#fff6dc',w:5});txt(o.l||'5¢',0,-169,38,'#8c3f3a');for(let i=0;i<8;i++)shape(ell(-42+(i%4)*28,-118+Math.floor(i/4)*32,9,9),{f:'#fffaf0',w:3})});
const heroB=(t,K)=>{const o=actS(t,K,1);if(!o.hide)hero(o.x,o.y??950,o.s||.92,t,{nolegs:1,nosh:1,...o})};
const dotB=(t,K)=>{const o=actS(t,K,0);if(!o.hide)DO(o.x,o.y??950,o.s||.95,t,{nolegs:1,nosh:1,b:'dame',...o})};
const earlS=(t,K,x=EX)=>{const o=actS(t,K,0);if(o.hide)return;stool(o.sx??x);EA(o.x??x,836,.86,t,{sit:1,nosh:1,...o})};
const SEATH={y:836,sit:1,nosh:1},STANDH={y:990,sit:0,nosh:0};
const billP=(l,s=130,r=.1)=>e=>at(e[0]+14,e[1]-20,1,()=>bill(s,{t:l}),r);
