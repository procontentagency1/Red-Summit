// usage: node perf.js <folder>   -> draw calls, triangles, rendered pixels, ms per frame (software GPU)
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
const web=path.resolve(process.argv[2]), nm=path.resolve(__dirname,'node_modules');
(async()=>{
 const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 const pg=await b.newPage({viewport:{width:844,height:390},deviceScaleFactor:2.75,hasTouch:true,isMobile:true});
 pg.setDefaultTimeout(240000); const errs=[]; pg.on('pageerror',e=>errs.push(e.message));
 await pg.route('**/*',r=>{const u=r.request().url();
  let f=u.includes('three@0.170.0')?nm+'/three'+u.split('three@0.170.0')[1]:u.includes('rapier3d')?nm+'/@dimforge/rapier3d-compat/rapier.es.js':web+new URL(u).pathname;
  if(!fs.existsSync(f)) return r.fulfill({status:404,body:''});
  let body=fs.readFileSync(f);
  if(f.endsWith('index.html')) body=body.toString().replace('window.sim={','window.sim={R,lock:true,');
  r.fulfill({body,contentType:f.endsWith('.html')?'text/html':f.endsWith('.js')?'text/javascript':'model/gltf-binary'});});
 await pg.goto('http://game.test/index.html'); await pg.waitForFunction('window.sim',null,{timeout:200000});
 await pg.waitForTimeout(15000);
 const out=await pg.evaluate(async()=>{const {R}=window.sim; window.sim.lock=true; R.info.autoReset=false;
  const frame=()=>new Promise(requestAnimationFrame); await frame(); await frame();
  R.info.reset(); await frame(); await frame(); R.info.reset(); const t0=performance.now(); await frame();
  const calls=R.info.render.calls, tris=R.info.render.triangles; const t1=performance.now();
  let n=0; while(performance.now()-t1<20000&&n<40){await frame();n++;}
  return {calls,tris,pixels:R.domElement.width*R.domElement.height,msPerFrame:Math.round((performance.now()-t1)/n)};});
 console.log(JSON.stringify(out), errs.slice(0,3)); await pg.screenshot({path:path.basename(web)+'.png'}); await b.close();
})();
