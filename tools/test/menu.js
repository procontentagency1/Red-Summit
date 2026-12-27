const {chromium}=require('playwright'), fs=require('fs'), path=require('path');
const web=path.resolve(__dirname,'../web'), nm=path.resolve(__dirname,'node_modules');
(async()=>{
  const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
  const pg=await b.newPage({viewport:{width:800,height:360},deviceScaleFactor:1.8,hasTouch:true}); pg.setDefaultTimeout(500000);
  const errs=[]; pg.on('pageerror',e=>errs.push(e.message)); pg.on('console',m=>{ if(m.type()==='error') errs.push(m.text()); });
 await pg.route('**/*',r=>{const u=r.request().url();
   let f=u.includes('three@0.170.0')?nm+'/three'+u.split('three@0.170.0')[1]:u.includes('rapier3d')?nm+'/@dimforge/rapier3d-compat/rapier.es.js':web+new URL(u).pathname;
   if(!fs.existsSync(f)) return r.fulfill({status:404,body:''});
   const t={'.html':'text/html','.js':'text/javascript','.jpg':'image/jpeg','.mp3':'audio/mpeg'}[path.extname(f)]||'application/octet-stream';
   r.fulfill({body:fs.readFileSync(f),contentType:t});});
  await pg.goto('http://game.test/index.html'); await pg.waitForTimeout(1200); await pg.screenshot({path:'m_load.png'});
  try{ await pg.waitForFunction('window.sim',null,{timeout:250000}); }catch(e){ console.log('NOSTART',errs, await pg.textContent('#what')); await b.close(); return; } await pg.evaluate(()=>window.sim.lock=true); await pg.waitForTimeout(9000); await pg.screenshot({path:'m_menu.png'});
  await pg.click('#howb'); await pg.waitForTimeout(3000); await pg.screenshot({path:'m_how.png'});
  await pg.click('#howb'); await pg.click('#play');
  // the intro runs on the clock: freeze it at chosen moments
  for(const [n,at] of [['i1',1.4],['i2',4.6],['i3',7.0]]){ await pg.evaluate(t=>window.sim.intro(t),at); await pg.waitForTimeout(5000); await pg.screenshot({path:`m_${n}.png`}); }
  await pg.evaluate(()=>window.sim.intro(null)); await pg.click('#skip'); await pg.waitForTimeout(6000); await pg.screenshot({path:'m_play.png'});
  console.log(await pg.evaluate(()=>window.sim.stage()),errs); await b.close();
})();
