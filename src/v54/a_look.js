  /* ---------- pilt: pinnadetail, taevapeegeldus, maapinna taimestik ---------- */
  const LOOK={det:null,time:{value:0},scat:[]};
  function detailTex(){ const S=256, c=document.createElement('canvas'); c.width=c.height=S; const g=c.getContext('2d'); const h=new Float32Array(S*S);
    for(const [n,amp] of [[8,.5],[16,.26],[32,.14],[64,.07],[128,.03]]){ const L=new Float32Array(n*n); for(let i=0;i<n*n;i++)L[i]=Math.random();
      for(let y=0;y<S;y++)for(let x=0;x<S;x++){ const fx=x/S*n, fy=y/S*n, x0=Math.floor(fx), y0=Math.floor(fy), tx=fx-x0, ty=fy-y0, sx=tx*tx*(3-2*tx), sy=ty*ty*(3-2*ty);
        const a=L[(y0%n)*n+x0%n], b=L[(y0%n)*n+(x0+1)%n], cc=L[((y0+1)%n)*n+x0%n], d=L[((y0+1)%n)*n+(x0+1)%n]; h[y*S+x]+=(a+(b-a)*sx+(cc-a+(a-b+d-cc)*sx)*sy)*amp; } }
    for(let k=0;k<26;k++){ let x=Math.random()*S, y=Math.random()*S, a=Math.random()*6.28; for(let s=0;s<70;s++){ a+=(Math.random()-.5)*.9; x+=Math.cos(a); y+=Math.sin(a); const xi=((x|0)%S+S)%S, yi=((y|0)%S+S)%S; h[yi*S+xi]-=.22; h[yi*S+(xi+1)%S]-=.1; } }
    const im=g.createImageData(S,S); for(let y=0;y<S;y++)for(let x=0;x<S;x++){ const H=(xx,yy)=>h[((yy+S)%S)*S+(xx+S)%S]; const dx=(H(x+1,y)-H(x-1,y))*3.2, dy=(H(x,y+1)-H(x,y-1))*3.2; const i=(y*S+x)*4;
        im.data[i]=clamp(128+dx*127,0,255); im.data[i+1]=clamp(128+dy*127,0,255); im.data[i+2]=clamp(H(x,y)*255,0,255); im.data[i+3]=255; } g.putImageData(im,0,0);
    const t=new THREE.CanvasTexture(c); t.wrapS=t.wrapT=THREE.RepeatWrapping; t.anisotropy=4; return t; }
  function detailMat(m,amt){ if(!m||!m.isMeshStandardMaterial||m.userData.det||m.transparent||!renderer.capabilities.isWebGL2)return; m.userData.det=true; LOOK.det=LOOK.det||detailTex();
    m.onBeforeCompile=sh=>{ sh.uniforms.detTex={value:LOOK.det}; sh.uniforms.detAmt={value:amt};
      sh.vertexShader=sh.vertexShader.replace('#include <common>','#include <common>\nvarying vec3 vWPosD;').replace('#include <begin_vertex>','#include <begin_vertex>\nvWPosD=(modelMatrix*vec4(transformed,1.0)).xyz;');
      sh.fragmentShader=sh.fragmentShader.replace('#include <common>','#include <common>\nvarying vec3 vWPosD; uniform sampler2D detTex; uniform float detAmt;').replace('#include <normal_fragment_maps>',`#include <normal_fragment_maps>
      { vec3 wN=inverseTransformDirection(normal,viewMatrix); vec3 aN=abs(wN); vec2 duv; vec3 t1; vec3 t2;
        if(aN.y>=aN.x&&aN.y>=aN.z){ duv=vWPosD.xz; t1=vec3(1.,0.,0.); t2=vec3(0.,0.,1.); } else if(aN.x>=aN.z){ duv=vWPosD.zy; t1=vec3(0.,0.,1.); t2=vec3(0.,1.,0.); } else { duv=vWPosD.xy; t1=vec3(1.,0.,0.); t2=vec3(0.,1.,0.); }
        vec4 d1=texture2D(detTex,duv*0.23); vec4 d2=texture2D(detTex,duv*1.13+0.37); vec2 dg=(d1.rg-0.5)+(d2.rg-0.5)*0.7; float dh=d1.b*0.6+d2.b*0.4;
        wN=normalize(wN-(t1*dg.x+t2*dg.y)*detAmt); normal=normalize((viewMatrix*vec4(wN,0.)).xyz);
        diffuseColor.rgb*=0.78+0.4*dh; roughnessFactor=clamp(roughnessFactor+(0.5-dh)*0.3,0.08,1.0); }`); };
    m.customProgramCacheKey=()=>'det'+amt; m.needsUpdate=true; }
  function tuftGeo(blades,h,w){ const pos=[],col=[],nor=[],ix=[]; for(let b=0;b<blades;b++){ const a=b/blades*Math.PI*2+rand(-.4,.4), r=rand(0,.16), bx=Math.cos(a)*r, bz=Math.sin(a)*r, hh=h*rand(.6,1.15), lean=rand(.05,.3), dx=Math.cos(a+1.57)*w, dz=Math.sin(a+1.57)*w, lx=Math.cos(a)*lean, lz=Math.sin(a)*lean; const o=pos.length/3;
      pos.push(bx-dx,0,bz-dz, bx+dx,0,bz+dz, bx-dx*.6+lx*.5,hh*.55,bz-dz*.6+lz*.5, bx+dx*.6+lx*.5,hh*.55,bz+dz*.6+lz*.5, bx+lx*1.6,hh,bz+lz*1.6);
      for(const k of [.35,.35,.75,.75,1.1])col.push(k,k,k); for(let i=0;i<5;i++)nor.push(0,1,0); ix.push(o,o+1,o+2, o+1,o+3,o+2, o+2,o+3,o+4); }
    const g=new THREE.BufferGeometry(); g.setAttribute('position',new THREE.Float32BufferAttribute(pos,3)); g.setAttribute('color',new THREE.Float32BufferAttribute(col,3)); g.setAttribute('normal',new THREE.Float32BufferAttribute(nor,3)); g.setIndex(ix); return g; }
  const SCAT={ farm:[['grass',15,[0x3f8a26,0x58a030,0x33741f],1],['flower',.7,[0xffd23f,0xff6fa8,0xffffff,0xb48cff],1]], piraat:[['grass',3.5,[0x9aa83a,0xb9b04a,0x7f9a3a],.8],['pebble',3,[0xe8dcc0,0xcfc0a0,0xf2a0a0,0xfff4e0],1]],
    krupt:[['pebble',5,[0x6d7384,0x555a68,0x8a8f9c],1],['grass',1.6,[0x3d6a4a,0x2f5a45],.55]], linn:[['pebble',3,[0x4a4d55,0x6a6d75,0x33363c],.8],['litter',1.2,[0xe8e4d8,0xc9d6e8,0xe8c9a0,0xd04a4a],1]],
    volur:[['pebble',3,[0x77707c,0x5c5663,0x938a99],1],['grass',1,[0x47603f,0x3a5238],.5]], kosmos:[['pebble',1.5,[0x3a4660,0x59e0ff,0x2a3348],.6]] };
  const GLOW={ krupt:[['glow',.45,[0x59ffc8,0x7fd8ff,0x9dffb0],1]], volur:[['glow',.55,[0xc59bff,0xff9bf0,0x8fb4ff],1]], kosmos:[['glow',.5,[0x59e0ff,0xff5cf0,0x8affc0],.9]], piraat:[['glow',.25,[0xfff0a0,0xffc46b],.7]] };
  function scatter(){ LOOK.scat.length=0; const T=currentTheme(); const key=T?T.key:'krupt'; const rich=!LITE; const cfg=(SCAT[key]||[]).concat(rich?GLOW[key]||[]:[]); if(!cfg.length||!arenaGroup)return; const cells=[]; MAP.forEach((row,r)=>[...row].forEach((ch,c)=>{ if(ch!=='#'&&ch!=='H')cells.push([tileX(c),tileZ(r)]); }));
    const D=new THREE.Object3D(), C=new THREE.Color();
    for(const [kind,per,cols,sc] of cfg){ const n=Math.round(cells.length*per*(rich&&kind!=='glow'?1.7:1)); let geo,mat;
      if(kind==='grass'){ geo=tuftGeo(5,.55,.045); mat=new THREE.MeshStandardMaterial({vertexColors:true,side:THREE.DoubleSide,roughness:.85}); mat.onBeforeCompile=sh=>{ sh.uniforms.uT=LOOK.time; sh.vertexShader=sh.vertexShader.replace('#include <common>','#include <common>\nuniform float uT;').replace('#include <begin_vertex>','#include <begin_vertex>\n#ifdef USE_INSTANCING\nvec3 ip=instanceMatrix[3].xyz; float sw=sin(uT*1.7+ip.x*.35+ip.z*.27)+.5*sin(uT*3.1+ip.x*.9); transformed.x+=sw*.09*position.y*position.y*4.; transformed.z+=sw*.05*position.y*position.y*4.;\n#endif'); }; }
      else if(kind==='flower'){ geo=new THREE.ConeGeometry(.09,.1,6); geo.translate(0,.42,0); const st=new THREE.CylinderGeometry(.012,.012,.4,4); st.translate(0,.2,0); geo=THREE.BufferGeometryUtils.mergeBufferGeometries([geo,st]); mat=new THREE.MeshStandardMaterial({roughness:.7}); }
      else if(kind==='glow'){ geo=new THREE.OctahedronGeometry(.085,0); geo.scale(1,2.1,1); geo.translate(0,.13,0); mat=new THREE.MeshBasicMaterial(); }
      else if(kind==='litter'){ geo=new THREE.PlaneGeometry(.3,.22); geo.rotateX(-Math.PI/2); geo.translate(0,.012,0); mat=new THREE.MeshStandardMaterial({roughness:.9,side:THREE.DoubleSide}); }
      else { geo=new THREE.IcosahedronGeometry(.11,0); geo.scale(1,.6,1); mat=new THREE.MeshStandardMaterial({roughness:.8,flatShading:true}); }
      const im=new THREE.InstancedMesh(geo,mat,n); im.receiveShadow=kind!=='glow'; im.castShadow=kind==='pebble'; let k=0;
      for(let i=0;i<n;i++){ const [cx,cz]=cells[(Math.random()*cells.length)|0]; const x=cx+rand(-2,2), z=cz+rand(-2,2); if(blockedMove(x,z,.25))continue; D.position.set(x,0,z); D.rotation.set(0,rand(0,6.28),0); const s=sc*rand(.6,1.5)*(kind==='pebble'?rand(.5,1.8):1); D.scale.set(s,s*(kind==='grass'?rand(.7,1.4):1),s); D.updateMatrix(); im.setMatrixAt(k,D.matrix); C.setHex(pick(cols)).convertSRGBToLinear().multiplyScalar(kind==='glow'?rand(1.1,1.6):rand(.8,1.1)); im.setColorAt(k,C); k++; }
      im.count=k; im.instanceMatrix.needsUpdate=true; if(im.instanceColor)im.instanceColor.needsUpdate=true; im.frustumCulled=false; arenaGroup.add(im); LOOK.scat.push(im); } }
  function dress(){ if(!arenaGroup)return; const Q=location.search; const T=currentTheme(); if(T&&T.key==='tallinn')return; const amt=T&&T.key==='kosmos'?.35:(T&&T.key==='tallinn'?.5:.85);
    if(!/nodet/.test(Q))arenaGroup.traverse(o=>{ if(o.isMesh&&!o.isInstancedMesh&&!o.isSkinnedMesh){ const ms=Array.isArray(o.material)?o.material:[o.material]; for(const m of ms){ if(m&&m.map)m.map.anisotropy=8; detailMat(m,amt); } } });
    if(!/noscat/.test(Q))scatter(); }
