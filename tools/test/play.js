// node play.js script.js : run a piece of test code inside the game
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
const web=path.resolve(__dirname,'../web'), nm=path.resolve(__dirname,'node_modules');
module.exports=async(fn,{w=400,h=200,dpr=1}={})=>{
 const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 const pg=await b.newPage({viewport:{width:w,height:h},deviceScaleFactor:dpr,hasTouch:true}); pg.setDefaultTimeout(500000); const errs=[];
 pg.on('pageerror',e=>errs.push(e.message+' '+(e.stack||'').slice(0,300))); pg.on('console',m=>m.type()==='error'&&errs.push(m.text().slice(0,900)));
 await pg.route('**/*',r=>{const u=r.request().url();
   let f=u.includes('three@0.170.0')?nm+'/three'+u.split('three@0.170.0')[1]:u.includes('rapier3d')?nm+'/@dimforge/rapier3d-compat/rapier.es.js':web+new URL(u).pathname;
   if(!fs.existsSync(f)) return r.fulfill({status:404,body:''});
   const t={'.html':'text/html','.js':'text/javascript','.jpg':'image/jpeg','.webp':'image/webp','.mp3':'audio/mpeg'}[path.extname(f)]||'application/octet-stream';
   r.fulfill({body:fs.readFileSync(f),contentType:t});});
 await pg.goto('http://game.test/'+(process.env.PAGE||'_t')+'.html'); try{ await pg.waitForFunction('window.sim',null,{timeout:250000}); }catch(e){ console.log('NOSTART',errs); await b.close(); return; }
 try{ await fn(pg); }catch(e){ console.log('TEST',e.message.slice(0,600)); }
 console.log('errors',errs.slice(0,4)); await b.close();
};
