SH.sort((a,b)=>a[0]-b[0]);SH[0][0]=0;
function draw(t){let i=SH.length-1;while(i>0&&SH[i][0]>t)i--;const[a,f,o]=SH[i],b=SH[i+1]?SH[i+1][0]:TM.dur,u=t-a;X.setTransform(1,0,0,1,0,0);X.globalAlpha=1;X.globalCompositeOperation='source-over';X.fillStyle='#222';X.fillRect(0,0,1920,1080);X.save();const k=o.soft?1:1+.07*(1-eo(u/.32));X.translate(960,540);X.scale(k,k);X.translate(-960,-540);f(u,b-a,t);X.restore();X.setTransform(1,0,0,1,0,0);X.globalAlpha=1;X.globalCompositeOperation='source-over';
 const h=stAt(t);if(h&&o.hud!==0){const y=o.hud=='in'?eo(P(u,.2,.5)):1;hud(t,{y,ck:o.ck?o.ck(u,b-a):h.ck,sv:o.sv?o.sv(u,b-a):h.sv,sink:h.sink,pop:o.pop?o.pop(u):0})}
 const z=P(t,TM.dur-.7,.6);if(z>0){X.globalAlpha=z;X.fillStyle='#14142a';X.fillRect(0,0,1920,1080);X.globalAlpha=1}vign()}
