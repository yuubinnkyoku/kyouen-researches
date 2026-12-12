'use strict';
// Question: is the 21-point core (columns 0..8 of the (17,17) witness) valid
// standalone on a 13x13 board (it uses y up to 15 at col 2... check max coords)?
const { forbidden4, forbidden4_rat } = require('./ablib.js');
const W17 = [0,1,5,18,19,45,46,49,54,56,68,88,89,93,102,111,115,123,125,129,139,176,184,218];
const b = 17;
const pts = W17.map(i => [Math.floor(i/b), i%b, 0]);
console.log('x range:', Math.min(...pts.map(p=>p[0])), Math.max(...pts.map(p=>p[0])));
console.log('y range:', Math.min(...pts.map(p=>p[1])), Math.max(...pts.map(p=>p[1])));
// core = columns 0..8 (21 points)
const core = pts.filter(p => p[0] <= 8);
console.log('core size:', core.length);
let bad = 0, q = 0;
for (let i=0;i<core.length;i++) for (let j=i+1;j<core.length;j++) for (let k=j+1;k<core.length;k++) for (let l=k+1;l<core.length;l++) {
  q++;
  if (forbidden4(core[i],core[j],core[k],core[l]) || forbidden4_rat(core[i],core[j],core[k],core[l])) { bad++; console.log('BAD', [i,j,k,l]); }
}
console.log('core standalone valid:', bad === 0, 'quads:', q);
// the 3 extras of (17,17)
const extras = pts.filter(p => p[0] > 8);
console.log('extras:', JSON.stringify(extras));
// how do extras interact with core: for each extra, count core 3-subsets that would be forbidden with it
for (const e of extras) {
  let cnt = 0;
  for (let i=0;i<core.length;i++) for (let j=i+1;j<core.length;j++) for (let k=j+1;k<core.length;k++) {
    if (forbidden4(core[i],core[j],core[k],e) || forbidden4_rat(core[i],core[j],core[k],e)) cnt++;
  }
  console.log(`extra (${e[0]},${e[1]}): forbidden core-triples = ${cnt} (0 means compatible)`);
}
// pairwise extra compatibility
for (let m=0;m<extras.length;m++) for (let n=m+1;n<extras.length;n++) {
  let cnt = 0;
  for (let i=0;i<core.length;i++) for (let j=i+1;j<core.length;j++) {
    if (forbidden4(core[i],core[j],extras[m],extras[n]) || forbidden4_rat(core[i],core[j],extras[m],extras[n])) cnt++;
  }
  console.log(`extras (${extras[m][0]},${extras[m][1]}) + (${extras[n][0]},${extras[n][1]}): forbidden core-pairs = ${cnt}`);
}
