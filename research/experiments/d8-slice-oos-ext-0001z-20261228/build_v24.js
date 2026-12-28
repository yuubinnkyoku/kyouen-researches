'use strict';
// Build claims_d8_v24.js from claims_d8_v23.js by exact string replacement.
// v2.4 edit (fast lane 2026-12-28 0145z):
//   E22: [3^j,2,1] odd-j series: k1->2 for odd j>=9 (census s=3j+3, n2=1).
//        Live table is the [3^j,2^n2,1] section in the r===1 block
//        (R.length===0 && n3>=1 && n2>0 && n4===0); the [R,3^j,2,1] section's
//        R.length===0 j-table further down is DEAD CODE for pure [3^j,2,1]
//        (same positional-dead-code trap as E2; an initial edit there was
//        caught by direct function test before publishing).
//        Probe: j=6..11 k<=12 engine-exact; odd j (5,7 covered, 9,11 new)
//        k1->2, even j clean.
const fs = require('fs');
let src = fs.readFileSync('claims_d8_v23.js', 'utf8');
const edits = [];
function edit(name, oldStr, newStr) {
  const count = src.split(oldStr).length - 1;
  if (count !== 1) { console.error('EDIT FAIL (' + name + '): occurrences=' + count); process.exit(1); }
  src = src.replace(oldStr, newStr);
  edits.push(name);
}
edit('E22-[3^j,2,1]odd-j-live-table',
`      if (n3 === 7) {
        if (n2 === 1 && s === 24) return k === 1 ? 2 : base;
        return base;
      }
      return base;
    }
    // R nonempty`,
`      if (n3 === 7) {
        if (n2 === 1 && s === 24) return k === 1 ? 2 : base;
        return base;
      }
      if (n3 >= 9 && n3 % 2 === 1 && n2 === 1 && s === 3 * n3 + 3) return k === 1 ? 2 : base;   // v2.4: odd j>=9 (probe j=9,11)
      return base;
    }
    // R nonempty`);
fs.writeFileSync('claims_d8_v24.js', src);
console.log('edits applied: ' + edits.join(', '));
