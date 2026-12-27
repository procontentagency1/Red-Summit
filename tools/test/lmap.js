const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
const web=path.resolve(__dirname,'../web'), nm=path.resolve(__dirname,'node_modules');
(async()=>{
 const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 const pg=await b.newPage({viewport:{width:844,height:390}}); pg.setDefaultTimeout(500000);
 await pg.route('**/*',r=>{const u=r.request().url();
   let f=u.includes('three@0.170.0')?nm+'/three'+u.split('three@0.170.0')[1]:u.includes('rapier3d')?nm+'/@dimforge/rapier3d-compat/rapier.es.js':web+new URL(u).pathname;
   if(!fs.existsSync(f)) return r.fulfill({status:404,body:''});
   const t={'.html':'text/html','.js':'text/javascript','.jpg':'image/jpeg','.mp3':'audio/mpeg'}[path.extname(f)]||'application/octet-stream';
   r.fulfill({body:fs.readFileSync(f),contentType:t});});
 await pg.goto('http://game.test/_pa.html'); await pg.waitForFunction('window.sim');
 await pg.evaluate(()=>{window.sim.lock=true; window.sim.go(0); window.__f=window.G.groundMat.fragmentShader;});
 const url=await pg.evaluate(()=>{ const {lightmap,SM}=window.G, c=document.createElement('canvas'); c.width=c.height=880; const g=c.getContext('2d'), d=g.createImageData(880,880);
   for(let j=0;j<880;j++) for(let i=0;i<880;i++){ const k=(Math.floor(j*SM/880)*SM+Math.floor(i*SM/880))*4, o=(j*880+i)*4; d.data[o]=d.data[o+1]=d.data[o+2]=lightmap[k]; d.data[o+3]=255; }
   g.putImageData(d,0,0); g.strokeStyle='red'; g.beginPath(); for(let s=0;s<=2000;s+=5){ const [x,z]=window.sim.pathPoint({br:-1,s},0); g[s?'lineTo':'moveTo']((x+220)*2,(z+220)*2); } g.stroke(); return c.toDataURL(); });
 fs.writeFileSync('lm.png',Buffer.from(url.split(',')[1],'base64'));
 await b.close();
})();
