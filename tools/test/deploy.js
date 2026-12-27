const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
const web=path.resolve(process.argv[2]), nm=path.resolve(__dirname,'node_modules');
(async()=>{
 const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 const pg=await b.newPage({viewport:{width:800,height:360},deviceScaleFactor:1}), errs=[], miss=[];
 pg.setDefaultTimeout(500000); pg.on('pageerror',e=>errs.push(e.message));
 await pg.route('**/*',r=>{ const u=new URL(r.request().url()); let f;
  if(u.href.includes('three@0.170.0')) f=nm+'/three'+u.href.split('three@0.170.0')[1];
  else if(u.href.includes('rapier3d')) f=nm+'/@dimforge/rapier3d-compat/rapier.es.js';
  else if(u.pathname.startsWith('/red-summit/')) f=path.join(web,u.pathname.slice(12)||'index.html');
  if(!f||!fs.existsSync(f)){ if(!/favicon/.test(u.pathname)) miss.push(u.href); return r.fulfill({status:404,body:''}); }
  const t={'.html':'text/html','.js':'text/javascript','.jpg':'image/jpeg','.webp':'image/webp','.mp3':'audio/mpeg'}[path.extname(f)]||'application/octet-stream';
  r.fulfill({body:fs.readFileSync(f),contentType:t}); });
 await pg.goto('https://procontentagency1.github.io/red-summit/');
 await pg.waitForFunction('window.sim'); await pg.click('#play'); await pg.click('#skip'); await pg.waitForTimeout(4000);
 await pg.screenshot({path:'u_deploy.png'});
 console.log('missing',JSON.stringify(miss),'errors',JSON.stringify(errs)); await b.close();
})();
