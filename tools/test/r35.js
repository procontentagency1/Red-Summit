require('./play.js')(async pg=>{
  await pg.click('#play'); await pg.click('#skip'); await pg.waitForTimeout(500);
  console.log((await pg.evaluate(()=>window.T.prof(0,29,53))).join('\n'));
},{w:400,h:200});
