# python3 tools/patch_v66.py <index.html (v64-ga)>   – muudab faili kohapeal
# v66: pehmemad värvid stiiliareenidel (GradeShaderi soft + tabel SOFT_LOOK; telefonis CSS-filter)
import sys
f=sys.argv[1]; s=open(f,encoding='utf8').read()
PAIRS=[
 ('const GradeShader={ uniforms:{tDiffuse:{value:null},tAO:{value:null},aoOn:{value:0},vig:{value:.42},sat:{value:1.1},exposure:{value:1.15}},',
  'const GradeShader={ uniforms:{tDiffuse:{value:null},tAO:{value:null},aoOn:{value:0},vig:{value:.42},sat:{value:1.1},exposure:{value:1.15},soft:{value:new THREE.Vector3(.15,0,0)}},'),
 ('  fragmentShader:`uniform sampler2D tDiffuse,tAO; uniform float vig,sat,exposure,aoOn; varying vec2 vUv;',
  '  fragmentShader:`uniform sampler2D tDiffuse,tAO; uniform float vig,sat,exposure,aoOn; uniform vec3 soft; varying vec2 vUv;'),
 ('      vec2 q=vUv-.5; c*=1.-vig*dot(q,q)*2.2; c=pow(c,vec3(1./2.2)); gl_FragColor=vec4(c,1.); }` };',
  '      vec2 q=vUv-.5; c*=1.-vig*dot(q,q)*2.2; c=pow(c,vec3(1./2.2));\n      // pehmemad värvid: ainult kõige erksam ots (soft.x lävi, soft.y tugevus) ja heledaim ots (soft.z) surutakse kokku\n      if(soft.y>0.||soft.z>0.){ float mx=max(c.r,max(c.g,c.b)), ch=mx-min(c.r,min(c.g,c.b)), l2=dot(c,vec3(.299,.587,.114));\n        float nch=min(ch,soft.x)+max(ch-soft.x,0.)*(1.-soft.y); c=vec3(l2)+(c-vec3(l2))*(nch/max(ch,1e-4));\n        float nl=min(l2,.72)+max(l2-.72,0.)*(1.-soft.z); c*=nl/max(l2,1e-4); }\n      gl_FragColor=vec4(c,1.); }` };\n// Areenistiili värvide pehmendus [lävi, küllastuse kokkusurumine, heleduse kokkusurumine]; krüpt jääb nagu on. window.MOLL_NOSOFT lülitab välja.\nconst SOFT_LOOK={farm:[.15,.45,.3],kosmos:[.15,.5,0],piraat:[.15,.4,.35],tallinn:[.2,.35,.4],linn:[.2,.35,.2],volur:[.2,.35,0]};'),
 ('    const sm=state.slowmo>0?Math.min(1,state.slowmo/.6):0; c.grade.uniforms.vig.value=.42+sm*.3; c.grade.uniforms.sat.value=1.1+sm*.35;',
  '    const sm=state.slowmo>0?Math.min(1,state.slowmo/.6):0; c.grade.uniforms.vig.value=.42+sm*.3; c.grade.uniforms.sat.value=1.1+sm*.35; { const T=currentTheme(), L=(!window.MOLL_NOSOFT&&T&&SOFT_LOOK[T.key])||null; c.grade.uniforms.soft.value.set(L?L[0]:.15,L?L[1]:0,L?L[2]:0); }'),
 ('    shadowPrep(); c.composer.render(); } else { shadowPrep(); renderer.render(scene,cam); } }',
  "    shadowPrep(); c.composer.render(); } else { softLite(); shadowPrep(); renderer.render(scene,cam); } }\n// Telefon ja säästurežiim (ilma järeltöötluseta): sama pehmendus ligikaudu, lõuendi CSS-filtriga\nlet softLiteKey=null; function softLite(){ const T=currentTheme(), L=(!window.MOLL_NOSOFT&&T&&SOFT_LOOK[T.key])||null, k=L?T.key:''; if(k===softLiteKey)return; softLiteKey=k;\n  renderer.domElement.style.filter=L?('saturate('+(1-L[1]*.6).toFixed(2)+')'+(L[2]?' brightness('+(1-L[2]*.2).toFixed(2)+')':'')):''; }"),
]
for i,(a,b) in enumerate(PAIRS):
    if s.count(a)!=1: raise SystemExit('ANKUR v66 #%d: %r'%(i,a[:60]))
    s=s.replace(a,b)
open(f,'w',encoding='utf8').write(s); print('patch v66 OK',len(s))
