require('./play.js')(async pg=>{
  const run=(f,a)=>pg.evaluate(f,a);
  const snap=async n=>{ await pg.waitForTimeout(2600); await pg.screenshot({path:`u_${n}.png`}); };
  await pg.click('#play'); await pg.click('#skip'); await pg.waitForTimeout(1500);
  await run(()=>{ window.sim.lock=true; window.T.hold(60,false,false); }); await snap('v_start');
  const cam=(n,e,a)=>run(([e,a])=>{ window.FIXCAM=[{x:e[0],y:e[1],z:e[2]},{x:a[0],y:a[1],z:a[2]}]; },[e,a]).then(()=>snap(n));
  await cam('v_air',[-560,34,-12],[-495,8,-44]);
  await cam('v_street',[-537,13.5,-27],[-500,10,-42]);
  await cam('v_far',[-545,22,-24],[-12,40,-27]);
  await cam('v_slope',[-120,30,175],[-20,20,60]);
  await cam('v_canyon',[-70,6,150],[30,4,148]);
  console.log(JSON.stringify(await run(()=>({d:window.T.why()}))));
},{w:800,h:360,dpr:1.4});
