import subprocess,numpy as np,sys
f,name=sys.argv[1:3]
p=subprocess.Popen(['ffmpeg','-v','error','-threads','2','-i',f,'-an','-vf','fps=10,scale=320:180,format=gray','-f','rawvideo','-'],stdout=subprocess.PIPE)
prev=None;A=[];G=[];Q=[];E=[];C=0
while 1:
    b=p.stdout.read(57600)
    if len(b)<57600:break
    v=np.frombuffer(b,np.uint8).reshape(180,320).astype(np.int16)
    gx=np.abs(np.diff(v,axis=1))[:-1]+np.abs(np.diff(v,axis=0))[:,:-1];E.append((gx>40).mean())
    if prev is not None:
        d=np.abs(v-prev);m=d.mean()
        if m>28:C+=1
        else:
            A.append((d>18).mean())
            g=(d>18)[:180,:320].reshape(9,20,16,20).mean((1,3));G.append((g>.04).sum()/144);Q.append((g>.04).sum()<8)
    prev=v
A,G,Q,E=map(np.array,(A,G,Q,E));print(name,'n',len(A),'| piksele w ruchu %.1f%% | pola ekranu w ruchu (z 144) srednio %.0f%% mediana %.0f%% | prawie martwe klatki %.0f%% | gestosc linii %.1f%% | ostre ciecia %d'%(A.mean()*100,G.mean()*100,np.median(G)*100,Q.mean()*100,E.mean()*100,C))
