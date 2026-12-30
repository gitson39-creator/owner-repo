import sys;sys.path.insert(0,'/tmp/claude-0/s/020109963714/scratchpad/sp2')
from common import *
bpy.ops.wm.open_mainfile(filepath=R+'uv2.blend');me=bpy.data.objects['LM'].data;n=len(me.polygons)
def g(k):b=np.empty(n,np.int32);me.attributes[k].data.foreach_get('value',b);return b
mid,fid=g('mid'),g('fid');vi=np.empty(n*3,np.int32);me.loops.foreach_get('vertex_index',vi);vi=vi.reshape(n,3);no=np.empty(n*3,np.float32);me.polygons.foreach_get('normal',no);no=no.reshape(n,3);ar=np.empty(n,np.float32);me.polygons.foreach_get('area',ar)
co=np.empty(len(me.vertices)*3,np.float32);me.vertices.foreach_get('co',co);co=co.reshape(-1,3);d=(co[vi[:,0]]*no).sum(1)
o=np.lexsort((fid,mid));a,b=o[:-1],o[1:]
same=(mid[a]==mid[b])&((no[a]*no[b]).sum(1)>.99995)&(np.abs(d[a]-d[b])<2e-4)&((vi[a][:,:,None]==vi[b][:,None,:]).sum((1,2))>=2)
gid=np.empty(n,np.int64);gid[o]=np.concatenate([[0],np.cumsum(~same)]);A=np.bincount(gid,weights=ar)
m=len(A);first=np.empty(m,np.int64);first[gid[::-1]]=np.arange(n)[::-1];gn=no[first];gd=d[first]
tri=co[vi].astype(np.float64);lo=np.full((m,3),1e9);hi=np.full((m,3),-1e9)
np.minimum.at(lo,gid,tri.min(1));np.maximum.at(hi,gid,tri.max(1))
stg=np.empty(n,np.int32);me.attributes['stg'].data.foreach_get('value',stg);gs=stg[first]
cand=np.nonzero(A>2e-4)[0];key=np.round(gn[cand]*200).astype(np.int64);kk=key[:,0]*1000003+key[:,1]*1009+key[:,2]
order=np.lexsort((gd[cand],kk));c=cand[order];kk=kk[order];lev=np.zeros(m,np.int64);nb={};pairs=0
for a in range(len(c)):
  b=a+1;i=c[a]
  while b<len(c) and kk[b]==kk[a] and gd[c[b]]-gd[i]<1.5e-4:
    j=c[b];b+=1
    ov=np.minimum(hi[i],hi[j])-np.maximum(lo[i],lo[j]);ax=np.argsort(np.abs(gn[i]))[:2]
    if (ov[ax]>6e-4).all() and not {gs[i],gs[j]}=={1,2}:nb.setdefault(i,[]).append(j);nb.setdefault(j,[]).append(i);pairs+=1
for i in sorted(nb,key=lambda q:-A[q]):
  used={lev[j] for j in nb[i] if lev[j]};l=1
  while l in used:l+=1
  lev[i]=l
# największa ścianka zostaje na miejscu, mniejsze leżą na niej
off=np.where(lev>0,(lev-1)*35,0).clip(0,250).astype(int)
print('grup',m,'par',pairs,'nakładających się',len(nb),'przesuniętych',(off>0).sum(),'poziomy',np.bincount(lev)[:12]);np.savez(R+'off.npz',gid=gid,off=off[gid].astype(np.uint8),mid=mid,fid=fid)
