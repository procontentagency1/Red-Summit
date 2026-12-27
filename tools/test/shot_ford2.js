require('./play.js')(async pg=>{
  const run=(f,a)=>pg.evaluate(f,a), logs=[]; pg.on('console',m=>{ if(m.type()==='error') logs.push(m.text().slice(0,200)); });
  await pg.click('#play'); await pg.click('#skip'); await pg.waitForTimeout(800);
  await run(()=>{ window.sim.lock=true; });
  await pg.addStyleTag({content:'#offers,#msg{display:none!important}'});
  const snap=async n=>{ await pg.waitForTimeout(2800); await pg.screenshot({path:`u_${n}.png`}); };
  await run(()=>{ window.T.at(5,661); window.T.hold(30,false,false); }); await snap('z_new');
  await run(()=>{ document.getElementById('demo').click(); }); await snap('z_old');
  await run(()=>{ document.getElementById('demo').click(); window.FIXCAM=null; window.T.at(5,648); }); await snap('y_new');
  await run(()=>{ document.getElementById('demo').click(); }); await snap('y_old');
  console.log('console errors',JSON.stringify(logs));
},{w:800,h:360,dpr:1.6});
