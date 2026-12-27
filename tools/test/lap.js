const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
const web=path.resolve(__dirname,'../web'), nm=path.resolve(__dirname,'node_modules');
(async()=>{
 const b=await chromium.launch({args:['--autoplay-policy=no-user-gesture-required','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 const pg=await b.newPage({viewport:{width:844,height:390},hasTouch:true});
 pg.setDefaultTimeout(240000); const errs=[]; pg.on('pageerror',e=>errs.push(e.message)); pg.on('console',m=>m.type()==='error'&&errs.push(m.text().slice(0,900)));
 await pg.route('**/*',r=>{const u=r.request().url();
  let f=u.includes('three@0.170.0')?nm+'/three'+u.split('three@0.170.0')[1]:u.includes('rapier3d')?nm+'/@dimforge/rapier3d-compat/rapier.es.js':web+new URL(u).pathname;
  if(!fs.existsSync(f)) return r.fulfill({status:404,body:''});
  const t={'.html':'text/html','.js':'text/javascript','.jpg':'image/jpeg'}[path.extname(f)]||'application/octet-stream';
  r.fulfill({body:fs.readFileSync(f),contentType:t});});
 await pg.goto('http://game.test/_lap.html');
 try{ await pg.waitForFunction('window.sim',null,{timeout:200000}); }catch(e){ console.log('NOSTART',errs.slice(0,6)); await b.close(); return; }
 const frames=n=>pg.evaluate(async n=>{for(let i=0;i<n;i++) await new Promise(requestAnimationFrame);},n);
 const shot=async(name)=>{ await frames(3); await pg.screenshot({path:name+'.png'}); console.log(name, JSON.stringify(await pg.evaluate(()=>({calls:window.sim.R.info.render.calls,tris:window.sim.R.info.render.triangles})))); };
 await frames(2); await shot('c1');
 await pg.mouse.click(420,120); await frames(2);
 await pg.evaluate(()=>window.sim.press('g',true)); await frames(8);
 console.log('sound level while driving', await pg.evaluate(()=>window.sim.loud()));
 await pg.evaluate(()=>window.sim.press('g',false));
 for(const [side,v] of [[0,40],[-3,40],[3,40],[0,7],[-5,25],[5,25]]){
   await pg.evaluate(()=>window.sim.go(1.95));
   console.log('lane',side,'top speed',v,JSON.stringify(await pg.evaluate(([side,v])=>window.sim.drive(1.9,side,v),[side,v]))); }
 const at=f=>(1.95+f*6.283185)%6.283185;
 for(const [name,from,to] of [['s1',.08,.17],['s2',.66,.73],['s3',.78,.84]]){
   await pg.evaluate(([a,b])=>{window.sim.go(a); window.sim.drive(b,0,13); window.sim.paint(); window.sim.press('g',true); window.sim.press('l',false); window.sim.press('r',false);},[at(from),at(to)]);
   await shot(name); }
 console.log(errs.slice(0,8)); await b.close();
})();
