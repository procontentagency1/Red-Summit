const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
const web=path.resolve(__dirname,'../web'), nm=path.resolve(__dirname,'node_modules');
(async()=>{
 const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 const pg=await b.newPage({viewport:{width:844,height:390},hasTouch:true}); pg.setDefaultTimeout(500000); const errs=[]; pg.on('pageerror',e=>errs.push(e.message));
 await pg.route('**/*',r=>{const u=r.request().url();
   let f=u.includes('three@0.170.0')?nm+'/three'+u.split('three@0.170.0')[1]:u.includes('rapier3d')?nm+'/@dimforge/rapier3d-compat/rapier.es.js':web+new URL(u).pathname;
   if(!fs.existsSync(f)) return r.fulfill({status:404,body:''});
   const t={'.html':'text/html','.js':'text/javascript','.jpg':'image/jpeg','.mp3':'audio/mpeg'}[path.extname(f)]||'application/octet-stream';
   r.fulfill({body:fs.readFileSync(f),contentType:t});});
 await pg.goto('http://game.test/_pa.html'); await pg.waitForFunction('window.sim');
 await pg.evaluate(()=>window.sim.lock=true); await pg.mouse.click(422,120); await pg.waitForTimeout(1500);
 const spots={bridge:'B=F[1]; u=window.G.span.u-15', deck:'B=F[1]; u=window.G.span.u-4', arch:'B=F[2]; u=B.len*0.3-13', sign:'B=F[0]; u=-24', mud:'B=F[4]; u=B.len*0.38-6', outer:'B=F[3]; u=B.len*0.33'};
 for(const [name,code] of Object.entries(spots)){
  await pg.evaluate(async code=>{ const F=window.sim.FORKS; let B,u; eval(code); const at=u=>u<0?window.G.onTrack(B.sa+u):B.at(u), [x,z]=at(u), [ax,az]=at(u+4); window.G.place(x,z,Math.atan2(-(az-z),ax-x)); window.G.lastAt.br=u<0?-1:F.indexOf(B); window.G.lastAt.u=u; window.G.lastAt.s=u<0?B.sa+u:B.sa; for(let i=0;i<22;i++) await new Promise(requestAnimationFrame); },code);
  await pg.screenshot({path:'f_'+name+'.png'});
 }
 console.log(errs);
 await b.close();
})();
