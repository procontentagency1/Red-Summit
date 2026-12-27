require('./play.js')(async pg=>{
  const run=(f,a)=>pg.evaluate(f,a);
  const snap=async n=>{ await pg.waitForTimeout(2600); await pg.screenshot({path:`u_${n}.png`}); };
  await pg.click('#play');
  await pg.waitForTimeout(300); await run(()=>window.sim.intro(1.8)); await snap('y_intro');
  await run(()=>window.sim.intro(null)); await pg.click('#skip'); await pg.waitForTimeout(1500);
  await run(()=>{ window.sim.lock=true; window.T.hold(60,false,false); }); await snap('y_start');
  await run(()=>{ window.sim.go(0); window.T.hold(60,false,false); }); await snap('y_canyon');
  await run(()=>{ window.sim.go(522); window.T.hold(60,false,false); }); await snap('y_mid');
  await run(()=>{ document.querySelector('#offers').style.display='none'; window.sim.go(0); window.FIXCAM=[{x:30,y:9,z:172},{x:-30,y:10,z:110}]; }); await snap('y_slope');
  await run(()=>{ window.FIXCAM=[{x:-545,y:24,z:-20},{x:-12,y:36,z:-27}]; }); await snap('y_far');
},{w:800,h:360,dpr:1.4});
