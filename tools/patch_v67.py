# python3 tools/patch_v67.py <index.html (v66-ga)>   – muudab faili kohapeal
# v67 sujuvus: stiiliareenide maastik ühendatakse suuremate ruutude kaupa (mergeStatic opts.chunk),
# ja vähese geomeetriaga materjal jääb kogu areeni peale üheks tükiks (opts.small) – joonistuskäsk maksab rohkem kui paar tuhat kolmnurka.
import sys
f=sys.argv[1]; s=open(f,encoding='utf8').read()
PAIRS=[
 ("    const CH=window.MOLL_CHUNK||12, wp=o.getWorldPosition(V3());",
  "    const CH=window.MOLL_CHUNK||(opts&&opts.chunk)||12, wp=o.getWorldPosition(V3());"),
 ("geos:[]}); byMat.get(mk).geos.push(geo); }); }\n",
  "geos:[],tk}); byMat.get(mk).geos.push(geo); triTk.set(tk,(triTk.get(tk)||0)+geo.index.count/3); }); }\n"
  "  const SMALL=window.MOLL_SMALL!==undefined?window.MOLL_SMALL:(opts&&opts.small)||0;\n"
  "  if(SMALL){ const all=[...byMat], one=new Map(); byMat.clear();   // järjekord peab jääma samaks (materjalide loomise järjekord määrab, kumb kahest peaaegu samal tasapinnal olevast pinnast peale jääb)\n"
  "    for(const [mk,v] of all){ if(triTk.get(v.tk)>=SMALL){ byMat.set(mk,v); continue; } const t=one.get(v.tk); if(t)t.geos.push(...v.geos); else { one.set(v.tk,v); byMat.set(v.tk+'@all',v); } } }\n"),
 ("  const byMat=new Map(); const texMats={};",
  "  const byMat=new Map(); const texMats={}; const triTk=new Map();"),
]
for i,(a,b) in enumerate(PAIRS):
    if s.count(a)!=1: raise SystemExit('ANKUR v67 #%d: %r'%(i,a[:60]))
    s=s.replace(a,b)
open(f,'w',encoding='utf8').write(s); print('patch v67 OK',len(s))
