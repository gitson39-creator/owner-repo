# python3 tts.py <take> [prefiksy rozdziałów]  -> scratchpad/en6v/vo/<rozdz>_<take>.mp3 + .json (czasy znaków)
import json,subprocess,sys,base64,os,concurrent.futures as cf
from tekst import S
Q='/tmp/claude-0/s/020109963714/scratchpad/';K=open(Q+'.el_key2').read().strip();O=Q+'en6v/vo/';os.makedirs(O,exist_ok=True)
take=sys.argv[1];ch={}
for i,t,g,_ in S:ch.setdefault(i[0],[]).append((i,t))
want=sys.argv[2] if len(sys.argv)>2 else ''.join(ch)
def go(c):
    txt='\n\n'.join(t for _,t in ch[c]);b=json.dumps({'text':txt,'model_id':'eleven_v4','voice_settings':{'stability':.5,'similarity_boost':.8,'use_speaker_boost':True},'seed':1000+int(take)*77+ord(c)})
    for k in range(4):
        r=subprocess.run(['curl','-s','-D',O+f'{c}.h','-m','170','-X','POST','https://api.elevenlabs.io/v1/text-to-speech/UgBBYS2sOqTuMpoF3BR0/with-timestamps?output_format=mp3_44100_128','-H','xi-api-key: '+K,'-H','Content-Type: application/json','-d',b],capture_output=True,text=True).stdout
        try:
            d=json.loads(r)
            if 'audio_base64' in d:break
        except Exception:d={'detail':r[:200]}
        import time;time.sleep(4+3*k)
    else:return c,'BLAD',str(d)[:300]
    open(O+f'{c}_{take}.mp3','wb').write(base64.b64decode(d['audio_base64']));a=d['alignment'];H={l.split(':')[0].lower():l.split(':')[1].strip() for l in open(O+f'{c}.h') if l.count(':')==1};json.dump({'txt':txt,'a':a},open(O+f'{c}_{take}.json','w'))
    return c,len(txt),round(int(H.get("character-cost",0) or 0)),a['character_end_times_seconds'][-1],''.join(a['characters'])==txt
with cf.ThreadPoolExecutor(2) as e:
    for x in e.map(go,want):print(x,flush=True)
