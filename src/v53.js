/* ================= v53: kangelaste pisipildid (3D-tegelased renderdatakse kaardile) ================= */
const V53=(()=>{
  function snap(key,size){ const M=buildModel(key); if(!M)return null;
    const sc=new THREE.Scene(); sc.add(new THREE.HemisphereLight(0xffffff,0x5a5060,1.15)); const dl=new THREE.DirectionalLight(0xffffff,1.25); dl.position.set(2.5,4,4); sc.add(dl);
    sc.add(M); const u=M.userData; const a=u.actions&&(u.actions.win||u.actions.idle); if(a){ a.play(); u.mixer.update(.45); } M.rotation.y=.45; M.updateMatrixWorld(true);
    const h=(MODELS[key]&&MODELS[key].height)||3; const c=V3(0,h*.5,0); const cam=new THREE.PerspectiveCamera(28,1,.1,100);
    const d=h*2.35; cam.position.set(d*.18,h*.62,d); cam.lookAt(c);
    const rt=new THREE.WebGLRenderTarget(size,size); rt.texture.encoding=THREE.sRGBEncoding; const cc=new THREE.Color(); renderer.getClearColor(cc); const ca=renderer.getClearAlpha();
    renderer.setRenderTarget(rt); renderer.setClearColor(0x000000,0); renderer.clear(); renderer.render(sc,cam);
    const px=new Uint8Array(size*size*4); renderer.readRenderTargetPixels(rt,0,0,size,size,px); renderer.setRenderTarget(null); renderer.setClearColor(cc,ca); rt.dispose();
    const cv=document.createElement('canvas'); cv.width=cv.height=size; const g=cv.getContext('2d'); const img=g.createImageData(size,size);
    for(let y=0;y<size;y++){ img.data.set(px.subarray((size-1-y)*size*4,(size-y)*size*4),y*size*4); } g.putImageData(img,0,0); return cv.toDataURL(); }
  function thumbs(){ Object.values(HEROES).forEach(H=>{ if(H.modelPaper)return; const key=H.model; if(!key||!GLTF[MODELS[key]&&MODELS[key].src||key])return; let url=null; try{ url=snap(key,192); }catch(e){ console.warn('pisipilt',key,e); } if(!url)return;
      document.querySelectorAll(`.hero[data-k="${H.key}"]`).forEach(card=>{ let im=card.querySelector('.thumb'); if(!im){ im=document.createElement('img'); im.className='thumb'; im.alt=''; card.appendChild(im); } im.src=url; im.style.display='block'; }); }); }
  return {thumbs,snap};
})();
