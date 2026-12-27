require('./play.js')(async pg=>{
  await pg.click('#play'); await pg.click('#skip'); await pg.waitForTimeout(800);
  for(const [i,a,b] of [[6,95,121],[7,6,40],[7,84,108],[8,28,52],[8,84,98],[10,88,105]]) console.log(i,JSON.stringify(await pg.evaluate(([i,a,b])=>window.T.prof(i,a,b),[i,a,b])));
},{w:640,h:300,dpr:1});
