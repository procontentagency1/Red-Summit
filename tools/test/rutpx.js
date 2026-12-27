require('./play.js')(async pg=>{
  const run=(f,a)=>pg.evaluate(f,a);
  const r=await run(()=>{ window.sim.play(); window.sim.lock=true; const T=window.T, {ruts,trackRT}=window.RUT, R=window.G.R, gl=R.getContext(), w=trackRT.width, h=trackRT.height;
    const read=()=>{ const d=new Uint8Array(w*h*4); R.setRenderTarget(trackRT); gl.readPixels(0,0,w,h,gl.RGBA,gl.UNSIGNED_BYTE,d); R.setRenderTarget(null); let n=0,sum=0,hash=0; for(let i=0;i<d.length;i+=4){ const v=d[i]*256+d[i+1]; if(v){ n++; sum+=d[i]+d[i+1]; hash=(hash*31+v+i)%1000000007; } } return {n,sum,hash}; };
    const before=read(); const tick=T.tick.bind(T); T.tick=v=>{ tick(v); ruts(); }; T.fork(5,4,400,9); T.fork(0,4,200,8); return {before,after:read()}; });
  console.log(process.env.PAGE,JSON.stringify(r));
},{w:400,h:200,dpr:1});
