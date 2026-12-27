const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
const web=path.resolve(__dirname,'../web'), nm=path.resolve(__dirname,'node_modules');
(async()=>{
 const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 for(const page of process.argv.slice(2)){
  const pg=await b.newPage({viewport:{width:800,height:360}}); pg.setDefaultTimeout(500000);
  pg.on('pageerror',e=>console.log('ERR',e.message));
  await pg.route('**/*',r=>{const u=r.request().url();
   let f=u.includes('three@0.170.0')?nm+'/three'+u.split('three@0.170.0')[1]:u.includes('rapier3d')?nm+'/@dimforge/rapier3d-compat/rapier.es.js':web+new URL(u).pathname;
   if(!fs.existsSync(f)) return r.fulfill({status:404,body:''});
   const t={'.html':'text/html','.js':'text/javascript','.jpg':'image/jpeg','.webp':'image/webp','.mp3':'audio/mpeg'}[path.extname(f)]||'application/octet-stream';
   r.fulfill({body:fs.readFileSync(f),contentType:t});});
  const t0=Date.now(); await pg.goto(`http://game.test/${page}.html`); await pg.waitForFunction('window.sim',null,{timeout:500000});
  console.log(page,'load',((Date.now()-t0)/1000).toFixed(1),'s'); await pg.close();
 }
 await b.close();
})();
