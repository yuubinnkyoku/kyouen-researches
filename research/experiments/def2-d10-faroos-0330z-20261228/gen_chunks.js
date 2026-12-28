'use strict';
// enumerate partitions of S, write chunk files of size C to dir
const fs = require('fs');
const S = parseInt(process.argv[2], 10), C = parseInt(process.argv[3], 10), dir = process.argv[4];
fs.mkdirSync(dir, {recursive: true});
const fams = [];
(function rec(rem, max, cur) {
  if (rem === 0) { fams.push(cur.join(',')); return; }
  for (let x = Math.min(max, rem); x >= 1; x--) { cur.push(x); rec(rem - x, x, cur); cur.pop(); }
})(S, S, []);
let n = 0;
for (let i = 0; i < fams.length; i += C){
  fs.writeFileSync(dir + '/c' + String(n).padStart(3,'0') + '.json', JSON.stringify(fams.slice(i, i+C)));
  n++;
}
console.log('S=' + S + ' fams=' + fams.length + ' chunks=' + n);
