const {chromium,devices}=require('playwright'),fs=require('fs'),path=require('path'),http=require('http');
const web=path.resolve(process.argv[2]), nm=path.resolve(__dirname,'node_modules');
const type=f=>({'.html':'text/html','.js':'text/javascript','.jpg':'image/jpeg','.webp':'image/webp','.mp3':'audio/mpeg','.png':'image/png','.webmanifest':'application/manifest+json'}[path.extname(f)]||'application/octet-stream');
(async()=>{
 const srv=http.createServer((q,s)=>{ const f=path.join(web,path.normalize(new URL(q.url,'http://x').pathname).replace(/^\/$/,'/index.html')); if(!f.startsWith(web)||!fs.existsSync(f)){ s.writeHead(404); return s.end(); } s.writeHead(200,{'content-type':type(f)}); fs.createReadStream(f).pipe(s); });
 await new Promise(r=>srv.listen(8765,r));
 const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 const ctx=await b.newContext({viewport:{width:800,height:360},deviceScaleFactor:1.4,hasTouch:true,isMobile:true}), pg=await ctx.newPage(), errs=[];
 pg.setDefaultTimeout(500000); pg.on('pageerror',e=>errs.push(e.message));
 await pg.route(/cdn\.jsdelivr\.net/,r=>{ const u=r.request().url(); r.fulfill({body:fs.readFileSync(u.includes('three@0.170.0')?nm+'/three'+u.split('three@0.170.0')[1]:nm+'/@dimforge/rapier3d-compat/rapier.es.js'),contentType:'text/javascript'}); });
 await pg.goto('http://localhost:8765/'); await pg.waitForFunction('window.sim'); await pg.waitForTimeout(2500);
 const c=await ctx.newCDPSession(pg);
 const m=await c.send('Page.getAppManifest'), i=await c.send('Page.getInstallabilityErrors');
 console.log('manifestErrors',JSON.stringify(m.errors),'installErrors',JSON.stringify(i.installabilityErrors));
 console.log('sw',await pg.evaluate(async()=>(await navigator.serviceWorker.ready).active.state),'button hidden',await pg.evaluate(()=>document.getElementById('install').hidden));
 await pg.screenshot({path:'u_menu.png'}); await pg.click('#install'); await pg.waitForTimeout(1500); await pg.screenshot({path:'u_menu2.png'});
 console.log('errors',JSON.stringify(errs)); await b.close(); srv.close();
})();
