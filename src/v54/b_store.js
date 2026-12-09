  /* ---------- pank, joonistused, pood ---------- */
  const BANK={coins:0,own:{},eq:{hat:null,trail:null,pet:null},st:{},story:0,stars:0}; try{ Object.assign(BANK,JSON.parse(localStorage.getItem('moll_bank')||'{}')); }catch(e){}
  const WAL={last:0,dirty:false,t:0};
  function saveBank(){ try{ localStorage.setItem('moll_bank',JSON.stringify(BANK)); }catch(e){} WAL.dirty=false; const el=$('#bankCoins'); if(el)el.textContent=BANK.coins; }
  let DRAWS=[]; try{ DRAWS=JSON.parse(localStorage.getItem('moll_draw')||'[]'); }catch(e){}
  function saveDraws(){ try{ localStorage.setItem('moll_draw',JSON.stringify(DRAWS)); return true; }catch(e){ return false; } }
  const dtex={};
  function drawTex(d){ if(!dtex[d.id]){ const t=new THREE.TextureLoader().load(d.url); t.encoding=THREE.sRGBEncoding; dtex[d.id]=t; } return dtex[d.id]; }
  function paperMesh(d,h){ const w=h*d.w/d.h; const geo=new THREE.PlaneGeometry(w,h); geo.translate(0,h/2,0); const map=drawTex(d);
    const m=new THREE.Mesh(geo,new THREE.MeshStandardMaterial({map,alphaTest:.4,side:THREE.DoubleSide,roughness:.95,envMapIntensity:.25,emissive:0x555555,emissiveMap:map})); m.castShadow=true;
    m.customDepthMaterial=new THREE.MeshDepthMaterial({depthPacking:THREE.RGBADepthPacking,map,alphaTest:.4}); const g=new THREE.Group(); g.add(m); return g; }
  function drawSkin(type){ const want=type==='kuningas'?'boss':(type==='roomaja'||type==='jassakas')?'foe':null; if(!want)return null; const L=DRAWS.filter(d=>d.type===want); if(!L.length)return null; if(want==='foe'&&Math.random()>.45)return null;
    const d=pick(L), h=want==='boss'?5:(type==='jassakas'?3.3:2.3);
    return {drawn:true,name:d.name||TX('txt.joonistus'),build:()=>{ const g=paperMesh(d,h); g.userData.M={paper:true,scale:1}; return g; },height:h,radius:want==='boss'?1.3:(type==='jassakas'?.9:.6),tint:0}; }
  const HATS={crown:{nm:TX('hats.crown.nm'),cost:30,make:()=>hatCrown()},wizard:{nm:TX('hats.wizard.nm'),cost:25,make:()=>hatWizard()},tricorn:{nm:TX('hats.tricorn.nm'),cost:25,make:()=>hatTricorn()},bandana:{nm:TX('hats.bandana.nm'),cost:15,make:()=>hatBandana()},hardhat:{nm:TX('hats.hardhat.nm'),cost:15,make:()=>hatHardhat()},halo:{nm:TX('hats.halo.nm'),cost:0,star:12,make:()=>hatHalo()},starcrown:{nm:TX('hats.starcrown.nm'),cost:0,star:40,make:()=>hatStarCrown()}};
  const TRAILS={rainbow:{nm:TX('trails.rainbow.nm'),cost:40,css:'linear-gradient(90deg,#e63946,#ffd60a,#3fb950,#2b6de8,#b48cff)'},fire:{nm:TX('trails.fire.nm'),cost:30,css:'linear-gradient(90deg,#ffd60a,#ff7a1a,#e63946)'},stars:{nm:TX('trails.stars.nm'),cost:30,css:'radial-gradient(circle,#fff 0 12%,#ffd60a 13% 30%,#232032 31%)'},bubbles:{nm:TX('trails.bubbles.nm'),cost:20,css:'radial-gradient(circle at 35% 35%,#fff 0 10%,#8fd3ff 11% 55%,#2b6de8 56%)'},starry:{nm:TX('trails.starry.nm'),cost:0,star:5,css:'radial-gradient(circle at 30% 40%,#ffd60a 0 9%,transparent 10%),radial-gradient(circle at 70% 60%,#fff3a0 0 7%,transparent 8%),radial-gradient(circle at 55% 25%,#ffd60a 0 5%,transparent 6%),#232032'},gold:{nm:TX('trails.gold.nm'),cost:0,star:30,css:'radial-gradient(circle,#fff8c0 0 18%,#ffd60a 19% 50%,#b8860b 51%)'},bolt:{nm:TX('trails.bolt.nm'),cost:0,star:55,css:'linear-gradient(120deg,#0b1a4a 0 35%,#9fe0ff 36% 44%,#fff 45% 50%,#9fe0ff 51% 58%,#0b1a4a 59%)'}};
  const PETS={kapi:{nm:'Pisi-Kapi',cost:0},kild:{nm:'Pisi-Kild',cost:40},vikat:{nm:'Pisi-Vikat',cost:40},tont:{nm:'Pisi-Tont',cost:0,star:20}};
  function attachHat(p){ const id=BANK.eq.hat; if(!id)return; let m=null,y=.25; if(HATS[id])m=HATS[id].make(); else { const d=DRAWS.find(x=>x.id===id&&x.type==='hat'); if(d){ m=new THREE.Group(); const a=paperMesh(d,.95), b=paperMesh(d,.95); b.rotation.y=Math.PI/2; m.add(a,b); y=.15; } } if(!m)return;
    const head=p.mesh.getObjectByName('head'); if(head)giveProp(p,m,y); else { m.scale.setScalar(1.5); m.position.y=(p.height||3)*.84; p.mesh.add(m); } }
  function petSel(p){ const id=BANK.eq.pet; const d=id&&DRAWS.find(x=>x.id===id&&x.type==='pet');
    if(d){ const g=paperMesh(d,1.25); g.userData={mixer:{update(){}},actions:{},cur:null,oneShot:null}; return {mesh:g,name:(d.name||TX('txt.sober')).toUpperCase()}; }
    if(id==='tont'&&BANK.stars>=PETS.tont.star){ const g=new THREE.Group(), b=buildGhost(); const bb=new THREE.Box3().setFromObject(b); b.scale.setScalar(1.2/Math.max(.1,bb.max.y-bb.min.y)); g.add(b); g.userData={mixer:{update(){}},actions:{},cur:null,oneShot:null}; return {mesh:g,name:TX('txt.pisi_tont')}; }
    const key=PETS[id]&&GLTF[id]?id:(p.hero.key==='kapi'?'kild':'kapi'); return {key,name:TX('pet.mini',{name:key.toUpperCase()})}; }
  function trail(p,dt){ const id=BANK.eq.trail; if(!id||!p.alive||(!p.anim.moving&&id!=='gold'))return; p.trT=(p.trT||0)-dt; if(p.trT>0)return; p.trT=.045; const y=p.pos.y+.25, C=new THREE.Color();
    if(id==='rainbow')puff(p.pos,{color:C.setHSL((state.time*.9)%1,1,.6).getHex(),size:.75,add:true,speed:.2,rise:.1,life:.7,y,spread:.15});
    else if(id==='fire')puff(p.pos,{color:pick([0xffd23f,0xff7a1a,0xff3b20]),size:.7,add:true,speed:.4,rise:1.4,life:.45,y,spread:.2});
    else if(id==='starry')puff(p.pos,{color:pick([0xffd60a,0xfff3a0,0xffffff]),size:.42,n:2,add:true,speed:.9,rise:1.1,life:1,y:y+.3,spread:.45});
    else if(id==='gold'){ const a=state.time*5+p.idx*2; puff(V3(p.pos.x+Math.cos(a)*.8,0,p.pos.z+Math.sin(a)*.8),{color:pick([0xffd60a,0xfff3a0]),size:.3,add:true,speed:.15,rise:1.6,life:.7,y:y+.1,spread:.05}); }
    else if(id==='bolt')puff(p.pos,{color:pick([0x9fe0ff,0xffffff,0x4aa8ff]),size:.5,n:2,add:true,speed:2.2,rise:.3,life:.25,y:y+.6,spread:.5});
    else if(id==='stars')puff(p.pos,{color:pick([0xfff3a0,0xffffff,0xffd23f]),size:.28,n:2,add:true,speed:1.2,rise:.8,life:.8,y:y+.5,spread:.5});
    else puff(p.pos,{color:pick([0x8fd3ff,0xcfeaff,0x5aa2ff]),size:.5,speed:.3,rise:1.6,life:.9,y,spread:.4,opacity:.55}); }
  function snapObj(obj,size,look){ const sc=new THREE.Scene(); sc.add(new THREE.HemisphereLight(0xffffff,0x6a6070,1.2)); const dl=new THREE.DirectionalLight(0xffffff,1.1); dl.position.set(2,4,4); sc.add(dl); sc.add(obj); obj.updateMatrixWorld(true);
    const box=new THREE.Box3().setFromObject(obj), s=box.getSize(V3()), c=box.getCenter(V3()); const cam=new THREE.PerspectiveCamera(30,1,.05,100), d=Math.max(s.x,s.y,s.z)*(look||2.3); cam.position.set(c.x+d*.35,c.y+d*.3,c.z+d); cam.lookAt(c);
    const rt=new THREE.WebGLRenderTarget(size,size); rt.texture.encoding=THREE.sRGBEncoding; const cc=new THREE.Color(); renderer.getClearColor(cc); const ca=renderer.getClearAlpha(); const env=scene.environment;
    renderer.setRenderTarget(rt); renderer.setClearColor(0,0); renderer.clear(); renderer.render(sc,cam); const px=new Uint8Array(size*size*4); renderer.readRenderTargetPixels(rt,0,0,size,size,px); renderer.setRenderTarget(null); renderer.setClearColor(cc,ca); rt.dispose();
    const cv=document.createElement('canvas'); cv.width=cv.height=size; const g=cv.getContext('2d'), im=g.createImageData(size,size); for(let y=0;y<size;y++)im.data.set(px.subarray((size-1-y)*size*4,(size-y)*size*4),y*size*4); g.putImageData(im,0,0); return cv.toDataURL(); }

  /* ---------- joonistuslaud ---------- */
  const DB={cv:null,g:null,col:'#232032',size:10,erase:false,undo:[],down:false,type:'foe',lx:0,ly:0};
  const DTYPE={foe:TX('dtype.foe'),boss:TX('dtype.boss'),pet:TX('dtype.pet'),hat:TX('dtype.hat')};
  const DHINT={foe:TX('dhint.foe'),boss:TX('dhint.boss'),pet:TX('dhint.pet'),hat:TX('dhint.hat')};
  function dbSnap(){ DB.undo.push(DB.g.getImageData(0,0,600,600)); if(DB.undo.length>14)DB.undo.shift(); }
  function dbPos(e){ const r=DB.cv.getBoundingClientRect(); return [(e.clientX-r.left)/r.width*600,(e.clientY-r.top)/r.height*600]; }
  function dbStroke(x,y){ const g=DB.g; g.globalCompositeOperation=DB.erase?'destination-out':'source-over'; g.strokeStyle=DB.col; g.fillStyle=DB.col; g.lineWidth=DB.erase?DB.size*2.2:DB.size; g.lineCap=g.lineJoin='round'; g.beginPath(); g.moveTo(DB.lx,DB.ly); g.lineTo(x,y); g.stroke(); DB.lx=x; DB.ly=y; }
  function dbExport(){ const src=DB.g.getImageData(0,0,600,600).data; let x0=600,y0=600,x1=-1,y1=-1; for(let y=0;y<600;y++)for(let x=0;x<600;x++){ if(src[(y*600+x)*4+3]>12){ if(x<x0)x0=x; if(x>x1)x1=x; if(y<y0)y0=y; if(y>y1)y1=y; } }
    if(x1<0||x1-x0<12||y1-y0<12)return null; const w=x1-x0+1,h=y1-y0+1, k=Math.min(1,236/Math.max(w,h)), W=Math.round(w*k), H=Math.round(h*k), P=10;
    const c=document.createElement('canvas'); c.width=W+P*2; c.height=H+P*2; const g=c.getContext('2d'); for(let i=0;i<20;i++){ const a=i/20*6.283; g.drawImage(DB.cv,x0,y0,w,h,P+Math.cos(a)*6,P+Math.sin(a)*6,W,H); }
    g.globalCompositeOperation='source-in'; g.fillStyle='#fffdf6'; g.fillRect(0,0,c.width,c.height); g.globalCompositeOperation='source-over'; g.drawImage(DB.cv,x0,y0,w,h,P,P,W,H); return {url:c.toDataURL('image/png'),w:c.width,h:c.height}; }
  function dbGallery(){ const el=$('#dbGal'); el.innerHTML=DRAWS.length?DRAWS.map(d=>`<div class="dg"><img src="${d.url}" alt=""><b></b><span>${DTYPE[d.type]}</span><button data-id="${d.id}" title="${TX('draw.delete')}">×</button></div>`).join(''):TXH('<p class="dnote">{{draw.empty}}</p>');
    el.querySelectorAll('.dg').forEach((n,i)=>{ n.querySelector('b').textContent=DRAWS[i].name||TX('txt.nimetu'); }); el.querySelectorAll('button').forEach(b=>b.addEventListener('click',()=>{ const id=b.dataset.id; DRAWS=DRAWS.filter(d=>d.id!==id); if(BANK.eq.hat===id)BANK.eq.hat=null; if(BANK.eq.pet===id)BANK.eq.pet=null; saveDraws(); saveBank(); dbGallery(); })); }
  function buildDraw(){ const el=document.createElement('div'); el.id='drawOv'; el.className='ov'; el.innerHTML=`<div class="sheet paper"><button class="ovx" aria-label="${TX('ui.close')}">×</button><h2>${TX('draw.title')}</h2>
      <div class="dbrow"><div class="dbtools"><div class="dbcols"></div><div class="dbsz"><button data-s="5"><i style="width:6px;height:6px"></i></button><button data-s="10" class="on"><i style="width:12px;height:12px"></i></button><button data-s="22"><i style="width:22px;height:22px"></i></button></div>
        <button class="btn2" id="dbErase">${TX('draw.eraser')}</button><button class="btn2" id="dbUndo">${TX('draw.undo')}</button><button class="btn2" id="dbClear">${TX('draw.clear')}</button></div>
      <canvas id="dbCv" width="600" height="600"></canvas>
      <div class="dbside"><label>${TX('draw.what')}</label><div class="seg" id="dbType">${Object.keys(DTYPE).map(k=>`<button data-t="${k}"${k==='foe'?' class="on"':''}>${DTYPE[k]}</button>`).join('')}</div><p class="dnote" id="dbHint">${DHINT.foe}</p>
        <label for="dbName">${TX('draw.name')}</label><input id="dbName" type="text" maxlength="16" placeholder="${TX('draw.name_ph')}"><button id="dbSave">${TX('draw.save')}</button><p class="dnote" id="dbMsg"></p><div id="dbGal"></div></div></div></div>`;
    document.body.appendChild(el); DB.cv=el.querySelector('#dbCv'); DB.g=DB.cv.getContext('2d');
    const cols=['#232032','#e63946','#ff8c1a','#ffd60a','#3fb950','#2b6de8','#9b5de5','#ff4f9a','#8a5a2b','#ffffff']; const cw=el.querySelector('.dbcols');
    cols.forEach((c,i)=>{ const b=document.createElement('button'); b.style.background=c; if(!i)b.className='on'; b.setAttribute('aria-label',TX('txt.varv')); b.addEventListener('click',()=>{ DB.col=c; DB.erase=false; $('#dbErase').classList.remove('acc'); cw.querySelectorAll('button').forEach(x=>x.classList.toggle('on',x===b)); }); cw.appendChild(b); });
    el.querySelectorAll('.dbsz button').forEach(b=>b.addEventListener('click',()=>{ DB.size=+b.dataset.s; el.querySelectorAll('.dbsz button').forEach(x=>x.classList.toggle('on',x===b)); }));
    $('#dbErase').addEventListener('click',()=>{ DB.erase=!DB.erase; $('#dbErase').classList.toggle('acc',DB.erase); });
    $('#dbUndo').addEventListener('click',()=>{ const s=DB.undo.pop(); if(s)DB.g.putImageData(s,0,0); });
    $('#dbClear').addEventListener('click',()=>{ dbSnap(); DB.g.clearRect(0,0,600,600); });
    el.querySelectorAll('#dbType button').forEach(b=>b.addEventListener('click',()=>{ DB.type=b.dataset.t; el.querySelectorAll('#dbType button').forEach(x=>x.classList.toggle('on',x===b)); $('#dbHint').textContent=DHINT[DB.type]; }));
    DB.cv.addEventListener('pointerdown',e=>{ e.preventDefault(); DB.cv.setPointerCapture(e.pointerId); dbSnap(); DB.down=true; [DB.lx,DB.ly]=dbPos(e); dbStroke(DB.lx+.01,DB.ly+.01); });
    DB.cv.addEventListener('pointermove',e=>{ if(!DB.down)return; const [x,y]=dbPos(e); dbStroke(x,y); });
    const up=()=>{ DB.down=false; }; DB.cv.addEventListener('pointerup',up); DB.cv.addEventListener('pointercancel',up);
    $('#dbSave').addEventListener('click',()=>{ const out=dbExport(); if(!out){ $('#dbMsg').textContent=TX('txt.joonista_enne_midagi_suuremat'); return; }
      const d={id:'d'+Date.now().toString(36),type:DB.type,name:$('#dbName').value.trim().slice(0,16),url:out.url,w:out.w,h:out.h}; DRAWS.push(d); while(DRAWS.length>16)DRAWS.shift();
      if(!saveDraws()){ DRAWS.pop(); $('#dbMsg').textContent=TX('txt.salvestamine_ei_onnestunud_kustuta_m'); return; }
      if(d.type==='hat')BANK.eq.hat=d.id; if(d.type==='pet')BANK.eq.pet=d.id; saveBank(); DB.g.clearRect(0,0,600,600); DB.undo.length=0; $('#dbName').value=''; $('#dbMsg').textContent=({foe:TX('txt.valmis_ta_tuleb_jargmises_mangus'),boss:TX('txt.valmis_ta_tuleb_jargmise_bossina'),pet:TX('txt.valmis_ta_on_nuud_sinu'),hat:TX('txt.valmis_muts_on_peas')})[d.type]; dbGallery(); });
    el.querySelector('.ovx').addEventListener('click',()=>el.classList.remove('show')); }

  /* ---------- pood ja kleepsualbum ---------- */
  const SHOPIMG={};
  function shopCard(kind,id,nm,cost,img,css,star){ if(star&&(BANK.stars||0)<star)return `<div class="sc lock"><div class="si"${css?` style="background:${css}"`:''}>${img?`<img src="${img}" alt="">`:''}</div><b></b><button class="btn2" disabled>${TX('shop.need_stars',{n:star})}</button></div>`; const own=cost===0||BANK.own[kind+':'+id]; const on=BANK.eq[kind]===id||(kind==='pet'&&!BANK.eq.pet&&id==='kapi');
    return `<div class="sc${on?' on':''}"><div class="si"${css?` style="background:${css}"`:''}>${img?`<img src="${img}" alt="">`:''}</div><b></b><button data-k="${kind}" data-id="${id}" data-c="${cost}" class="btn2${own&&!on?' acc':''}"${!own&&BANK.coins<cost?' disabled':''}>${on?TX('txt.kasutusel_vota_ara'):own?TX('txt.vota_kasutusele'):TX('shop.buy_for',{n:cost})}</button></div>`; }
  function renderShop(){ const el=$('#shopOv .shopbody'); const sec=(t,h)=>`<h3>${t}</h3><div class="sgrid">${h}</div>`; const names=[];
    const add=(kind,id,nm,cost,img,css,star)=>{ names.push(nm); return shopCard(kind,id,nm,cost,img,css,star); };
    if(!SHOPIMG.ptont){ try{ SHOPIMG.ptont=snapObj(buildGhost(),128,2.2); }catch(e){} }
    for(const k in HATS){ if(!SHOPIMG[k]){ try{ SHOPIMG[k]=snapObj(HATS[k].make(),128,2.2); }catch(e){} } } for(const k in PETS){ if(!SHOPIMG['p'+k]&&GLTF[k]){ try{ SHOPIMG['p'+k]=V53.snap(k,128); }catch(e){} } }
    let h=sec(TX('txt.mutsid'),Object.keys(HATS).map(k=>add('hat',k,HATS[k].nm,HATS[k].cost,SHOPIMG[k],null,HATS[k].star)).join('')+DRAWS.filter(d=>d.type==='hat').map(d=>add('hat',d.id,d.name||TX('txt.minu_muts'),0,d.url)).join(''));
    h+=sec(TX('txt.jaljed'),Object.keys(TRAILS).map(k=>add('trail',k,TRAILS[k].nm,TRAILS[k].cost,null,TRAILS[k].css,TRAILS[k].star)).join(''));
    h+=sec(TX('txt.lemmikloomad'),Object.keys(PETS).map(k=>add('pet',k,PETS[k].nm,PETS[k].cost,SHOPIMG['p'+k],null,PETS[k].star)).join('')+DRAWS.filter(d=>d.type==='pet').map(d=>add('pet',d.id,d.name||TX('txt.minu_loom'),0,d.url)).join(''));
    el.innerHTML=h; el.querySelectorAll('.sc b').forEach((b,i)=>{ b.textContent=names[i]; }); $('#shopCoins').textContent=BANK.coins; const ss=$('#shopStars'); if(ss)ss.textContent=BANK.stars||0;
    el.querySelectorAll('button').forEach(b=>b.addEventListener('click',()=>{ const k=b.dataset.k,id=b.dataset.id,c=+b.dataset.c,key=k+':'+id; const own=c===0||BANK.own[key];
      if(!own){ if(BANK.coins<c)return; BANK.coins-=c; BANK.own[key]=1; BANK.eq[k]=id; sfx('coin'); } else BANK.eq[k]=BANK.eq[k]===id?null:id; saveBank(); renderShop(); })); }
  function renderAlbum(){ const roster=[]; const push=n=>{ if(n&&!roster.includes(n))roster.push(n); }; for(const k in BOTS)push(BOTS[k].name); for(const t in THEMES){ const F=THEMES[t].foes||{}; for(const k in F)push(F[k].name); } for(const n in BANK.st)push(n);
    const got=roster.filter(n=>BANK.st[n]).length; const el=$('#albumOv .albody'); el.innerHTML=`<p class="dnote">${TX('album.summary',{got:got,total:roster.length})}</p><div class="agrid">`+roster.map(n=>`<div class="ast${BANK.st[n]?' got':''}"><b></b><span>${BANK.st[n]?'× '+BANK.st[n]:'?'}</span></div>`).join('')+'</div>';
    el.querySelectorAll('.ast b').forEach((b,i)=>{ b.textContent=BANK.st[roster[i]]?roster[i]:'? ? ?'; }); }
  function buildOverlays(){ buildDraw();
    for(const [id,title,body] of [['shopOv',TX('txt.pood'),TXH('<p class="dnote">{{shop.intro}}</p><div class="shopbody"></div>')],['albumOv',TX('txt.kleepsualbum'),'<div class="albody"></div>']]){ const el=document.createElement('div'); el.id=id; el.className='ov'; el.innerHTML=`<div class="sheet paper"><button class="ovx" aria-label="${TX('ui.close')}">×</button><h2>${title}</h2>${body}</div>`; document.body.appendChild(el); el.querySelector('.ovx').addEventListener('click',()=>el.classList.remove('show')); }
    document.querySelectorAll('.ov').forEach(o=>{ const x=o.querySelector('.ovx'); o.appendChild(x); o.addEventListener('pointerdown',e=>{ if(e.target===o)o.classList.remove('show'); });
      const b=document.createElement('button'); b.className='btn2 acc ovback'; b.textContent=TX('txt.tagasi_menuusse'); b.addEventListener('click',()=>o.classList.remove('show')); o.querySelector('.sheet').appendChild(b); });
    addEventListener('keydown',e=>{ if(e.code==='Escape')document.querySelectorAll('.ov.show').forEach(o=>o.classList.remove('show')); }); }
