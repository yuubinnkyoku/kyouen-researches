'use strict';
// Build claims_d8_v21.js from claims_d8_v2.js by exact string replacements.
// v2.1 edits (fast lane 2026-12-28 0030z):
//   E17: [a,b,c,3,1] non-equal R: window T = c-2 uniformly (old sigma-split
//        T=((c+sig)%2===1)?c-2:3-sig refuted by probe c=7..12, s=24..38, k<=12;
//        215/215 families exact). c<=6 behavior unchanged.
//   E18: [a,b,c,3,2] non-equal R: window T = c-1 uniformly (old
//        T=(sig===0)?c-1:4 refuted, same probe). c<=6 behavior unchanged.
const fs = require('fs');
let src = fs.readFileSync('claims_d8_v2.js', 'utf8');
const edits = [];
function edit(name, oldStr, newStr) {
  const count = src.split(oldStr).length - 1;
  if (count !== 1) { console.error('EDIT FAIL (' + name + '): occurrences=' + count); process.exit(1); }
  src = src.replace(oldStr, newStr);
  edits.push(name);
}
edit('E17-[a,b,c,3,1]W=c-2',
`        const c = R[2];
        const T = ((c + sig) % 2 === 1) ? c - 2 : 3 - sig;
        return (k % 2 !== sig && k <= T) ? 2 : base;`,
`        const c = R[2];
        const T = c - 2;                                  // v2.1: sigma-split refuted (probe c=7..12)
        return (k % 2 !== sig && k <= T) ? 2 : base;`);
edit('E18-[a,b,c,3,2]W=c-1',
`        if (Lp.length >= 3) {                             // [a,b,c,3,2]
          const c = Lp[Lp.length - 1];
          const T = (sig === 0) ? c - 1 : 4;
          return (k % 2 !== sig && k <= T) ? 2 : base;
        }`,
`        if (Lp.length >= 3) {                             // [a,b,c,3,2]
          const c = Lp[Lp.length - 1];
          const T = c - 1;                                // v2.1: sigma-split refuted (probe c=7..12)
          return (k % 2 !== sig && k <= T) ? 2 : base;
        }`);
fs.writeFileSync('claims_d8_v21.js', src);
console.log('edits applied: ' + edits.join(', '));
