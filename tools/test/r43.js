require('./play.js')(async pg=>{
  const run=(f,a)=>pg.evaluate(f,a), say=(n,v)=>console.log(n,JSON.stringify(v));
  await pg.click('#play'); await pg.click('#skip'); await pg.waitForTimeout(1500);
  say('samplers per shader',await run(()=>{ const gl=window.G.R.getContext(), out=[]; for(const p of window.G.R.info.programs){ const n=gl.getProgramParameter(p.program,gl.ACTIVE_UNIFORMS); let k=0; for(let i=0;i<n;i++){ const u=gl.getActiveUniform(p.program,i); if([gl.SAMPLER_2D,gl.SAMPLER_CUBE,gl.SAMPLER_2D_SHADOW,gl.SAMPLER_3D,gl.SAMPLER_2D_ARRAY].includes(u.type)) k+=u.size; } out.push(k); } return {max:Math.max(...out),limitHere:gl.getParameter(gl.MAX_TEXTURE_IMAGE_UNITS)}; }));
  await run(()=>{ window.sim.lock=true; });
  say('trail',await run(()=>window.T.fork(5,4,2000,9).stuck));
  say('trailBack',await run(()=>window.T.back2(5,9).stuck));
  say('slow through ford',await run(()=>window.T.fork(5,4,2000,4).stuck));
},{w:800,h:360,dpr:1});
