const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
const web=path.resolve(__dirname,'../web'), nm=path.resolve(__dirname,'node_modules');
(async()=>{
 const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 const pg=await b.newPage({viewport:{width:844,height:390}}); pg.setDefaultTimeout(400000);
 await pg.route('**/*',r=>{const u=r.request().url();
   let f=u.includes('three@0.170.0')?nm+'/three'+u.split('three@0.170.0')[1]:u.includes('rapier3d')?nm+'/@dimforge/rapier3d-compat/rapier.es.js':web+new URL(u).pathname;
   if(!fs.existsSync(f)) return r.fulfill({status:404,body:''});
   const t={'.html':'text/html','.js':'text/javascript','.jpg':'image/jpeg','.mp3':'audio/mpeg'}[path.extname(f)]||'application/octet-stream';
   r.fulfill({body:fs.readFileSync(f),contentType:t});});
 await pg.goto('http://game.test/index.html'); await pg.waitForFunction('window.sim',null,{timeout:400000});
 console.log(JSON.stringify(await pg.evaluate(()=>window.sim.blocks.map(a=>a.map(v=>Math.round(v*10)/10)))));
 for(const [name,s,side] of [['b_chic',168,2.5],['b_step',427,0],['b_log',310,0]]){
   await pg.evaluate(([s,side])=>{window.sim.lock=true; window.sim.go(s,side);},[s,side]);
   await pg.evaluate(async()=>{ for(let i=0;i<8;i++) await new Promise(requestAnimationFrame); });
   await pg.screenshot({path:name+'.png'});
 }
 await b.close();
})();
