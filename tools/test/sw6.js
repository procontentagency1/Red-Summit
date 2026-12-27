require('./play.js')(async pg=>{
  const run=(f,a)=>pg.evaluate(f,a);
  await pg.click('#play'); await pg.click('#skip'); await pg.waitForTimeout(1500);
  await run(()=>{ window.sim.lock=true; });
  const found=await run(()=>window.T.drops());
  for(let k=0;k<found.length;k++){ const d=found[k];
    const r=await run(d=>{ window.T.put(d.x,d.z,d.yaw); window.T.hold(30,false,false); window.T.hold(330,true,false); window.T.up(); window.T.hold(90,false,false);
      const out=[{low:window.T.why2(),y:window.T.hold(1,false,false).y}];
      for(let n=0;n<4;n++){ window.sim.game.winchPress(); window.T.hold(720,true,false); if(window.sim.game.winch.on) window.sim.game.winchPress(); const w=window.T.why2(); if(w.up<0.5){ window.T.up(); window.T.hold(60,false,false); } out.push({...window.T.why2(),y:window.T.hold(1,false,false).y}); if(w.fromRoad<7) break; }
      return out; },d);
    console.log('drop',k,'height',d.drop,JSON.stringify(r));
  }
  // dust while really driving
  await run(()=>{ window.T.go(60); window.T.run(300,16,false); }); await pg.keyboard.down('ArrowUp'); await pg.waitForTimeout(9000); await pg.screenshot({path:'u_d_dust.png'}); await pg.keyboard.up('ArrowUp');
  await run(()=>{ window.T.go(window.T.gateS()-22); window.T.run(100,9,false); }); await pg.keyboard.down('ArrowUp'); await pg.waitForTimeout(7000); await pg.screenshot({path:'u_d_dust2.png'}); await pg.keyboard.up('ArrowUp');
},{w:800,h:360,dpr:1.4});
