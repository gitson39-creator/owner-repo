import numpy as np,json
from numpy.fft import rfft,irfft,rfftfreq
S='/tmp/claude-0/s/020109963714/scratchpad/en3/';z=np.load(S+'stems.npz');from sound_t import wczytaj;T=wczytaj();sr=44100
def bp(x):
    X=rfft(x);f=rfftfreq(len(x),1/sr);X[(f<300)|(f>4500)]=0;return irfft(X,len(x))
v=bp(z['v']);m=bp(z['m'].mean(0));f=bp(z['f'].mean(0))
db=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9)
bad=[];A=[]
for w,a,b,i in T['words']:
    s=slice(int(a*sr),int(max(b,a+.12)*sr));V,M,F=db(v[s]),db(m[s]),db(f[s]);A.append((V-M,V-F))
    if V-F<9 or V-M<13: bad.append((round(min(V-F,V-M),1),i,w,round(a,2),'V%.0f M%.0f F%.0f'%(V,M,F)))
A=np.array(A);print('mediana V-M %.1f, V-F %.1f; 5proc %.1f %.1f'%(*np.median(A,0),*np.percentile(A,5,0)))
print(len(bad));[print(*q) for q in sorted(bad)[:45]]
print('sekcje: muzyka / efekty / glos dB');ids=list(T['seg'])
for c in 'abcdefghijkl':
    I=[k for k in ids if k[0]==c];s=slice(int(T['seg'][I[0]][0]*sr),int(T['seg'][I[-1]][1]*sr));print(c,*(round(db(z[k][...,s].mean(0) if k!='v' else z[k][s]),1) for k in 'mfv'))
g=np.convolve(np.abs(z['v']+z['m'].mean(0)+z['f'].mean(0)),np.ones(4410)/4410,'same')[::4410];q=np.where(g<2e-4)[0]/10;print('cisze',q[:80])

# poziom kazdej kwestii i przerwy: efekty glosniejsze niz glos?
P=[]
for k,i in enumerate(ids[:-1]):
    a,b=T['seg'][i][1]+.1,T['seg'][ids[k+1]][0]-.05
    if b-a>.3: s=slice(int(a*sr),int(b*sr));P.append((round(float(np.abs(z['f'][:,s]).max()),2),round(float(np.abs(z['m'][:,s]).max()),2),i))
P.sort(reverse=True);print('najglosniejsze przerwy (fx,muz)',P[:14]);print('najcichsze',P[-10:])
