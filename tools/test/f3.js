require('./play.js')(async pg=>{
  const run=(f,a)=>pg.evaluate(f,a);
  const snap=async n=>{ await pg.waitForTimeout(2600); await pg.screenshot({path:`u_${n}.png`}); };
  await pg.click('#play'); await pg.click('#skip'); await pg.waitForTimeout(1500);
  await run(()=>{ window.sim.lock=true; });
  console.log(JSON.stringify(await run(()=>window.T.mill())));
  await run(()=>window.T.at(5,645)); await snap('h_drive');
  await run(()=>window.T.millCam(5,17,3.5,1.6)); await snap('h_front');
  await run(()=>window.T.millCam(16,7,4,1.5)); await snap('h_wheel');
  await run(()=>window.T.millCam(-12,13,5,2)); await snap('h_left');
},{w:800,h:360,dpr:1.4});
