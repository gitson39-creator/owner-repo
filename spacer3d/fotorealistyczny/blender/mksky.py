import numpy as np;from sky import rdhdr;from PIL import Image
R='/tmp/claude-0/s/020109963714/scratchpad/sp2/'
S=rdhdr(R+'sky/s4k.hdr');SH,SW=S.shape[:2];sy=np.unravel_index(S.sum(2).argmax(),S.shape[:2]);es=90-(sy[0]+.5)/SH*180;print('słońce w zdjęciu: wys',es,'az',((sy[1]+.5)/SW-.5)*360-np.degrees(1.557))
W,H=4096,1138   # od 90 do -10 stopni
el=90-(np.arange(H)+.5)/H*100
# wysokości: 28 -> es, gładko
src=np.where(el<=0,el,0);k=np.linspace(0,90,500);from numpy import interp
a=(np.log(es/90)/np.log(28/90));src=np.where(el>0,90*(np.clip(el,0,90)/90)**a,el);src=np.where((el>0)&(el<6),src+0*el,src);print('potęga',a)
az=((np.arange(W)+.5)/W-.5)*360;ux=np.mod(.5+(np.radians(az)+1.557)/(2*np.pi),1)*SW-.5;vy=(90-np.maximum(src,.35))/180*SH-.5
ix=np.floor(ux).astype(int);fx=(ux-ix)[None,:,None].astype(np.float32);iy=np.clip(np.floor(vy).astype(int),0,SH-2);fy=(vy-iy)[:,None,None].astype(np.float32)
C=np.minimum(S,14);g=lambda r:C[r][:,ix%SW]*(1-fx)+C[r][:,(ix+1)%SW]*fx
o=(g(iy)*(1-fy)+g(iy+1)*fy)*1.5
hz=o[(el>1)&(el<4)].mean((0,1));print('horyzont',hz,'zenit',o[:60].mean((0,1)))
M=10;rng=np.random.default_rng(1);Image.fromarray(np.clip(np.sqrt(np.clip(o/M,0,1))*255+rng.random(o.shape,np.float32),0,255).astype(np.uint8)).save(R+'site/assets/city/sky.jpg',quality=96,subsampling=0)
x=o*.75;x=x*(2.51*x+.03)/(x*(2.43*x+.59)+.14);Image.fromarray((np.clip(x,0,1)**(1/2.2)*255).astype(np.uint8)).resize((1600,444)).save(R+'skyt.jpg')
