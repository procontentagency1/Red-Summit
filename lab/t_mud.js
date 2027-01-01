// The memory of the ground. A net of 8 cm around the jeep holds how far the ground was pressed down or pushed up (metres), how wet it was churned and how often a wheel
// came by. Wheels dig, the mud goes to both sides, and a side that is too steep slumps. Everything is kept in patches of 2.56 m, in memory and in IndexedDB.
// It knows nothing of pictures or of the land: trail.js says how soft a spot is and takes the patches that changed.
export const N=1024, CELL=.08, PATCH=32, PM=CELL*PATCH, SPAN=N*CELL, FORMAT=1;
const M=N-1, HW=.13, EDGE=.22, LIP=.52, key=(i,j)=>i+','+j;

// world: name of the land in the store. soft(x,z): {max, rate, lip, rep, wet}. print(i,j): a number that changes when the land of that patch changes. tread: {get(k), set(k,list), clear()}
export function makeMud({world,soft,print,tread,most=6000}){
  const Z=new Float32Array(N*N), W=new Float32Array(N*N), P=new Uint8Array(N*N), kept=new Map(), live=new Map(), show=new Set(), unsaved=new Set(); let at=null, db=null, off=false;
  const inside=(i,j)=>at&&i>=at[0]-16&&i<at[0]+16&&j>=at[1]-16&&j<at[1]+16;
  const pack=(i,j)=>{ const d=new Uint8Array(PATCH*PATCH*4), v=new DataView(d.buffer); let any=false; for(let b=0;b<PATCH;b++) for(let a=0;a<PATCH;a++){ const o=((j*PATCH+b)&M)*N+((i*PATCH+a)&M), q=(b*PATCH+a)*4, z=Math.round(Z[o]*1e4); if(z||P[o]||W[o]>.002) any=true; v.setInt16(q,z); d[q+2]=Math.round(W[o]*255); d[q+3]=P[o]; } return any?d:null; };
  const unpack=(i,j,d)=>{ const v=d&&new DataView(d.buffer,d.byteOffset); for(let b=0;b<PATCH;b++) for(let a=0;a<PATCH;a++){ const o=((j*PATCH+b)&M)*N+((i*PATCH+a)&M), q=(b*PATCH+a)*4; Z[o]=d?v.getInt16(q)/1e4:0; W[o]=d?d[q+2]/255:0; P[o]=d?d[q+3]:0; } };
  const hold=(i,j)=>{ const d=pack(i,j), k=key(i,j); if(d) kept.set(k,d); else kept.delete(k); };
  const touched=(i,j)=>{ const k=key(i,j); show.add(k); unsaved.add(k); };

  // keeps the net around the jeep: what leaves it is put away, what enters it is laid down again
  function move(x,z){ const i=Math.round(x/PM), j=Math.round(z/PM); if(at&&at[0]===i&&at[1]===j) return; const old=at; if(old) for(const k of [...live.keys()]){ const [a,b]=k.split(',').map(Number); if(a<i-16||a>=i+16||b<j-16||b>=j+16) live.delete(k); }
    const was=(a,b)=>old&&a>=old[0]-16&&a<old[0]+16&&b>=old[1]-16&&b<old[1]+16; if(old) for(let b=old[1]-16;b<old[1]+16;b++) for(let a=old[0]-16;a<old[0]+16;a++) if((a<i-16||a>=i+16||b<j-16||b>=j+16)&&unsaved.has(key(a,b))) hold(a,b);
    at=[i,j]; for(const k of [...show]){ const [a,b]=k.split(',').map(Number); if(!inside(a,b)) show.delete(k); } for(let b=j-16;b<j+16;b++) for(let a=i-16;a<i+16;a++) if(!was(a,b)){ unpack(a,b,kept.get(key(a,b))); show.add(key(a,b)); } }

  // one wheel rolled from a to b: every spot it covered is pressed once
  const lips=[]; function roll(ax,az,bx,bz){ if(off||!at) return; const L=Math.hypot(bx-ax,bz-az); if(L<1e-4||L>2) return; const q=soft((ax+bx)/2,(az+bz)/2), ux=(bx-ax)/L, uz=(bz-az)/L, i0=Math.floor((Math.min(ax,bx)-LIP)/CELL), i1=Math.ceil((Math.max(ax,bx)+LIP)/CELL), j0=Math.floor((Math.min(az,bz)-LIP)/CELL), j1=Math.ceil((Math.max(az,bz)+LIP)/CELL); let out=0, room=0; lips.length=0;
    for(let j=j0;j<=j1;j++) for(let i=i0;i<=i1;i++){ const x=(i+.5)*CELL-ax, z=(j+.5)*CELL-az, t=x*ux+z*uz; if(t<0||t>=L) continue; const s=Math.abs(x*uz-z*ux); if(s>=LIP) continue; const o=(j&M)*N+(i&M), X=(i+.5)*CELL, Y=(j+.5)*CELL;
      if(s<EDGE){ const e=s<HW?1:1-(s-HW)/(EDGE-HW), deep=q.max*(.86+.22*Math.sin(X*1.9+Y*1.3)*Math.sin(Y*2.3-X*.8)), d=(Z[o]+deep)*q.rate*e*e*(3-2*e); if(d>0){ Z[o]-=d; out+=d; } W[o]+=(q.wet-W[o])*.45*e; if(s<HW&&P[o]<255) P[o]++; }
      else { const w=(s<.30?(s-EDGE)/(.30-EDGE):(LIP-s)/(LIP-.30))*Math.max(0,1-Z[o]/(q.max*.62))*(.75+.5*Math.sin(X*7.1+Y*3.3)*Math.sin(Y*6.2-X*4.1)); if(w>0){ room+=w; lips.push(o,w); } } }
    if(room>0&&out>0){ const k=out*q.lip/room; for(let n=0;n<lips.length;n+=2){ const o=lips[n], d=lips[n+1]*k; Z[o]+=d; W[o]=Math.max(W[o],Math.min(q.wet*.75,W[o]+d*9*q.wet)); } }
    for(let b=Math.floor(j0/PATCH);b<=Math.floor(j1/PATCH);b++) for(let a=Math.floor(i0/PATCH);a<=Math.floor(i1/PATCH);a++) if(inside(a,b)){ touched(a,b); live.set(key(a,b),q.rep); } }

  // the sides give way until they are no steeper than this mud can stand. Only where a wheel was, and only until it rests
  function slump(most=24){ let n=0; for(const [k,rep] of [...live]){ if(n++>=most) break; live.delete(k); const [pi,pj]=k.split(',').map(Number), lim=rep*CELL; let moved=0, right=false, down=false; for(let b=0;b<PATCH;b++) for(let a=0;a<PATCH;a++){ const i=pi*PATCH+a, j=pj*PATCH+b, o=(j&M)*N+(i&M); for(let s=0;s<2;s++){ if(s?b===PATCH-1&&!inside(pi,pj+1):a===PATCH-1&&!inside(pi+1,pj)) continue; const r=s?((j+1)&M)*N+(i&M):(j&M)*N+((i+1)&M), d=Z[o]-Z[r], e=Math.abs(d)-lim; if(e>.0004){ const g=Math.sign(d)*e*.22; Z[o]-=g; Z[r]+=g; if(e>moved) moved=e; if(s?b===PATCH-1:a===PATCH-1){ if(s) down=true; else right=true; } } } }
      if(moved){ touched(pi,pj); if(moved>.001) live.set(k,rep); if(right){ touched(pi+1,pj); if(!live.has(key(pi+1,pj))) live.set(key(pi+1,pj),rep); } if(down){ touched(pi,pj+1); if(!live.has(key(pi,pj+1))) live.set(key(pi,pj+1),rep); } } } }

  const depthAt=(x,z)=>{ if(off||!at) return 0; const u=x/CELL-.5, v=z/CELL-.5, i=Math.floor(u), j=Math.floor(v), a=u-i, b=v-j, g=(s,t)=>Z[((j+t)&M)*N+((i+s)&M)]; return inside(Math.floor(i/PATCH),Math.floor(j/PATCH))?(g(0,0)*(1-a)+g(1,0)*a)*(1-b)+(g(0,1)*(1-a)+g(1,1)*a)*b:0; };
  // hands over the patches that changed, oldest first: put(column,row,Float32Array z and wetness in pairs). Softened a little, so a rut that runs askew over the net has no steps
  const pair=new Float32Array(PATCH*PATCH*2); function changed(put,most=1e9){ let n=0; for(const k of show){ if(n++>=most) break; show.delete(k); const [i,j]=k.split(',').map(Number); for(let b=0;b<PATCH;b++) for(let a=0;a<PATCH;a++){ const J=j*PATCH+b, I=i*PATCH+a, r=(J&M)*N, u=((J-1)&M)*N, d=((J+1)&M)*N, c=I&M, e=(I-1)&M, f=(I+1)&M, q=(b*PATCH+a)*2; pair[q]=(Z[r+c]*4+(Z[r+e]+Z[r+f]+Z[u+c]+Z[d+c])*2+Z[u+e]+Z[u+f]+Z[d+e]+Z[d+f])/16; pair[q+1]=(W[r+c]*4+(W[r+e]+W[r+f]+W[u+c]+W[d+c])*2+W[u+e]+W[u+f]+W[d+e]+W[d+f])/16; } put((i*PATCH)&M,(j*PATCH)&M,pair); } return show.size; }

  // ---------- the store. A patch whose land has changed since is left out; the rest stays
  const wait=r=>new Promise((ok,no)=>{ r.onsuccess=()=>ok(r.result); r.onerror=()=>no(r.error); });
  async function open(){ try{ const r=indexedDB.open('rs-ground',1); r.onupgradeneeded=()=>r.result.createObjectStore('patch'); db=await wait(r); db.onversionchange=()=>{ db.close(); db=null; }; const st=db.transaction('patch').objectStore('patch'), R=IDBKeyRange.bound(world+'|',world+'|\uffff'), [K,V]=await Promise.all([wait(st.getAllKeys(R)),wait(st.getAll(R))]), bad=[], all=K.map((k,n)=>[k,V[n]]).sort((a,b)=>b[1].t-a[1].t);
      all.forEach(([k,v],n)=>{ const s=k.slice(world.length+1), [i,j]=s.split(',').map(Number); if(n>=most||v.v!==FORMAT||v.land!==print(i,j)){ bad.push(k); return; } if(v.d?.length===PATCH*PATCH*4) kept.set(s,v.d); if(v.s?.length) tread.set(s,v.s); }); if(bad.length){ const w=db.transaction('patch','readwrite').objectStore('patch'); for(const k of bad) w.delete(k); } return {patches:kept.size,dropped:bad.length}; }catch(e){ db=null; return {patches:0,dropped:0,error:String(e)}; } }
  let busy=null; function save(few=1e9){ if(!db||!unsaved.size) return busy||Promise.resolve(!!db); const list=[]; for(const k of unsaved){ if(list.length>=few) break; list.push(k); unsaved.delete(k); } return busy=new Promise(ok=>{ try{ const t=db.transaction('patch','readwrite'), st=t.objectStore('patch'), now=Date.now(); for(const k of list){ const [i,j]=k.split(',').map(Number); if(inside(i,j)) hold(i,j); const d=kept.get(k), s=tread.get(k); if(d||s?.length) st.put({v:FORMAT,land:print(i,j),t:now,d:d||null,s:s||null},world+'|'+k); else st.delete(world+'|'+k); } const back=()=>{ for(const k of list) unsaved.add(k); ok(false); }; t.oncomplete=()=>ok(true); t.onerror=t.onabort=back; }catch(e){ for(const k of list) unsaved.add(k); ok(false); } }); }
  async function clear(){ Z.fill(0); W.fill(0); P.fill(0); kept.clear(); live.clear(); unsaved.clear(); tread.clear(); if(at) for(let b=at[1]-16;b<at[1]+16;b++) for(let a=at[0]-16;a<at[0]+16;a++) show.add(key(a,b)); if(db) await busy, await wait(db.transaction('patch','readwrite').objectStore('patch').delete(IDBKeyRange.bound(world+'|',world+'|\uffff'))).catch(()=>{}); }
  return {move,roll,slump,depthAt,changed,open,save,clear,mark:k=>unsaved.add(k),passes:(x,z)=>P[(Math.floor(z/CELL)&M)*N+(Math.floor(x/CELL)&M)],get saved(){ return !!db; },get waiting(){ return unsaved.size; },get live(){ return live.size; },get size(){ return kept.size; },set off(v){ off=v; },Z,W};
}
