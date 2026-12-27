const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
const web=path.resolve(__dirname,'../web'), nm=path.resolve(__dirname,'node_modules');
(async()=>{
 const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 const pg=await b.newPage({viewport:{width:1100,height:432}}); pg.setDefaultTimeout(500000);
 await pg.route('**/*',r=>{const u=r.request().url();
   let f=u.includes('three@0.170.0')?nm+'/three'+u.split('three@0.170.0')[1]:u.includes('rapier3d')?nm+'/@dimforge/rapier3d-compat/rapier.es.js':web+new URL(u).pathname;
   if(!fs.existsSync(f)) return r.fulfill({status:404,body:''});
   const t={'.html':'text/html','.js':'text/javascript','.jpg':'image/jpeg','.mp3':'audio/mpeg'}[path.extname(f)]||'application/octet-stream';
   r.fulfill({body:fs.readFileSync(f),contentType:t});});
 await pg.goto('http://game.test/_pa.html'); await pg.waitForFunction('window.sim');
 await pg.evaluate(()=>{window.sim.lock=true; window.sim.go(0);});
 const time=async name=>{ const r=await pg.evaluate(async()=>{ const next=()=>new Promise(requestAnimationFrame); for(let i=0;i<2;i++) await next(); const t=performance.now(); for(let i=0;i<6;i++) await next(); return [(performance.now()-t)/6, window.G.R.info.render.triangles, window.G.R.info.render.calls, window.G.R.domElement.width+'x'+window.G.R.domElement.height]; }); console.log(name.padEnd(22),Math.round(r[0]),'ms',r[1],r[2],r[3]); };
 await time('all');
 await pg.evaluate(()=>window.G.patchGround.visible=false); await time('no patch');
 await pg.evaluate(()=>{ window.G.patchGround.visible=true; for(const c of window.G.chunks) c.hi.material=c.lo.material=new window.G.THREE.MeshBasicMaterial({visible:false}); }); await time('patch, no chunks');
 await pg.evaluate(()=>window.G.patchGround.visible=false); await time('neither');
 await b.close();
})();
