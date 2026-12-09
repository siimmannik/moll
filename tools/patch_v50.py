"""v50: Raekoja plats – tüütud turistid vastasteks, puud (Maa-ameti üksikpuud), munakivi-detail maapinnal, autod ära, Maa-ameti viide."""
p='/home/claude/moll/src/themes.js'; s=open(p).read()
def one(a,b):
    global s; assert s.count(a)==1, ('EI LEIDNUD: '+a[:90]+' ... count='+str(s.count(a))); s=s.replace(a,b)

# ---- turistid + kajakas + kaardikilp ----
one("function skinShield(kind){ const g=new THREE.Group();",
"""/* ---- TURISTID (Raekoja plats) ---- */
const TSHIRTS=[0xff5f3a,0x3fa0ff,0xffd23f,0xff4fa3,0x40e0a0,0xffffff,0x8a40ff];
function buildTourist(kind='selfie',scale=1){ const g=new THREE.Group(); const skin=pick([0xf2c9a0,0xe8b48a,0xd9a070,0xf5d6b8,0xc98a5a]); const shirt=pick(TSHIRTS); const shorts=pick([0xd8d0b8,0x2a3a6a,0x6a4a2a,0x8a8f9c]); const hair=pick([0x3a2a1a,0x6a4a2a,0xe0c070,0x2a2a2a,0xb04030]);
  const legL=pbox(.24,.7,.24,skin,-.17,.35,0), legR=pbox(.24,.7,.24,skin,.17,.35,0); g.add(legL,legR);
  for(const l of [legL,legR]){ l.add(pbox(.26,.32,.26,shorts,0,.2,0)); l.add(pbox(.26,.1,.34,0x8a5a2b,0,-.32,.04)); }   /* lühikesed püksid + sandaalid */
  const body=pbox(.7,.8,.42,shirt,0,1.1,0); g.add(body); body.add(pbox(.72,.06,.44,0xffffff,0,-.38,0));
  if(kind==='selfie'||kind==='kaamera')for(let k=0;k<4;k++)body.add(pbox(.18,.16,.02,pick([0xffffff,0xffe070,0x40c070]),-.22+k*.15,-.05+(k%2)*.22,.22));   /* lilleline särk */
  const head=named(psph(.36,skin,0,1.85,0,12),'head'); g.add(head);
  head.add(psph(.37,hair,0,.1,-.06,10)); head.children[0].scale.set(1,.7,1);
  [-1,1].forEach(s=>{ head.add(psph(.06,0x111111,s*.13,.05,.32,5)); }); head.add(pbox(.2,.04,.02,0xc03030,0,-.14,.34));
  const armL=pbox(.18,.7,.18,skin,-.5,1.1,0), armR=pbox(.18,.7,.18,skin,.5,1.1,0); g.add(armL,armR); for(const a of [armL,armR])a.add(pbox(.2,.3,.2,shirt,0,.22,0));
  let arm=armR, restRot=0;
  if(kind==='selfie'){ head.add(pcyl(.4,.4,.16,pick([0xff4040,0x2060d0,0xffffff]),0,.34,0,10)); head.add(pbox(.36,.05,.28,0x2a2a2a,0,.3,.32));   /* nokamüts */
    head.add(pbox(.5,.12,.06,0x111111,0,.05,.33,0,{roughness:.2}));   /* päikeseprillid */
    armR.rotation.x=-1.8; armR.add(pcyl(.03,.03,1.4,0x333333,0,-.9,0,6)); armR.add(pbox(.3,.5,.05,0x111111,0,-1.6,0)); armR.add(pbox(.26,.44,.02,0x9fe0ff,0,-1.6,.03,0,glow(0x9fe0ff,.6))); restRot=-1.8; }
  else if(kind==='kaamera'){ head.add(pcyl(.55,.42,.14,0xd8c8a0,0,.3,0,10)); head.add(pcyl(.42,.42,.16,0xd8c8a0,0,.42,0,10));   /* ämbrimüts */
    body.add(pbox(.74,.6,.1,0x7a7a5a,0,.05,.22)); for(const [x,y] of [[-.2,.1],[.2,.1],[-.2,-.15],[.2,-.15]])body.add(pbox(.2,.14,.03,0x5a5a40,x,y,.28));   /* vest taskutega */
    const cam=pbox(.5,.32,.24,0x1a1a1a,0,-.05,.4); cam.add(pcyl(.12,.14,.3,0x2a2a2a,0,0,.2,10)); cam.children[0].rotation.x=Math.PI/2; cam.add(pbox(.14,.1,.06,0x9fe0ff,.12,.2,0,0,glow(0x9fe0ff,1.2))); body.add(cam); body.add(pbox(.06,.9,.03,0x333333,-.3,.1,.22)); body.add(pbox(.06,.9,.03,0x333333,.3,.1,.22));
    armR.rotation.x=-1.2; restRot=-1.2; }
  else if(kind==='seljakott'){ body.add(pbox(.7,1.1,.55,pick([0xd04030,0x2a6ad0,0x40a060]),0,.1,-.5)); body.add(pbox(.6,.3,.5,0x2a2a2a,0,.6,-.5)); body.add(pbox(.74,.08,.6,0x2a2a2a,0,-.2,-.5)); body.add(pcyl(.1,.1,.5,0x8a8f9c,-.3,.75,-.5,8)); body.add(pbox(.3,.2,.2,0x2a2a2a,.35,.9,-.5));   /* hiiglaslik seljakott, matt, pudel */
    head.add(pcyl(.12,.12,.3,0xf0f0f0,-.25,.45,0,6)); head.add(pcyl(.12,.12,.3,0xf0f0f0,.25,.45,0,6)); head.add(pcone(.5,.3,0x5a8a3a,0,.3,0,8));   /* matkamüts */
    for(const a of [armL,armR]){ a.add(pcyl(.025,.025,1.6,0x8a8f9c,0,-.4,.1,6)); }   /* matkakepid */
    restRot=-.3; armR.rotation.x=-.3; }
  else if(kind==='kaart'){ head.add(pcyl(.44,.44,.1,0xf0e0c0,0,.32,0,12)); head.add(pcyl(.28,.28,.22,0xf0e0c0,0,.44,0,12)); head.add(pcyl(.3,.3,.06,0xc03030,0,.4,0,12));   /* õlgkübar paelaga */
    body.add(pbox(.28,.5,.12,0xffd23f,-.42,-.1,.1)); body.add(pbox(.25,.05,.05,0x2a2a2a,-.42,.2,.1));   /* vöökott */
    for(const a of [armL,armR])a.rotation.x=-1.4; restRot=-1.4; }
  else if(kind==='giid'){ body.material=cmat(0x2a2a3a); body.add(pbox(.7,.82,.1,0xffffff,0,0,.2)); body.add(pbox(.08,.5,.03,0xc03030,0,.1,.27));   /* pintsak, lips */
    body.add(pbox(.26,.18,.03,0xffffff,.2,.2,.24)); body.add(pbox(.2,.04,.02,0x2a6ad0,.2,.22,.26));   /* nimesilt */
    armR.rotation.x=-2.6; armR.add(pcyl(.03,.03,1.4,0x8a8f9c,0,-.9,0,6)); const um=pcone(.9,.35,0xff4040,0,-1.55,0,10); um.rotation.x=Math.PI; armR.add(um); for(let k=0;k<5;k++)armR.add(pbox(.02,.3,.6,0xffffff,Math.sin(k*1.26)*.35,-1.45,Math.cos(k*1.26)*.35)); restRot=-2.6;   /* tõstetud vihmavari */
    armL.rotation.x=-1.6; const mg=pcone(.2,.4,0xffd23f,0,-.5,.1,10); mg.rotation.x=-Math.PI/2; armL.add(mg); armL.add(pcyl(.06,.06,.2,0x2a2a2a,0,-.4,-.05,8));   /* ruupor */
    head.add(pbox(.44,.14,.02,0x2a2a2a,0,.02,.35,0,{roughness:.2})); }
  else if(kind==='kohver'){ body.add(pbox(.6,.06,.44,0xffffff,0,0,0)); armL.rotation.x=-.6; const k=pbox(.55,.8,.3,pick([0xd04030,0x2a6ad0,0xffd23f]),0,-.9,.35); armL.add(k); k.add(pbox(.3,.08,.08,0x2a2a2a,0,.46,0)); for(const x of [-.2,.2])k.add(pcyl(.07,.07,.08,0x2a2a2a,x,-.42,-.1,8)); k.children[1].rotation.x=Math.PI/2; k.children[2].rotation.x=Math.PI/2; k.add(pbox(.4,.3,.02,0xffffff,0,.1,.16)); k.add(pbox(.3,.05,.02,0xc03030,0,.1,.17));   /* rullkohver kleepsuga */
    head.add(pcyl(.42,.42,.12,0x8a8f9c,0,.32,0,10)); head.add(pbox(.3,.2,.02,0xffffff,0,.32,.4)); }
  g.userData={legs:[legL,legR],arm,restRot,swingSign:-1.2}; g.scale.setScalar(scale); return g; }
function buildSeagull(){ const g=buildPigeon(0xf4f4f4,0xb8bec8,0xf4f4f4,0xffa020); g.add(pbox(.12,.04,.2,0x2a2a2a,0,.42,-.6)); g.scale.setScalar(1.45); return g; }
function skinShield(kind){ const g=new THREE.Group();
  if(kind==='map'){ g.add(pbox(1.5,1.05,.03,0xf6f0dc,0,0,0)); for(let i=0;i<3;i++)g.add(pbox(.02,1.05,.035,0xd8d0b0,-.5+i*.5,0,0)); for(let k=0;k<7;k++)g.add(pbox(rand(.15,.4),rand(.12,.3),.01,pick([0xc8e0a0,0x9fd0ff,0xf0c080,0xd0d0d0]),rand(-.6,.6),rand(-.4,.4),.02)); for(let k=0;k<5;k++)g.add(pbox(rand(.3,.9),.03,.012,0xe0b060,rand(-.4,.4),rand(-.45,.45),.021,rand(0,3))); g.add(psph(.05,0xff3030,.2,.1,.03,6)); g.add(pbox(.3,.08,.012,0x2a2a2a,-.45,.42,.021)); }
  else""")
open(p,'w').write(s)

one("function buildPigeon(){ const g=new THREE.Group(); const b=0x8a8f9c, d=0x5a6070;","function buildPigeon(b=0x8a8f9c,d=0x5a6070,hc=0x5a7a5a,bk=0xf0b040){ const g=new THREE.Group();")
one("const head=named(psph(.16,0x5a7a5a,0,.6,.35,8),'head'); g.add(head);\n  g.add(pcone(.05,.14,0xf0b040,0,.58,.55,5));","const head=named(psph(.16,hc,0,.6,.35,8),'head'); g.add(head);\n  g.add(pcone(.05,.14,bk,0,.58,.55,5));")
one("const l=pbox(.05,.18,.05,0xf0b040,x,.09,0); g.add(l); legs.push(l); }); g.userData={legs,arm:null}; return g; }","const l=pbox(.05,.18,.05,bk,x,.09,0); g.add(l); legs.push(l); }); g.userData={legs,arm:null}; return g; }")
# ---- munakivi-detail (multiply) ----
one("  facade:{uv:.25,fn:(g,S)=>{",
"""  cobbleDetail:{uv:.5,rough:1,fn:(g,S)=>{ g.fillStyle='#ffffff'; g.fillRect(0,0,S,S); const n=9, c=S/n; /* 1 plaat = 2 m → kivi ~22 cm; ainult varjud/vuugid, värv jääb ortofotolt */
    for(let r=0;r<n;r++)for(let q=0;q<n;q++){ const x=q*c+(r%2?c/2:0)+rand(-1.5,1.5), y=r*c+rand(-1.5,1.5); g.fillStyle=`rgba(0,0,0,${rand(.16,.3)})`; g.fillRect(x-1,y-1,c+2,c+2); g.fillStyle=`rgba(255,255,255,${rand(.85,1)})`; g.fillRect(x+2,y+2,c-4,c-4); g.fillStyle='rgba(255,255,255,.35)'; g.fillRect(x+2,y+2,c-4,3); g.fillStyle='rgba(0,0,0,.12)'; g.fillRect(x+2,y+c-6,c-4,2); } }},
  facade:{uv:.25,fn:(g,S)=>{""")

# ---- THEMES.tallinn ----
one("THEMES.tallinn={ key:'tallinn', name:'Tallinn', tag:'Päris Tallinn · Maa-ameti 3D-hooned ja ortofoto · luukered vanalinnas',",
    "THEMES.tallinn={ key:'tallinn', name:'Tallinn', tag:'Päris Tallinn · tüütud turistid · andmed: Maa- ja Ruumiamet 2026 (hooned, ortofoto, puud)',")
one("  names:['Toompea-Toivo','Raekoja-Rein','Viru-Villu','Pikk-Peeter','Harju-Hardi','Nunne-Nele','Kalamaja-Kalev','Oleviste-Oskar','Lühike-Leo','Müürivahe-Mari','Vana-Turu-Tõnu','Kiek-in-de-Kök-Kusti','Paks-Margareeta','Katariina-Kaie','Rataskaevu-Raul','Sauna-Sass'],\n  place:{ill:'vanalinna',in:'vanalinnas',nom:'Vanalinn'}, noBones:false,",
    "  names:['Selfie-Sven','Kaamera-Kalle','Kruiisi-Kristjan','Rullkohver-Rein','Giid-Gunnar','Sandaali-Sass','Päikeseprilli-Pille','Jäätise-Jaan','Bussi-Berta','Vihmavarju-Villu','Magneti-Mari','Suveniiri-Siiri','Kaardi-Kaie','Seljakoti-Sander','Segway-Sulev','Tripadvisori-Toivo'],\n  place:{ill:'vanalinna',in:'vanalinnas',nom:'Vanalinn'}, noBones:true,")
# ground: + munakivi-overlay + puud
one("o.material=tmat(n.startsWith('wall_')?'facade':'roofReal',{color:col}); } }); add(m); }",
    """o.material=tmat(n.startsWith('wall_')?'facade':'roofReal',{color:col}); } }); add(m);
      const ov=new THREE.Mesh(new THREE.PlaneGeometry(ARENA*2+24,ARENA*2+24),tmat('cobbleDetail',{transparent:true,blending:THREE.MultiplyBlending,depthWrite:false})); ov.rotation.x=-Math.PI/2; ov.position.y=.012; add(ov);   /* munakivivuugid ortofoto peale */
      for(const [x,z,hh,cr,typ,y] of (D.trees||[])){ if(Math.abs(x)>ARENA+60||Math.abs(z)>ARENA+60)continue; const inA=Math.abs(x)<ARENA&&Math.abs(z)<ARENA; if(inA&&blockedMove(x,z,.4))continue; if(inA)addO(x,z,.9,.9,'stone',6);
        if(typ==='O'){ add(tcyl(.14,.22,hh*.45,'bark',x,y+hh*.22,z,6)); for(let k=0;k<3;k++)add(pcone(cr*.5*(1-k*.22),hh*.32,k%2?0x2f6a3a:0x3a7a44,x,y+hh*(.38+k*.22),z,8)); }
        else if(GLTF.f_tree){ add(gp('f_tree',x,z,rand(0,6.28),Math.max(.5,hh/5.3*.85),y)); } else { add(tcyl(.16,.26,hh*.5,'bark',x,y+hh*.25,z,6)); add(tsph(cr*.5,'leaves',x,y+hh*.7,z,8)); } } }""")
# outside: autod ära
one("""    /* paar autot ja pinki vabadel ruutudel */
    if(GLTF.c_car){ let n=0; for(let tries=0;tries<200&&n<4;tries++){ const c=Math.floor(rand(1,MAPW-1)), r=Math.floor(rand(1,MAPH-1)); if(MAP[r][c]!=='.')continue; const x=tileX(c), z=tileZ(r); if(Math.hypot(x,z)<14)continue; const ry=ROT4(); const along=Math.abs(Math.sin(ry))>.5; if(blockedMove(x,z,2.6))continue; addO(x,z,along?2.2:4.2,along?4.2:2.2,'stone',1.8); add(gp(pick(['c_car','c_taxi','c_van','c_police']),x,z,ry)); n++; } } },
  foes:{ },""",
"""    /* turistide rekvisiidid: paar pinki ja prügikasti platsi servas */
    if(GLTF.c_bench){ let n=0; for(let tries=0;tries<200&&n<3;tries++){ const c=Math.floor(rand(1,MAPW-1)), r=Math.floor(rand(1,MAPH-1)); if(MAP[r][c]!=='.')continue; const x=tileX(c), z=tileZ(r); if(Math.hypot(x,z)<10||blockedMove(x,z,1.8))continue; const ry=ROT4(); addO(x,z,2.4,1.2,'low',1.1); add(gp('c_bench',x,z,ry)); add(gp('c_bin',x+1.6,z,rand(0,6),.95)); n++; } } },
  foes:{ roomaja:{name:'Selfie-turist',build:()=>buildTourist('selfie'),height:2.3,radius:.5}, laskur:{name:'Kaameraturist',build:()=>buildTourist('kaamera'),height:2.3,radius:.5}, jassakas:{name:'Seljakotiturist',build:()=>buildTourist('seljakott',1.35),height:3.1,radius:.8},
    kuningas:{name:'GIIDI-KUNINGAS',build:()=>buildTourist('giid',1.7),height:4.0,radius:1.0,hat:()=>hatCrown(0xffd23f)}, rott:{name:'Kajakas',build:buildSeagull,height:1.0,radius:.4}, pommar:{name:'Kohvriturist',build:()=>buildTourist('kohver'),height:2.3,radius:.5}, kilp:{name:'Kaarditurist',build:()=>buildTourist('kaart'),height:2.3,radius:.55,shield:'map'} },""")
one("    $(add,x,z){ add(pbox(2.4,.05,2.4,0xffd23f,x,.02,z,0,glow(0xffd23f,.4))); add(pbox(.6,.04,.6,0xffd23f,x,.06,z,0,glow(0xffd23f,.8))); } }),",
    "    $(add,x,z){ add(pbox(2.4,.05,2.4,0xffd23f,x,.02,z,0,glow(0xffd23f,.4))); add(pbox(.6,.04,.6,0xffd23f,x,.06,z,0,glow(0xffd23f,.8))); }, R(){}, T(){}, C(){}, P(){}, '+'(){}, L(){} }),")
open(p,'w').write(s); print('themes OK')
p='/home/claude/moll/src/index.html'; s=open(p).read()
one("const ao=(noTint&&!(o.material.name==='ortho'))?","const ao=(noTint&&!(o.material.name==='ortho'||/cobbleDetail/.test(o.material.name||'')))?")
open(p,'w').write(s); print('index OK')
