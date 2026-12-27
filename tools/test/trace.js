const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
const web=path.resolve(__dirname,'../web'), nm=path.resolve(__dirname,'node_modules');
(async()=>{
 const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 for(const page of ["_trace"]){
  const pg=await b.newPage({viewport:{width:320,height:180}}); pg.setDefaultTimeout(400000); const errs=[]; pg.on('pageerror',e=>errs.push(e.message));
  await pg.route('**/*',r=>{const u=r.request().url();
   let f=u.includes('three@0.170.0')?nm+'/three'+u.split('three@0.170.0')[1]:u.includes('rapier3d')?nm+'/@dimforge/rapier3d-compat/rapier.es.js':web+new URL(u).pathname;
   if(!fs.existsSync(f)) return r.fulfill({status:404,body:''});
   const t={'.html':'text/html','.js':'text/javascript','.jpg':'image/jpeg','.mp3':'audio/mpeg'}[path.extname(f)]||'application/octet-stream';
   r.fulfill({body:fs.readFileSync(f),contentType:t});});
  await pg.goto(`http://game.test/${page}.html`); try{ await pg.waitForFunction('window.ready',null,{timeout:300000}); }catch(e){ console.log('NOSTART',errs); continue; }
  for(const [side,v,from,dist,last] of [[-3,30,270,70,14],[-3,30,1070,70,14],[3,30,50,60,22]]){ const log=await pg.evaluate(a=>window.trace(...a),[side,v,from,dist]); console.log(side,from,"\n"+log.slice(-last).join("\n")); }
  console.log(errs.slice(0,4)); await pg.close();
 }
 await b.close();
})();
