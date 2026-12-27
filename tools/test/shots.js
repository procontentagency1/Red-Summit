// screenshots at phone size: start, driving through mud, and after
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
const web=path.resolve(__dirname,'../web'), nm=path.resolve(__dirname,'node_modules');
(async()=>{
 const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 const pg=await b.newPage({viewport:{width:844,height:390},hasTouch:true});
 pg.setDefaultTimeout(240000); const errs=[]; pg.on('pageerror',e=>errs.push(e.message)); pg.on('console',m=>['error','warning'].includes(m.type())&&errs.push(m.text().slice(0,900)));
 await pg.route('**/*',r=>{const u=r.request().url();
  let f=u.includes('three@0.170.0')?nm+'/three'+u.split('three@0.170.0')[1]:u.includes('rapier3d')?nm+'/@dimforge/rapier3d-compat/rapier.es.js':web+new URL(u).pathname;
  if(!fs.existsSync(f)) return r.fulfill({status:404,body:''});
  const t={'.html':'text/html','.js':'text/javascript','.jpg':'image/jpeg'}[path.extname(f)]||'application/octet-stream';
  r.fulfill({body:fs.readFileSync(f),contentType:t});});
 await pg.goto('http://game.test/index.html');
 try{ await pg.waitForFunction('window.sim',null,{timeout:200000}); }catch(e){ console.log('NOSTART',errs.slice(0,6)); await b.close(); return; }
 await pg.evaluate(()=>window.sim.lock=true); await pg.waitForTimeout(3000);
 await pg.screenshot({path:'m1.png'}); console.log('shot1',errs.slice(0,6));
 const drive=n=>pg.evaluate(async n=>{const s=window.sim; const rad=a=>45+7*Math.cos(3*a)+4*Math.cos(5*a); s.press('g',true);
  for(let i=0;i<n;i++){ const t=s.body.translation(), r=s.body.rotation(); const a=Math.atan2(t.x,t.z)+0.2, x=rad(a)*Math.sin(a), z=rad(a)*Math.cos(a);
   const yaw=Math.atan2(2*(r.w*r.y+r.x*r.z),1-2*(r.y*r.y+r.z*r.z)), e=Math.atan2(-(z-t.z),x-t.x)-yaw, err=Math.atan2(Math.sin(e),Math.cos(e));
   s.press('l',err>0.1); s.press('r',err<-0.1); await new Promise(requestAnimationFrame); }
  const t=s.body.translation(); return [t.x,t.y,t.z,s.veh.currentVehicleSpeed(),s.dirty.mud.value];},n);
 for(const [k,n] of [[2,22],[3,34],[4,40]]){ console.log(JSON.stringify(await drive(n))); await pg.screenshot({path:`m${k}.png`}); }
 console.log(errs.slice(0,8)); await b.close();
})();
