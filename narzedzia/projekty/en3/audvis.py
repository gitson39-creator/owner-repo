import numpy as np,wave,subprocess
from sound_t import wczytaj
S='/tmp/claude-0/s/020109963714/scratchpad/en3/';z=np.load(S+'stems.npz');T=wczytaj();sr=44100;M=np.load(S+'M.npy').mean(0);F=np.load(S+'F.npy').mean(0)
db=lambda x:round(float(20*np.log10(np.sqrt((x**2).mean())+1e-6)))
for n,x in (('muzyka',M),('efekty',F),('glos',z['v'])):
    P=np.zeros(8193)
    for i in range(0,len(x)-16384,220500):P+=np.abs(np.fft.rfft(x[i:i+16384]*np.hanning(16384)))**2
    f=np.fft.rfftfreq(16384,1/sr);e=[P[(f>=a)&(f<b)].sum() for a,b in ((0,60),(60,120),(120,250),(250,500),(500,1000),(1000,2000),(2000,4000),(4000,8000),(8000,20000))];print(n,[round(float(10*np.log10(q/sum(e)+1e-9)),1) for q in e])
print('muzyka na kwestie (surowy poziom):');print(' '.join(f"{i}:{db(M[int(a*sr):int(b*sr)])}" for i,(a,b) in T['seg'].items()))
print('efekty:');print(' '.join(f"{i}:{db(F[int(a*sr):int(b*sr)])}" for i,(a,b) in T['seg'].items()))
for n,t in (('rag',13.5),('walc',110.2),('praca',222),('nora',628.9),('hymn',604),('poscig',564)):
    x=M[int(t*sr):int((t+8)*sr)].copy();x/=abs(x).max();w=wave.open(S+f'x_{n}.wav','w');w.setparams((1,2,sr,0,'NONE',''));w.writeframes((x*32000).astype('<i2').tobytes());w.close()
    subprocess.run(['ffmpeg','-v','error','-y','-i',S+f'x_{n}.wav','-lavfi','showspectrumpic=s=900x420:legend=0:scale=log:stop=4000:drange=70',S+f'x_{n}.png'])
subprocess.run(f"cd {S} && ffmpeg -v error -y -i x_rag.png -i x_walc.png -i x_praca.png -i x_nora.png -i x_hymn.png -i x_poscig.png -filter_complex 'xstack=inputs=6:layout=0_0|w0_0|0_h0|w0_h0|0_h0+h0|w0_h0+h0' aud.png",shell=True)
