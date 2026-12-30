// node shot.js "q=1&bake=0" WxH nazwa:x,y,z,tx,ty,tz ...   (nazwa "ov" = Widok 3D)
const {open}=require('./lib.js');(async()=>{const [q,wh,...L]=process.argv.slice(2);const [w,h]=wh.split('x').map(Number);const t0=Date.now();const {b,p,n}=await open(q,{width:w,height:h});console.log('siatek',n,'baked',await p.evaluate(()=>window.__baked),'s',(Date.now()-t0)/1000);
await p.addStyleTag({content:'body>*:not(canvas):not(#gl){visibility:hidden!important}#gl{visibility:visible!important}'});
for(const s of L){const [nm,c]=s.split(':');if(nm.startsWith('ov')){await p.evaluate(()=>window.__walk.enterOverview());await p.waitForTimeout(1200);if(nm.startsWith('ovr')){await p.evaluate(()=>document.querySelector('#ov-floor button[data-f="roof"]').click());await p.waitForTimeout(1200)}}
if(c){const v=c.split(',').map(Number);await p.evaluate(v=>{const k=window.__walk.camera;k.position.set(v[0],v[1],v[2]);k.lookAt(v[3],v[4],v[5]);k.updateMatrixWorld()},v)}
await p.evaluate(()=>window.__walk.renderNow(3));await p.screenshot({path:`s_${nm}.png`,timeout:90000});console.log(nm,(Date.now()-t0)/1000)}await b.close()})()
