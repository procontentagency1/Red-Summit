require('./play.js')(async pg=>{
  const run=(f,a)=>pg.evaluate(f,a), say=async n=>console.log(n,JSON.stringify(await run(()=>[getComputedStyle(document.getElementById('fps')).display, getComputedStyle(document.getElementById('fps')).visibility, document.getElementById('fpsb').textContent, document.getElementById('fps').textContent]))), logs=[]; pg.on('console',m=>{ if(m.type()==='error') logs.push(m.text().slice(0,300)); });
  await pg.click('#play'); await pg.click('#skip'); await pg.waitForTimeout(1500);
  await pg.tap('#more'); await pg.waitForTimeout(500); await pg.tap('#fpsb'); await pg.waitForTimeout(2500); await say('after one tap');
  await pg.tap('#tomenu'); await pg.waitForTimeout(1500); await pg.click('#play'); await pg.waitForTimeout(2000); await say('after menu and back');
  await pg.reload(); await pg.waitForFunction('window.sim',null,{timeout:250000}); await pg.click('#play'); await pg.click('#skip'); await pg.waitForTimeout(2500); await say('after reopening');
  console.log('console errors',JSON.stringify(logs));
},{w:873,h:393,dpr:1});
