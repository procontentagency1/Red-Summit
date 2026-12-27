const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
const web=path.resolve(__dirname,'../web'), nm=path.resolve(__dirname,'node_modules');
(async()=>{
 const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 for(const page of ['_new']){
  const pg=await b.newPage({viewport:{width:320,height:180}}); pg.setDefaultTimeout(400000); const errs=[]; pg.on('pageerror',e=>errs.push(e.message));
  await pg.route('**/*',r=>{const u=r.request().url();
   let f=u.includes('three@0.170.0')?nm+'/three'+u.split('three@0.170.0')[1]:u.includes('rapier3d')?nm+'/@dimforge/rapier3d-compat/rapier.es.js':web+new URL(u).pathname;
   if(!fs.existsSync(f)) return r.fulfill({status:404,body:''});
   const t={'.html':'text/html','.js':'text/javascript','.jpg':'image/jpeg','.mp3':'audio/mpeg'}[path.extname(f)]||'application/octet-stream';
   r.fulfill({body:fs.readFileSync(f),contentType:t});});
  await pg.goto(`http://game.test/${page}.html`); try{ await pg.waitForFunction('window.ready',null,{timeout:300000}); }catch(e){ console.log('NOSTART',errs); continue; }
  for(const [side,v] of [[0,14],[0,30],[3,30],[-3,30]]) console.log(page,side,v,JSON.stringify(await pg.evaluate(([s,v])=>window.measure(s,v),[side,v])));
  console.log('accel',JSON.stringify(await pg.evaluate(()=>window.accel())));
  for(const f of await pg.evaluate(()=>window.forks())) console.log('fork',JSON.stringify(f));
  console.log('flips',JSON.stringify(await pg.evaluate(()=>window.fl||[])),JSON.stringify(await pg.evaluate(()=>[window.sim.FORKS[1].len,window.sim.FORKS[1].at(window.sim.FORKS[1].len*0.56)])));
  console.log(errs.slice(0,4)); await pg.close();
 }
 await b.close();
})();
