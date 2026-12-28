'use strict';
// Build claims_d8_v23.js from claims_d8_v22.js by exact string replacement.
// v2.3 edit (fast lane 2026-12-28 0130z):
//   E21: [R,3,1] R length >=4 (equal or non-equal): value 2 at k!~sigma,
//        k <= min(R)-2. Same unified form as E17 (R3 non-equal, W=c-2) and
//        parallel to E19 ([R,2,1] flip window min(R)-2).
//        Old R4 rule (sigma=0: k<=3; sigma=1: k2 only) refuted by probe:
//        [a,b,c,d,3,1] s=26..34 (91 families) + [a^5,3,1] a=5..7 (3 families),
//        all k<=12 engine-exact with W=min(R)-2 (probe_r41).
const fs = require('fs');
let src = fs.readFileSync('claims_d8_v22.js', 'utf8');
const edits = [];
function edit(name, oldStr, newStr) {
  const count = src.split(oldStr).length - 1;
  if (count !== 1) { console.error('EDIT FAIL (' + name + '): occurrences=' + count); process.exit(1); }
  src = src.replace(oldStr, newStr);
  edits.push(name);
}
edit('E21-[R,3,1]R4-unified',
`      if (R.length >= 4) {
        if (sig === 0) return (k % 2 !== sig && k <= 3) ? 2 : base;
        if (k === 2) return 2;                             // v2: probe sigma=1 (s>=25 only)
        return base;
      }`,
`      if (R.length >= 4) {                               // v2.3: unified window W=min(R)-2 (probe R4/R5)
        return (k % 2 !== sig && k <= R[R.length - 1] - 2) ? 2 : base;
      }`);
fs.writeFileSync('claims_d8_v23.js', src);
console.log('edits applied: ' + edits.join(', '));
