'use strict';
const fs = require('fs'), vm = require('vm');
let src = fs.readFileSync(__dirname + '/census_slack_ext.js', 'utf8').split('function main()')[0];
const sandbox = { console, require, process, __dirname };
vm.createContext(sandbox);
vm.runInContext(src + '\nthis.__api = { buildBuckets, repsOf, classesOf, ncut5, ndiagMin, spanArgmin, ndiagArgmin, symTypes };', sandbox);
const A = sandbox.__api;

function bruteNcut5(pts) {
  let best = Infinity; const n = pts.length; const chosen = [];
  (function rec(start) {
    if (chosen.length === 5) { let a = Infinity, b = -Infinity, c = Infinity, d = -Infinity; for (const p of chosen) { if (p[0] < a) a = p[0]; if (p[0] > b) b = p[0]; if (p[1] < c) c = p[1]; if (p[1] > d) d = p[1]; } const s = Math.max(b - a, d - c) + 1; if (s < best) best = s; return; }
    for (let i = start; i < n; i++) { chosen.push(pts[i]); rec(i + 1); chosen.pop(); }
  })(0); return best;
}
function bruteNdiag(pts) {
  let best = Infinity; const n = pts.length; const chosen = [];
  (function rec(start) {
    if (chosen.length === 5) { let a = Infinity, b = -Infinity, c = Infinity, d = -Infinity; for (const p of chosen) { const u = p[0] - p[1], v = p[0] + p[1]; if (u < a) a = u; if (u > b) b = u; if (v < c) c = v; if (v > d) d = v; } const s = Math.max(b - a, d - c); if (s < best) best = s; return; }
    for (let i = start; i < n; i++) { chosen.push(pts[i]); rec(i + 1); chosen.pop(); }
  })(0); return best;
}

const B = A.buildBuckets(2000);
let bad = 0, tested = 0;
for (let M = 5; M <= 2000; M += 4) {
  const rs = A.repsOf(B, M); if (rs.length < 5) continue;
  for (const q0 of [3, 5, 7]) for (const c of A.classesOf(rs, q0)) {
    if (c.pts.length < 5) continue;
    const n1 = A.ncut5(c.pts), n2 = bruteNcut5(c.pts);
    const d1 = A.ndiagMin(c.pts), d2 = bruteNdiag(c.pts);
    tested++;
    if (n1 !== n2 || d1 !== d2) { bad++; if (bad < 6) console.log('MISMATCH M=' + M + ' q0=' + q0 + ' w0=' + JSON.stringify(c.w0) + ' size=' + c.pts.length + ' n ' + n1 + ' vs ' + n2 + ' nd ' + d1 + ' vs ' + d2); }
  }
}
console.log('tested', tested, 'bad', bad);
// argmin consistency: spanArgmin.span+1 === ncut5, ndiagArgmin.nd === ndiagMin
let bad2 = 0;
for (let M = 5; M <= 2000; M += 4) {
  const rs = A.repsOf(B, M); if (rs.length < 5) continue;
  for (const c of A.classesOf(rs, 3)) {
    if (c.pts.length < 5) continue;
    const sa = A.spanArgmin(c.pts), na = A.ndiagArgmin(c.pts);
    if (sa.span + 1 !== A.ncut5(c.pts) || na.nd !== A.ndiagMin(c.pts)) { bad2++; console.log('ARGMIN MISMATCH M=' + M, sa.span + 1, A.ncut5(c.pts), na.nd, A.ndiagMin(c.pts)); }
    if (!sa.sub || !na.sub) { bad2++; console.log('NULL SUB M=' + M); }
  }
}
console.log('argmin bad', bad2);
