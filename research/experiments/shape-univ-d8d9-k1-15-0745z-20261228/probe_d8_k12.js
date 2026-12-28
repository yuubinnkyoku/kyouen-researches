'use strict';
const { H } = require('./engine.js');
const par = (s) => 2 * (1 - (s % 2));
const parp = (s) => 2 * (s % 2);
// probe specific D8 families at kappa=1 and 2
const fams = [
  [3,3,3],[3,3,3,3],[3,3,3,3,3],[3,3,3,3,3,3],
  [4,3,2],[5,3,2],[6,3,2],[7,3,2],[3,3,3,2],[4,3,3,2],[5,3,3,2],[4,4,2],[5,4,2],[6,4,2],[5,5,2],[4,4,3,2],[5,4,3,2],
  [5,2,2],[3,3,2,2],[4,3,2,2],[3,3,3,2,2],[2,2,2,1,1,1],[2,2,2,2,1,1,1],[2,2,1,1,1,1,1]
];
for (const kap of [1,2]) {
  const P = kap%2===1?par:parp;
  console.log('--- kappa='+kap+' (P='+(kap%2===1?'par':'parp')+') D8');
  for (const X of fams) {
    const s = X.reduce((a,b)=>a+b,0);
    if (s < kap+8) { console.log('  X=['+X.join(',')+'] s='+s+' OUT OF DOMAIN'); continue; }
    console.log('  X=['+X.join(',')+'] s='+s+' v='+H(s-kap,X,s-kap-8)+' P(s)='+P(s));
  }
}
