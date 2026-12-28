// silnik 2D "ink": nierówny kontur, kreskowanie, pacynki, faktura
const INK='#1b1f3a',CREAM='#f8edd2';let X,SEED=1;
const fr=n=>n-Math.floor(n),rnd=(a,b=0)=>fr(Math.sin(a*127.1+b*311.7+SEED*74.7)*43758.5453);
const ns=(t,s)=>{const i=Math.floor(t),f=t-i,u=f*f*(3-2*f);return (rnd(i,s)*(1-u)+rnd(i+1,s)*u)*2-1};
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),mix=(a,b,t)=>a+(b-a)*t;
const eo=t=>1-Math.pow(1-cl(t),3),eio=t=>{t=cl(t);return t*t*(3-2*t)},back=t=>{t=cl(t);const c=1.9;return 1+(c+1)*Math.pow(t-1,3)+c*Math.pow(t-1,2)};
const P=(t,a,d)=>cl((t-a)/d);
const ell=(x,y,a,b=a,r=0,n=40)=>Array.from({length:n},(_,i)=>{const q=i/n*6.2832,c=Math.cos(q)*a,s=Math.sin(q)*b;return[x+c*Math.cos(r)-s*Math.sin(r),y+c*Math.sin(r)+s*Math.cos(r)]});
const rect=(x,y,w,h)=>[[x,y],[x+w,y],[x+w,y+h],[x,y+h]];
const rrect=(x,y,w,h,r)=>{const o=[];[[x+w-r,y+r,-1.57],[x+w-r,y+h-r,0],[x+r,y+h-r,1.57],[x+r,y+r,3.14]].forEach(([a,b,q])=>{for(let i=0;i<=6;i++)o.push([a+r*Math.cos(q+i/6*1.57),b+r*Math.sin(q+i/6*1.57)])});return o};
function res(p,closed,step){const o=[],n=p.length;for(let i=0;i<(closed?n:n-1);i++){const a=p[i],b=p[(i+1)%n],d=Math.hypot(b[0]-a[0],b[1]-a[1]),k=Math.max(1,Math.round(d/step));for(let j=0;j<k;j++)o.push([mix(a[0],b[0],j/k),mix(a[1],b[1],j/k)])}if(!closed)o.push(p[n-1]);return o}
function rough(p,s,amp,closed=true){return res(p,closed,9).map((q,i)=>[q[0]+ns(i*.23,s)*amp,q[1]+ns(i*.23,s+9)*amp])}
const path=(p,c=true)=>{X.beginPath();p.forEach((q,i)=>i?X.lineTo(q[0],q[1]):X.moveTo(q[0],q[1]));c&&X.closePath()};
const smo=(p,k=2)=>{while(k--){const o=[],n=p.length;for(let i=0;i<n;i++){const a=p[i],b=p[(i+1)%n];o.push([a[0]*.78+b[0]*.22,a[1]*.78+b[1]*.22],[a[0]*.22+b[0]*.78,a[1]*.22+b[1]*.78])}p=o}return p};
function shape(p,o={}){if(o.sm)p=smo(p,o.sm);const s=o.s||1,q=rough(p,s,o.a??1.6);if(o.rim){path(q);X.lineJoin='round';X.strokeStyle='#fff6df';X.lineWidth=o.rim;X.stroke()}
 if(o.f){path(q);X.fillStyle=o.f;X.fill()}if(o.h)hatch(q,o.h,s);if(o.w!==0)line(q,o.w||6,o.c||INK,s,true);return q}
function line(q,w=6,c=INK,s=1,closed=false){X.strokeStyle=c;X.lineCap='round';const n=q.length;for(let i=0;i<(closed?n:n-1);i++){const a=q[i],b=q[(i+1)%n];X.lineWidth=w*(.82+.36*ns(i*.17,s+3));X.beginPath();X.moveTo(a[0],a[1]);X.lineTo(b[0],b[1]);X.stroke()}}
const stroke=(p,w,c,s=1,a=1.2)=>line(rough(p,s,a,false),w,c,s);
// kreskowanie: zwężające się kliny w masce; from..to = część szerokości
function hatch(p,h,s=1){let x0=1e9,x1=-1e9,y0=1e9,y1=-1e9;p.forEach(q=>{x0=Math.min(x0,q[0]);x1=Math.max(x1,q[0]);y0=Math.min(y0,q[1]);y1=Math.max(y1,q[1])});
 X.save();path(p);X.clip();const cx=(x0+x1)/2,cy=(y0+y1)/2,R=Math.hypot(x1-x0,y1-y0)/2;const an=h.r||0,W=h.r?R:(x1-x0)/2,H=h.r?R:(y1-y0)/2;X.translate(cx,cy);X.rotate(an);X.fillStyle=h.c||INK;X.globalAlpha=h.o??1;
 const g=h.g||14,w=h.w||6,f=h.from??0,t=h.to??1;let i=0;for(let y=-H;y<H;y+=g,i++){const e=rnd(i,s+5),a=mix(-W,W,t),b=mix(-W,W,f+(e-.5)*.25);X.beginPath();X.moveTo(a,y-w/2);X.lineTo(b,y+(e-.5)*3);X.lineTo(a,y+w/2);X.fill()}X.restore()}
function txt(t,x,y,z,c=INK,o={}){X.save();X.translate(x,y);X.rotate(o.r||0);X.font=z+'px Hand';X.textAlign=o.al||'center';X.textBaseline='middle';X.lineJoin='round';if(o.ol){X.strokeStyle=o.ol;X.lineWidth=o.ow||10;X.strokeText(t,0,0)}X.fillStyle=c;X.strokeStyle=c;X.lineWidth=z*.045;X.fillText(t,0,0);X.strokeText(t,0,0);X.restore()}
function sign(x,y,w,h,t,z,o={}){X.save();X.translate(x,y);X.rotate(o.r||0);shape(rect(-w/2,-h/2,w,h),{f:o.f||'#fbf1d8',s:o.s||31,w:7,a:2.4});(Array.isArray(t)?t:[t]).forEach((l,i,a)=>txt(l,0,(i-(a.length-1)/2)*z*.95+3,z,o.c||INK));X.restore()}
// kończyna: 2 kości (IK) -> rura o zmiennej grubości
function ik(a,b,l1,l2,bend){let dx=b[0]-a[0],dy=b[1]-a[1],d=Math.min(Math.hypot(dx,dy),l1+l2-1);const q=Math.atan2(dy,dx),c=Math.acos(cl((l1*l1+d*d-l2*l2)/(2*l1*d),-1,1))*bend;return[[a[0]+l1*Math.cos(q+c),a[1]+l1*Math.sin(q+c)],[a[0]+d*Math.cos(q),a[1]+d*Math.sin(q)]]}
function limb(a,b,l1,l2,bend,w1,w2,o){const[j,e]=ik(a,b,l1,l2,bend),c=[];for(let i=0;i<=16;i++){const t=i/16;let p=t<.5?[mix(a[0],j[0],t*2),mix(a[1],j[1],t*2)]:[mix(j[0],e[0],t*2-1),mix(j[1],e[1],t*2-1)];const q=[(1-t)**2*a[0]+2*t*(1-t)*j[0]+t*t*e[0],(1-t)**2*a[1]+2*t*(1-t)*j[1]+t*t*e[1]];const k=.28*Math.sin(t*3.14);c.push([mix(p[0],q[0],k),mix(p[1],q[1],k)])}
 const L=[],R=[];c.forEach((p,i)=>{const u=c[Math.max(0,i-1)],v=c[Math.min(16,i+1)],d=Math.hypot(v[0]-u[0],v[1]-u[1])||1,nx=-(v[1]-u[1])/d,ny=(v[0]-u[0])/d,w=mix(w1,w2,i/16)/2;L.push([p[0]+nx*w,p[1]+ny*w]);R.unshift([p[0]-nx*w,p[1]-ny*w])});
 const c0=[],aa=Math.atan2(c[0][1]-c[1][1],c[0][0]-c[1][0]);for(let i=1;i<7;i++){const q=aa+1.5708-i/7*3.1416;c0.push([c[0][0]+Math.cos(q)*w1/2,c[0][1]+Math.sin(q)*w1/2])}const pl=L.concat(R).concat(c0.sort((p,q)=>0).map((p,i,a)=>p));shape(o.nocap?L.concat(R):pl,o);if(o.tick){X.fillStyle=o.tick;for(let i=2;i<15;i+=1.35){const k=Math.floor(i);if(k>5&&k<12)continue;const A=bend>0?R[16-k]:L[k],B=bend>0?L[k]:R[16-k],m=.35+.25*rnd(i,o.s);const v=c[Math.min(16,k+1)],u=c[k],d=Math.hypot(v[0]-u[0],v[1]-u[1])||1,ux=(v[0]-u[0])/d*3.4,uy=(v[1]-u[1])/d*3.4;X.beginPath();X.moveTo(A[0]-ux,A[1]-uy);X.lineTo(mix(A[0],B[0],m),mix(A[1],B[1],m));X.lineTo(A[0]+ux,A[1]+uy);X.fill()}}return{e,j}}
function hand(x,y,r,f,o={}){X.save();X.translate(x,y);X.rotate(r);const k=o.k||1;X.scale(k,k);shape([[-14,-16],[14,-20],[40,-18],[58,-10],[60,2],[46,8],[58,14],[42,22],[12,22],[-12,16]],{sm:1,f,s:o.s||4,w:o.w??5,rim:o.rim});stroke([[22,-6],[50,-4]],3.5,o.c||INK);stroke([[22,6],[46,8]],3.5,o.c||INK);stroke([[6,-16],[20,-30],[32,-28]],o.w?5:9,o.w===0?f:INK);X.restore()}
function eyes(x,y,r,o){const lx=(o.lx||0)*r*.42,ly=(o.ly||0)*r*.42,lid=cl(o.lid??0),gp=o.gp||r*1.95;[-1,1].forEach(d=>{const cx=x+d*gp/2,sq=d>0&&!o.hero?.92:1;shape(ell(cx,y,r*sq,r*sq,0,24),{f:'#fffaf0',w:o.w??5,s:60+d,a:.7});if(lid<.93){X.save();path(ell(cx,y,r*.95,r*.95));X.clip();X.fillStyle='#14142a';path(ell(cx+lx,y+ly,r*.42*(o.ps||1)));X.fill();X.fillStyle=o.skin;X.fillRect(cx-r*1.2,y-r*1.2,r*2.4,r*2.3*lid);X.restore();if(lid>.05)stroke([[cx-r*.95,y-r*1.2+r*2.3*lid],[cx+r*.95,y-r*1.2+r*2.3*lid]],5,INK)}else{X.fillStyle=o.skin;path(ell(cx,y,r*1.06));X.fill();stroke([[cx-r*.9,y],[cx-r*.45,y+r*.3],[cx+r*.45,y+r*.3],[cx+r*.9,y]],5.5,INK)}})}
// --- dodatki en1 ---
const lerpP=(a,b,t)=>[mix(a[0],b[0],t),mix(a[1],b[1],t)];
const shadow=(x,y,w,a=.28)=>{X.save();X.globalAlpha=a;X.fillStyle='#2a1838';path(ell(x,y,w,w*.13));X.fill();X.restore()};
const glow=(x,y,r,c,a=1)=>{const g=X.createRadialGradient(x,y,0,x,y,r);g.addColorStop(0,c);g.addColorStop(1,c.replace(/[\d.]+\)$/,'0)'));X.save();X.globalAlpha=a;X.fillStyle=g;X.fillRect(x-r,y-r,r*2,r*2);X.restore()};
const at=(x,y,s,f,r=0)=>{X.save();X.translate(x,y);X.rotate(r);Array.isArray(s)?X.scale(s[0],s[1]):X.scale(s,s);f();X.restore()};
const fill=(p,c,a=1)=>{X.save();X.globalAlpha*=a;X.fillStyle=c;path(p);X.fill();X.restore()};
const tint=(c,a,m='multiply')=>{X.save();X.setTransform(1,0,0,1,0,0);X.globalCompositeOperation=m;X.globalAlpha=a;X.fillStyle=c;X.fillRect(0,0,1920,1080);X.restore()};
const CC=new Map();
function cached(key,f,k=1.15){let c=CC.get(key);if(!c){c=document.createElement('canvas');c.width=2900*k;c.height=1900*k;const o=X;X=c.getContext('2d');X.scale(k,k);X.translate(490,410);f();X=o;CC.set(key,c);if(CC.size>18)CC.delete(CC.keys().next().value)}else{CC.delete(key);CC.set(key,c)}X.drawImage(c,-490,-410,2900,1900)}
function rays(x,y,c,al,t,n=18){X.save();X.globalAlpha=al;X.fillStyle=c;for(let i=0;i<n;i++){const a=i/n*6.283+t*.12,w=3.1416/n;path([[x,y],[x+Math.cos(a)*2800,y+Math.sin(a)*2800],[x+Math.cos(a+w)*2800,y+Math.sin(a+w)*2800]]);X.fill()}X.restore()}
function bubble(x,y,w,h,t,z,o={}){X.save();X.translate(x,y);X.scale(o.k??1,o.k??1);const d=o.dir||-1,b=rrect(-w/2,-h/2,w,h,Math.min(w,h)*.32);shape(b,{f:o.f||'#fffaf0',w:7,s:33,a:2.2});const tx=o.tx??d*w*.24;fill([[tx-24,h/2-7],[tx+24,h/2-7],[tx+d*34,h/2+52]],o.f||'#fffaf0');stroke([[tx-26,h/2-1],[tx+d*34,h/2+54],[tx+25,h/2-1]],7,INK,5);(Array.isArray(t)?t:[t]).forEach((l,i,a)=>txt(l,0,(i-(a.length-1)/2)*z*.98+3,z,o.c||INK));X.restore()}
let slab=(t,x,y,z,o={})=>{X.save();X.translate(x,y);X.rotate(o.r||0);X.font=z+'px Slab';X.textAlign='center';X.textBaseline='middle';X.lineJoin='round';for(let i=10;i>0;i--){X.fillStyle=X.strokeStyle='#16182e';X.lineWidth=z*.09;X.strokeText(t,i*z*.009,i*z*.011);}X.fillStyle=o.c||'#fff3d6';X.fillText(t,0,0);X.restore()};
const sup=(t,a,d=.3)=>back(P(t,a,d));
const wob=(t,f=2,a=1,p=0)=>Math.sin(t*f+p)*a;
const crv=(p,k=8)=>{const o=[],n=p.length;for(let i=0;i<n-1;i++){const a=p[Math.max(0,i-1)],b=p[i],c=p[i+1],d=p[Math.min(n-1,i+2)];for(let j=0;j<k;j++){const t=j/k,f=q=>.5*(2*b[q]+(c[q]-a[q])*t+(2*a[q]-5*b[q]+4*c[q]-d[q])*t*t+(3*b[q]-a[q]-3*c[q]+d[q])*t*t*t);o.push([f(0),f(1)])}}o.push(p[n-1]);return o};
const curve=(p,w,c,s=1)=>stroke(crv(p),w,c,s,.6);
