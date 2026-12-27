require('./play.js')(async pg=>{
  const snap=async n=>{ await pg.waitForTimeout(2600); await pg.screenshot({path:`u_${n}.png`}); };
  const run=(f,a)=>pg.evaluate(f,a);
  await pg.click('#play'); await pg.click('#skip'); await pg.waitForTimeout(1500);
  await run(()=>{ window.sim.lock=true; });
  const found=await run(()=>window.T.drops());
  for(let k=0;k<4;k++){ const d=found[k];
    const r=await run(d=>{ window.T.put(d.x,d.z,d.yaw); window.T.hold(30,false,false); window.T.hold(330,true,false); window.T.up(); window.T.hold(90,false,false);
      const low=window.T.why2(), at=window.T.hold(1,false,false), to=window.T.back(), dist=Math.hypot(to[0]-at.x,to[1]-at.z); const res=window.T.drive([to],9,45); return {low,dist:+dist.toFixed(0),reached:res.reached,sec:res.sec,end:window.T.why2()}; },d);
    console.log('drop',k,JSON.stringify(r));
  }
  // dust while really driving
  await run(()=>{ window.T.go(60); window.T.run(300,16,false); }); await pg.keyboard.down('ArrowUp'); await pg.waitForTimeout(9000); await pg.screenshot({path:'u_d_dust.png'}); await pg.keyboard.up('ArrowUp');
  await run(()=>{ window.T.go(window.T.gateS()-22); window.T.run(100,9,false); }); await pg.keyboard.down('ArrowUp'); await pg.waitForTimeout(7000); await pg.screenshot({path:'u_d_dust2.png'}); await pg.keyboard.up('ArrowUp');
},{w:800,h:360,dpr:1.4});
