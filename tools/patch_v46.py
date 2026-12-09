"""v46: Blenderi mudelid linna, farmi ja kosmose stiilis (c_*, f_*, s_*)."""
p='/home/claude/moll/src/themes.js'; s=open(p).read()
def one(a,b):
    global s; assert s.count(a)==1, ('EI LEIDNUD: '+a[:90]+' ... count='+str(s.count(a))); s=s.replace(a,b)

# ======================= LINN =======================
one("  wall(add,x,z,sides,r,c,g){ const hgt=4+Math.floor(_h2(r*3,c*5)*3)*1.5; const key=pick(['brick','brickDark','concrete','plaster']); const ck=key;\n    add(tbox(TILE,hgt,TILE,ck,x,hgt/2,z));",
    "  wall(add,x,z,sides,r,c,g){ const useF=!!GLTF.c_facade; const hgt=useF?6.2:4+Math.floor(_h2(r*3,c*5)*3)*1.5; const key=pick(['brick','brickDark','concrete','plaster']); const ck=key;\n    add(tbox(useF?TILE-.5:TILE,hgt,useF?TILE-.5:TILE,ck,x,hgt/2,z));")
one("    sides.forEach(([dc,dr,rot])=>{ const rows=Math.floor(hgt/1.6);",
    "    if(useF){ sides.forEach(([dc,dr])=>add(gp(_h2(c*7+dc,r*11+dr)<.62?'c_facade':'c_facade2',x+dc*(TILE/2-.3),z+dr*(TILE/2-.3),Math.atan2(dc,dr)))); return; }\n    sides.forEach(([dc,dr,rot])=>{ const rows=Math.floor(hgt/1.6);")
# koonused põrandal
one("    if(v>.55&&v<.62){ const cone=pcone(.22,.55,0xff7020,x+rand(-1.2,1.2),.27,z+rand(-1.2,1.2),8); add(cone); add(pbox(.5,.06,.5,0xff7020,cone.position.x,.03,cone.position.z)); } },",
    "    if(v>.55&&v<.62){ if(GLTF.c_cone){ add(gp('c_cone',x+rand(-1.2,1.2),z+rand(-1.2,1.2),rand(0,6),.85)); if(v>.585)add(gp('c_cone',x+rand(-1.2,1.2),z+rand(-1.2,1.2),rand(0,6),.85)); } else { const cone=pcone(.22,.55,0xff7020,x+rand(-1.2,1.2),.27,z+rand(-1.2,1.2),8); add(cone); add(pbox(.5,.06,.5,0xff7020,cone.position.x,.03,cone.position.z)); } } },")
one("    P(add,x,z,g){ addO(x,z,.9,.9,'stone',5); add(pcyl(.16,.22,5,tmat('metalDark'),x,2.5,z,8));",
    "    P(add,x,z,g){ if(GLTF.c_lamp){ addO(x,z,.9,.9,'stone',5); const ry=ROT4(); add(gp('c_lamp',x,z,ry)); if(LANTERNS.length<4){ const L=new THREE.PointLight(0xffe8b0,1.6,13,1.4); L.position.set(x+Math.cos(ry)*1.0,4.7,z-Math.sin(ry)*1.0); g.add(L); LANTERNS.push({L,base:1.6,seed:Math.random()*10}); } return; }\n      addO(x,z,.9,.9,'stone',5); add(pcyl(.16,.22,5,tmat('metalDark'),x,2.5,z,8));")
one("    B(add,x,z,g){ if(Math.random()<.5){ const m=new THREE.Group(); m.add(pcyl(.5,.5,1.5,0xd82a2a,0,.75,0,12));",
    "    B(add,x,z,g){ if(GLTF.c_gascan){ if(Math.random()<.5)themeExplosive(g,gp('c_gascan',0,0),x,z,2.1); else themeBreakable(g,gp('c_dumpster',0,0),x,z,ROT4(),2,0x3f8f4f,2.2,1.6); return; }\n      if(Math.random()<.5){ const m=new THREE.Group(); m.add(pcyl(.5,.5,1.5,0xd82a2a,0,.75,0,12));")
one("    R(add,x,z){ addO(x,z,3.6,2.0,'stone',1.6); const col=pick([0xd84a3a,0x3a6ad8,0xe8e8e8,0xf0c020,0x2a2a30]);",
    "    R(add,x,z){ if(GLTF.c_car){ const ry=ROT4(); const along=Math.abs(Math.sin(ry))>.5; addO(x,z,along?2.0:3.8,along?3.8:2.0,'stone',1.7); add(gp('c_car',x,z,ry)); return; }\n      addO(x,z,3.6,2.0,'stone',1.6); const col=pick([0xd84a3a,0x3a6ad8,0xe8e8e8,0xf0c020,0x2a2a30]);")
one("    T(add,x,z){ addO(x,z,1.4,1.4,'stone',5); add(tbox(1.7,.6,1.7,'concrete',x,.3,z));",
    "    T(add,x,z){ if(GLTF.c_tree){ addO(x,z,1.4,1.4,'stone',5); add(gp('c_tree',x,z,rand(0,6.28),rand(.9,1.1))); return; } addO(x,z,1.4,1.4,'stone',5); add(tbox(1.7,.6,1.7,'concrete',x,.3,z));")
one("    C(add,x,z){ addO(x,z,2.4,1.0,'low',1.1); const m=grp(x,z,ROT4()); for(let i=0;i<3;i++)m.add(tbox(2.2,.06,.14,'planks',0,.56,-.2+i*.2));",
    "    C(add,x,z){ if(GLTF.c_bench){ const ry=pick([0,Math.PI]); addO(x,z,2.4,1.2,'low',1.1); add(gp('c_bench',x,z,ry)); add(gp('c_bin',x+1.6,z+(ry?-.2:.2),rand(0,6),.95)); return; } addO(x,z,2.4,1.0,'low',1.1); const m=grp(x,z,ROT4()); for(let i=0;i<3;i++)m.add(tbox(2.2,.06,.14,'planks',0,.56,-.2+i*.2));")
one("    '+'(add,x,z){ addO(x,z,.7,.7,'stone',1.2); add(pcyl(.2,.26,.9,0xd82a2a,x,.45,z,8));",
    "    '+'(add,x,z){ if(GLTF.c_hydrant){ if(_h2(Math.round(x*3),Math.round(z*3))<.6){ addO(x,z,.8,.8,'stone',1.5); add(gp('c_hydrant',x,z,ROT4())); } else { addO(x,z,2.0,1.6,'stone',2.4); add(gp('c_kiosk',x,z,ROT4())); } return; } addO(x,z,.7,.7,'stone',1.2); add(pcyl(.2,.26,.9,0xd82a2a,x,.45,z,8));")
one("    L(add,x,z,g){ const m=new THREE.Group(); m.add(pcyl(.1,.12,3,tmat('metalDark'),x,1.5,z,7)); m.add(pbox(1.3,.8,.16,0x1a1a22,x,3.1,z));",
    "    L(add,x,z,g){ if(GLTF.c_neon){ themeLantern(g,add,x,z,gp('c_neon',x,z,ROT4()),0xff4fa3,4.15,0xff4fa3); return; } const m=new THREE.Group(); m.add(pcyl(.1,.12,3,tmat('metalDark'),x,1.5,z,7)); m.add(pbox(1.3,.8,.16,0x1a1a22,x,3.1,z));")
one("    E(add,x,z){ tileFloor(add,x,z,'sidewalk'); add(pbox(2.4,.5,.4,tmat('concrete'),x,.25,z-1.2));",
    "    E(add,x,z){ if(GLTF.c_subway){ tileFloor(add,x,z,'sidewalk'); add(gp('c_subway',x,z,0)); return; } tileFloor(add,x,z,'sidewalk'); add(pbox(2.4,.5,.4,tmat('concrete'),x,.25,z-1.2));")
# outside: pilvelõhkujad, reklaamtahvlid
one("    for(let i=0;i<6;i++){ const a=rand(0,6.28), R=ARENA+rand(5,9); const bb=pbox(4,2.2,.2,pick([0xff4fa3,0x40e0ff,0xffd23f]),Math.cos(a)*R,rand(9,16),Math.sin(a)*R,-a,glow(0xff4fa3,.5)); add(bb); }   // reklaamtahvlid",
    "    if(GLTF.c_skyscraper){ for(let i=0;i<9;i++){ const a=i/9*Math.PI*2+rand(-.2,.2), R=ARENA+rand(34,60); add(gp('c_skyscraper',Math.cos(a)*R,Math.sin(a)*R,rand(0,6.28),rand(.55,1.0),-.5)); } }\n    if(GLTF.c_billboard){ for(let i=0;i<5;i++){ const a=i/5*Math.PI*2+rand(-.3,.3), R=ARENA+rand(5,8); const px=Math.cos(a)*R, pz=Math.sin(a)*R; add(gp('c_billboard',px,pz,Math.atan2(-px,-pz),1.0,rand(2,7))); } for(let i=0;i<5;i++){ const a=rand(0,6.28), R=ARENA+rand(4.5,7.5); add(gp(pick(['c_kiosk','c_lamp','c_dumpster','c_bin','c_car']),Math.cos(a)*R,Math.sin(a)*R,rand(0,6.28))); } }\n    else for(let i=0;i<6;i++){ const a=rand(0,6.28), R=ARENA+rand(5,9); const bb=pbox(4,2.2,.2,pick([0xff4fa3,0x40e0ff,0xffd23f]),Math.cos(a)*R,rand(9,16),Math.sin(a)*R,-a,glow(0xff4fa3,.5)); add(bb); }   // reklaamtahvlid")

# ======================= FARM =======================
one("  wall(add,x,z,sides,r,c){ const v=_h2(r*5,c*3);\n    if(v<.4){ for(let j=0;j<2;j++)for(let i=0;i<2;i++){",
    "  wall(add,x,z,sides,r,c){ const v=_h2(r*5,c*3);\n    if(v<.4&&GLTF.f_haystack){ const along=sides.some(([dc])=>dc!==0)?Math.PI/2:0; add(tbox(2.4,3.8,2.4,'hay',x,1.9,z)); add(gp('f_haystack',x,z,along)); if(sides.some(([dc])=>dc!==0)&&sides.some(([,dr])=>dr!==0))add(gp('f_haystack',x,z,along+Math.PI/2)); }\n    else if(v<.7&&GLTF.f_barnwall){ add(tbox(TILE-.5,4,TILE-.5,'barnRed',x,2,z)); add(tbox(TILE+.4,.35,TILE+.4,'roofTiles',x,4.15,z)); add(pbox(TILE+.5,.12,TILE+.5,0x5a3a2a,x,3.95,z)); sides.forEach(([dc,dr])=>add(gp('f_barnwall',x+dc*(TILE/2-.3),z+dr*(TILE/2-.3),Math.atan2(dc,dr)))); if(_h2(c*11,r*13)<.3)add(gp('f_haybale',x+rand(-.6,.6),z+rand(-.6,.6),rand(0,6),.7,4.3)); }\n    else if(v<.4){ for(let j=0;j<2;j++)for(let i=0;i<2;i++){")
one("    P(add,x,z){ addO(x,z,.8,.8,'stone',5); add(tcyl(.16,.22,4.5,'bark',x,2.25,z,7)); add(tbox(.9,.9,.8,'planks',x,4.6,z));",
    "    P(add,x,z){ if(GLTF.f_birdhouse){ addO(x,z,.8,.8,'stone',5); add(gp('f_birdhouse',x,z,ROT4())); return; } addO(x,z,.8,.8,'stone',5); add(tcyl(.16,.22,4.5,'bark',x,2.25,z,7)); add(tbox(.9,.9,.8,'planks',x,4.6,z));")
one("    B(add,x,z,g){ if(Math.random()<.5){ const m=new THREE.Group(); m.add(pbox(.9,1.1,.6,0xd82a2a,0,.55,0));",
    "    B(add,x,z,g){ if(GLTF.f_gascan){ if(Math.random()<.5)themeExplosive(g,gp('f_gascan',0,0),x,z,1.7); else themeBreakable(g,gp('f_haybale',0,0),x,z,ROT4(),2,0xe0c060,2.0,1.7); return; }\n      if(Math.random()<.5){ const m=new THREE.Group(); m.add(pbox(.9,1.1,.6,0xd82a2a,0,.55,0));")
one("    R(add,x,z){ addO(x,z,3.6,2.4,'stone',2.4); const m=grp(x,z,ROT4()); m.add(pbox(2.2,1.2,1.5,0xd8402a,0,1.3,0));",
    "    R(add,x,z){ if(GLTF.f_tractor){ const ry=ROT4(); const along=Math.abs(Math.sin(ry))>.5; addO(x,z,along?2.4:3.6,along?3.6:2.4,'stone',2.4); add(gp('f_tractor',x,z,ry)); return; }\n      addO(x,z,3.6,2.4,'stone',2.4); const m=grp(x,z,ROT4()); m.add(pbox(2.2,1.2,1.5,0xd8402a,0,1.3,0));")
one("    T(add,x,z){ addO(x,z,1.3,1.3,'stone',5); add(tcyl(.22,.34,2.4,'bark',x,1.2,z,7));",
    "    T(add,x,z){ if(GLTF.f_tree){ addO(x,z,1.3,1.3,'stone',5); add(gp('f_tree',x,z,rand(0,6.28),rand(.85,1.05))); return; } addO(x,z,1.3,1.3,'stone',5); add(tcyl(.22,.34,2.4,'bark',x,1.2,z,7));")
one("    C(add,x,z){ addO(x,z,2.4,1.2,'low',1.0); const m=grp(x,z,ROT4()); m.add(tbox(2.3,.7,1.0,'planks',0,.35,0));",
    "    C(add,x,z){ if(GLTF.f_trough){ addO(x,z,3.2,1.2,'low',1.2); add(gp('f_trough',x,z,pick([0,Math.PI]))); add(gp('f_pumpkin',x+1.9,z+.9,rand(0,6),.55)); return; } addO(x,z,2.4,1.2,'low',1.0); const m=grp(x,z,ROT4()); m.add(tbox(2.3,.7,1.0,'planks',0,.35,0));")
one("    '+'(add,x,z){ addO(x,z,.6,.6,'stone',3); add(tcyl(.08,.1,2.6,'bark',x,1.3,z,6)); add(pbox(1.8,.1,.1,0x6a4a2a,x,2.0,z));",
    "    '+'(add,x,z){ if(GLTF.f_scarecrow){ addO(x,z,.7,.7,'stone',3); add(gp('f_scarecrow',x,z,ROT4())); return; } addO(x,z,.6,.6,'stone',3); add(tcyl(.08,.1,2.6,'bark',x,1.3,z,6)); add(pbox(1.8,.1,.1,0x6a4a2a,x,2.0,z));")
one("    L(add,x,z,g){ const m=new THREE.Group(); m.add(tcyl(.08,.1,2.6,'bark',x,1.3,z,6)); m.add(pbox(.4,.06,.3,0x2a2a2a,x,2.55,z));",
    "    L(add,x,z,g){ if(GLTF.f_lamp){ themeLantern(g,add,x,z,gp('f_lamp',x,z,ROT4()),0xffc060,3.1,0xffc36a); return; } const m=new THREE.Group(); m.add(tcyl(.08,.1,2.6,'bark',x,1.3,z,6)); m.add(pbox(.4,.06,.3,0x2a2a2a,x,2.55,z));")
one("    $(add,x,z){ addO(x,z,1.6,1.6,'stone',1.2); add(tcyl(.9,.95,1.0,'cobble',x,.5,z,10));",
    "    $(add,x,z){ if(GLTF.f_well){ addO(x,z,1.6,1.6,'stone',1.2); add(gp('f_well',x,z,ROT4())); return; } addO(x,z,1.6,1.6,'stone',1.2); add(tcyl(.9,.95,1.0,'cobble',x,.5,z,10));")
one("    '~'(add,x,z){ addO(x,z,TILE,TILE,'bush',1); for(let i=0;i<8;i++){ const cx=x+rand(-1.5,1.5), cz=z+rand(-1.5,1.5); add(pbox(.14,2.2,.14,0x6fa030,cx,1.1,cz));",
    "    '~'(add,x,z){ if(GLTF.f_corn){ addO(x,z,TILE,TILE,'bush',1); add(gp('f_corn',x,z,rand(0,6.28),rand(.85,1.0))); return; } addO(x,z,TILE,TILE,'bush',1); for(let i=0;i<8;i++){ const cx=x+rand(-1.5,1.5), cz=z+rand(-1.5,1.5); add(pbox(.14,2.2,.14,0x6fa030,cx,1.1,cz));")
one("    '-'(add,x,z){ addO(x,z,4,.6,'low',1.1); for(let i=0;i<2;i++)add(tbox(3.8,.14,.1,'planks',x,.5+i*.45,z));",
    "    '-'(add,x,z){ if(GLTF.f_fence){ addO(x,z,4,.6,'low',1.1); add(gp('f_fence',x,z,0)); return; } addO(x,z,4,.6,'low',1.1); for(let i=0;i<2;i++)add(tbox(3.8,.14,.1,'planks',x,.5+i*.45,z));")
one("    '|'(add,x,z){ addO(x,z,.6,4,'low',1.1); for(let i=0;i<2;i++)add(tbox(.1,.14,3.8,'planks',x,.5+i*.45,z));",
    "    '|'(add,x,z){ if(GLTF.f_fence){ addO(x,z,.6,4,'low',1.1); add(gp('f_fence',x,z,Math.PI/2)); return; } addO(x,z,.6,4,'low',1.1); for(let i=0;i<2;i++)add(tbox(.1,.14,3.8,'planks',x,.5+i*.45,z));")
# põranda kõrvitsad
one("if(v>.8&&v<.84)add(psph(.3,0xe87020,x+rand(-1,1),.25,z+rand(-1,1),8)); },",
    "if(v>.8&&v<.84){ if(GLTF.f_pumpkin)add(gp('f_pumpkin',x+rand(-1,1),z+rand(-1,1),rand(0,6),rand(.4,.6))); else add(psph(.3,0xe87020,x+rand(-1,1),.25,z+rand(-1,1),8)); } if(v>.2&&v<.215&&GLTF.f_wheelbarrow)add(gp('f_wheelbarrow',x+rand(-.8,.8),z+rand(-.8,.8),rand(0,6),.9)); },")
# outside: laut, silo, tuulik, puud, aed
one("    const bx=-ARENA-12, bz=-ARENA-6; add(tbox(9,6,7,'barnRed',bx,3,bz));",
    "    const bx=-ARENA-12, bz=-ARENA-6; if(GLTF.f_barn){ add(gp('f_barn',bx,bz,Math.atan2(-bx,-bz),1.1)); add(gp('f_tractor',bx+7,bz+5,rand(0,6.28))); for(let k=0;k<5;k++)add(gp('f_haybale',bx-8+rand(-2,2),bz+3+k*2,rand(0,6.28))); } else { add(tbox(9,6,7,'barnRed',bx,3,bz));")
one("add(pbox(.3,4,.3,0x5a3a2a,bx+4.6,2,bz+3.6));\n    add(tcyl(2.2,2.2,10,'metal',ARENA+10,5,-ARENA-4,12));",
    "add(pbox(.3,4,.3,0x5a3a2a,bx+4.6,2,bz+3.6)); }\n    if(GLTF.f_silo){ add(gp('f_silo',ARENA+10,-ARENA-4,0,1.0)); add(gp('f_silo',ARENA+15.5,-ARENA-6,0,.85)); } else { add(tcyl(2.2,2.2,10,'metal',ARENA+10,5,-ARENA-4,12));")
one("for(let k=0;k<5;k++)add(pcyl(2.25,2.25,.14,0x8a8f9c,ARENA+10,1+k*2,-ARENA-4,12));\n    const mill=new THREE.Group();",
    "for(let k=0;k<5;k++)add(pcyl(2.25,2.25,.14,0x8a8f9c,ARENA+10,1+k*2,-ARENA-4,12)); }\n    if(GLTF.f_windmill){ const mx=ARENA+8, mz=ARENA+12, th=Math.atan2(-mx,-mz); add(gp('f_windmill',mx,mz,th)); const sails=gp('f_sails',mx+Math.sin(th)*2.05,mz+Math.cos(th)*2.05,th,1.0,8.6); sails.name='dyn'; g.add(sails); THEME_ANIM.push({m:sails,rz:.8}); }\n    else { const mill=new THREE.Group();")
one("bl.name='dyn'; mill.add(bl); g.add(mill); THEME_ANIM.push({m:bl,rz:.9});\n    for(let i=0;i<40;i++){ const a=i/40*Math.PI*2, R=ARENA+5; add(tcyl(.09,.11,1.2,'bark',Math.cos(a)*R,.6,Math.sin(a)*R,5)); }",
    "bl.name='dyn'; mill.add(bl); g.add(mill); THEME_ANIM.push({m:bl,rz:.9}); }\n    if(GLTF.f_fence){ const R=ARENA+5, n=Math.ceil((R*2)/3.9); for(let i=0;i<n;i++){ const t=-R+1.95+i*3.9; add(gp('f_fence',t,R,0)); add(gp('f_fence',t,-R,0)); add(gp('f_fence',R,t,Math.PI/2)); add(gp('f_fence',-R,t,Math.PI/2)); } }\n    else for(let i=0;i<40;i++){ const a=i/40*Math.PI*2, R=ARENA+5; add(tcyl(.09,.11,1.2,'bark',Math.cos(a)*R,.6,Math.sin(a)*R,5)); }")
one("    for(let i=0;i<7;i++){ const a=rand(0,6.28), R=ARENA+rand(7,20); add(tcyl(.25,.35,3,'bark',Math.cos(a)*R,1.5,Math.sin(a)*R,7)); add(tsph(1.8,'leaves',Math.cos(a)*R,4,Math.sin(a)*R,9)); }",
    "    for(let i=0;i<9;i++){ const a=rand(0,6.28), R=ARENA+rand(7,22); if(GLTF.f_tree){ add(gp('f_tree',Math.cos(a)*R,Math.sin(a)*R,rand(0,6.28),rand(1.0,1.5))); continue; } add(tcyl(.25,.35,3,'bark',Math.cos(a)*R,1.5,Math.sin(a)*R,7)); add(tsph(1.8,'leaves',Math.cos(a)*R,4,Math.sin(a)*R,9)); }\n    if(GLTF.f_scarecrow){ for(let i=0;i<3;i++){ const a=rand(0,6.28), R=ARENA+rand(8,16); add(gp('f_scarecrow',Math.cos(a)*R,Math.sin(a)*R,rand(0,6.28))); add(gp('f_corn',Math.cos(a)*R+rand(-3,3),Math.sin(a)*R+rand(-3,3),rand(0,6.28),1.1)); } }")

# ======================= KOSMOS =======================
one("  wall(add,x,z,sides,r,c){ add(tbox(TILE,4,TILE,'metal',x,2,z)); add(tbox(TILE+.3,.35,TILE+.3,'metalDark',x,4.1,z));",
    "  wall(add,x,z,sides,r,c){ const useW=!!GLTF.s_wall; add(tbox(useW?TILE-.5:TILE,4,useW?TILE-.5:TILE,'metal',x,2,z)); add(tbox(TILE+.3,.35,TILE+.3,'metalDark',x,4.1,z));")
one("    sides.forEach(([dc,dr])=>{ faceBox(add,x,z,dc,dr,3.6,.16,.1,0x40e0ff,2.6,0,glow(0x40e0ff,1)); faceBox(add,x,z,dc,dr,3.2,1.4,.12,tmat('metalDark'),1.0,0);",
    "    if(useW){ sides.forEach(([dc,dr])=>{ add(gp('s_wall',x+dc*(TILE/2-.3),z+dr*(TILE/2-.3),Math.atan2(dc,dr))); if(_h2(c*5+dc,r*9+dr)<.22){ const px=x+dc*(TILE/2+.55), pz=z+dr*(TILE/2+.55); addO(px,pz,dc?1.0:1.7,dc?1.7:1.0,'low',1.2); add(gp('s_console',px,pz,Math.atan2(dc,dr))); } }); return; }\n    sides.forEach(([dc,dr])=>{ faceBox(add,x,z,dc,dr,3.6,.16,.1,0x40e0ff,2.6,0,glow(0x40e0ff,1)); faceBox(add,x,z,dc,dr,3.2,1.4,.12,tmat('metalDark'),1.0,0);")
one("    P(add,x,z,g){ addO(x,z,1.2,1.2,'stone',5); add(tcyl(.62,.72,4.2,'metal',x,2.1,z,8));",
    "    P(add,x,z,g){ if(GLTF.s_pillar){ addO(x,z,1.4,1.4,'stone',5); add(gp('s_pillar',x,z,ROT4())); if(LANTERNS.length<4){ const L=new THREE.PointLight(0x40e0ff,1.5,12,1.5); L.position.set(x,2.5,z); g.add(L); LANTERNS.push({L,base:1.5,seed:Math.random()*10}); } return; }\n      addO(x,z,1.2,1.2,'stone',5); add(tcyl(.62,.72,4.2,'metal',x,2.1,z,8));")
one("    B(add,x,z,g){ if(Math.random()<.5){ const m=new THREE.Group(); m.add(tcyl(.5,.5,1.4,'metal',0,.7,0,8));",
    "    B(add,x,z,g){ if(GLTF.s_cell){ if(Math.random()<.5)themeExplosive(g,gp('s_cell',0,0),x,z,1.95); else themeBreakable(g,gp('s_crate',0,0),x,z,ROT4(),2,0xe8e8e8,1.8,1.8); return; }\n      if(Math.random()<.5){ const m=new THREE.Group(); m.add(tcyl(.5,.5,1.4,'metal',0,.7,0,8));")
one("    R(add,x,z){ addO(x,z,3.0,2.6,'stone',2.4); const a=tsph(1.5,'rock',x,1.0,z,8);",
    "    R(add,x,z){ if(GLTF.s_asteroid){ addO(x,z,3.0,2.4,'stone',2.4); add(gp('s_asteroid',x,z,rand(0,6.28),rand(.85,1.1))); for(let i=0;i<3;i++)add(psph(.12,0xa040ff,x+rand(-1,1),1.9+rand(-.3,.3),z+rand(-.6,.6),5,glow(0xa040ff,1.2))); return; } addO(x,z,3.0,2.6,'stone',2.4); const a=tsph(1.5,'rock',x,1.0,z,8);")
one("    T(add,x,z){ addO(x,z,1.0,1.0,'stone',6); add(tcyl(.12,.32,6,'metal',x,3,z,6));",
    "    T(add,x,z){ if(GLTF.s_antenna){ addO(x,z,1.0,1.0,'stone',6); add(gp('s_antenna',x,z,rand(0,6.28))); return; } addO(x,z,1.0,1.0,'stone',6); add(tcyl(.12,.32,6,'metal',x,3,z,6));")
one("    C(add,x,z){ addO(x,z,2.6,1.2,'low',1.2); const m=grp(x,z,ROT4()); m.add(tbox(2.4,.5,1.0,'metalDark',0,.25,0));",
    "    C(add,x,z){ if(GLTF.s_pod){ addO(x,z,2.8,1.4,'low',1.4); add(gp('s_pod',x,z,pick([0,Math.PI]))); return; } addO(x,z,2.6,1.2,'low',1.2); const m=grp(x,z,ROT4()); m.add(tbox(2.4,.5,1.0,'metalDark',0,.25,0));")
one("    '+'(add,x,z){ addO(x,z,.9,.9,'stone',1.4); const a=tsph(.6,'rock',x,.5,z,6);",
    "    '+'(add,x,z){ if(GLTF.s_asteroid){ if(_h2(Math.round(x*3),Math.round(z*3))<.5){ addO(x,z,1.4,1.2,'stone',1.4); add(gp('s_asteroid',x,z,rand(0,6.28),.42)); } else { addO(x,z,1.6,1.0,'low',1.6); add(gp('s_console',x,z,ROT4())); } return; } addO(x,z,.9,.9,'stone',1.4); const a=tsph(.6,'rock',x,.5,z,6);")
one("    L(add,x,z,g){ const m=new THREE.Group(); m.add(tcyl(.1,.14,3,'metal',x,1.5,z,6)); m.add(pcyl(.3,.3,.15,0x262c3a,x,3.0,z,8));",
    "    L(add,x,z,g){ if(GLTF.s_lamp){ themeLantern(g,add,x,z,gp('s_lamp',x,z,ROT4()),0x9fe0ff,3.55,0x9fe0ff); return; } const m=new THREE.Group(); m.add(tcyl(.1,.14,3,'metal',x,1.5,z,6)); m.add(pcyl(.3,.3,.15,0x262c3a,x,3.0,z,8));")
one("    $(add,x,z){ add(tcyl(1.3,1.4,.15,'metalDark',x,.07,z,8)); add(pcyl(1.0,1.0,.08,0xa040ff,x,.18,z,8,glow(0xa040ff,1.2)));",
    "    $(add,x,z){ if(GLTF.s_teleporter){ add(gp('s_teleporter',x,z,0,.8)); return; } add(tcyl(1.3,1.4,.15,'metalDark',x,.07,z,8)); add(pcyl(1.0,1.0,.08,0xa040ff,x,.18,z,8,glow(0xa040ff,1.2)));")
one("    '~'(add,x,z){ addO(x,z,TILE,TILE,'bush',1); add(tbox(3.4,.3,3.4,'metalDark',x,.15,z)); add(tbox(3.0,.08,3.0,'dirt',x,.32,z));",
    "    '~'(add,x,z){ if(GLTF.s_plant){ addO(x,z,TILE,TILE,'bush',1); add(gp('s_plant',x,z,ROT4())); return; } addO(x,z,TILE,TILE,'bush',1); add(tbox(3.4,.3,3.4,'metalDark',x,.15,z)); add(tbox(3.0,.08,3.0,'dirt',x,.32,z));")
one("    E(add,x,z){ tileFloor(add,x,z,'metalDark'); add(tbox(.5,3.4,3.4,'metal',x-1.7,1.7,z));",
    "    E(add,x,z){ if(GLTF.s_airlock){ tileFloor(add,x,z,'metalDark'); add(gp('s_airlock',x,z-1.3,0)); return; } tileFloor(add,x,z,'metalDark'); add(tbox(.5,3.4,3.4,'metal',x-1.7,1.7,z));")
one("    '-'(add,x,z){ addO(x,z,4,.6,'low',1.1); add(tbox(3.6,.3,.4,'metalDark',x,.15,z));",
    "    '-'(add,x,z){ if(GLTF.s_barrier){ addO(x,z,4,.6,'low',1.1); add(gp('s_barrier',x,z,0)); return; } addO(x,z,4,.6,'low',1.1); add(tbox(3.6,.3,.4,'metalDark',x,.15,z));")
one("    '|'(add,x,z){ addO(x,z,.6,4,'low',1.1); add(tbox(.4,.3,3.6,'metalDark',x,.15,z));",
    "    '|'(add,x,z){ if(GLTF.s_barrier){ addO(x,z,.6,4,'low',1.1); add(gp('s_barrier',x,z,Math.PI/2)); return; } addO(x,z,.6,4,'low',1.1); add(tbox(.4,.3,3.6,'metalDark',x,.15,z));")
# outside
one("    for(let i=0;i<14;i++){ const a=rand(0,6.28), R=ARENA+rand(12,40); const r=tsph(rand(.8,2.6),'rock',Math.cos(a)*R,rand(2,18),Math.sin(a)*R,6); r.scale.set(rand(.7,1.3),rand(.6,1),rand(.8,1.4)); r.name='dyn'; g.add(r); THEME_ANIM.push({m:r,rx:rand(.1,.4),ry:rand(.1,.4),bob:rand(.3,.8),y0:r.position.y}); }",
    "    for(let i=0;i<14;i++){ const a=rand(0,6.28), R=ARENA+rand(12,40); let r; if(GLTF.s_asteroid){ r=gp('s_asteroid',Math.cos(a)*R,Math.sin(a)*R,rand(0,6.28),rand(.4,1.4),rand(2,18)); } else { r=tsph(rand(.8,2.6),'rock',Math.cos(a)*R,rand(2,18),Math.sin(a)*R,6); r.scale.set(rand(.7,1.3),rand(.6,1),rand(.8,1.4)); } r.name='dyn'; g.add(r); THEME_ANIM.push({m:r,rx:rand(.1,.4),ry:rand(.1,.4),bob:rand(.3,.8),y0:r.position.y}); }")
one("    for(let i=0;i<12;i++){ const a=i/12*Math.PI*2, R=ARENA+3; const h=rand(5,9); add(tbox(1.2,h,1.2,'metalDark',Math.cos(a)*R,h/2-.5,Math.sin(a)*R)); add(pbox(1.3,.1,1.3,0x40e0ff,Math.cos(a)*R,h-.4,Math.sin(a)*R,0,glow(0x40e0ff,.9))); }",
    "    for(let i=0;i<12;i++){ const a=i/12*Math.PI*2, R=ARENA+3; if(GLTF.s_pillar){ add(gp('s_pillar',Math.cos(a)*R,Math.sin(a)*R,a,rand(1.1,1.8))); continue; } const h=rand(5,9); add(tbox(1.2,h,1.2,'metalDark',Math.cos(a)*R,h/2-.5,Math.sin(a)*R)); add(pbox(1.3,.1,1.3,0x40e0ff,Math.cos(a)*R,h-.4,Math.sin(a)*R,0,glow(0x40e0ff,.9))); }\n    if(GLTF.s_dome){ for(let i=0;i<3;i++){ const a=i/3*Math.PI*2+.9, R=ARENA+rand(15,22); const px=Math.cos(a)*R, pz=Math.sin(a)*R; add(gp('s_dome',px,pz,rand(0,6.28),rand(.9,1.4))); add(gp('s_antenna',px+rand(-5,5),pz+rand(-5,5),rand(0,6.28),rand(.8,1.3))); } }")
one("    for(let i=0;i<4;i++){ const a=i/4*Math.PI*2+.4, R=ARENA+14; const px=Math.cos(a)*R, pz=Math.sin(a)*R; add(pcyl(.2,.3,6,0x9aa3b0,px,3,pz,6)); const pan=pbox(5,.2,3,0x1a2a5a,px,6.2,pz,-a,{roughness:.2,metalness:.5}); pan.rotation.x=-.5; add(pan); }   // päikesepaneelid",
    "    for(let i=0;i<6;i++){ const a=i/6*Math.PI*2+.4, R=ARENA+rand(9,14); const px=Math.cos(a)*R, pz=Math.sin(a)*R; if(GLTF.s_solar){ add(gp('s_solar',px,pz,Math.atan2(-px,-pz),1.0)); continue; } add(pcyl(.2,.3,6,0x9aa3b0,px,3,pz,6)); const pan=pbox(5,.2,3,0x1a2a5a,px,6.2,pz,-a,{roughness:.2,metalness:.5}); pan.rotation.x=-.5; add(pan); }   // päikesepaneelid")

open(p,'w').write(s); print('OK v46 patch', len(s))
