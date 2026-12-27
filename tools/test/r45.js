require('./play.js')(async pg=>{
  const run=(f,a)=>pg.evaluate(f,a), say=(n,v)=>console.log(n,JSON.stringify(v)), logs=[]; pg.on('console',m=>{ if(m.type()==='error') logs.push(m.text().slice(0,200)); });
  await pg.screenshot({path:'u_menu.png'});
  await pg.click('#play'); await pg.click('#skip'); await pg.waitForTimeout(800);
  await pg.click('#more'); await pg.click('#fpsb'); await pg.waitForTimeout(400);
  await pg.screenshot({path:'u_more.png'});
  say('fps text',await run(()=>[document.getElementById('fps').textContent, getComputedStyle(document.getElementById('fps')).display, localStorage.getItem('rs-fps')]));
  await pg.click('#fpsb'); say('off',await run(()=>[getComputedStyle(document.getElementById('fps')).display, document.getElementById('fps2').textContent]));
  await pg.click('#fpsb'); await run(()=>document.body.classList.remove('more'));
  await run(()=>{ window.sim.lock=true; window.T.at(5,655); }); await pg.waitForTimeout(3000); await pg.screenshot({path:'u_ford_btn.png'});
  say('button',await run(()=>{ const b=document.getElementById('demo'); const a=[b.hidden,b.textContent]; b.click(); a.push(b.textContent); b.click(); a.push(b.textContent); return a; }));
  say('trail',await run(()=>window.T.fork(5,4,2000,9).stuck));
  say('trailBack',await run(()=>window.T.back2(5,9).stuck));
  say('slow through ford',await run(()=>window.T.fork(5,4,2000,4).stuck));
  say('console errors',logs);
},{w:800,h:360,dpr:1});
