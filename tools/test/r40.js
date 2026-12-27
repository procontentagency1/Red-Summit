const fs=require('fs');
require('./play.js')(async pg=>{
  await pg.click('#play'); await pg.click('#skip'); await pg.waitForTimeout(500);
  const d=await pg.evaluate(()=>window.T.ford()); fs.writeFileSync('../ford/data.json',JSON.stringify(d));
  console.log(d.cx,d.cz,d.level,d.flow,Math.min(...d.h),Math.max(...d.h),Math.min(...d.rd));
},{w:400,h:200});
