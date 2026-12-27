require('./play.js')(async pg=>{
  await pg.evaluate(()=>{ window.sim.lock=true; window.sim.play(); });
  for(const [jeep,top,type] of [['rusty',7,'drum'],['rusty',10,'drum'],['rusty',16,'drum'],['rusty',10,'log'],['falcon',16,'drum'],['rhino',10,'log']]){
    const r=await pg.evaluate(([jeep,top,type])=>{ const g=window.sim.game; g.wear(jeep); window.T.go(0); g.loadUp({type,from:'base',to:'summit',pay:30,count:g.ride().load});
      const up=window.T.run(60*320,top,true); if(up.arrived){ g.loadUp({type,from:'summit',to:'base',pay:30,count:g.ride().load}); up.down=window.T.run(60*220,top,true); } up.coins=window.T.info().coins; return up; },[jeep,top,type]);
    console.log(jeep,type,'limit',Math.round(top*3.6),JSON.stringify(r)); }
});
