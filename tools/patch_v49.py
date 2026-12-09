"""v49: päris Tallinn (Raekoja plats) – Maa-ameti LOD2 hooned + ortofoto. CITY andmed build-ist, THEMES.tallinn, 'H' hooneruut."""
p='/home/claude/moll/src/index.html'; s=open(p).read()
def one(a,b,cnt=1):
    global s; assert s.count(a)==cnt, ('EI LEIDNUD: '+a[:90]+' ... count='+str(s.count(a))); s=s.replace(a,b)
# 'H' = hoone (päris linn): mitte läbitav, aga OBST tuleb täpsetest ribadest, mitte ruudust
one("WALK=MAP.map(row=>[...row].map(ch=>!'#PBR-|TC+L'.includes(ch)));","WALK=MAP.map(row=>[...row].map(ch=>!'#PBR-|TC+LH'.includes(ch)));")
one("const TILES={'#':{n:'Sein',c:'#5b5f6b'},","const TILES={'#':{n:'Sein',c:'#5b5f6b'},'H':{n:'Hoone (päris linn)',c:'#8a7a6a'},")
# ortofoto maapind: AO-ta (muidu tumeneb)
one("const ao=noTint?(0.72+0.28*Math.min(1,Math.max(0,ps.getY(i)+0.15)/1.1))*(1+(_vn(ps.getX(i)*0.9+3,ps.getZ(i)*0.9-2)-0.5)*0.16):1;",
    "const ao=(noTint&&!(o.material.name==='ortho'))?(0.72+0.28*Math.min(1,Math.max(0,ps.getY(i)+0.15)/1.1))*(1+(_vn(ps.getX(i)*0.9+3,ps.getZ(i)*0.9-2)-0.5)*0.16):1;")
# kaamera kaugus stiilist
one("p.cam=new THREE.PerspectiveCamera(60,1,0.1,200);","p.cam=new THREE.PerspectiveCamera(60,1,0.1,(currentTheme()||{}).far||200);")
open(p,'w').write(s); print('index OK')

p='/home/claude/moll/src/themes.js'; s=open(p).read()
one("function applyThemeSky(T){ const night=effNight(); const s=T.sky[night?'night':'day']; const u=sky.material.uniforms;",
    "function applyThemeSky(T){ const night=effNight(); const s=T.sky[night?'night':'day']; const u=sky.material.uniforms; scene.fog.near=T.fogNear||55; scene.fog.far=T.fogFar||125; const far=T.far||200; sky.scale.setScalar(Math.max(1,far/190)); camera.far=far; camera.updateProjectionMatrix(); for(const p of (state.players||[]))if(p.cam){ p.cam.far=far; p.cam.updateProjectionMatrix(); }")
# CITY presetid + THEMES.tallinn
one("/* ================= PIRAADISAAR – anime-stiilis troopiline saar ================= */",
"""/* ================= TALLINN – päris linn (Maa-ameti LOD2 hooned + ortofoto) ================= */
function cityData(){ const n=activeMapName(); for(const k in CITY){ if(CITY[k].name===n)return CITY[k]; } return null; }
THEMES.tallinn={ key:'tallinn', name:'Tallinn', tag:'Päris Tallinn · Maa-ameti 3D-hooned ja ortofoto · luukered vanalinnas', forceDay:true, tint:false, far:700, fogNear:180, fogFar:620,
  names:['Toompea-Toivo','Raekoja-Rein','Viru-Villu','Pikk-Peeter','Harju-Hardi','Nunne-Nele','Kalamaja-Kalev','Oleviste-Oskar','Lühike-Leo','Müürivahe-Mari','Vana-Turu-Tõnu','Kiek-in-de-Kök-Kusti','Paks-Margareeta','Katariina-Kaie','Rataskaevu-Raul','Sauna-Sass'],
  place:{ill:'vanalinna',in:'vanalinnas',nom:'Vanalinn'}, noBones:false,
  sky:{day:{top:0x2f6fd0,mid:0x8fc4f0,bot:0xe8e2d0,fog:0xd8dde6,sun:0xfff0c8,sunI:1.05,hemi:0xa8c8ff,ground:0x6a6a60,hemiI:.5},night:{top:0x06102a,mid:0x1a2f5a,bot:0x3a4a6a,fog:0x1a2438,sun:0x9fb4ff,sunI:.4,hemi:0x2c3a6a,ground:0x1a2a12,hemiI:.35}},
  ground(add){ const D=cityData(); if(D&&GLTF['t_'+D.key]){ add(gp('t_'+D.key,0,0,0,1,0)); } else { const p=new THREE.Mesh(new THREE.PlaneGeometry(ARENA*2+80,ARENA*2+80),tmat('cobble')); p.rotation.x=-Math.PI/2; p.position.y=-.12; p.receiveShadow=true; add(p); } },
  floor(add,x,z,ch){ },
  wall(add,x,z,sides,r,c){ add(tbox(TILE,4,TILE,'stone',x,2,z)); },
  props:Object.assign({},THEMES.linn.props,{ H(){}, G(){}, S(){}, '~'(){}, E(add,x,z){ add(pcyl(.7,.7,.05,0x3a3a3a,x,.03,z,14)); add(pcyl(.55,.55,.03,0x555555,x,.06,z,14)); for(let k=0;k<4;k++)add(pbox(.9,.02,.06,0x2a2a2a,x,.08,z-.3+k*.2)); },
    $(add,x,z){ add(pbox(2.4,.05,2.4,0xffd23f,x,.02,z,0,glow(0xffd23f,.4))); add(pbox(.6,.04,.6,0xffd23f,x,.06,z,0,glow(0xffd23f,.8))); } }),
  outside(add,g){ const D=cityData(); if(D){ for(const [x,z,w,d] of D.obst)addO(x,z,w,d,'wall',9); }
    /* areeni piir: koonused + peenike joon */
    for(let i=0;i<4;i++){ const n=Math.ceil(ARENA*2/6); for(let k=0;k<=n;k++){ const t=-ARENA+k*6; const [x,z]=i===0?[t,-ARENA]:i===1?[t,ARENA]:i===2?[-ARENA,t]:[ARENA,t]; if(blockedMove(x,z,.3))continue; if(GLTF.c_cone)add(gp('c_cone',x,z,rand(0,6),.9)); else add(pcone(.22,.55,0xff7020,x,.27,z,8)); } }
    add(pbox(ARENA*2,.02,.12,0xff7020,0,.01,-ARENA)); add(pbox(ARENA*2,.02,.12,0xff7020,0,.01,ARENA)); add(pbox(.12,.02,ARENA*2,0xff7020,-ARENA,.01,0)); add(pbox(.12,.02,ARENA*2,0xff7020,ARENA,.01,0));
    /* paar autot ja pinki vabadel ruutudel */
    if(GLTF.c_car){ let n=0; for(let tries=0;tries<200&&n<4;tries++){ const c=Math.floor(rand(1,MAPW-1)), r=Math.floor(rand(1,MAPH-1)); if(MAP[r][c]!=='.')continue; const x=tileX(c), z=tileZ(r); if(Math.hypot(x,z)<14)continue; const ry=ROT4(); const along=Math.abs(Math.sin(ry))>.5; if(blockedMove(x,z,2.6))continue; addO(x,z,along?2.2:4.2,along?4.2:2.2,'stone',1.8); add(gp(pick(['c_car','c_taxi','c_van','c_police']),x,z,ry)); n++; } } },
  foes:{ },
};
for(const k in CITY){ const D=CITY[k]; if(D.name){ PRESETS[D.name]=D.map; PRESET_THEME[D.name]='tallinn'; } }
/* ================= PIRAADISAAR – anime-stiilis troopiline saar ================= */""")
open(p,'w').write(s); print('themes OK')

# build: CITY andmed src/city_*.json → const CITY={...} enne themes.js
p='/home/claude/moll/build/build.mjs'; s=open(p).read()
one("const src = src0.replace('/*__THEMES__*/', themesJs);",
    "const cityFiles = fs.readdirSync(path.join(ROOT, 'src')).filter(f => /^city_.*\\.json$/.test(f)).sort();\nconst CITY = {}; for (const f of cityFiles) { const d = JSON.parse(fs.readFileSync(path.join(ROOT, 'src', f), 'utf8')); CITY[d.key] = d; }\nconst src = src0.replace('/*__THEMES__*/', 'const CITY=' + JSON.stringify(CITY) + ';\\n' + themesJs);")
open(p,'w').write(s); print('build OK')
