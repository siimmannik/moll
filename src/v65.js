/* v65: lisadetailid arvutis (telefonis ja säästurežiimis välja lülitatud): löögisädemed, jalgade tolm, maandumispilv, jäljed maas */
const V65=(()=>{
  const RICH=!LITE; if(!RICH)return {RICH};
  const N=700, MARKS=[], MAXM=14, _v=new THREE.Vector3(); let P=null, MT=null, MG=null;
  const gdt=dt=>state.hitStop>0?0:(state.slowmo>0?dt*.25:dt);
  function init(){ const g=new THREE.BufferGeometry(); g.setAttribute('position',new THREE.BufferAttribute(new Float32Array(N*3),3)); g.setAttribute('color',new THREE.BufferAttribute(new Float32Array(N*3),3));
    const m=new THREE.Points(g,new THREE.PointsMaterial({map:TEX_SOFT,size:.17,vertexColors:true,transparent:true,depthWrite:false,blending:THREE.AdditiveBlending,sizeAttenuation:true})); m.frustumCulled=false; m.renderOrder=940;
    P={m,v:new Float32Array(N*3),life:new Float32Array(N),max:new Float32Array(N),c:new Float32Array(N*3),gr:new Float32Array(N),n:0,live:0}; scene.add(m); }
  function emit(x,y,z,vx,vy,vz,life,r,g,b,gr){ if(!P)init(); const i=P.n, j=i*3; P.n=(i+1)%N; const a=P.m.geometry.attributes.position.array; a[j]=x; a[j+1]=y; a[j+2]=z; P.v[j]=vx; P.v[j+1]=vy; P.v[j+2]=vz; P.life[i]=P.max[i]=life; P.c[j]=r; P.c[j+1]=g; P.c[j+2]=b; P.gr[i]=gr; P.live=2; }
  function step(g){ if(!P||P.live<=0)return; const a=P.m.geometry.attributes.position.array, c=P.m.geometry.attributes.color.array; let any=false;
    for(let i=0;i<N;i++){ if(P.life[i]<=0)continue; const j=i*3; P.life[i]-=g; if(P.life[i]<=0){ c[j]=c[j+1]=c[j+2]=0; continue; } any=true; P.v[j+1]-=P.gr[i]*g; a[j]+=P.v[j]*g; a[j+1]+=P.v[j+1]*g; a[j+2]+=P.v[j+2]*g;
      if(a[j+1]<.04&&P.gr[i]>0){ a[j+1]=.04; P.v[j+1]*=-.3; P.v[j]*=.55; P.v[j+2]*=.55; } const k=P.life[i]/P.max[i]; c[j]=P.c[j]*k; c[j+1]=P.c[j+1]*k; c[j+2]=P.c[j+2]*k; }
    P.m.geometry.attributes.position.needsUpdate=true; P.m.geometry.attributes.color.needsUpdate=true; if(!any)P.live--; }
  function sparks(e,src,big){ const y=(e.pos.y||0)+(e.height||2)*.55, n=big?26:9, foe=e.team==='e'; let dx=0,dz=0; if(src&&src.pos){ dx=e.pos.x-src.pos.x; dz=e.pos.z-src.pos.z; const L=Math.hypot(dx,dz)||1; dx/=L; dz/=L; }
    for(let i=0;i<n;i++){ const a=rand(0,6.283), s=rand(1.5,big?8:5); emit(e.pos.x-dx*.3,y+rand(-.2,.2),e.pos.z-dz*.3,dx*s*.6+Math.cos(a)*s*.5,rand(.5,4.5),dz*s*.6+Math.sin(a)*s*.5,rand(.22,.6),1,foe?rand(.6,.9):.3,foe?rand(.15,.4):.22,12); } }
  function dust(x,y,z,n,sp,k=1){ for(let i=0;i<n;i++){ const a=rand(0,6.283), s=rand(.3,1)*sp; emit(x+Math.cos(a)*.15,y+.08,z+Math.sin(a)*.15,Math.cos(a)*s,rand(.15,.6),Math.sin(a)*s,rand(.35,.7),.2*k,.19*k,.17*k,0); } }
  function markTex(){ const c=document.createElement('canvas'); c.width=c.height=128; const g=c.getContext('2d'), gr=g.createRadialGradient(64,64,4,64,64,62); gr.addColorStop(0,'rgba(0,0,0,.75)'); gr.addColorStop(.45,'rgba(0,0,0,.4)'); gr.addColorStop(1,'rgba(0,0,0,0)'); g.fillStyle=gr; g.fillRect(0,0,128,128);
    g.strokeStyle='rgba(0,0,0,.85)'; g.lineCap='round'; for(let i=0;i<9;i++){ let a=i/9*6.283+rand(-.3,.3), x=64, y=64; g.lineWidth=rand(1.5,3); g.beginPath(); g.moveTo(x,y); for(let s=0;s<5;s++){ a+=rand(-.5,.5); const d=rand(7,13); x+=Math.cos(a)*d; y+=Math.sin(a)*d; g.lineTo(x,y); } g.stroke(); } return new THREE.CanvasTexture(c); }
  function mark(x,z,r){ if(!MT){ MT=markTex(); MG=new THREE.CircleGeometry(1,20); MG.rotateX(-Math.PI/2); } let M=MARKS.length>=MAXM?MARKS.shift():null;
    if(!M){ M={m:new THREE.Mesh(MG,new THREE.MeshBasicMaterial({map:MT,transparent:true,depthWrite:false,polygonOffset:true,polygonOffsetFactor:-2,polygonOffsetUnits:-2}))}; M.m.renderOrder=1; scene.add(M.m); }
    M.t=26; M.m.position.set(x,.025,z); M.m.rotation.y=rand(0,6.283); M.m.scale.set(r,1,r); M.m.visible=true; MARKS.push(M); }
  function clear(){ for(const M of MARKS)scene.remove(M.m); MARKS.length=0; if(P){ P.life.fill(0); P.m.geometry.attributes.color.array.fill(0); P.m.geometry.attributes.color.needsUpdate=true; } }
  const _dmg=damage; damage=function(e,amt,src,big=false){ const ok=e&&e.alive&&e.pos&&state.mode==='play', hp0=ok?e.hp:0; const r=_dmg(e,amt,src,big);
    if(ok&&e.hp<hp0){ const hard=big||!e.alive||hp0-e.hp>=e.maxHp*.3; sparks(e,src,hard); if(hard&&e.team==='e'&&(e.pos.y||0)<.4)mark(e.pos.x,e.pos.z,e.alive?rand(.8,1.1):rand(1.2,1.7)); } return r; };
  const _tick=tick; tick=function(dt){ _tick(dt); const rep=V61.R.on&&V61.R.phase==='play'; if(P)P.m.visible=!rep; if(rep||V61.PH.on)return;
    if(state.mode!=='play'){ if(state.mode!=='pause'&&state.mode!=='sync'&&(MARKS.length||(P&&P.live>0)))clear(); return; } const g=gdt(dt); if(!(g>0))return;
    for(const e of ents){ if(!e.alive||!e.pos)continue; const pl=e.team==='p', air=pl?e.onGround===false:e.fly!==undefined;
      if(pl){ if(e._air&&!air)dust(e.pos.x,e.pos.y,e.pos.z,16,2.6,1.3); e._air=air; }
      if(air||!e.anim||!e.anim.moving||e.ride)continue; e._ft=(e._ft||0)-g; if(e._ft<=0){ e._ft=pl?.16:.3; dust(e.pos.x,e.pos.y||0,e.pos.z,pl?2:1,.7); } }
    step(g); for(let i=MARKS.length-1;i>=0;i--){ const M=MARKS[i]; M.t-=g; M.m.material.opacity=Math.min(.8,M.t/6); if(M.t<=0){ M.m.visible=false; scene.remove(M.m); MARKS.splice(i,1); } } };
  MOLL.tick=tick;
  return {RICH,sparks,dust,mark,MARKS,get P(){return P;}};
})();
