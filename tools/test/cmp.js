const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
const web=path.resolve(__dirname,'../web'), nm=path.resolve(__dirname,'node_modules');
(async()=>{
 const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 const shots={};
 for(const page of ['_pa','_pb']){
  const pg=await b.newPage({viewport:{width:640,height:300}}); pg.setDefaultTimeout(300000); const errs=[]; pg.on('pageerror',e=>errs.push(e.message));
  await pg.route('**/*',r=>{const u=r.request().url();
   let f=u.includes('three@0.170.0')?nm+'/three'+u.split('three@0.170.0')[1]:u.includes('rapier3d')?nm+'/@dimforge/rapier3d-compat/rapier.es.js':web+new URL(u).pathname;
   if(!fs.existsSync(f)) return r.fulfill({status:404,body:''});
   const t={'.html':'text/html','.js':'text/javascript','.jpg':'image/jpeg'}[path.extname(f)]||'application/octet-stream';
   r.fulfill({body:fs.readFileSync(f),contentType:t});});
  await pg.goto(`http://game.test/${page}.html`); await pg.waitForFunction('window.ready',null,{timeout:300000});
  await pg.waitForTimeout(3000); shots[page]=(await pg.screenshot()).toString('base64'); fs.writeFileSync(page+'.png',Buffer.from(shots[page],'base64')); await pg.close();
 }
 const pg=await b.newPage();
 console.log(await pg.evaluate(async([a,c])=>{ const load=async d=>{const i=new Image(); i.src='data:image/png;base64,'+d; await i.decode(); const cv=document.createElement('canvas'); cv.width=i.width; cv.height=i.height; const g=cv.getContext('2d'); g.drawImage(i,0,0); return g.getImageData(0,0,i.width,i.height).data;};
  const x=await load(a), y=await load(c); let sum=0, big=0, n=x.length/4; for(let i=0;i<x.length;i+=4){ const d=(Math.abs(x[i]-y[i])+Math.abs(x[i+1]-y[i+1])+Math.abs(x[i+2]-y[i+2]))/3; sum+=d; if(d>24) big++; }
  return `average difference ${(sum/n).toFixed(2)} of 255; pixels that differ clearly ${(big/n*100).toFixed(2)} %`; },[shots._pa,shots._pb]));
 await b.close();
})();
