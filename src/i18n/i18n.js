/* KEELED: tekstid on failides src/i18n/<keel>.json. TX(võti, {muutujad}) annab teksti, TXL(võti) loendi (repliigid),
   TXH(html) asendab HTML-is {{võti}} kohad. Lehe HTML-is olevad {{võti}} kohad täidab i18nDom kohe lehe avamisel. */
var I18N=/*__I18N_TABLES__*/{};
/* Keel on lehe avamisel paigas: aadressi ?lang=en (jääb meelde), lehe enda window.MOLL_LANG, viimati valitud keel, muidu eesti. */
var LANG=(function(){ var m=/[?&]lang=([a-z]+)/.exec(location.search), l=m&&m[1], saved=null;
  try{ if(I18N[l])localStorage.setItem('moll_lang',l); saved=localStorage.getItem('moll_lang'); }catch(e){}
  return [l,window.MOLL_LANG,saved].filter(function(x){ return I18N[x]; })[0]||'et'; })();
function TX(k,p){ var s=I18N[LANG][k]; if(s===undefined)s=I18N.et[k]; if(s===undefined){ console.warn('i18n: puudub võti',k); return k; }
  if(p&&typeof s==='string')s=s.replace(/\{(\w+)\}/g,function(m,n){ return n in p?p[n]:m; }); return s; }
function TXL(k){ var a=TX(k); return Array.isArray(a)?a.slice():[a]; }
/* Nimi, mille võti selgub alles töö käigus (nt kaardi nimi 'map.Krüpt'); kui tabelis seda pole, jääb nimi nii, nagu on. */
function TXD(pre,id){ return I18N.et[pre+id]===undefined?id:TX(pre+id); }
function TXH(s){ return s.replace(/\{\{([\w.]+)\}\}/g,function(m,k){ return TX(k); }); }
function i18nDom(root){ var todo=[], w=document.createTreeWalker(root,NodeFilter.SHOW_TEXT), n, i, v, p, els, at=['placeholder','title','aria-label','alt'];
  while((n=w.nextNode())){ if(n.data.indexOf('{{')>=0&&!/^(SCRIPT|STYLE)$/.test(n.parentNode.nodeName))todo.push(n); }
  for(i=0;i<todo.length;i++){ n=todo[i]; v=TXH(n.data); p=n.parentNode; if(/[<&]/.test(v)&&p.childNodes.length===1)p.innerHTML=v; else n.data=v; }
  els=root.querySelectorAll('[placeholder],[title],[aria-label],[alt]');
  for(i=0;i<els.length;i++)at.forEach(function(a){ var x=els[i].getAttribute(a); if(x&&x.indexOf('{{')>=0)els[i].setAttribute(a,TXH(x)); }); }
try{ i18nDom(document.body); document.title=TX('brand.name'); document.documentElement.lang=LANG;
  (function(){ var m=document.querySelector('meta[name="apple-mobile-web-app-title"]'), b=document.getElementById('langBtn'); if(m)m.content=TX('brand.name');
    /* Veebis on inglise leht kaustas en/ (seal on window.MOLL_LANG='en'), eesti leht selle kohal: keelenupp salvestab valiku ja viib õigele lehele.
       Ühefailises mängus (moll.html) kausta en/ pole, seal laetakse sama leht uuesti. */
    if(b)b.addEventListener('click',function(){ var to=LANG==='et'?'en':'et', sub=!!window.MOLL_LANG, web=!!window.MODEL_BASE&&location.protocol!=='file:'; try{ localStorage.setItem('moll_lang',to); }catch(e){}
      location.replace(new URL(to==='en'&&!sub&&web?'en/':to==='et'&&sub?'../':'./',location.origin+location.pathname).href); }); })();
}finally{ document.documentElement.classList.add('i18n'); }
