const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
const web=path.resolve('../web'), nm=path.resolve('node_modules');
(async()=>{
 const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 const pg=await b.newPage({viewport:{width:1100,height:600},hasTouch:true});
 const errs=[]; pg.on('pageerror',e=>errs.push(e.message)); pg.on('console',m=>m.type()==='error'&&errs.push(m.text()));
 await pg.route('**/*',r=>{const u=r.request().url();
  let f=u.includes('three@0.170.0')?nm+'/three'+u.split('three@0.170.0')[1]:u.includes('rapier3d')?nm+'/@dimforge/rapier3d-compat/rapier.es.js':web+new URL(u).pathname;
  if(!fs.existsSync(f)) return r.fulfill({status:404,body:''});
  r.fulfill({body:fs.readFileSync(f),contentType:f.endsWith('.html')?'text/html':f.endsWith('.js')?'text/javascript':'model/gltf-binary'});});
 await pg.goto('http://game.test/index.html'); await pg.waitForFunction('window.sim',null,{timeout:90000});
 // step the physics without drawing, so the numbers do not depend on frame rate
 await pg.waitForTimeout(12000);
 await pg.screenshot({path:'s5.png'}); console.log(errs.slice(0,5)); await b.close();
})();
