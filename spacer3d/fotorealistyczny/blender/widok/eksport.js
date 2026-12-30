// zrzut mieszkania (geometria, materiały, tekstury) do GLB dla Blendera
const fs=require('fs');process.chdir('/tmp/claude-0/s/020109963714/scratchpad/sp2');const {open}=require('../lib.js');(async()=>{const {b,p}=await open('q=2&bake=0',{width:320,height:200});
const ST=process.argv[2]||'dom';if(ST==='gole'){await p.evaluate(()=>window.__walk.setFurnished(false));await p.waitForTimeout(3000)}
const r=await p.evaluate(async()=>{const THREE=await import('three');const {GLTFExporter}=await import('three/addons/exporters/GLTFExporter.js');
 const src=window.__walk.flatRoot??window.__walk.scene,out=new THREE.Group(),mm=new Map(),info=[];window.__walk.scene.updateMatrixWorld(true);
 const city=window.__city?.root;const vis=o=>{for(let q=o;q;q=q.parent)if(!q.visible)return false;return true};
 const go=o=>{if(o===city||o===window.__city?.dome)return;if(o.isMesh&&vis(o)&&!o.isReflector&&!Array.isArray(o.material)){const M=o.material,g=new THREE.BufferGeometry();for(const k of['position','normal','uv'])if(o.geometry.attributes[k])g.setAttribute(k,o.geometry.attributes[k].isInterleavedBufferAttribute?o.geometry.attributes[k].clone():o.geometry.attributes[k]);if(o.geometry.index)g.setIndex(o.geometry.index);
   if(!M.isMeshStandardMaterial&&!M.isMeshBasicMaterial){info.push(['pominięte',o.name,M.type]);return}
   let m=mm.get(M);if(!m){m=new THREE.MeshStandardMaterial({color:M.color,map:M.map??null,normalMap:M.normalMap??null,roughnessMap:M.roughnessMap??null,metalnessMap:M.metalnessMap??null,roughness:M.roughness??1,metalness:M.metalness??0,opacity:M.opacity,transparent:M.transparent,alphaTest:M.alphaTest,side:M.side});if(M.normalScale)m.normalScale.copy(M.normalScale);if(M.emissive){m.emissive.copy(M.emissive);m.emissiveMap=M.emissiveMap;m.emissiveIntensity=1}
     m.name='m'+mm.size;mm.set(M,m);info.push([m.name,M.name,M.type,'#'+M.color.getHexString(),M.roughness,M.metalness,M.opacity,M.transparent,M.transmission??0,M.emissiveIntensity??0,!!M.map,o.name])}
   const list=o.isInstancedMesh?[...Array(o.count).keys()]:[-1];for(const i of list){const x=new THREE.Mesh(g,m);const w=o.matrixWorld.clone();if(i>=0){const t=new THREE.Matrix4();o.getMatrixAt(i,t);w.multiply(t)}w.decompose(x.position,x.quaternion,x.scale);x.name=(o.name||'s')+'_'+m.name;out.add(x)}}
  for(const c of o.children)go(c)};
 for(const c of window.__walk.scene.children)go(c);
 const ab=await new GLTFExporter().parseAsync(out,{binary:true,maxTextureSize:2048});window.__glb=new Uint8Array(ab);return {n:out.children.length,info,len:ab.byteLength}});
fs.writeFileSync(`ovr/info_${ST}.json`,JSON.stringify(r.info));console.log(r.n,r.len);const fd=fs.openSync(`ovr/${ST}.glb`,'w');for(let i=0;i<r.len;i+=8e6){const s=await p.evaluate(([a,z])=>{const u=window.__glb.subarray(a,z);let t='';for(let k=0;k<u.length;k+=32768)t+=String.fromCharCode(...u.subarray(k,k+32768));return btoa(t)},[i,Math.min(r.len,i+8e6)]);fs.writeSync(fd,Buffer.from(s,'base64'))}fs.closeSync(fd);await b.close()})()
