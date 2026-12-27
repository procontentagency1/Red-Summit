const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
const web=path.resolve(__dirname,'../web'), nm=path.resolve(__dirname,'node_modules');
(async()=>{
 const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 const pg=await b.newPage({viewport:{width:844,height:390},hasTouch:true}); pg.setDefaultTimeout(500000); const errs=[]; pg.on('pageerror',e=>errs.push(e.message));
 await pg.route('**/*',r=>{const u=r.request().url();
   let f=u.includes('three@0.170.0')?nm+'/three'+u.split('three@0.170.0')[1]:u.includes('rapier3d')?nm+'/@dimforge/rapier3d-compat/rapier.es.js':web+new URL(u).pathname;
   if(!fs.existsSync(f)) return r.fulfill({status:404,body:''});
   const t={'.html':'text/html','.js':'text/javascript','.jpg':'image/jpeg','.mp3':'audio/mpeg'}[path.extname(f)]||'application/octet-stream';
   r.fulfill({body:fs.readFileSync(f),contentType:t});});
 await pg.goto('http://game.test/_pa.html'); await pg.waitForFunction('window.sim');
 await pg.evaluate(()=>window.sim.lock=true); await pg.mouse.click(422,120); await pg.waitForTimeout(1500);
 const out=await pg.evaluate(async()=>{ const F=window.sim.FORKS, B=F[1], sp=window.G.span, u=sp.u-17, [x,z]=B.at(u), [ax,az]=B.at(u+4); window.G.place(x,z,Math.atan2(-(az-z),ax-x)); window.G.lastAt.br=1; window.G.lastAt.u=u;
   const log=[]; for(let i=0;i<60;i++) await new Promise(requestAnimationFrame); window.sim.press('g',true); let shot=false;
   for(let i=0;i<600;i++){ await new Promise(requestAnimationFrame); const t=window.sim.body.translation(), a=(t.x-sp.x)*sp.tx+(t.z-sp.z)*sp.tz; if(Math.abs(a)<6) log.push([+a.toFixed(1), +(t.y-((sp.ya+sp.yb)/2+(sp.yb-sp.ya)*a/(sp.half*2))).toFixed(2)]); if(a>-3) break; }
   window.sim.press('g',false); return log.filter((_,i)=>i%6===0); });
 console.log('along, height above deck',JSON.stringify(out));
 await pg.screenshot({path:'f_deck.png'});
 console.log(errs);
 await b.close();
})();
