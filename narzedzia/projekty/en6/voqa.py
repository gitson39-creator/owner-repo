import sys;sys.path.insert(0,sys.path[0])
# cięcie na akapity + ocena: ASR, mówca, F0, głośność
import json,sys,os,re,subprocess,numpy as np,difflib
from tekst import S
Q='/tmp/claude-0/s/020109963714/scratchpad/';O=Q+'en6v/vo/';take,part=sys.argv[1],sys.argv[2]
os.chdir(Q+'yt1');src=open('emb.py').read().split("print('film self")[0].replace("print([(i.name","0 and print([(i.name");exec(src)
from faster_whisper import WhisperModel
W=WhisperModel('small.en',compute_type='int8',cpu_threads=1)
nm=lambda s:re.sub(r"[^a-z0-9' ]",' ',s.lower().replace('-',' ')).split()
R={}
for ch in part:
    d=json.load(open(O+f'{ch}_{take}.json'));a=d['a'];x=ld(O+f'{ch}_{take}.mp3');p=0
    for i,t,g,_ in S:
        if i[0]!=ch:continue
        k=d['txt'].index(t,p);p=k+len(t);s=a['character_start_times_seconds'][k];e=a['character_end_times_seconds'][p-1]
        y=x[int(max(0,s-.05)*16000):int((e+.12)*16000)].copy();sg,_=W.transcribe(y,word_timestamps=False,condition_on_previous_text=False);h=''.join(q.text for q in sg)
        r=difflib.SequenceMatcher(None,nm(t),nm(h)).ratio()
        try:em=round(float(E(np.pad(y,(0,max(0,8000-len(y)))))@c),2)
        except Exception:em=0
        f=f0(y) if len(y)>4000 else [0,0,0]
        R[i]=dict(s=s,e=e,asr=round(r,2),em=em,f0=float(f[1]),db=round(float(20*np.log10(np.sqrt((y**2).mean())+1e-9)),1),h=h.strip())
json.dump(R,open(O+f'qa_{take}_{part}.json','w'))
