require('./play.js')(async pg=>{
  const snap=async n=>{ await pg.waitForTimeout(2600); await pg.screenshot({path:`u_${n}.png`}); };
  const run=(f,a)=>pg.evaluate(f,a);
  await pg.click('#play'); await pg.click('#skip'); await pg.waitForTimeout(1500);
  await run(()=>{ window.sim.lock=true; });
  // look for places where the road has a real drop beside it, and drive off one
  const found=await run(()=>window.T.drops()); console.log('drops',JSON.stringify(found));
  for(let k=0;k<2;k++){ const d=found[k];
    await run(d=>{ window.T.put(d.x,d.z,d.yaw); window.T.hold(30,false,false); },d);
    const before=await run(()=>window.T.hold(1,false,false));
    const after=await run(()=>window.T.hold(330,true,false));
    console.log('drop',k,'from',before.y,'to',after.y,'moved',Math.hypot(after.x-before.x,after.z-before.z).toFixed(1), JSON.stringify(await run(()=>window.T.why2())));
    if(k===0){ await snap('c_drop'); }
  }
  await run(()=>{ window.T.go(40); window.T.run(200,14,false); }); await snap('c_dust');
  await run(()=>{ window.T.go(window.T.gateS()-30); }); await run(()=>window.T.hold(60,true,false)); await run(()=>window.sim.peek(-1.2,0,1.3)); await snap('c_gateroad');
},{w:800,h:360,dpr:1.4});
