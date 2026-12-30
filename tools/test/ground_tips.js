// Quick logic check only. No WebGL, Rapier or new game state.
const assert=require('node:assert/strict'), fs=require('node:fs'), path=require('node:path');
const html=fs.readFileSync(path.resolve(__dirname,'../../index.html'),'utf8');
function section(start,stop){
  const i=html.indexOf(start), j=html.indexOf(stop,i);
  assert(i>=0&&j>i,'Missing source section '+start);
  return html.slice(i,j);
}
const source=section('const smooth=','\n')+'\n'+section('function updateRutTips','function ruts(');
const lastHit=[[0,1],[0,2],[1,3],[1,4]], tips=new Float32Array(16), hasTips={value:false};
const carU={uW1:{value:{x:.3,y:1,z:.4,w:2}},uW2:{value:{x:1,y:2.5,z:1,w:4.25}}};
function build(overrides={}){
  const mock={lastHit,carU,hasTips,rutTips:{value:tips},zone:'canyon',skipPrints:false,
    patchGround:{visible:true},mudMask:()=>1,...overrides};
  return new Function(...Object.keys(mock),source+';return updateRutTips')(...Object.values(mock));
}
const update=build();
update();
assert(hasTips.value);
for(let i=0;i<4;i++) assert.equal(tips[4*i+3],1);
assert.equal(tips[9],-1);
assert.equal(tips[4],1);
assert.equal(tips[13],1);
lastHit.fill(null,2);
function move(x){
  Object.assign(carU.uW1.value,{x,z:x});
  update();
}
for(const x of [1e4,2.1,.079,0]){ move(x); assert(!hasTips.value); }
for(const x of [-.21,.21]){ move(x); assert(hasTips.value); assert.equal(tips[0],Math.sign(x)); }
for(const override of [{zone:'swamp'},{skipPrints:true},{patchGround:{visible:false}},{mudMask:()=>0}]){
  move(.4);
  build(override)();
  assert(!hasTips.value);
}
for(let i=0;i<=1500;i++){
  move(i/1000);
  assert(tips.every(Number.isFinite));
  assert(tips[3]>=0&&tips[3]<=1);
  assert.equal(hasTips.value,i>=80);
}
console.log('PASS: four wheels, forward/reverse, missing contacts, gap cutoff, dry, swamp, hidden, 1501 distances');
