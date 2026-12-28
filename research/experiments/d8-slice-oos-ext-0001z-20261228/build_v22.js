'use strict';
// Build claims_d8_v22.js from claims_d8_v21.js by exact string replacements.
// v2.2 edits (fast lane 2026-12-28 0100z):
//   E19: [R,2,1] unified window law for R.length>=3 (equal or non-equal):
//        flip at k!~sigma, k <= min(R)-2; value 2 at k=min(R)-2 (when min(R)!~sigma,
//        which is implied inside the window). Replaces the R3 sigma-split + c=7
//        sigma=1 quirk (T=4) and the R4 sigma-split; adds R5/R6 (were bare base).
//        Probe: R3 non-eq c=5..10 s=24..34, R4 s=24..34, [a^5,2,1] a=5..8,
//        [a^6,2,1] a=5..8, all k<=12, engine-exact.
//   E20: [R,3^j,1^4] sigma=1 k0 gate: add R.length>=3 ([5,5,5,3,3,1^4]@25 and
//        [5^5,3,3,1^4]@35 have k0->2; R2 with R[0]=5 stays clean).
const fs = require('fs');
let src = fs.readFileSync('claims_d8_v21.js', 'utf8');
const edits = [];
function edit(name, oldStr, newStr) {
  const count = src.split(oldStr).length - 1;
  if (count !== 1) { console.error('EDIT FAIL (' + name + '): occurrences=' + count); process.exit(1); }
  src = src.replace(oldStr, newStr);
  edits.push(name);
}
edit('E19-[R,2,1]R3+R4-unified',
`      if (R.length === 3) {
        const c = R[2];
        const odd = ((c + sig) % 2 === 1);
        let T = odd ? c - 2 : 3 - sig;
        if (c === 7 && sig === 1) T = 4;                   // v2: probe [8,7,7,2,1]@25, [9,8,7,2,1]@27
        if (k % 2 !== sig && k <= T) {
          if (k === T && odd) return 2;
          return flip;
        }
        return base;
      }
      if (R.length === 4) {
        if (sig === 0) return (k % 2 !== sig && k <= 3) ? ((k === 3) ? 2 : flip) : base;
        return (k === 2) ? flip : base;                  // [5,5,5,5,2,1]@23 census
      }
      return base;`,
`      if (R.length >= 3) {                               // v2.2: unified window W=min(R)-2 (probe R3..R6)
        const d = R[R.length - 1];
        if (k % 2 !== sig && k <= d - 2) {
          if (k === d - 2) return 2;
          return flip;
        }
        return base;
      }
      return base;`);
edit('E20-[R,3^j,1^4]k0-gate-R3',
`      if (sig === 1 && R.length >= 2 && (R[0] >= 6 || n3 >= 3) && k === k0) return 2;`,
`      if (sig === 1 && R.length >= 2 && (R[0] >= 6 || n3 >= 3 || R.length >= 3) && k === k0) return 2;   // v2.2: R>=3 gate ([5,5,5,3,3,1^4]@25, [5^5,3,3,1^4]@35)`);
fs.writeFileSync('claims_d8_v22.js', src);
console.log('edits applied: ' + edits.join(', '));
