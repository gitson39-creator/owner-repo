# drzewa: szkielet metodą kolonizacji przestrzeni, gałązki na końcach, światło z gęstości liści (prawo Beera)
import numpy as np,sys,math;from scipy.spatial import cKDTree;from scipy import ndimage as nd
R='/tmp/claude-0/s/020109963714/scratchpad/sp2/dz/'
EL,AZ=28,145;p,t=math.radians(90-EL),math.radians(AZ);SUN=np.array([math.sin(p)*math.sin(t),math.cos(p),math.sin(p)*math.cos(t)])
# H wysokość wzorcowa; prof: promień korony (ułamek H) na wysokości; droop: zwis; card: wielkość gałązki w m; n: liczba gałązek
S={'lipa':dict(H=15,b=.17,prof=[(.17,.10),(.28,.23),(.44,.27),(.62,.24),(.80,.17),(.93,.08),(1,.01)],lob=.16,droop=-.15,card=.56,n=9500,tr=.028),
 'klon':dict(H=14,b=.19,prof=[(.19,.10),(.32,.25),(.50,.30),(.70,.265),(.87,.18),(.96,.09),(1,.01)],lob=.15,droop=.05,card=.60,n=9000,tr=.026),
 'dab':dict(H=16,b=.19,prof=[(.19,.12),(.32,.26),(.48,.33),(.68,.30),(.85,.20),(.95,.12),(1,.02)],lob=.28,droop=.1,card=.58,n=11500,tr=.036),
 'brzoza':dict(H=16,b=.18,prof=[(.18,.05),(.28,.14),(.45,.19),(.65,.165),(.82,.11),(.95,.045),(1,.01)],lob=.22,droop=-.9,card=.52,n=6500,tr=.017)}
def nrm(a):return a/np.maximum(np.linalg.norm(a,axis=-1,keepdims=True),1e-9)
def gen(sp,seed):
  q=S[sp];H=q['H'];g=np.random.default_rng(seed);ph,pr=np.array(q['prof']).T
  # obrys z płatami: szum na (kąt, wysokość)
  L=[(g.uniform(0,2*np.pi),g.uniform(q['b'],.95),g.uniform(.35,.8),g.uniform(.07,.16),g.choice([-1,1])*g.uniform(.5,1)) for _ in range(26)]
  def rad(a,h):
    r=np.interp(h,ph,pr)*H;m=np.zeros_like(a)
    for a0,h0,wa,wh,s in L:m+=s*np.exp(-(np.angle(np.exp(1j*(a-a0)))/wa)**2-((h-h0)/wh)**2)
    return r*np.clip(1+q['lob']*m,.45,1.5)
  lean=g.normal(0,.012,2)*H
  # punkty przyciągania: kępy (konary) z prześwitami między nimi
  P=[];CC=[];dmin=H*{'lipa':.105,'klon':.115,'dab':.135,'brzoza':.085}[sp];tr=0
  while tr<4000 and len(CC)<{'lipa':64,'klon':52,'dab':46,'brzoza':44}[sp]:
    tr+=1;h=g.uniform(q['b']+.03,.97);a=g.uniform(0,2*np.pi);u=g.uniform(.25,1)**.5;rr=rad(np.array([a]),np.array([h]))[0]
    if g.uniform()>rr/(max(pr)*H*1.2):continue
    c=np.array([math.cos(a)*u*rr,h*H,math.sin(a)*u*rr])
    if CC and np.min(np.linalg.norm((np.array(CC)-c)*[1,1.35,1],axis=1))<dmin:continue
    CC.append(c)
  for c in CC:
    s=dmin*g.uniform(.55,.95);m=int(85*(s/(dmin*.55))**2);P+=list(c+g.normal(0,1,(m,3))*[s,s*.62,s])
  P=np.array(P)
  # pień: łagodnie wygięty, sięga ~75% (brzoza prawie do czubka)
  D=.42;top=.93 if sp=='brzoza' else .62 if sp in('klon','dab') else .8;n0=int(top*H/D);bx=np.cumsum(g.normal(0,.035 if sp!='dab' else .07,(n0+1,2)),0);bx-=bx[0]
  N=[np.array([bx[i,0]*min(1,i/6),i*D,bx[i,1]*min(1,i/6)]) for i in range(n0+1)];par=[-1]+list(range(n0));alive=np.ones(len(P),bool);di,dk=H*.30,D*1.9
  for it in range(75):
    T=cKDTree(np.array(N));d,ix=T.query(P[alive],distance_upper_bound=di);ok=np.isfinite(d);A=np.nonzero(alive)[0]
    if not ok.any():break
    dirs={}
    for j,i in zip(A[ok],ix[ok]):
      if N[i][1]<q['b']*H*.75:continue
      dirs.setdefault(int(i),[]).append(nrm(P[j]-N[i]))
    new=[]
    for i,v in dirs.items():
      s=np.sum(v,0)
      pd=nrm(N[i]-N[par[i]]) if par[i]>=0 else np.array([0,1.,0]);s=nrm(nrm(s)+pd*.45+g.normal(0,.12,3)+np.array([0,.08,0]));x=N[i]+s*D
      if T.query(x)[0]>D*.45:new.append((i,x))
    if not new:break
    for i,x in new:N.append(x);par.append(i)
    dd=cKDTree(np.array(N)).query(P)[0];alive&=dd>dk
  N=np.array(N);par=np.array(par);n=len(N);ch=[[] for _ in range(n)]
  for i in range(1,n):ch[par[i]].append(i)
  # grubości: model rurowy
  r=np.zeros(n);ex=2.35
  for i in range(n-1,-1,-1):r[i]=.011 if not ch[i] else (np.sum(r[ch[i]]**ex)+.006**ex)**(1/ex)
  k=q['tr']*H*.5/r[1];r=np.where(r>.011,.011+(r-.011)*(k*r[1]-.011)/(r[1]-.011),r);h=N[:,1];r[:n0+1]*=1+.55*np.exp(-h[:n0+1]/.5)
  # wygładzenie gałęzi
  for _ in range(2):
    M=N.copy()
    for i in range(1,n):
      if ch[i]:c=ch[i][int(np.argmax(r[ch[i]]))];M[i]=.5*N[i]+.25*(N[par[i]]+N[c])
    N=M
  # gałązki: na cienkich odcinkach
  thin=[i for i in range(1,n) if r[i]<.030 and N[i][1]>q['b']*H*.8];ln=np.array([1. if ch[i] else 2.2 for i in thin]);C0=np.array([0,H*(q['b']+.36),0])
  def cards(m,sc):
    pick=np.concatenate([np.arange(len(thin)),g.choice(len(thin),max(m-len(thin),0),p=ln/ln.sum())])[:m] if m>=len(thin) else g.choice(len(thin),m,replace=False,p=ln/ln.sum());out=[]
    for j in pick:
      i=thin[j];f=g.uniform();b=N[par[i]]*(1-f)+N[i]*f+g.normal(0,.17,3)*[1,.7,1];d=nrm(N[i]-N[par[i]]);o=nrm((N[i]-C0)*[1,.8,1])
      ax=nrm(d*.45+o*.45+g.normal(0,.65,3)+np.array([0,q['droop']+.12,0]));L=q['card']*sc*g.uniform(.72,1.18)
      nn=np.array([0,.60,0])+o*.45+g.normal(0,.72,3);nn=nrm(nn-ax*(nn@ax));sd=np.cross(ax,nn);out.append((b-ax*L*.06,ax,nn,sd,L,g.integers(4),g.uniform(.12,.55)*(1.6 if sp=='brzoza' else 1)))
    return out
  return dict(N=N,par=par,ch=ch,r=r,H=H,C0=C0,cards=cards,sp=sp,q=q,trunk=n0)
def mesh(T,ncard,sc,seg,rmin,sides):
  """zwraca wierzchołki: pos, normal, normal korony, uv, rodzaj(0 kora,1 liść), trójkąty"""
  si=list(S).index(T['sp']);P=[];Nn=[];K=[];U=[];Q=[];I=[];n=0;C0=T['C0']
  # kora: rury wzdłuż łańcuchów
  N,par,ch,r=T['N'],T['par'],T['ch'],T['r'];st=[(0,None)]
  while st:
    i,prev=st.pop();chain=[prev] if prev is not None else [];j=i
    while True:
      chain.append(j)
      if not ch[j]:break
      c=sorted(ch[j],key=lambda c:-r[c])
      for e in c[1:]:
        if r[e]>=rmin:st.append((e,j))
      if r[c[0]]<rmin:break
      j=c[0]
    if len(chain)<2:continue
    pts=N[chain];rr=r[chain].copy();
    if prev is not None:rr[0]=min(rr[0],rr[1]*1.25)
    m=max(3,int(np.interp(rr.max(),[.02,.06,.2,.4],[3,4,sides*.75,sides])));tg=nrm(np.gradient(pts,axis=0));u=nrm(np.cross(tg[0],[.3,.1,1.]));v=0
    for k in range(len(pts)):
      u=nrm(u-tg[k]*(u@tg[k]));w=np.cross(tg[k],u)
      if k:v+=np.linalg.norm(pts[k]-pts[k-1])
      for a in range(m+1):
        an=2*np.pi*a/m;d=u*math.cos(an)+w*math.sin(an);fl=1
        if prev is None and pts[k][1]<.9:fl=1+.28*(1-pts[k][1]/.9)*math.sin(an*3+1)
        P.append(pts[k]+d*rr[k]*fl);Nn.append(d);K.append(d);U.append((a/m*max(1,round(rr.max()*6.28/.7)),v/1.1));Q.append(-min(rr[k]/.2,1)*.78)
      if k:
        for a in range(m):x=n+(k-1)*(m+1)+a;y=x+m+1;I+=[(x,x+1,y+1),(x,y+1,y)]
    n+=len(pts)*(m+1)
  nb=len(I)
  for b,ax,nn,sd,L,v,bend in T['cards'](ncard,sc):
    kc=nrm((b+ax*L*.5-C0)*[1,.75,1]);e=.004
    for k in range(seg+1):
      f=k/seg;an=bend*f*f;a2=ax*math.cos(an)-nn*math.sin(an)+np.array([0,-.25*bend*f,0]);c=b+a2*L*f;n2=nrm(nn*math.cos(an)+ax*math.sin(an))
      for s in(-1,1):P.append(c+sd*s*L*.5-n2*L*.05*0);Nn.append(n2);K.append(kc);U.append(((v+.5+s*(.5-e))/4,1-(si+1-(e+f*(1-2*e)))/4));Q.append(1)
      if k:x=n+(k-1)*2;I+=[(x,x+1,x+3),(x,x+3,x+2)]
    n+=(seg+1)*2
  return dict(P=np.array(P),N=np.array(Nn),K=np.array(K),U=np.array(U),Q=np.array(Q),I=np.array(I),nb=nb)
COV=[.40,.42,.42,.36]
def light(T,M0,Ms):
  """gęstość liści z pełnego modelu -> przepuszczalność w stronę słońca i nieba dla każdego wierzchołka"""
  H=T['H'];v=.28;lo=M0['P'].min(0)-1.2;sh=np.ceil((M0['P'].max(0)+1.2-lo)/v).astype(int);G=np.zeros(sh);l=M0['Q']==1;q=M0['P'][l].reshape(-1,2,3);seg=q.shape[0]
  g=np.random.default_rng(0);nv=(M0['seg']+1)*2;C=M0['P'][l].reshape(-1,nv,3);A=np.linalg.norm(C[:,1]-C[:,0],axis=1)**2*COV[list(S).index(T['sp'])];m=14
  f=g.uniform(size=(len(C),m,2));f[...,0]=.5+(f[...,0]-.5)*.75;f[...,1]=.1+.85*f[...,1];z=f[...,1]*M0['seg'];k=np.minimum(z.astype(int),M0['seg']-1);z-=k;ii=np.arange(len(C))[:,None];a=C[ii,2*k]*(1-f[...,:1])+C[ii,2*k+1]*f[...,:1];b=C[ii,2*k+2]*(1-f[...,:1])+C[ii,2*k+3]*f[...,:1];p=a*(1-z[...,None])+b*z[...,None]
  ix=((p-lo)/v).astype(int).reshape(-1,3);np.add.at(G,tuple(ix.T),np.repeat(A/m,m));G=nd.gaussian_filter(G,.6)/v**3   # m2 liści na m3
  def trans(P,d,k=.5,off=.35):
    t=np.arange(off,H*1.1,v);o=np.zeros(len(P))
    for s in t:o+=nd.map_coordinates(G,(((P+d*s)-lo)/v-.5).T,order=1,mode='constant')*v
    return np.exp(-k*o)
  D=[]
  for i in range(22):y=1-(i+.5)/22;a=i*2.39996;D.append((math.sqrt(1-y*y)*math.cos(a),y,math.sqrt(1-y*y)*math.sin(a)))
  D=np.array(D)
  for M in Ms:
    P=M['P'];M['sun']=trans(P,SUN);sk=0;w=0
    for d in D:sk=sk+trans(P,d)*(.35+.65*d[1]);w+=.35+.65*d[1]
    M['sky']=sk/w
if __name__=='__main__':
  import time,pickle
  from concurrent.futures import ProcessPoolExecutor as PP
  J=[(s,100*i+k) for i,s in enumerate(S) for k in(1,2)]
  def job(a):
    s,seed=a;T=gen(s,seed+(int(sys.argv[1]) if len(sys.argv)>1 else 0));q=S[s];M0=mesh(T,q['n'],1.0,1,.013,10);M0['seg']=1;M1=mesh(T,int(q['n']*.27),1.9,1,.045,6);M1['seg']=1;light(T,M0,[M0,M1])
    for M in(M0,M1):
      M['P']=M['P']/T['H'];
    h=[len(M0['I']),M0['nb'],len(M1['I']),M1['nb'],len(T['N'])];return s,h,[M0,M1]
  import multiprocessing as mp
  t=time.time()
  with PP(4,mp_context=mp.get_context('fork')) as e:O=list(e.map(job,J))
  for s,h,_ in O:print(s,h)
  pickle.dump([(s,m) for s,_,m in O],open(R+'drzewa.pkl','wb'));print('czas',round(time.time()-t))
