// xcheck_js.js - value checksum over the STAB audit subspace using the pinned engine.js (Hraw).
const { Hraw } = require('./engine.js');
function partitions(s) {
  const out = [];
  function rec(rem, mx, cur) {
    if (rem === 0) { out.push(cur.slice()); return; }
    for (let x = Math.min(mx, rem); x >= 1; x--) { cur.push(x); rec(rem - x, x, cur); cur.pop(); }
  }
  rec(s, s, []);
  return out;
}
const S_MAX = parseInt(process.argv[2] || '12', 10);
const Z_MAX = parseInt(process.argv[3] || '8', 10);
const D_MAX = parseInt(process.argv[4] || '12', 10);
let sum = 0, n = 0;
const perS = [];
for (let s = 1; s <= S_MAX; s++) {
  let ss = 0;
  for (const X of partitions(s)) {
    for (let z = 0; z <= Z_MAX; z++) {
      for (let d = 1; d <= D_MAX; d++) {
        const v = Hraw(s + d, X, z);
        ss = (ss + v * (1 + ((z * 31 + d * 17 + s * 13) % 997))) % 2147483647;
        n++;
      }
    }
  }
  perS.push(ss);
  sum = (sum + ss) % 2147483647;
}
console.log(JSON.stringify({ S_MAX, Z_MAX, D_MAX, n, sum, perS }));
