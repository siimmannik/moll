/* KEELED: tekstid on failides src/i18n/<keel>.json. TX(võti, {muutujad}) annab teksti, TXL(võti) loendi (repliigid),
   TXH(html) asendab HTML-is {{võti}} kohad. Lehe HTML-is olevad {{võti}} kohad täidab i18nDom kohe lehe avamisel. */
var I18N=/*__I18N_TABLES__*/{};
var LANG=I18N[window.MOLL_LANG]?window.MOLL_LANG:'et';
function TX(k,p){ var s=I18N[LANG][k]; if(s===undefined)s=I18N.et[k]; if(s===undefined){ console.warn('i18n: puudub võti',k); return k; }
  if(p&&typeof s==='string')s=s.replace(/\{(\w+)\}/g,function(m,n){ return n in p?p[n]:m; }); return s; }
function TXL(k){ var a=TX(k); return Array.isArray(a)?a.slice():[a]; }
function TXH(s){ return s.replace(/\{\{([\w.]+)\}\}/g,function(m,k){ return TX(k); }); }
function i18nDom(root){ var todo=[], w=document.createTreeWalker(root,NodeFilter.SHOW_TEXT), n, i, v, p, els, at=['placeholder','title','aria-label','alt'];
  while((n=w.nextNode())){ if(n.data.indexOf('{{')>=0&&!/^(SCRIPT|STYLE)$/.test(n.parentNode.nodeName))todo.push(n); }
  for(i=0;i<todo.length;i++){ n=todo[i]; v=TXH(n.data); p=n.parentNode; if(/[<&]/.test(v)&&p.childNodes.length===1)p.innerHTML=v; else n.data=v; }
  els=root.querySelectorAll('[placeholder],[title],[aria-label],[alt]');
  for(i=0;i<els.length;i++)at.forEach(function(a){ var x=els[i].getAttribute(a); if(x&&x.indexOf('{{')>=0)els[i].setAttribute(a,TXH(x)); }); }
try{ i18nDom(document.body); }finally{ document.documentElement.classList.add('i18n'); }
