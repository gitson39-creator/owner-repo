// NASZ bohater (oryginalny): niebieski chłopak w żółtej bluzie. Origin = stopy, wys. ~600
const SK='#2b86d9',SKD='#1c62ac',HD='#f4b31a',HDD='#cf8a10',HR='#1a2a6b';
function hero(x,y,s,t,o={}){X.save();X.translate(x,y);X.scale(s*(o.flip?-1:1),s);X.rotate(o.rot||0);const br=Math.sin(t*2.6)*3,rim=11,sq=o.sq||0;
 const hip=[0,-230+sq*70],sh=[0+(o.lean||0)*60,-440+br+sq*90],W0={w:0};
 if(!o.nolegs){[[-26,-30,1],[30,34,-1]].forEach(([hx,fx,b],i)=>{limb([hx,hip[1]],[fx+(o.step?Math.sin(o.step+i*3.14)*50:0),-22-(o.step?Math.max(0,Math.cos(o.step+i*3.14))*26:0)],125,125,b*(sq?1:.25),62,50,{f:i?'#efe6cf':'#d9ccb0',w:0,rim,s:7+i});const q=fx+(o.step?Math.sin(o.step+i*3.14)*50:0);shape([[q-30,-30],[q+22,-30],[q+52,-12],[q+54,0],[q-32,0]],{f:'#d8412f',w:0,rim,s:9});shape(rect(q-32,-7,87,8),{f:'#7b1d18',w:0,s:3})})}
 const armB=o.hb||[-105,-250],armF=o.hf||[120,-250];
 const ab=limb([sh[0]-62,sh[1]+34],armB,110,110,o.bb??1,56,44,{f:HDD,w:0,rim,s:12});hand(ab.e[0],ab.e[1],Math.atan2(ab.e[1]-ab.j[1],ab.e[0]-ab.j[0])+(o.rb||0),SKD,{w:0,k:.95,c:'#123f75',rim:9});
 const T=[[sh[0]-78,sh[1]+22],[sh[0]-40,sh[1]],[sh[0]+42,sh[1]],[sh[0]+78,sh[1]+24],[78,hip[1]-20],[70,hip[1]+30],[-70,hip[1]+30],[-80,hip[1]-20]];
 shape(T,{sm:2,f:HD,w:0,rim,s:14,h:{c:HDD,g:15,w:7,from:.62,to:1}});
 shape([[-46,hip[1]-62],[46,hip[1]-62],[58,hip[1]],[-58,hip[1]]],{f:HDD,w:0,s:15});stroke([[sh[0]-14,sh[1]+18],[sh[0]-16,sh[1]+80]],5,'#fff6df');stroke([[sh[0]+16,sh[1]+18],[sh[0]+19,sh[1]+70]],5,'#fff6df');
 for(let i=0;i<16;i++){X.fillStyle='#ffe9a8';X.globalAlpha=.8;X.fillRect(-66+rnd(i,2)*128,sh[1]+30+rnd(i,3)*170,3,3);X.globalAlpha=1}
 // głowa
 X.save();X.translate(sh[0]+4,sh[1]-6);shape(rect(-24,-34,48,60),{f:SKD,w:0,s:16});X.rotate((o.tilt||0)+Math.sin(t*1.7)*.015);X.translate(0,-104);
 shape(ell(-6,30,86,36),{f:HDD,w:0,s:19}); // kaptur za głową
 const F=[[-70,-52],[-40,-86],[30,-88],[66,-56],[72,0],[60,52],[24,80],[-18,80],[-56,54],[-72,6]];
 shape(F,{sm:2,f:SK,w:0,rim,s:17,h:{c:SKD,g:12,w:5,from:.72,to:1}});shape(ell(-74,8,17,22),{f:SK,w:0,rim:0,s:18});
 shape([[-84,-6],[-88,-70],[-52,-112],[-8,-122],[20,-150],[54,-146],[34,-122],[74,-104],[82,-58],[58,-34],[36,-58],[-10,-50],[-46,-62],[-60,-16]],{sm:1,f:HR,w:0,rim:9,s:20});stroke([[-60,-74],[-20,-98],[26,-100]],5,'#4a63c8');stroke([[-66,-52],[-40,-74]],4,'#4a63c8');
 const e=o.eye||{};eyes(18,-4,23,{hero:1,w:0,skin:SK,...e});const bl=e.brow||0;stroke([[-26,-40-bl*12],[-4,-46-bl*14]],8,'#10194a');stroke([[34,-46-bl*14],[58,-38-bl*10]],8,'#10194a');
 stroke([[24,14],[36,30],[24,34]],5,SKD);const m=o.mouth||'smirk';if(m=='o')shape(ell(26,56,11,13),{f:'#0d2a52',w:0});else if(m=='flat')stroke([[4,56],[46,56]],7,'#0d2a52');else if(m=='grin'){shape([[-4,44],[56,40],[44,66],[12,68]],{f:'#fffaf0',w:4,c:'#0d2a52',s:3})}else stroke([[2,50],[24,60],[50,46]],7,'#0d2a52');
 X.restore();
 if(o.prop)o.prop(armF);
 const af=limb([sh[0]+58,sh[1]+36],armF,112,112,o.bf??-1,58,46,{f:HD,w:0,rim,s:13,h:{c:HDD,g:12,w:5,from:.7,to:1}});hand(af.e[0],af.e[1],Math.atan2(af.e[1]-af.j[1],af.e[0]-af.j[0])+(o.rf||0),SK,{w:0,c:'#123f75',rim:9});X.restore();return af}
// tłum: kremowi Egipcjanie z granatowym tuszem
function man(x,y,s,t,o={}){const q=o.id||1,w0=o.wow||0;X.save();X.translate(x,y);X.scale(s*(o.flip?-1:1),s);const br=Math.sin(t*2.2+q)*3,k=o.kneel||0;X.translate(0,k*150);X.rotate(k*(o.bow||0)*.35);
 const C=['#2f6f73','#c96f35','#7a4f86','#d9a32b'][q%4],D=['#1f4c50','#94491d','#553460','#a87514'][q%4];
 if(k<.6)[-28,28].forEach((d,i)=>{limb([d,-230],[d*1.1,-14],112,112,i?-.15:.15,40,30,{f:CREAM,s:q+i,w:6,tick:INK});shape([[d-22,-16],[d+30,-16],[d+38,0],[d-24,0]],{f:'#a9713a',s:q})});
 const U=o.up?[[-150,-560-Math.sin(t*9+q)*14],[150,-560+Math.sin(t*9+q)*14]]:[[-66,-275],[66,-275]];
 const A=[];[-1,1].forEach((d,i)=>{A.push(()=>{const a=limb([d*66,-432+br],U[i],112,106,o.up?-d*.6:-d,38,28,{f:CREAM,s:q+5+i,w:6,tick:INK});hand(a.e[0],a.e[1],o.up?-1.57:1.57+d*.5,CREAM,{k:.72,s:q+4,w:6});shape(ell(mix(a.j[0],a.e[0],.75),mix(a.j[1],a.e[1],.75),17,13),{f:C,s:q,w:5})})});
 shape([[-74,-446+br],[74,-446+br],[60,-300],[62,-250],[-62,-250],[-60,-300]],{f:CREAM,s:q+1,h:{g:13,w:6,from:.6,to:1}});
 shape([[-66,-272],[66,-272],[92,-120],[-92,-120]],{f:'#fffaf0',s:q+2,h:{r:1.57,g:17,w:7,from:.1,to:1}});shape([[-18,-272],[18,-272],[24,-140],[0,-118],[-24,-140]],{f:C,s:q+3});shape(rect(-70,-284,140,24),{f:D,s:q+4});
 A.forEach(f=>f());
 shape(ell(0,-438+br,80,30),{f:C,s:q+6,h:{r:1.57,g:15,w:6,from:0,to:1,c:'#f4d58a'}});
 X.save();X.translate(0,-452+br);X.rotate((o.tilt||0)+Math.sin(t*1.3+q)*.02);shape(rect(-22,-30,44,44),{f:CREAM,s:q});const nem=q%2;
 if(nem)shape([[-62,-190],[62,-190],[88,-120],[96,-8],[52,0],[50,-60],[-50,-60],[-52,0],[-96,-8],[-88,-120]],{f:C,s:q+7,h:{g:17,w:9,from:-.1,to:1.4,c:'#f4d58a'}});else shape([[-80,-150],[-50,-196],[50,-196],[80,-150],[86,-26],[-86,-26]],{f:'#20213f',s:q+7});
 shape([[-56,-150],[56,-150],[58,-60],[34,-16],[-34,-16],[-58,-60]],{sm:1,f:CREAM,s:q+8,h:{g:13,w:6,from:.62,to:1}});
 if(nem)shape([[-62,-176],[62,-176],[60,-146],[-60,-146]],{f:'#f4c23c',s:q+9});else shape([[-70,-190],[70,-190],[62,-140],[-62,-140]],{f:'#20213f',s:q+9});
 eyes(4,-104,21,{skin:CREAM,...(o.eye||{})});stroke([[-20,-134-w0*10],[-2,-137-w0*12]],6,INK);stroke([[14,-137-w0*12],[34,-134-w0*10]],6,INK);stroke([[6,-84],[16,-66],[4,-62]],5,INK);const w=o.wow||0;if(w)shape(ell(4,-40,8+8*w,5+11*w),{f:'#3a1730',s:3,w:5});else stroke([[-18,-42],[22,-44]],6,INK);if(q%3==0)shape([[-9,-16],[11,-16],[7,34],[-3,36]],{f:'#20213f',s:4});X.restore();X.restore()}
function phone(w,h,o={}){shape(rrect(-w/2,-h/2,w,h,w*.13),{f:'#23263f',w:o.w||6,s:5,rim:o.rim});const on=o.on??1;shape(rrect(-w*.41,-h*.42,w*.82,h*.84,w*.06),{f:on?'#c9f2e4':'#14162b',w:0,s:6,a:.8})}
