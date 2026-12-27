const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
const web=path.resolve(__dirname,'../web'), nm=path.resolve(__dirname,'node_modules');
(async()=>{
 const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 for(const [page,s] of process.argv.slice(2).map(a=>a.split(':'))){
  const pg=await b.newPage({viewport:{width:1100,height:432}}); pg.setDefaultTimeout(500000);
  await pg.route('**/*',r=>{const u=r.request().url();
   let f=u.includes('three@0.170.0')?nm+'/three'+u.split('three@0.170.0')[1]:u.includes('rapier3d')?nm+'/@dimforge/rapier3d-compat/rapier.es.js':web+new URL(u).pathname;
   if(!fs.existsSync(f)) return r.fulfill({status:404,body:''});
   const t={'.html':'text/html','.js':'text/javascript','.jpg':'image/jpeg','.webp':'image/webp','.mp3':'audio/mpeg'}[path.extname(f)]||'application/octet-stream';
   r.fulfill({body:fs.readFileSync(f),contentType:t});});
  await pg.goto(`http://game.test/${page}.html`); await pg.waitForFunction('window.sim');
  await pg.evaluate(async s=>{window.sim.lock=true; window.sim.play&&window.sim.play(); if(s[0]==='f'){ window.T.at(5,+s.slice(1)); } else if(s[0]==='w'){ await window.sim.game.travel('swamp'); if(window.sim.play) {} window.sim.go&&0; } else window.sim.go(+s); },s);
  const r=await pg.evaluate(async()=>{ const next=()=>new Promise(requestAnimationFrame); for(let i=0;i<2;i++) await next(); const t=performance.now(); const d=[]; let p=performance.now(); for(let i=0;i<15;i++){ await next(); const n=performance.now(); d.push(n-p); p=n; } d.sort((a,b)=>a-b); return [d[4], window.G.R.info.render.triangles, window.G.R.domElement.width+'x'+window.G.R.domElement.height]; });
  console.log(page,s,Math.round(r[0]),'ms',r[1],r[2]); await pg.close();
 }
 await b.close();
})();
