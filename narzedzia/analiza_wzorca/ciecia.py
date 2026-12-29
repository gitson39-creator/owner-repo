"""Cięcia i gwałtowne zmiany kadru (próg 22, 10 kl./s). ciecia.py film.mp4 "" nazwa ; film z paskiem napisów: "crop=iw:iw*9/16:0:0,". Zapisuje cut_<nazwa>.json w bieżącym katalogu."""
import sys,subprocess,numpy as np,json
p,crop=sys.argv[1],sys.argv[2]; W,H=96,54
c=subprocess.Popen(['ffmpeg','-v','error','-threads','2','-i',p,'-vf',f'{crop}fps=10,scale={W}:{H}','-pix_fmt','rgb24','-f','rawvideo','-'],stdout=subprocess.PIPE)
F=[]
while True:
    b=c.stdout.read(W*H*3)
    if len(b)<W*H*3:break
    F.append(np.frombuffer(b,np.uint8).reshape(H,W,3).astype(np.float32))
F=np.array(F);d=np.abs(F[1:]-F[:-1]).mean((1,2,3));cut=[]
for i in range(len(d)):
    if d[i]>22 and d[i]>=d[max(0,i-3):i+4].max() and (not cut or i-cut[-1]>5):cut.append(i)
T=len(F)/10;t=np.array([0]+[i/10 for i in cut]+[T]);L=np.diff(t)
print(sys.argv[3],f"T={T:.0f}s ciec {len(cut)} ({len(cut)/T*60:.1f}/min) srednie ujecie {L.mean():.1f}s mediana {np.median(L):.1f} najdluzsze {np.sort(L)[-4:]} | w 1. minucie {sum(1 for x in cut if x<600)}")
json.dump([i/10 for i in cut],open('cut_'+sys.argv[3]+'.json','w'))
