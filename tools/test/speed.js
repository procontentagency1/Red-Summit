// Use the _t2 page from the exact.js comparison. Simulated clock, no drawing.
// This checks the route and restoration only. Do not use these times as FPS.
const assert=require('node:assert/strict');
process.env.PAGE='_t2';
let passed=false;
require('./play.js')(async pg=>{
  const result=await pg.evaluate(async()=>{
    sim.play();
    sim.R.render=()=>{};
    localStorage.setItem('rs-save','{"coins":323}');
    T.hold(120,false,false);
    sim.game.loadUp(sim.game.offers()[0]);
    const state=()=>JSON.stringify([
      sim.body.translation(),sim.body.rotation(),sim.body.linvel(),sim.body.angvel(),
      sim.box,sim.camera(),sim.game.zone(),localStorage.getItem('rs-save'),sim.game.save(),
      sim.R.domElement.width,sim.R.domElement.height,sim.game.job().t,
      sim.game.job().items.map(i=>[i.state,i.health,i.strain])
    ]);
    const before=state(), raf=window.requestAnimationFrame;
    let now=performance.now(), cancelledPatch=false;
    window.requestAnimationFrame=cb=>{
      if(!cancelledPatch&&spdLabel.textContent.includes('Full patch shader')){
        cancelledPatch=true;
        spdClose.click();
      }
      queueMicrotask(()=>cb(now+=1000/30));
    };
    try{
      await spdb.onclick();
      const cancel=state(), cancelled=cancelledPatch&&!spd.open;
      await spdb.onclick();
      return {before,cancel,after:state(),cancelled,report:spdOut.value};
    }finally{ window.requestAnimationFrame=raf; }
  });
  assert(result.cancelled);
  assert.equal(result.before,result.cancel);
  assert.equal(result.before,result.after);
  assert(!/NaN|Infinity/.test(result.report));
  const rows=result.report.split('\n\n').slice(1);
  for(const name of ['Mud idle','Driving','Mud launch','River','Village','Canyon']){
    assert(rows.some(row=>row.startsWith(name+' · As it is')));
  }
  for(const name of ['Mud idle','River','Crossing']){
    assert(rows.some(row=>row.startsWith(name+' · Full patch shader\n')),name);
  }
  for(const mode of ['Without water','Without ground','Without ground and water','Basic water','Without ford stones']){
    assert(rows.some(row=>row.startsWith('River · '+mode+'\n')),mode);
  }
  for(const mode of ['As it is','Without spray drawing']){
    const row=rows.find(r=>r.startsWith('Crossing · '+mode+'\n'));
    assert(row,mode);
    const run=row.match(/Spray (\d+) \| ([\d.]+) \/ ([\d.]+) m/);
    assert(run&&+run[1]>0&&+run[2]>5&&+run[3]>5,row);
    console.log(mode,run[0]);
  }
  for(const name of ['Driving','Mud launch']){
    const normal=rows.find(row=>row.startsWith(name+' · As it is'));
    const off=rows.find(row=>row.startsWith(name+' · Without deep tracks'));
    assert.match(normal,/ [1-9]\d* prints$/);
    assert.match(off,/ 0 prints$/);
  }
  await pg.click('#spdCopy');
  assert.equal(await pg.innerText('#spdCopy'),'Copied');
  await pg.click('#spdClose');
  assert.equal(await pg.evaluate(()=>sim.stage()),'play');
  passed=true;
  console.log('PASS: cancel, cargo, jeep, save, route, deep tracks, copy');
},{w:740,h:360,dpr:1}).then(()=>{ if(!passed) process.exitCode=1; });
