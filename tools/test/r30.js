require('./play.js')(async pg=>{
  await pg.click('#play'); await pg.click('#skip'); await pg.waitForTimeout(500);
  const r=await pg.evaluate(()=>window.T.vsite()); for(const x of r.rows) console.log(x); delete r.rows; console.log(JSON.stringify(r));
},{w:400,h:200});
