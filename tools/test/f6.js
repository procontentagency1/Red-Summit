require('./play.js')(async pg=>{
  const run=(f,a)=>pg.evaluate(f,a);
  await pg.click('#play'); await pg.click('#skip'); await pg.waitForTimeout(1500);
  await run(()=>{ window.sim.lock=true; });
  await run(()=>{ document.querySelector('#offers').style.display='none'; });
  const cam=async(n,e,a)=>{ await run(([e,a])=>{ window.sim.go(0); window.FIXCAM=[{x:e[0],y:e[1],z:e[2]},{x:a[0],y:a[1],z:a[2]}]; },[e,a]); await pg.waitForTimeout(3000); await pg.screenshot({path:`u_${n}.png`}); };
  await cam('w_high',[-40,150,260],[0,0,40]);
  await cam('w_low',[30,9,172],[-30,10,110]);
  await cam('w_north',[60,45,-200],[0,25,-60]);
  await run(()=>{ window.FIXCAM=null; window.sim.go(300); window.T.hold(60,false,false); }); await pg.waitForTimeout(3000); await pg.screenshot({path:'u_w_drive.png'});
},{w:800,h:360,dpr:1.4});
