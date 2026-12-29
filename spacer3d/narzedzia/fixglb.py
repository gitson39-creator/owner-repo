import json,struct
d=open('flat.glb','rb').read();n=struct.unpack('<I',d[12:16])[0];j=json.loads(d[20:20+n]);rest=d[20+n:]
bad=0
for k in j['nodes']:
  for f in('matrix','translation','rotation','scale'):
    if f in k and any(v is None for v in k[f]): bad+=1;print(k['name'],f,k[f],{q:k[q] for q in k if q!='name'}) if bad<4 else 0;k['_x']=1
drop={i for i,k in enumerate(j['nodes']) if k.pop('_x',0)}
for sc in j['scenes']: sc['nodes']=[i for i in sc['nodes'] if i not in drop]
for i in drop: j['nodes'][i]={'name':'x'}
nn=[a for a in j['accessors'] if any(v is None for v in a.get('min',[])+a.get('max',[]))];print('zle',bad,'acc',len(nn),nn[:3])
b=json.dumps(j).encode();b+=b' '*(-len(b)%4);o=struct.pack('<I',len(b))+b'JSON'+b+rest;open('flat2.glb','wb').write(b'glTF'+struct.pack('<II',2,12+len(o))+o)
