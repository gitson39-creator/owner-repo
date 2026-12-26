import numpy as np,subprocess
sr=44100;N=sr*15;R=np.random.default_rng(3)
vo=np.frombuffer(subprocess.run('ffmpeg -v error -i vo.mp3 -ac 1 -ar 44100 -f f32le -'.split(),capture_output=True).stdout,np.float32)[:N]
V=np.zeros(N);V[:len(vo)]=vo;M=np.zeros(N);F=np.zeros(N)
def add(B,t,x,g=1):
    i=int(t*sr);x=x[:max(0,N-i)];B[i:i+len(x)]+=x*g
def pz(f,d=.9,b=.5):
    p=int(sr/f);y=R.uniform(-1,1,p);y=(y+np.roll(y,1)+np.roll(y,2))/3;o=np.empty(int(d*sr));
    for i in range(0,len(o),p):
        k=min(p,len(o)-i);o[i:i+k]=y[:k];y=.994*(b*y+(1-b)*np.roll(y,1))
    return o*np.exp(-np.arange(len(o))/sr*2.2)
def cl(f,d):
    t=np.arange(int(d*sr))/sr;v=1+.004*np.sin(2*np.pi*5.2*t);ph=2*np.pi*np.cumsum(f*v)/sr
    return (np.sin(ph)+.33*np.sin(3*ph)+.16*np.sin(5*ph))*np.minimum(1,t/.025)*np.minimum(1,(d-t)/.05)
m=lambda n:440*2**((n-69)/12)
b=60/112
for k in range(26):
    t=k*b/1; 
    if 6.9<t<11.0 or t>13.6: continue
    add(M,t,pz(m([38,45,41,45,43,38,45,37][k%8]),1),.75)
    if k%2: 
        for n in [62,65,69]: add(M,t,pz(m(n),.4),.22)
for i,(n,l) in enumerate([(74,.5),(75,.5),(78,.5),(79,1),(78,.5),(75,.5),(74,1.5),(69,.5),(74,.5),(75,.5),(78,1),(81,1.5)]):
    t=sum(x[1] for x in [(74,.5),(75,.5),(78,.5),(79,1),(78,.5),(75,.5),(74,1.5),(69,.5),(74,.5),(75,.5),(78,1),(81,1.5)][:i])*b+b
    if t<6.6: add(M,t,cl(m(n),l*b*.92),.12)
for i,n in enumerate([69,68,67,66]): add(M,11.2+i*.42,cl(m(n-5),.4 if i<3 else .9),.16)
def pop(f0,f1,d): t=np.arange(int(d*sr))/sr;f=f0*(f1/f0)**(t/d);return np.sin(2*np.pi*np.cumsum(f)/sr)*np.exp(-t/d*3.5)
def nz(d,a,c): 
    x=R.normal(0,1,int(d*sr));X=np.fft.rfft(x);f=np.fft.rfftfreq(len(x),1/sr);X*=np.exp(-((f-a)/c)**2);y=np.fft.irfft(X,len(x));y/=abs(y).max();return y*np.sin(np.linspace(0,np.pi,len(x)))**.7
thud=lambda:pop(150,48,.28)+.3*nz(.06,900,900).sum()*0
for t in [.12,.5]: add(F,t,nz(.22,500,260),.22)
add(F,.95,pop(260,900,.16),.5);add(F,.97,nz(.7,2600,1500),.3);add(F,1.55,thud(),.7);add(F,1.95,pop(500,1100,.07),.35);add(F,2.05,nz(.1,3000,800),.25)
for t in [2.34,2.5]: add(F,t,pop(880,860,.1),.3)
add(F,3.5,nz(.35,1500,900),.25)
for i in range(3): add(F,4.45+i*.07,cl(m(74+i*4)*2,1.2-i*.07)*np.exp(-np.linspace(0,5,int((1.2-i*.07)*sr))),.13)
for i in range(6): add(F,4.72+i*.09,thud(),.35)
add(F,4.5,nz(1.5,700,350),.22)
add(F,7.02,nz(.35,1800,1000),.35);add(F,7.1,thud(),.4)
for t in [7.72,8.62-.0]: add(F,t,pop(700,900,.05),.3)
for i in range(3): add(F,7.8+i*.25,pop(1320,1320,.08),.16)
add(F,8.6,pop(190,110,.35)+.5*pop(196*1.5,120,.35),.5);add(F,9.6,thud(),.7);add(F,10.5,pop(300,800,.12),.4)
for i in range(12): add(F,10.55+i*.04,nz(.02,3500,900),.25)
add(F,12.2,pop(900,120,.5),.4);add(F,13.05,pop(260,700,.14),.5);add(F,13.1,thud(),.5)
t=np.arange(int(.45*sr))/sr;f=620+260*np.sin(np.pi*t/.45);ph=2*np.pi*np.cumsum(f)/sr;add(F,14.1,(np.sin(ph)+.6*np.sin(2*ph)+.3*np.sin(3*ph))*np.sin(np.pi*t/.45),.18)
amb=nz(15,420,240);amb=R.normal(0,1,N);A=np.fft.rfft(amb);f=np.fft.rfftfreq(N,1/sr);A*=np.exp(-((f-380)/220)**2);amb=np.fft.irfft(A,N);amb/=amb.std()
V*=.12/np.sqrt((V[np.abs(V)>.01]**2).mean());env=np.convolve(np.abs(V),np.ones(8000)/8000,'same');duck=1-.45*np.clip(env/.05,0,1)
y=V+M*.13*duck+F*.17+amb*.0035
import wave
y=np.tanh(y*1.1);w=wave.open('/tmp/claude-0/s/020109963714/scratchpad/en0t/mix.wav','w');w.setparams((1,2,sr,0,'NONE',''));w.writeframes((y*32000).astype('<i2').tobytes())
