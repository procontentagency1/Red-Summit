// time per picture, same machine, same window: node fps.js page[:s] ...
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
const web=path.resolve(__dirname,'../web'), nm=path.resolve(__dirname,'node_modules');
(async()=>{
 const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 for(const arg of process.argv.slice(2)){
  const [page,s]=arg.split(':');
  const pg=await b.newPage({viewport:{width:640,height:300}}); pg.setDefaultTimeout(400000);
  await pg.route('**/*',r=>{const u=r.request().url();
   let f=u.includes('three@0.170.0')?nm+'/three'+u.split('three@0.170.0')[1]:u.includes('rapier3d')?nm+'/@dimforge/rapier3d-compat/rapier.es.js':web+new URL(u).pathname;
   if(!fs.existsSync(f)) return r.fulfill({status:404,body:''});
   const t={'.html':'text/html','.js':'text/javascript','.jpg':'image/jpeg','.mp3':'audio/mpeg'}[path.extname(f)]||'application/octet-stream';
   r.fulfill({body:fs.readFileSync(f),contentType:t});});
  await pg.goto(`http://game.test/${page}.html`); await pg.waitForFunction('window.sim',null,{timeout:400000});
  await pg.evaluate(()=>window.sim.lock=true); if(s) await pg.evaluate(s=>window.sim.go(+s),s);
  const ms=await pg.evaluate(async()=>{ const next=()=>new Promise(requestAnimationFrame); for(let i=0;i<4;i++) await next(); const t=performance.now(); for(let i=0;i<14;i++) await next(); return (performance.now()-t)/14; });
  console.log(arg,Math.round(ms),'ms per picture'); await pg.close();
 }
 await b.close();
})();
