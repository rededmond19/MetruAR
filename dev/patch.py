import sys,re
src=open('src/index.html',encoding='utf8').read();s=src
def rep(a,b,cnt=1):
    global s
    n=s.count(a)
    if n!=cnt: raise SystemExit(f'PATCH FAIL ({n} matches): {a[:90]}')
    s=s.replace(a,b)
# 1. extra photo files
rep("fab_hide:'tex/fab_hide.jpg'};","fab_hide:'tex/fab_hide.jpg',meadow_d:'tex/meadow_d.jpg',meadow_n:'tex/meadow_n.jpg',cliff_d:'tex/cliff_d.jpg',cliff_n:'tex/cliff_n.jpg',water_n:'tex/water_n.jpg',env:'tex/env.jpg'};\nconst PHOTO_CRED2=['Ground037, Rock023 – ambientCG (CC0)','immenstadter_horn (HDRI) – Greg Zaal, Poly Haven (CC0)','waternormals – three.js (MIT)'];")
# 2. HDRI environment + water normals
ENV=r'''
/* cer real (HDRI Poly Haven, codat 8 biți cu gamma 2.2, maxim 6) -> lumină ambientală și reflexii */
function applyEnvPhoto(){const img=PHOTO.env;if(!img||!THREE.DataUtils||!R3)return;const w=img.naturalWidth,h=img.naturalHeight;const c=document.createElement('canvas');c.width=w;c.height=h;const x=c.getContext('2d');x.drawImage(img,0,0);const s=x.getImageData(0,0,w,h).data;const d=new Uint16Array(w*h*4);const lut=new Uint16Array(256);for(let i=0;i<256;i++)lut[i]=THREE.DataUtils.toHalfFloat(6*Math.pow(i/255,2.2));const one=THREE.DataUtils.toHalfFloat(1);
  for(let y=0;y<h;y++){const sr=(h-1-y)*w*4,dr=y*w*4;for(let i=0;i<w*4;i+=4){d[dr+i]=lut[s[sr+i]];d[dr+i+1]=lut[s[sr+i+1]];d[dr+i+2]=lut[s[sr+i+2]];d[dr+i+3]=one}}
  const t=new THREE.DataTexture(d,w,h,THREE.RGBAFormat,THREE.HalfFloatType);t.mapping=THREE.EquirectangularReflectionMapping;t.magFilter=t.minFilter=THREE.LinearFilter;t.wrapS=THREE.RepeatWrapping;t.needsUpdate=true;
  const pm=new THREE.PMREMGenerator(R3);const rt=pm.fromEquirectangular(t);pm.dispose();t.dispose();if(rt&&rt.texture){SC.environment=rt.texture;ENVPHOTO=1}}
let ENVPHOTO=0;
function applyWaterPhoto(){const img=PHOTO.water_n;if(!img||!M3.water)return;const t=photoTex(img,false);t.repeat.set(96,96);M3.water.normalMap=t;M3.water.normalScale.set(.9,.9);M3.water.color.setRGB(.012,.035,.03);M3.water.opacity=.9;M3.water.roughness=.14;M3.water.envMapIntensity=.9;M3.water.needsUpdate=true}
const TPH={uPh:{value:0},uPG:{value:null},uPF:{value:null},uPS:{value:null},uPR:{value:null},uPN:{value:null},uPRN:{value:null},uPhA:{value:new THREE.Vector4(.3,.72,1.05,1.5)},uPhB:{value:new THREE.Vector4(.8,.7,.75,.6)}};
function terrPhotoU(){if(TPH.uPh.value||!PHOTO.meadow_d||!PHOTO.meadow_n||!PHOTO.cliff_d||!PHOTO.cliff_n||!PHOTO.grassTop||!PHOTO.soil)return;
  TPH.uPG.value=photoTex(PHOTO.meadow_d,true);TPH.uPN.value=photoTex(PHOTO.meadow_n,false);TPH.uPR.value=photoTex(PHOTO.cliff_d,true);TPH.uPRN.value=photoTex(PHOTO.cliff_n,false);TPH.uPF.value=photoTex(PHOTO.grassTop.d,true);TPH.uPS.value=photoTex(PHOTO.soil.d,true);TPH.uPh.value=1}
'''
rep("function photoTex(img,srgb,rot){",ENV.strip('\n')+"\nfunction photoTex(img,srgb,rot){")
rep("buildMaterials();try{applyPhotos()}catch(e){console.error(e)}","buildMaterials();try{applyPhotos()}catch(e){console.error(e)}try{applyEnvPhoto();applyWaterPhoto()}catch(e){console.error(e)}")
# 3. terrain shader
rep("sh.uniforms.detMap={value:DETTEX};","sh.uniforms.detMap={value:DETTEX};try{terrPhotoU()}catch(e){}for(const k in TPH)sh.uniforms[k]=TPH[k];")
rep("sh.vertexShader='varying vec3 vTW;\\n'+sh.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\\nvTW=position;');","sh.vertexShader='varying vec3 vTW;varying vec3 vWN;\\n'+sh.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\\nvTW=position;vWN=normal;');")
rep("sh.fragmentShader='uniform sampler2D detMap;uniform float uSnow,uTime,uCloud;varying vec3 vTW;uniform float uLock[","sh.fragmentShader='uniform sampler2D detMap;uniform sampler2D uPG,uPF,uPS,uPR,uPN,uPRN;uniform float uPh;uniform vec4 uPhA,uPhB;varying vec3 vWN;uniform float uSnow,uTime,uCloud;varying vec3 vTW;uniform float uLock[")
OLD="diffuseColor.rgb*=mix(1.0,dt*2.0,.42)*mix(1.,dt2*2.,.22)*mix(1.,dt3*2.,.12);"
NEW=("if(uPh>.5){vec2 pw=vTW.xz;vec2 pwB=vec2(pw.x*.8-pw.y*.6,pw.x*.6+pw.y*.8);vec2 pwC=vec2(pw.x*.6+pw.y*.8,-pw.x*.8+pw.y*.6);"
 "const vec3 IG=vec3(2.9,3.115,8.26);const vec3 IF=vec3(3.135,4.24,9.43);const vec3 IS=vec3(7.87,11.76,20.);const vec3 IR=vec3(3.65,3.72,3.86);"
 "vec3 pg=mix(vec3(1.),texture2D(uPG,pw*.19).rgb*IG,.6)*mix(vec3(1.),texture2D(uPG,pwB*.057+.37).rgb*IG,uPhB.x)*mix(vec3(1.),texture2D(uPG,pwC*.019+.11).rgb*IG,uPhB.y);"
 "vec3 pf=mix(vec3(1.),texture2D(uPF,pw*.15).rgb*IF,.7)*mix(vec3(1.),texture2D(uPF,pwB*.043).rgb*IF,uPhB.x);"
 "vec3 ps=mix(vec3(1.),texture2D(uPS,pw*.17).rgb*IS,.7)*mix(vec3(1.),texture2D(uPS,pwB*.05).rgb*IS,uPhB.x);"
 "vec3 pr=mix(vec3(1.),texture2D(uPR,pw*.085).rgb*IR,.8)*mix(vec3(1.),texture2D(uPR,pwC*.027).rgb*IR,uPhB.x);"
 "float lum=dot(cc,vec3(.3,.59,.11));float fw=grn*(1.-smoothstep(.09,.16,lum));float gw=grn-fw;"
 "float dryp=gw*smoothstep(uPhB.z,uPhB.z+.35,dt3*dd2.g*2.);gw-=dryp*uPhB.w;fw+=dryp*uPhB.w;"
 "vec3 rat=gw*pg+fw*pf+sol*ps+gry*pr;"
 "vec3 nat=gw*vec3(1.127,1.049,.395)+fw*vec3(1.29,.957,.43)+sol*vec3(1.354,.906,.533)+gry*vec3(1.017,.998,.961);"
 "float kk=gw*uPhA.x+fw*.5+sol*.6+gry*.8;vec3 tg=mix(cc,nat*lum,kk)*uPhA.y;"
 "vec3 oc=tg*clamp(rat,0.,3.5)*mix(1.,dt2*2.,.14)*mix(1.,dt3*2.,.12);float ol=dot(oc,vec3(.3,.59,.11));diffuseColor.rgb=max(mix(vec3(ol),oc,uPhA.z),0.);}else{"+OLD+"}")
rep(OLD,NEW)
NRM=("#include <normal_fragment_maps>\\nif(uPh>.5){vec2 pw=vTW.xz;vec2 pwB=vec2(pw.x*.8-pw.y*.6,pw.x*.6+pw.y*.8);vec3 n1=texture2D(uPN,pw*.19).xyz*2.-1.;vec3 n2=texture2D(uPN,pwB*.057+.37).xyz*2.-1.;vec3 n3=texture2D(uPRN,pw*.085).xyz*2.-1.;vec3 n4=texture2D(uPRN,pwB*.027).xyz*2.-1.;"
 "vec2 pn=((n1.xy*.6+vec2(n2.x*.8-n2.y*.6,n2.x*.6+n2.y*.8)*1.2)*(1.-gry)*(1.-uSnow*.7)+(n3.xy+n4.xy)*gry*1.2)*uPhA.w;vec3 wn=normalize(vWN+vec3(pn.x,0.,-pn.y));normal=normalize((viewMatrix*vec4(wn,0.)).xyz);}")
rep("diffuseColor.rgb*=1.-uCloud*smoothstep(.95,1.35,cl*1.8)*.28;}')};\n    TERRMESH=new THREE.Mesh(g,mat);","diffuseColor.rgb*=1.-uCloud*smoothstep(.95,1.35,cl*1.8)*.28;}').replace('#include <normal_fragment_maps>','"+NRM+"')};\n    TERRMESH=new THREE.Mesh(g,mat);")
# 3b. roughness maps saved with roughness in the red channel only -> three reads green
rep("function photoTex(img,srgb,rot){","function fixArm(img){try{const w=img.naturalWidth,h=img.naturalHeight;if(!w)return img;const c=document.createElement('canvas');c.width=w;c.height=h;const x=c.getContext('2d',{willReadFrequently:true});x.drawImage(img,0,0);const im=x.getImageData(0,0,w,h),d=im.data;let sr=0,sg=0,n=0;for(let i=0;i<d.length;i+=388){sr+=d[i];sg+=d[i+1];n++}sr/=n;sg/=n;if(sg>24||sr<32)return img;for(let i=0;i<d.length;i+=4){d[i+1]=d[i];d[i]=255;d[i+2]=0}x.putImageData(im,0,0);return c}catch(e){return img}}\nfunction photoTex(img,srgb,rot){")
rep("arm=photoTex(P.a,false,rot);","arm=photoTex(fixArm(P.a),false,rot);")
# 3c. grass tufts lit like the ground (normals up) and toned to the photo meadow
rep("const geo=THREE.BufferGeometryUtils.mergeBufferGeometries([g1,g2,g3]);\n  const m=new THREE.MeshStandardMaterial({map:grassTex(),alphaTest:.45,side:THREE.DoubleSide,roughness:.95});","const geo=THREE.BufferGeometryUtils.mergeBufferGeometries([g1,g2,g3]);\n  const m=new THREE.MeshStandardMaterial({map:grassTex(),alphaTest:.45,side:THREE.DoubleSide,roughness:.95});if(PHOTO.meadow_d)m.color.setRGB(.5,.5,.42);")
rep("diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.85,.88,.92),uSnow*.7);')};","diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.85,.88,.92),uSnow*.7);').replace('#include <normal_fragment_maps>','#include <normal_fragment_maps>\\nnormal=normalize((viewMatrix*vec4(0.,1.,0.,0.)).xyz);')};")
rep("uv.push(P[k][i]/(k==='paved'?5:3),P[k][i+2]/(k==='paved'?5:3))","uv.push(P[k][i]/(k==='paved'?5:4.3),P[k][i+2]/(k==='paved'?5:4.3))")
rep("R3.toneMappingExposure=.85;","R3.toneMappingExposure=.82;")
# 3d. large-scale weathering variation on every photo material (world space, no tiling)
rep("diffuseColor.rgb*=1.-uCloud*smoothstep(.95,1.35,cl*1.8)*.28;}\\ndiffuseColor.rgb*=mix(vec3(.6,.57,.52)","diffuseColor.rgb*=1.-uCloud*smoothstep(.95,1.35,cl*1.8)*.28;}\\n{float mv=texture2D(uDetC,vCW*.047).g*texture2D(uDetC,vCW*.0113+.31).b*4.;diffuseColor.rgb*=mix(1.,clamp(mv,.5,1.6),.24);}\\ndiffuseColor.rgb*=mix(vec3(.6,.57,.52)")
rep("m.customProgramCacheKey=()=>'rs3|'","m.customProgramCacheKey=()=>'rs4|'")
# 4. credits
rep("${Object.entries(PROP_CRED).map(([k,a])=>k+' – '+a).join(' · ')}</p></details>`","${Object.entries(PROP_CRED).map(([k,a])=>k+' – '+a).join(' · ')} · ${PHOTO_CRED2.join(' · ')}</p></details>`")
exec(open('tools/patch2.py').read()) if __import__('os').path.exists('tools/patch2.py') else None
open('out/index.html','w',encoding='utf8').write(s)
loc=s.replace('https://cdn.jsdelivr.net/npm/three@0.147.0/build/three.min.js','lib/three.min.js').replace('https://cdn.jsdelivr.net/npm/three@0.147.0/examples/js/utils/BufferGeometryUtils.js','lib/BufferGeometryUtils.js').replace('https://cdn.jsdelivr.net/npm/three@0.147.0/examples/js/loaders/GLTFLoader.js','lib/GLTFLoader.js')
open('site2/index.html','w',encoding='utf8').write(loc);print('ok',len(s)-len(src))
