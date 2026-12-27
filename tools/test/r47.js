require('./play.js')(async pg=>{
  const run=(f,a)=>pg.evaluate(f,a), say=(n,v)=>console.log(n,JSON.stringify(v)), logs=[]; pg.on('console',m=>{ if(m.type()==='error') logs.push(m.text().slice(0,300)); });
  await pg.click('#play'); await pg.click('#skip'); await pg.waitForTimeout(1500);
  await pg.tap('#more'); await pg.waitForTimeout(600); await pg.tap('#fpsb'); await pg.waitForTimeout(2500);
  say('one tap on fps',await run(()=>[getComputedStyle(document.getElementById('fps')).display, document.getElementById('fpsb').textContent, document.body.classList.contains('more')]));
  await pg.screenshot({path:'u_p_menu.png'});
  await pg.tap('#spdb'); await pg.waitForFunction(()=>/screenshot/.test(document.getElementById('spd').textContent),null,{timeout:400000});
  say('speed',await run(()=>document.getElementById('spd').textContent));
  await pg.screenshot({path:'u_p_speed.png'});
  await pg.tap('#spd'); say('closed',await run(()=>document.getElementById('spd').hidden));
},{w:873,h:393,dpr:1});
