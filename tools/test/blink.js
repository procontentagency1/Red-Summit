// counts frames that end with the canvas wiped (size changed after the last drawing)
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
const web=path.resolve(__dirname,'../web'), nm=path.resolve(__dirname,'node_modules');
(async()=>{
 const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 const pg=await b.newPage({viewport:{width:1100,height:480},deviceScaleFactor:2}), errs=[];
 pg.setDefaultTimeout(500000); pg.on('pageerror',e=>errs.push(e.message));
 await pg.route('**/*',r=>{ const u=r.request().url(); let f=u.includes('three@0.170.0')?nm+'/three'+u.split('three@0.170.0')[1]:u.includes('rapier3d')?nm+'/@dimforge/rapier3d-compat/rapier.es.js':web+new URL(u).pathname;
  if(!fs.existsSync(f)) return r.fulfill({status:404,body:''});
  r.fulfill({body:fs.readFileSync(f),contentType:{'.html':'text/html','.js':'text/javascript','.jpg':'image/jpeg','.webp':'image/webp','.mp3':'audio/mpeg'}[path.extname(f)]||'application/octet-stream'}); });
 const page=process.argv[2], s=fs.readFileSync(`${web}/${page}`,'utf8');
 fs.writeFileSync(`${web}/_bl.html`,s.replace('window.sim={',`window.LOG={sizes:0,wiped:0,frames:0};
{ let dirty=false; const S=R.setSize.bind(R), D=R.render.bind(R); R.setSize=(...a)=>{ LOG.sizes++; dirty=true; S(...a); }; R.render=(...a)=>{ if(!R.getRenderTarget()) dirty=false; D(...a); };
  const look=()=>{ LOG.frames++; if(dirty) LOG.wiped++; requestAnimationFrame(look); }; setTimeout(()=>requestAnimationFrame(look),0); }
window.sim={`));
 await pg.goto('http://game.test/_bl.html'); await pg.waitForFunction('window.sim'); await pg.click('#play'); await pg.click('#skip');
 await pg.waitForTimeout(45000);
 console.log(page,JSON.stringify(await pg.evaluate(()=>window.LOG)),'errors',JSON.stringify(errs)); await b.close();
})();
