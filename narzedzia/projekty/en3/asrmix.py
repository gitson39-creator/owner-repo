# ASR gotowego miksu: czy lektor jest zrozumiały na tle muzyki i efektów
import sys,json,re,subprocess,numpy as np,difflib
from faster_whisper import WhisperModel
f,k=sys.argv[1],int(sys.argv[2]);from sound_t import wczytaj;T=wczytaj();ids=list(T['seg'])
x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32)
nm=lambda s:re.sub(r"[^a-z0-9' ]",' ',s.lower().replace('-',' ')).split()
M=WhisperModel('small.en',compute_type='int8',cpu_threads=1)
for i in ids[k::4]:
    a,b=T['seg'][i];g,_=M.transcribe(x[int(max(0,a-.15)*16000):int((b+.2)*16000)],condition_on_previous_text=False,beam_size=2);h=' '.join(q.text for q in g);t=' '.join(w[0] for w in T['words'] if w[3]==i)
    r=difflib.SequenceMatcher(None,nm(t),nm(h)).ratio()
    if r<.93: print(i,round(r,2),'|',t,'|',h)
print('ok',k)
