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
  await pg.goto('http://game.test/index.html');
  try{ await pg.waitForFunction('window.sim',null,{timeout:250000}); }catch(e){ console.log('NOSTART',errs); await b.close(); return; }
  await pg.waitForTimeout(4000); console.log('menu', await pg.evaluate(()=>[window.sim.stage(), window.sim.R.domElement.width]));
  await pg.click('#howb'); await pg.waitForTimeout(3000); await pg.screenshot({path:'m_how.png'}); await pg.click('#howb');
  await pg.click('#qual'); await pg.waitForTimeout(1500); console.log('lancar', await pg.evaluate(()=>[document.getElementById('qual').textContent, window.sim.R.domElement.width]));
  await pg.click('#qual'); await pg.click('#mode2'); console.log('gear', await pg.textContent('#mode2')); await pg.click('#mode2');
  await pg.click('#play'); await pg.waitForTimeout(2000); await pg.click('#skip');
  await pg.keyboard.down('ArrowUp');
  await pg.evaluate(async()=>{ for(let i=0;i<70;i++) await new Promise(requestAnimationFrame); });
  console.log('drive', await pg.evaluate(()=>[window.sim.stage(), document.getElementById('speed').textContent]));
  await pg.screenshot({path:'m_play.png'}); await pg.keyboard.up('ArrowUp');
  console.log(await pg.evaluate(()=>window.sim.stage()),errs); await b.close();
})();
