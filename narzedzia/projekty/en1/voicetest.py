import json,subprocess,sys,base64,concurrent.futures as cf
Q='/tmp/claude-0/s/020109963714/scratchpad/';K=open(Q+'.el_key2').read().strip()
T="You were probably expecting slaves, and whips. But the people who built the pyramids were workers, and they were paid. They got bread, beer, and a surprising amount of beef. Unfortunately, the job is taken."
V={'nat':'UgBBYS2sOqTuMpoF3BR0','dyn':'3jR9BuQAOPMWUjWpi0ll'}
C=[('nat','eleven_multilingual_v2',.5)]
def go(c):
    v,m,s=c;f=Q+f'yt1/x_{v}_{m[7:]}.mp3'
    b=json.dumps({'text':T,'model_id':m,'voice_settings':{'stability':s,'similarity_boost':.8,'style':0,'use_speaker_boost':True}})
    r=subprocess.run(['curl','-s','-m','90','-o',f,'-w','%{http_code}','-X','POST',f'https://api.elevenlabs.io/v1/text-to-speech/{V[v]}?output_format=mp3_44100_128','-H','xi-api-key: '+K,'-H','Content-Type: application/json','-d',b],capture_output=True,text=True).stdout
    return f,r,(open(f,'rb').read(200) if r!='200' else '')
with cf.ThreadPoolExecutor(3) as e:
    for x in e.map(go,C):print(x)
