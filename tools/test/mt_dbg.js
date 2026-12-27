// look at places along the mountain: node mt.js name:s[:metres-driven] ...
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
const web=path.resolve(__dirname,'../web'), nm=path.resolve(__dirname,'node_modules');
(async()=>{
 const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--autoplay-policy=no-user-gesture-required']});
 const pg=await b.newPage({viewport:{width:844,height:390},hasTouch:true});
 pg.setDefaultTimeout(400000); const errs=[]; pg.on('pageerror',e=>errs.push(e.message)); pg.on('console',m=>['error','warning'].includes(m.type())&&!m.text().includes('GPU stall')&&errs.push(m.text().slice(0,600)));
 await pg.route('**/*',r=>{const u=r.request().url();
  let f=u.includes('three@0.170.0')?nm+'/three'+u.split('three@0.170.0')[1]:u.includes('rapier3d')?nm+'/@dimforge/rapier3d-compat/rapier.es.js':web+new URL(u).pathname;
  if(!fs.existsSync(f)) return r.fulfill({status:404,body:''});
  const t={'.html':'text/html','.js':'text/javascript','.jpg':'image/jpeg','.mp3':'audio/mpeg'}[path.extname(f)]||'application/octet-stream';
  r.fulfill({body:fs.readFileSync(f),contentType:t});});
 const t0=Date.now();
 await pg.goto('http://game.test/_dbg.html');
 try{ await pg.waitForFunction('window.sim',null,{timeout:400000}); }catch(e){ console.log('NOSTART',errs.slice(0,6)); await b.close(); return; }
 console.log('ready after',(Date.now()-t0)/1000,'s');
 await pg.evaluate(()=>window.sim.lock=true); await pg.mouse.click(422,120); await pg.waitForTimeout(2500);
 for(const arg of process.argv.slice(2)){
   const [name,s,side,go]=arg.split(':');
   await pg.evaluate(([s,side])=>window.sim.go(+s,+side||0),[s,side]);
   await pg.evaluate(async()=>{ for(let i=0;i<8;i++) await new Promise(requestAnimationFrame); });
   if(+go) await pg.evaluate(async n=>{ window.sim.press('g',true); for(let i=0;i<n;i++) await new Promise(requestAnimationFrame); },+go);
   for(let k=0;k<5;k++){ await pg.evaluate(()=>new Promise(requestAnimationFrame)); console.log(await pg.evaluate(()=>JSON.stringify(window.dbg))); } await pg.screenshot({path:`${name}.png`}); await pg.evaluate(()=>window.sim.press('g',false)); console.log(name,await pg.evaluate(()=>JSON.stringify([window.sim.body.translation(),window.sim.loud().toFixed(3),window.sim.R.info?.render.triangles,window.sim.sounds()])).catch(e=>''));
 }
 console.log(errs.slice(0,8)); await b.close();
})();
