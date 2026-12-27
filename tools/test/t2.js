const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
const web=path.resolve('../web'), nm=path.resolve('node_modules');
(async()=>{
 const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 const pg=await b.newPage({viewport:{width:844,height:390},hasTouch:true});
 const errs=[]; pg.on('pageerror',e=>errs.push(e.message)); pg.on('console',m=>m.type()==='error'&&errs.push(m.text()));
 await pg.route('**/*',r=>{const u=r.request().url();
  let f=u.includes('three@0.170.0')?nm+'/three'+u.split('three@0.170.0')[1]:u.includes('rapier3d')?nm+'/@dimforge/rapier3d-compat/rapier.es.js':web+new URL(u).pathname;
  if(!fs.existsSync(f)) return r.fulfill({status:404,body:''});
  r.fulfill({body:fs.readFileSync(f),contentType:f.endsWith('.html')?'text/html':f.endsWith('.js')?'text/javascript':'model/gltf-binary'});});
 await pg.goto('http://game.test/index.html'); await pg.waitForFunction('window.sim',null,{timeout:90000});
 // step the physics without drawing, so the numbers do not depend on frame rate
 const out=await pg.evaluate(async()=>{await new Promise(r=>setTimeout(r,8000));const {body,veh,press}=window.sim;
  const snap=n=>{const t=body.translation(),q=body.rotation();return [n,+t.x.toFixed(1),+t.y.toFixed(2),+t.z.toFixed(1),'up='+(1-2*(q.x*q.x+q.z*q.z)).toFixed(2),'v='+veh.currentVehicleSpeed().toFixed(1),[0,1,2,3].map(i=>+veh.wheelIsInContact(i)).join('')]};
  const log=[snap('rest')]; press('g',true); await new Promise(r=>setTimeout(r,6000)); log.push(snap('gas')); press('l',true); await new Promise(r=>setTimeout(r,6000)); log.push(snap('gas+left')); return log;});
 console.log(out); await pg.screenshot({path:'s4.png'}); console.log(errs.slice(0,5)); await b.close();
})();
