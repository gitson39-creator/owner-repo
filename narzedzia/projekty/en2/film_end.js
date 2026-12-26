SH.sort((a,b)=>a[0]-b[0]);SH[0][0]=0;
function draw(t){let i=SH.length-1;while(i>0&&SH[i][0]>t)i--;const[a,f,o]=SH[i],b=SH[i+1]?SH[i+1][0]:TM.dur,u=t-a;X.setTransform(1,0,0,1,0,0);X.globalAlpha=1;X.globalCompositeOperation='source-over';X.fillStyle='#222';X.fillRect(0,0,1920,1080);X.save();const k=1+.07*(1-eo(u/.32));X.translate(960,540);X.scale(k,k);X.translate(-960,-540);f(u,b-a,t);X.restore();X.setTransform(1,0,0,1,0,0);
 if(o.hud){const y=typeof o.hud=='function'?eo(P(u,.2,.5)):1,[n,s]=dayAt(t);hud(t,{y,n:o.n?o.n(u,b-a):n,sus:(o.s??s)*(.94+.06*Math.sin(t*5))})}
 const z=P(t,TM.dur-.7,.6);if(z>0){X.globalAlpha=z;X.fillStyle='#14142a';X.fillRect(0,0,1920,1080);X.globalAlpha=1}vign()}
