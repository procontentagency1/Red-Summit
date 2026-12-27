require('./play.js')(async pg=>{
  await pg.click('#play'); await pg.click('#skip'); await pg.waitForTimeout(500);
  const r=await pg.evaluate(()=>window.T.topmap());
  require('fs').writeFileSync('u_top.png',Buffer.from(r.png.split(',')[1],'base64')); delete r.png; console.log(JSON.stringify(r));
},{w:400,h:200});
