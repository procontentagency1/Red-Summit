require('./play.js')(async pg=>{
  await pg.click('#play'); await pg.click('#skip'); await pg.waitForTimeout(500);
  console.log(JSON.stringify(await pg.evaluate(()=>window.T.where())));
},{w:400,h:200});
