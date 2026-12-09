  /* ---------- tähed ---------- */
  const UNLOCKS=[[5,'trail','starry'],[12,'hat','halo'],[20,'pet','tont'],[30,'trail','gold'],[40,'hat','starcrown'],[55,'trail','bolt']];
  const SR={ws:'',t:0,hurt:false,combo:0,k0:0,boss:false,hp:[],game:0,show:0,fresh:[]};
  const SPATH='M50 6 L62 37 L95 39 L69 60 L78 93 L50 74 L22 93 L31 60 L5 39 L38 37 Z';
  const STAR='<svg viewBox="0 0 100 100"><path class="sh" d="'+SPATH+'"/><path class="st" d="'+SPATH+'"/></svg>';
  const unlockName=(k,id)=>(k==='hat'?HATS:k==='trail'?TRAILS:PETS)[id].nm;
  function hatHalo(){ const g=new THREE.Group(); const m=new THREE.Mesh(new THREE.TorusGeometry(.34,.05,8,24),new THREE.MeshStandardMaterial({color:0xffd60a,emissive:0xffc400,emissiveIntensity:1.4,roughness:.3})); m.rotation.x=Math.PI/2; m.position.y=.78; g.add(m);
    for(let i=0;i<5;i++){ const a=i/5*Math.PI*2; const s=new THREE.Mesh(new THREE.OctahedronGeometry(.07),m.material); s.position.set(Math.sin(a)*.34,.78,Math.cos(a)*.34); g.add(s); } return g; }
  function hatStarCrown(){ const g=hatCrown(0x3fc9ff); const mat=new THREE.MeshStandardMaterial({color:0xfff3a0,emissive:0xffd60a,emissiveIntensity:1.6}); for(let i=0;i<6;i++){ const a=i/6*Math.PI*2; const s=new THREE.Mesh(new THREE.OctahedronGeometry(.075),mat); s.position.set(Math.sin(a)*.33,.7,Math.cos(a)*.33); g.add(s); } return g; }
  function starsInit(){ const sc=$('#score'); if(sc&&!$('#starCnt'))sc.insertAdjacentHTML('beforeend','<div id="starCnt">★ 0</div>'); const h=$('#hud'); if(h&&!$('#starPop'))h.insertAdjacentHTML('beforeend','<div id="starPop"></div>');
    const st=document.querySelector('#over .stats'); if(st&&!$('#oStars'))st.insertAdjacentHTML('beforeend',TXH('<div><b id="oStars">0</b><span>{{over.stars}}</span></div>')); const ov=$('#over'); if(ov&&!$('#oNew')){ const p=document.createElement('p'); p.id='oNew'; ov.insertBefore(p,$('#again')); } }
  function starsReset(){ SR.ws=''; SR.game=0; SR.show=0; SR.fresh=[]; const c=$('#starCnt'); if(c)c.textContent='★ 0'; const p=$('#starPop'); if(p)p.className=''; const o=$('#oStars'); if(o)o.textContent='0'; const n=$('#oNew'); if(n)n.textContent=''; }
  function starsLeave(){ const p=$('#starPop'); if(p)p.className=''; SR.show=0; }
  function awardStars(n,caps){ n=clamp(n|0,1,3); const before=BANK.stars||0; BANK.stars=before+n; SR.game+=n; const got=[];
    for(const [th,k,id] of UNLOCKS){ if(before<th&&BANK.stars>=th){ BANK.own[k+':'+id]=1; got.push(unlockName(k,id)); } } SR.fresh.push(...got); saveBank();
    const p=$('#starPop'); if(p){ p.innerHTML='<div class="sp-row">'+[0,1,2].map(i=>`<i class="s${i<n?' on':''}" style="animation-delay:${(.12+i*.3).toFixed(2)}s">${STAR}</i>`).join('')+'</div><div class="sp-cap"></div>'+(got.length?'<div class="sp-new"></div>':''); p.querySelector('.sp-cap').textContent=caps.join(' · '); if(got.length)p.querySelector('.sp-new').textContent=TX('stars.new_prize',{list:got.join(', ')}); p.className='show'; }
    SR.show=got.length?3.2:1.65; const c=$('#starCnt'); if(c)c.textContent='★ '+SR.game; const o=$('#oStars'); if(o)o.textContent=SR.game; const nw=$('#oNew'); if(nw)nw.textContent=SR.fresh.length?TX('stars.new_in_shop',{list:SR.fresh.join(', ')}):'';
    for(let i=0;i<n;i++)setTimeout(()=>{ if(state.mode==='play')sfx(i===2?'super':'coin'); },120+i*300); return n; }
  function starsTick(dt,rdt){ if(SR.show>0){ SR.show-=rdt; if(SR.show<=0){ const p=$('#starPop'); if(p)p.className=''; } }
    if(isHill())return; const ws=state.waveState;
    if(ws==='fight'&&SR.ws!=='fight'){ SR.t=0; SR.hurt=false; SR.combo=0; SR.k0=state.kills; SR.boss=false; SR.hp=state.players.map(p=>p.hp); }
    if(ws==='fight'&&!V52.PICK.on&&!CM.on){ SR.t+=dt; SR.combo=Math.max(SR.combo,V52.CB.n||0); if(!SR.boss&&ents.some(e=>e.type==='kuningas'&&e.team==='e'&&e.label!==TX('txt.luuprints')))SR.boss=true;
      state.players.forEach((p,i)=>{ const h=SR.hp[i]; if(h!==undefined&&p.hp<h-.5)SR.hurt=true; SR.hp[i]=p.hp; }); }
    if(ws==='break'&&SR.ws==='fight'&&state.wave>0&&state.mode==='play'&&state.players.some(p=>p.alive)){ const N=Math.max(1,state.kills-SR.k0); const lim=SET.gameMode==='duel'?26:14+3.5*N+(SR.boss?35:0); const caps=[]; let n=1;
      if(SR.t<=lim){ n++; caps.push(TX('txt.kiire')); } if(!SR.hurt){ n++; caps.push(TX('txt.puhas_too')); } else if(SR.combo>=10){ n++; caps.push(TX('stars.combo_n',{n:SR.combo})); } awardStars(n,caps); }
    SR.ws=ws; }
