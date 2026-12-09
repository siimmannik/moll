"""v47: farmi aia vilkumine, ilusamad autod (c_car/c_taxi/c_van), stiilipõhised vastaste nimed + kohanimed repliikides."""
import re
p='/home/claude/moll/src/themes.js'; s=open(p).read()
def one(a,b):
    global s; assert s.count(a)==1, ('EI LEIDNUD: '+a[:90]+' ... count='+str(s.count(a))); s=s.replace(a,b)

# ---- farm: vilkumine (aia vanad latid + kattuvad põllulapid + tarapostid) ----
one("} add(pbox(ARENA*2+10,.06,.06,0xd8c8a0,0,1.0,ARENA+5)); add(pbox(ARENA*2+10,.06,.06,0xd8c8a0,0,1.0,-ARENA-5)); add(pbox(.06,.06,ARENA*2+10,0xd8c8a0,ARENA+5,1.0,0)); add(pbox(.06,.06,ARENA*2+10,0xd8c8a0,-ARENA-5,1.0,0));",
    "} if(!GLTF.f_fence){ add(pbox(ARENA*2+10,.06,.06,0xd8c8a0,0,1.0,ARENA+5)); add(pbox(ARENA*2+10,.06,.06,0xd8c8a0,0,1.0,-ARENA-5)); add(pbox(.06,.06,ARENA*2+10,0xd8c8a0,ARENA+5,1.0,0)); add(pbox(.06,.06,ARENA*2+10,0xd8c8a0,-ARENA-5,1.0,0)); }")
one("const key=pick(['hay','grass','dirt']); add(tbox(w,.4,d,key,Math.cos(a)*R,-.1,Math.sin(a)*R,rand(0,6.28)));",
    "const key=pick(['hay','grass','dirt']); add(tbox(w,.4,d,key,Math.cos(a)*R,-.1+i*.012,Math.sin(a)*R,rand(0,6.28)));")
one("if(GLTF.f_fence){ const R=ARENA+5, n=Math.ceil((R*2)/3.9); for(let i=0;i<n;i++){ const t=-R+1.95+i*3.9;",
    "if(GLTF.f_fence){ const R=ARENA+5, sp=4.25, n=Math.floor((R*2-.4)/sp); for(let i=0;i<n;i++){ const t=-R+2.2+i*sp;")

# ---- linn: autod ----
one("    R(add,x,z){ if(GLTF.c_car){ const ry=ROT4(); const along=Math.abs(Math.sin(ry))>.5; addO(x,z,along?2.0:3.8,along?3.8:2.0,'stone',1.7); add(gp('c_car',x,z,ry)); return; }",
    "    R(add,x,z){ if(GLTF.c_car){ const ry=ROT4(); const along=Math.abs(Math.sin(ry))>.5; addO(x,z,along?2.2:4.2,along?4.2:2.2,'stone',1.8); const v=_h2(Math.round(x*3),Math.round(z*3)); add(gp(v<.45?'c_car':v<.75?'c_taxi':'c_van',x,z,ry)); return; }")
one("add(gp(pick(['c_kiosk','c_lamp','c_dumpster','c_bin','c_car']),Math.cos(a)*R,Math.sin(a)*R,rand(0,6.28))); } }",
    "add(gp(pick(['c_kiosk','c_lamp','c_dumpster','c_bin','c_car','c_taxi','c_van']),Math.cos(a)*R,Math.sin(a)*R,rand(0,6.28))); } }")

# ---- nimed + kohad ----
NAMES={
 'linn':("['Robo-Rein','Kruvi-Kusti','Aku-Aare','Piiks-Pille','Traat-Toivo','Diood-Diana','Mutter-Mati','Ratas-Raul','Neon-Nele','Antenn-Anu','Poldi-Priit','Kaabel-Kalev','Plekk-Peeter','Laser-Liina','Tuvi-Tõnu','Droon-Doris']","{ill:'linna',in:'linnas',nom:'Linn'}",True),
 'farm':("['Kana-Kalev','Muna-Mari','Tibu-Toivo','Sulg-Sass','Nokk-Nele','Kukk-Kusti','Põhu-Priit','Sõnnik-Sven','Kaera-Kaie','Porgand-Pille','Rohu-Rein','Sõra-Sander','Kärss-Kalle','Sarv-Sulev','Heina-Heino','Nisu-Nils']","{ill:'farmi',in:'farmis',nom:'Farm'}",True),
 'kosmos':("['Kosmo-Kalev','Rakett-Rein','Plasma-Pille','Orbiit-Ott','Meteor-Mati','Galaktika-Gerli','Ufo-Uku','Laser-Leo','Planeet-Priit','Komeet-Kaie','Antenn-Anu','Neutron-Nele','Kraater-Kusti','Vaakum-Villu','Satelliit-Sass','Tulnuk-Toomas']","{ill:'jaama',in:'jaamas',nom:'Jaam'}",True),
 'piraat':("['Kapten-Konks','Papagoi-Paul','Rumm-Rein','Kompass-Kalev','Ankur-Anu','Purje-Priit','Aarde-Aare','Meremees-Mati','Krabi-Kusti','Merevaht-Villu','Tormi-Toivo','Laine-Liina','Kuldhammas-Kalle','Piraat-Pille','Hai-Heino','Ahter-Aare']","{ill:'saarele',in:'saarel',nom:'Saar'}",False),
 'volur':("['Võlukepp-Villu','Loitsu-Liina','Nõid-Nele','Katla-Kalev','Kummitus-Kusti','Luua-Leo','Konn-Kaie','Poti-Priit','Nõiajook-Nils','Sambla-Sass','Troll-Toivo','Ämblik-Anu','Küünla-Kalle','Raamat-Rein','Maagia-Mari','Öökull-Ott']","{ill:'kooli',in:'koolis',nom:'Kool'}",False),
}
for k,(names,place,nb) in NAMES.items():
    a="THEMES.%s={ key:'%s',"%(k,k)
    one(a, a+" names:%s, place:%s, noBones:%s,"%(names,place,'true' if nb else 'false'))
open(p,'w').write(s); print('themes OK', len(s))

# ---- index.html ----
p2='/home/claude/moll/src/index.html'; s=open(p2).read()
one("const DUEL={\n  names:[","function duelNames(){ const T=(typeof currentTheme==='function')&&currentTheme(); return (T&&T.names)||DUEL.names; }\nfunction duelPool(T,event){ let pool=T[event]; const th=(typeof currentTheme==='function')&&currentTheme(); if(pool&&th&&th.noBones){ const f=pool.filter(l=>!/kont|kond|luu|krüpt|pealuu|lihas/i.test(l)); if(f.length)pool=f; } return pool; }\nfunction placeWord(f){ const th=(typeof currentTheme==='function')&&currentTheme(); const pl=(th&&th.place)||{ill:'krüpti',in:'krüptis',nom:'Krüpt'}; return pl[f]; }\nconst DUEL={\n  names:[")
one("givePersona(e,pickTrait(),pick(DUEL.names));","givePersona(e,pickTrait(),pick(duelNames()));")
one("const name=pick(DUEL.names.filter(x=>x!==state.lastName));","const name=pick(duelNames().filter(x=>x!==state.lastName));")
one("'Kes julgeb mu krüpti tulla?'","'Kes julgeb mu {p} tulla?'")
one("'Krüpt, aita oma kuningat!'","'{P}, aita oma kuningat!'")
one("'Sa oled mu krüptis liiga kaua.'","'Sa oled mu {ps} liiga kaua.'")
one("function fmt(s,e){ return s.replace(/\\{n\\}/g,(e.shortName||e.label||'')); }",
    "function fmt(s,e){ return s.replace(/\\{n\\}/g,(e.shortName||e.label||'')).replace(/\\{ps\\}/g,placeWord('in')).replace(/\\{p\\}/g,placeWord('ill')).replace(/\\{P\\}/g,placeWord('nom')); }")
one("const T=DUEL.traits[e.persona]; const pool=T[event]; if(!pool||!pool.length)return;","const T=DUEL.traits[e.persona]; const pool=duelPool(T,event); if(!pool||!pool.length)return;")
open(p2,'w').write(s); print('index OK', len(s))
