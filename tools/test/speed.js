// Use the _t2 page from the exact.js comparison. Simulated clock, no drawing.
// This checks the route and restoration only. Do not use these times as FPS.
const assert=require('node:assert/strict');
process.env.PAGE='_t2';
// node speed.js terrain exercises the three-way comparison with known frame times.
const terrain=process.argv[2]==='terrain';
let passed=false;
require('./play.js')(async pg=>{
  const result=await pg.evaluate(async terrain=>{
    sim.play();
    const launch=terrain?terrainb:spdb;
    const render=sim.R.render.bind(sim.R), order=[];
    let inspected='', terrainScene;
    const usingCache=()=>{
      let n=0;
      terrainScene?.traverse(o=>{ if(o.material?.defines?.GRID_CACHE!==undefined)n++; });
      return n>0;
    };
    sim.R.render=(scene,cam)=>{
      if(!terrain)return;
      if(sim.R.getRenderTarget()?.texture.internalFormat==='RGBA32UI')return render(scene,cam);
      if(!cam.isPerspectiveCamera||inspected===spdLabel.textContent)return;
      inspected=spdLabel.textContent;
      terrainScene=scene;
      if(usingCache()!==inspected.endsWith('Grid cache'))throw Error('Wrong ground material');
      order.push(inspected);
    };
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
      if(!cancelledPatch&&spdLabel.textContent.includes(terrain?'Grid cache':'Full patch shader')){
        cancelledPatch=true;
        spdClose.click();
      }
      const rate=terrain?(spdLabel.textContent.endsWith('Grid cache')?36:spdLabel.textContent.endsWith('As it is')?33:30):30;
      queueMicrotask(()=>cb(now+=1000/rate));
    };
    try{
      await launch.onclick();
      const cancel=state(), cancelled=cancelledPatch&&!spd.open&&!usingCache();
      order.length=0;
      await launch.onclick();
      return {before,cancel,after:state(),cancelled,report:spdOut.value,order,leaked:usingCache()};
    }finally{ window.requestAnimationFrame=raf; }
  },terrain);
  assert(!result.leaked);
  assert(result.cancelled);
  assert.equal(result.before,result.cancel);
  assert.equal(result.before,result.after);
  assert(!/NaN|Infinity/.test(result.report));
  const rows=result.report.split('\n\n').slice(1);
  if(terrain){
    assert.equal(result.order.length,54);
    assert.equal(rows.length,9);
    for(const name of ['Mud idle','River','Crossing']){
      const site=result.order.filter(label=>label.includes(' · '+name+' · '));
      const orders=new Set();
      for(let n=1;n<=6;n++){
        const modes=site.filter(l=>l.includes('Round '+n+'/6')).map(l=>l.split(' · ').pop());
        orders.add(modes.join('/'));
        assert.deepEqual(modes.sort(),['As it is','Full patch shader','Grid cache']);
      }
      assert.equal(orders.size,6);
      assert(result.report.includes(name+' | B vs A 10.0% (6/6 wins) | C vs B 9.1% (6/6 wins)'));
    }
    console.log('PASS: six balanced orders, expected FPS deltas, cache selection and cleanup');
  }else{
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
  }
  await pg.click('#spdCopy');
  assert.equal(await pg.innerText('#spdCopy'),'Copied');
  await pg.click('#spdClose');
  assert.equal(await pg.evaluate(()=>sim.stage()),'play');
  passed=true;
  console.log('PASS: cancel, cargo, jeep, save, route, deep tracks, copy');
},{w:740,h:360,dpr:1}).then(()=>{ if(!passed) process.exitCode=1; });
