(function(){ const idx=n=>{ const a=[[0,0]]; for(let i=1;i<=n-2;i++){ a.push([i,i]); if(i%2===1)a.push([i,i+1]); } a.push([n-1,n-1]); return a; };
  const W=ch=>ch==='#';
  function spread(rows){ const R=idx(rows.length), C=idx(rows[0].length); return R.map(([r1,r2])=>C.map(([c1,c2])=>{ const rg=r1!==r2, cg=c1!==c2;
      if(!rg&&!cg)return rows[r1][c1]; if(!rg)return W(rows[r1][c1])&&W(rows[r1][c2])?'#':'.'; if(!cg)return W(rows[r1][c1])&&W(rows[r2][c1])?'#':'.';
      return W(rows[r1][c1])&&W(rows[r1][c2])&&W(rows[r2][c1])&&W(rows[r2][c2])?'#':'.'; }).join('')); }
  for(const k of Object.keys(PRESETS)){ if(PRESETS[k].some(r=>r.includes('H')))continue; PRESETS[k]=spread(PRESETS[k]); }
})();
