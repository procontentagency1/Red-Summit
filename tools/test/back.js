require('./play.js')(async pg=>{
  const snap=async n=>{ await pg.waitForTimeout(1800); await pg.screenshot({path:`u_${n}.png`}); };
  const where=()=>pg.evaluate(()=>[window.sim.game.stageOf(), !!window.sim.game.job(), window.T.why().d.toFixed(1), document.getElementById('play').textContent]);
  await pg.click('#play'); await pg.click('#skip'); await pg.waitForTimeout(1500);
  await pg.evaluate(()=>{ const g=window.sim.game; g.loadUp({type:'drum',from:'base',to:'summit',pay:30,count:4}); window.T.run(60*6,7,false); });
  console.log('driving',await where());
  await pg.click('#more'); await snap('b_drop'); await pg.click('#tomenu'); await snap('b_menu'); console.log('menu',await where());
  await pg.click('#garage'); await pg.click('#goods .row button:nth-child(3)'); await snap('b_shop'); console.log('garage',await where());
  await pg.click('#done'); await pg.click('#play'); await pg.waitForTimeout(2000); console.log('continue',await where());
  await pg.click('#more'); await pg.click('#togarage'); await pg.click('#done'); console.log('garage and back',await where());
},{w:800,h:360,dpr:1.8});
