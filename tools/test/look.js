// node look.js page outprefix [frames] : drive a little, then picture at several places, at the phone's own size
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
const web=path.resolve(__dirname,'../web'), nm=path.resolve(__dirname,'node_modules');
(async()=>{
 const [page,out,...spots]=process.argv.slice(2);
 const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 const pg=await b.newPage({viewport:{width:800,height:360},deviceScaleFactor:1.8,hasTouch:true}); pg.setDefaultTimeout(500000); const errs=[];
 pg.on('pageerror',e=>errs.push(e.message)); pg.on('console',m=>m.type()==='error'&&errs.push(m.text().slice(0,900)));
 await pg.route('**/*',r=>{const u=r.request().url();
   let f=u.includes('three@0.170.0')?nm+'/three'+u.split('three@0.170.0')[1]:u.includes('rapier3d')?nm+'/@dimforge/rapier3d-compat/rapier.es.js':web+new URL(u).pathname;
   if(!fs.existsSync(f)) return r.fulfill({status:404,body:''});
   const t={'.html':'text/html','.js':'text/javascript','.jpg':'image/jpeg','.mp3':'audio/mpeg'}[path.extname(f)]||'application/octet-stream';
   r.fulfill({body:fs.readFileSync(f),contentType:t});});
 await pg.goto(`http://game.test/${page}.html`); try{ await pg.waitForFunction('window.sim',null,{timeout:200000}); }catch(e){ console.log('NOSTART',errs); await b.close(); return; }
 await pg.evaluate(()=>(window.sim.lock=true, window.sim.play&&window.sim.play())); await pg.mouse.click(400,120); await pg.waitForTimeout(1500);
 for(const sp of spots){ const [s,go]=sp.split('+');
   await pg.evaluate(async([s,go])=>{ const f=()=>new Promise(requestAnimationFrame); window.sim.go(s); for(let i=0;i<6;i++) await f(); if(go){ window.sim.press('g',true); for(let i=0;i<go;i++) await f(); } },[+s,+go||0]);
   await pg.screenshot({path:`${out}_${s}.png`}); await pg.evaluate(()=>window.sim.press('g',false)); }
 console.log(errs.slice(0,3)); await b.close();
})();
