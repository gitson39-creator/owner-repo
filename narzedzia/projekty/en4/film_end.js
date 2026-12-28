if(SH.length){SH.sort((a,b)=>a[0]-b[0]);SH[0][0]=0}
function draw(t){let i=SH.length-1;while(i>0&&SH[i][0]>t)i--;const[a,f,o]=SH[i],b=SH[i+1]?SH[i+1][0]:TM.dur,u=t-a;X.setTransform(1,0,0,1,0,0);X.globalAlpha=1;X.filter='none';X.globalCompositeOperation='source-over';X.fillStyle='#222';X.fillRect(0,0,1920,1080);HV=null;X.save();f(u,b-a,t);X.restore();X.setTransform(1,0,0,1,0,0);X.globalAlpha=1;X.globalCompositeOperation='source-over';
 const l=stAt(t);vign();grain(t);if(l.nw&&o.hud!==0){let v=HV;if(v==null)v=mixW(l,t);const y=o.hud=='in'?back(cl(u/.45)):typeof o.hud=='function'?o.hud(u):1;hudD(v,l.dt,t,{y,pop:o.pop?o.pop(u,t):0,sp:l.nw[0]!=l.nw[1]?26:6})}
 const z=P(t,TM.dur-.7,.6);if(z>0)Rf(0,0,1920,1080,'#14142a',z)}
function mixW(l,t){const[a,b]=l.nw;if(a==b)return a;const s=l.id=='j14'||l.id=='h17'?l.a+.1:l.a+(l.e-l.a)*.35,e=l.id=='h17'||l.id=='j14'?l.e+1.5:l.e+.1,k=eio((t-s)/(e-s));return b>a*8&&a>0?Math.exp(mix(Math.log(a),Math.log(b),k)):mix(a,b,k)}
function init(c){X=c.getContext('2d')}
