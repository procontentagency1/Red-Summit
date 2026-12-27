const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
const web=path.resolve('../web'), three=path.resolve('node_modules/three');
(async()=>{
 const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 const pg=await b.newPage({viewport:{width:844,height:390},hasTouch:true});
 const errs=[]; pg.on('pageerror',e=>errs.push(e.message)); pg.on('console',m=>m.type()==='error'&&errs.push(m.text()));
 await pg.route('**/*',r=>{const u=r.request().url();
  let f=u.includes('cdn.jsdelivr')?three+u.split('three@0.170.0')[1]:web+new URL(u).pathname;
  if(!fs.existsSync(f)) return r.fulfill({status:404,body:''});
  r.fulfill({body:fs.readFileSync(f),contentType:f.endsWith('.html')?'text/html':f.endsWith('.js')?'text/javascript':'model/gltf-binary'});});
 await pg.goto('http://game.test/index.html'); await pg.waitForTimeout(9000);
 await pg.screenshot({path:'s1.png'});
 await pg.keyboard.down('ArrowUp'); await pg.waitForTimeout(5000); await pg.keyboard.down('ArrowLeft'); await pg.waitForTimeout(3000);
 await pg.screenshot({path:'s2.png'}); console.log(errs.slice(0,6)); await b.close();
})();
