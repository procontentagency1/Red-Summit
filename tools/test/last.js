require('./play.js')(async pg=>{
  // a stand-in for the page's storage service, to run the saving path
  await pg.addInitScript(()=>{ window.__writes=[]; const stored={t:Date.now()+1e6,coins:777,jeep:'rhino',jeeps:['rusty','rhino'],own:[],look:{},trips:3};
    window.claude={use:async n=>n==='user'?{id:async()=>'me'}:{doc:p=>({get:async()=>({exists:true,data:()=>Object.freeze(stored)}),set:async d=>{ window.__writes.push([p,d.coins]); }})}}; });
  await pg.reload(); await pg.waitForFunction('window.sim',null,{timeout:250000}); await pg.waitForTimeout(1500);
  console.log('loaded', await pg.evaluate(()=>[window.sim.game.save().coins, window.sim.game.ride().id]));
  await pg.click('#play'); await pg.click('#skip');
  await pg.evaluate(()=>{ const g=window.sim.game; g.loadUp({type:'log',from:'base',to:'summit',pay:30,count:g.ride().load}); window.T.run(60*5,7,false); });
  await pg.waitForTimeout(2500); await pg.screenshot({path:'u_logs.png'});
  const r=await pg.evaluate(()=>window.T.run(60*330,9,true)); console.log('trip',JSON.stringify(r)); await pg.waitForTimeout(1500);
  console.log('writes', await pg.evaluate(()=>JSON.stringify(window.__writes)), await pg.evaluate(()=>window.sim.game.save().coins));
});
