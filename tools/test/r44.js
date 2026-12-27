require('./play.js')(async pg=>{
  await pg.click('#play'); await pg.click('#skip'); await pg.waitForTimeout(500);
  console.log(JSON.stringify(await pg.evaluate(()=>{ const out=[]; [0,5].forEach(i=>{ const F=window.T.mudSpots?window.T.mudSpots(i):null; out.push(F); }); return out; })));
},{w:400,h:200});
