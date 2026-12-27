// node water.js page prefix : pictures of every water, from the driver's eye
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
const web=path.resolve(__dirname,'../web'), nm=path.resolve(__dirname,'node_modules');
(async()=>{
 const [page,out,...only]=process.argv.slice(2);
 const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 const pg=await b.newPage({viewport:{width:800,height:360},deviceScaleFactor:1.8,hasTouch:true}); pg.setDefaultTimeout(500000); const errs=[];
 pg.on('pageerror',e=>errs.push(e.message)); pg.on('console',m=>m.type()==='error'&&errs.push(m.text().slice(0,900)));
 await pg.route('**/*',r=>{const u=r.request().url();
   let f=u.includes('three@0.170.0')?nm+'/three'+u.split('three@0.170.0')[1]:u.includes('rapier3d')?nm+'/@dimforge/rapier3d-compat/rapier.es.js':web+new URL(u).pathname;
   if(!fs.existsSync(f)) return r.fulfill({status:404,body:''});
   const t={'.html':'text/html','.js':'text/javascript','.jpg':'image/jpeg','.mp3':'audio/mpeg'}[path.extname(f)]||'application/octet-stream';
   r.fulfill({body:fs.readFileSync(f),contentType:t});});
 await pg.goto(`http://game.test/${page}.html`); try{ await pg.waitForFunction('window.sim',null,{timeout:250000}); }catch(e){ console.log('NOSTART',errs); await b.close(); return; }
 await pg.evaluate(()=>(window.sim.lock=true, window.sim.play())); await pg.waitForTimeout(1500);
 const spots=await pg.evaluate(()=>window.sim.waterSpots());
 spots.push(['mid',spots[2][1]+9,25],['under',spots[1][1]+9,0,[0.85,2.5,1]],['fall',spots[1][1]+4,0,[-0.9,1.5,1.1]],['lake2',spots[3][1]+10,0,[1.35,3,1.2]],['lake3',spots[3][1]+10,0,[-1.35,3,1.2]]);
 for(const [name,s,go,peek] of spots){ if(only.length&&!only.includes(name)) continue;
   await pg.evaluate(async([s,go,peek])=>{ const f=()=>new Promise(requestAnimationFrame); window.sim.go(s); window.sim.peek(...(peek||[0,0,1])); for(let i=0;i<8;i++) await f(); if(go){ window.sim.press('g',true); for(let i=0;i<go;i++) await f(); } },[s,go,peek]);
   await pg.screenshot({path:`${out}_${name}.png`}); await pg.evaluate(()=>window.sim.press('g',false)); }
 console.log(errs.slice(0,3)); await b.close();
})();
