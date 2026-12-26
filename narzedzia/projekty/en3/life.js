// ===== ŻYCIE: kołysanie statku, gesty, pierwszy plan (nakładka na zestawy) =====
let INSP=0,SETS={};const ss=x=>{x=cl(x);return x*x*(3-2*x)};
const gst=(t,q)=>ss((Math.sin(t*1.7+q)+.25)*1.6);
{const f=sprite;sprite=function(...a){INSP++;try{return f(...a)}finally{INSP--}}}
{const f=walker;walker=function(x,y,s,id,ph,o={}){if(!o.idle||INSP)return f(x,y,s,id,ph,o);X.save();X.translate(x,y);X.rotate(Math.sin(ph*1.25+id*1.3)*.035);X.scale(1,1+Math.sin(ph*2.3+id)*.022);f(0,0,s,id,ph,o);X.restore()}}
{const f=hero;hero=function(x,y,s,t,o={}){if(INSP||o.still)return f(x,y,s,t,o);const n={...o},free=!o.hf&&!o.hb&&!o.prop&&!o.propB&&o.step==null&&!o.sit;n.tilt=(o.tilt||0)+Math.sin(t*2.1)*.045;
 if(o.step==null)n.rot=(o.rot||0)+Math.sin(t*1.6)*.016;
 if(free){const g=gst(t,1),h=gst(t,3.6),T=o.mouth=='talk'?1:.75;n.hf=[mix(120,176,g*T)+Math.sin(t*6)*10*g,mix(-250,-405,g*T)+Math.sin(t*7.4)*16*g];n.hb=[mix(-105,-160,h*T),mix(-250,-390,h*T)+Math.sin(t*6.7)*14*h]}
 else{if(o.hf)n.hf=[o.hf[0]+Math.sin(t*3.9)*8,o.hf[1]+Math.sin(t*5.1)*9];if(o.hb)n.hb=[o.hb[0]+Math.sin(t*3.3+1)*7,o.hb[1]+Math.sin(t*4.6)*9]}
 return f(x,y,s,t,n)}}
{const f=folk;folk=function(x,y,s,t,o={}){if(INSP||o.manq||o.still)return f(x,y,s,t,o);const q=o.id||1,n={...o},free=!o.hl&&!o.hr&&!o.prop&&o.st==null&&!o.sit;n.tilt=(o.tilt||0)+Math.sin(t*1.9+q)*.05;
 if(o.st==null)n.rot=(o.rot||0)+Math.sin(t*1.5+q)*.018;
 if(free){const g=gst(t,q*1.7),W=(o.w??look(q).w);n.hr=[mix(78*W+10,130,g)+Math.sin(t*6+q)*9*g,mix(-232,-395,g)+Math.sin(t*7+q)*16*g]}
 else{if(o.hr)n.hr=[o.hr[0]+Math.sin(t*3.7+q)*7,o.hr[1]+Math.sin(t*4.9+q)*8];if(o.hl)n.hl=[o.hl[0]+Math.sin(t*3.4+q)*7,o.hl[1]+Math.sin(t*5.2+q)*8]}
 return f(x,y,s,t,n)}}
{const f=ship;ship=function(x,y,s,t,o={}){if(s>.3)SETS.ship=1;return f(x,y+Math.sin(t*1.3)*7*s,s,t,{...o,r:(o.r||0)+Math.sin(t*.9)*.007})}}
{const f=skyB;skyB=function(m='day',H){SETS.sky=m;return f(m,H)}}
{const f=twinkle;twinkle=function(t,H){f(t,H);f(t*1.3+40,H);for(let i=0;i<2;i++){const v=fr(t*.16+i*.5)*4;if(v<1){const x=300+rnd(i,Math.floor(t*.16+i*.5))*1300,y=60+rnd(i,9)*150;X.save();X.globalAlpha=1-v;stroke([[x+v*420,y+v*150],[x+v*420-110,y+v*150-40]],5,'#fff9e0');X.restore()}}}}
for(const k of ['corr','deck','saloon','stairs','boilers','dock','bridge','cabin','spuds','radio','nest','amap'])(0,eval)(`{const f=${k};${k}=function(...a){SETS.${k}=1;return f(...a)}}`);
let LOW=[];
// napisy zawsze w kadrze i obok licznika
let HUDON=0;const safe=(x0,y0,x1,y1,lim)=>{const L=q=>q<=0?0:lim?(q<70?q:Math.max(0,140-q)):q;let dx=0,dy=0;if(x1-x0<1860){if(x0<26)dx=L(26-x0);else if(x1>1894)dx=-L(x1-1894)}if(y1-y0<900){if(y0<20)dy=L(20-y0);else if(y1>1060)dy=-L(y1-1060)}if(HUDON&&y0+dy<232&&x0+dx<462&&x1>200){const q=462-x0-dx;if(q<260&&x1+dx+q<1910)dx+=lim?L(q):q;else if(q<260)dx+=Math.max(0,1900-x1-dx)}return[dx,dy]};
const lowT=(f,p)=>(...a)=>{if(!INSP){const m=X.getTransform(),k=Math.hypot(m.a,m.b)||1,i=p?1:0,x=a[i],y=a[i+1];let w,h;if(p){X.font=a[3]+'px Slab';w=X.measureText(a[0]).width+20;h=a[3]*.95}else{w=a[2];h=a[3]}const cx=m.a*x+m.c*y+m.e,cy=m.b*x+m.d*y+m.f,r=(a[p?4:6]||{}).r||0,W=(w*Math.abs(Math.cos(r))+h*Math.abs(Math.sin(r)))*k/2,H=(h+w*Math.abs(Math.sin(r)))*k/2;const[dx,dy]=safe(cx-W,cy-H,cx+W,cy+H,!p),D=m.a*m.d-m.b*m.c;if((dx||dy)&&Math.abs(D)>1e-6){a[i]+=(m.d*dx-m.c*dy)/D;a[i+1]+=(m.a*dy-m.b*dx)/D}if(cy+dy>700)LOW.push([f,a,m,X.globalAlpha])}return f(...a)};slab=lowT(slab,1);sign=lowT(sign,0);bubble=(f=>(x,y,w,h,...r)=>{if(!INSP){const m=X.getTransform(),k=m.a,cx=k*x+m.c*y+m.e,cy=m.b*x+m.d*y+m.f;const[dx,dy]=safe(cx-w*k/2,cy-h*k/2,cx+w*k/2,cy+h*k/2,0);x+=dx/k;y+=dy/k}return f(x,y,w,h,...r)})(bubble);
const FGC={corr:[0,26],deck:[100,26],saloon:[100,26],stairs:[100,26],boilers:[200,20],dock:[0,26]};
const NOFG=new Set('a4 c3 c6 c9 d5 d6 f5 f7 g8 g10 h7 h8 h9 h10 h11 h12 i3 i8 i11 i12 j2 j5 j6 j7 j8 j9 j12 j13 j14 j15 j16 k1 k2 k3 k4 k5 k6 l3 l4 l5 l6'.split(' ')); // ciche sceny i zbliżenia bez przechodniów (po kwestii, nie po czasie)
function fgLife(u,d,t,i){const q=NOFG.has(SH[i][2].l);
 const k=Object.keys(FGC).find(k=>SETS[k]);
 if(k&&!q&&d>1.6){let ON=0;const[c,n]=FGC[k];for(let j=0;j<6;j++){const a=.25+j*1.45+rnd(i,j)*.4;if(a+.6>d)break;const s=1.5+rnd(i,j+5)*.3;const p=(u-a)/1.5;if(p>0&&p<1){const dir=(i+j)%2?1:-1;walker(dir>0?mix(-420,2340,p):mix(2340,-420,p),1770+rnd(i,j+9)*70,s,c+1+Math.floor(rnd(i,j+2)*n),u*8,{flip:dir<0,tc:'#5a2f1c',ta:.2});ON=1}}
  if(ON){X.save();LOW.forEach(([f,a,m,g])=>{X.setTransform(m);X.globalAlpha=g;f(...a)});X.restore()}}
 if(!k&&SETS.sky=='day'||!k&&SETS.sky=='eve'||!k&&SETS.sky=='dawn')for(let j=0;j<3;j++){const p=fr(t*.23+j*.34+i*.17);gull((i+j)%2?mix(-300,2220,p):mix(2220,-300,p),330+j*250+Math.sin(t*2+j)*50,1.05+j*.35,t+j,{flip:!((i+j)%2)})}
 if(!k&&(SETS.sky=='night')&&!SETS.nest&&!SETS.bridge)for(let j=0;j<46;j++){const z=.4+rnd(j,3),v=fr(rnd(j,1)-t*.09*z);fill(ell(v*2100-90,fr(rnd(j,2)+t*.05*z)*1140-30,2+z*3.4),'#e6eeff',.75)}
}
const PD=[[1,.3],[-1,.5],[.8,-1],[-.8,-.6],[1,-.4],[-1,1]];
function camLife(u,d,i,t){const A=Math.min(38,13*d),[a,b]=PD[i%6],p=d>0?cl(u/d)*2-1:0,z=1.012+Math.min(.05,.012*u);X.translate(960,540);X.rotate(Math.sin(t*1.05)*.0065);X.scale(z,z);X.translate(-960+a*A*p,-540+b*A*.5*p+Math.sin(t*1.7)*5)}
