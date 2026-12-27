require('./play.js')(async pg=>{
  await pg.click('#play'); await pg.click('#skip'); await pg.waitForTimeout(1500);
  await pg.click('#more'); await pg.screenshot({path:'u_desk_menu.png'});
  await pg.click('#fpsb'); await pg.waitForTimeout(4000);
  console.log(JSON.stringify(await pg.evaluate(()=>{ const e=document.getElementById('fps'), r=e.getBoundingClientRect(), s=getComputedStyle(e), top=document.elementFromPoint(r.x+2,r.y+2); return {text:e.textContent,show:s.display,vis:s.visibility,box:[r.x,r.y,r.width,r.height],over:top&&(top.id||top.tagName)}; })));
  await pg.screenshot({path:'u_desk_fps.png'});
},{w:1536,h:700,dpr:1});
