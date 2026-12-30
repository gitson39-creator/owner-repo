# drzewa.pkl -> site/assets/city/drzewa.bin + drzewa.json (oraz npz dla Blendera)
import pickle,numpy as np,json
R='/tmp/claude-0/s/020109963714/scratchpad/sp2/';O=pickle.load(open(R+'dz/drzewa.pkl','rb'));buf=b'';J=[]
def put(a):
  global buf
  buf+=b'\0'*(-len(buf)%4);o=len(buf);buf+=a.tobytes();return o
i8=lambda a:np.clip(np.round(a*127),-127,127).astype(np.int8)
bl={}
for i,(s,MM) in enumerate(O):
  e=dict(gat=s,lod=[]);r=0
  M=MM[0];r=float(np.percentile(np.linalg.norm(M['P']-[0,.52,0],axis=1),99.9))
  for l,M in enumerate(MM):
    n=len(M['P']);pad=lambda a:np.concatenate([a,np.zeros((n,1),a.dtype)],1)
    q=M['Q'];kind=np.where(q==1,255,np.round(-np.minimum(q,0)*255)).astype(np.uint8)
    pos=np.round(np.clip(M['P'],-1.2,1.2)/1.2*32767).astype(np.int16)
    e['lod'].append(dict(n=n,i=int(M['I'].size),pos=put(pad(pos)),nrm=put(pad(i8(M['N']))),kor=put(pad(i8(M['K']))),uv=put(M['U'].astype(np.float32)),
      li=put(np.stack([np.round(np.clip(M['sky'],0,1)*255),np.round(np.clip(M['sun'],0,1)*255),kind,kind*0],1).astype(np.uint8)),idx=put(M['I'].astype(np.uint32 if n>65535 else np.uint16)),big=int(n>65535)))
    bl[f'{i}_{l}_P']=M['P'];bl[f'{i}_{l}_U']=M['U'];bl[f'{i}_{l}_I']=M['I'];bl[f'{i}_{l}_L']=q==1
  e['r']=round(r,4);J.append(e)
open(R+'site/assets/city/drzewa.bin','wb').write(buf);json.dump(J,open(R+'site/assets/city/drzewa.json','w'));np.savez_compressed(R+'dz/drzewa_bl.npz',**bl);print(len(buf)/1e6,'MB',[(e['gat'],e['r'],[l['i']//3 for l in e['lod']]) for e in J])
