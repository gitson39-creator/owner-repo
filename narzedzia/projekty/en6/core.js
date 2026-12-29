// ===== REŻYSERIA =====
const SH=[],LN={};TM.L.forEach(l=>LN[l.id]=l);
const T=(id,w,n=0)=>{const l=LN[id];if(!l)throw Error('linia '+id);if(!w)return l.a;if(w=='end')return l.e;let k=0;for(const[q,a]of l.w)if(q==w.toLowerCase()&&k++==n)return a;{console.error("SLOWO "+id+" "+w);return l.a+.01}};
const S_=(id,w,f,o={})=>{const n=Array.isArray(w)?w[1]:0,s=Array.isArray(w)?w[0]:w;SH.push([Math.max(0,T(id,s,n)+(o.off||0)-(w?.06:.1)),f,{...o,id:id+(s?':'+s:'')}])};
// wejście postaci: idzie od x0 do x1 z prędkością v, potem stoi
const ent=(t,a,x0,x1,v=520)=>{const d=Math.abs(x1-x0)/v,u=(t-a)/d;return u<=0?{x:x0,on:0,flip:x1<x0}:u<1?{x:mix(x0,x1,u),step:t*9,flip:x1<x0,on:1}:{x:x1,on:1,done:1,flip:x1<x0}};
const throwP=(a,b,k,h=300)=>[mix(a[0],b[0],k),mix(a[1],b[1],k)-Math.sin(k*3.1416)*h];
const shake=(u,a=14)=>{const k=a*Math.max(0,1-u/.5);X.translate(Math.sin(u*70)*k,Math.cos(u*83)*k)};
const push=(u,d,x0,y0,z0,x1,y1,z1)=>{const k=eio(u/d);cam(mix(x0,x1,k),mix(y0,y1,k),mix(z0,z1,k))};
const drift=(u,d,z=1.06,x=960,y=540)=>cam(mix(960,x,eio(u/d)),mix(540,y,eio(u/d)),mix(1,z,u/d));
const stAt=t=>{let l=TM.L[0];for(const q of TM.L){if(q.a<=t+.1)l=q;else break}return l};
let HV=null;// ręczna wartość licznika ustawiana przez ujęcie
function vign(){const g=X.createRadialGradient(960,520,560,960,540,1240);g.addColorStop(0,'rgba(30,12,40,0)');g.addColorStop(1,'rgba(30,12,40,.34)');X.fillStyle=g;X.fillRect(0,0,1920,1080)}
let GR=null;function grain(t){if(!GR){GR=document.createElement('canvas');GR.width=GR.height=512;const c=GR.getContext('2d'),d=c.createImageData(512,512);for(let i=0;i<d.data.length;i+=4){const v=rnd(i,7)*255;d.data[i]=d.data[i+1]=d.data[i+2]=v;d.data[i+3]=15}c.putImageData(d,0,0)}const k=Math.floor(t*12),ox=Math.floor(rnd(k,1)*512),oy=Math.floor(rnd(k,2)*512);X.save();X.globalCompositeOperation='overlay';for(let x=-ox;x<1920;x+=512)for(let y=-oy;y<1080;y+=512)X.drawImage(GR,x,y);X.restore()}
