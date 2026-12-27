'use strict';
// edge-spot-s15-16.js — START RULE spot battery, s=15,16 complete (K3516).
// For every has-1 non-all-ones family (n>=3) of s=15,16:
//   generic -> deviations = [s+1+(s%2) .. 2s-3] odd (maximal block);
//   other   -> deviations = [s+1+m-((m+s)%2) .. 2s-3] odd, m = min non-1.
// Deterministic; per-s fresh engine (memory); fail-closed.
function freshEngine() {
  for (const k of Object.keys(require.cache)) if (k.endsWith('engine.js')) delete require.cache[k];
  for (let i = module.children.length - 1; i >= 0; i--) if (module.children[i].filename.endsWith('engine.js')) module.children.splice(i, 1);
  const e = require('./engine.js');
  if (typeof global !== 'undefined' && typeof global.gc === 'function') global.gc();
  return e;
}
function partitionsHas1(s) {
  const out = [];
  function rec(rem, maxP, cur) {
    if (rem === 0) { if (cur.length >= 3 && cur.includes(1) && !cur.every(t => t === 1)) out.push(cur.slice()); return; }
    for (let p = Math.min(rem, maxP); p >= 1; p--) { cur.push(p); rec(rem - p, p, cur); cur.pop(); }
  }
  rec(s, s, []); return out;
}
function isGeneric(X) {
  const ones = X.filter(t => t === 1).length;
  const non1 = X.filter(t => t > 1);
  return ones >= 2 && (non1.some(t => t >= 3) || non1.length >= 2);
}
function blockFrom(start, s) { const out = []; for (let R = start; R <= 2 * s - 3; R += 2) out.push(R); return out; }
const out = {};
let FAIL = false;
for (const s of [15, 16]) {
  const { H } = freshEngine();
  let fams = 0, pts = 0, gen = 0, oth = 0, ok = 0;
  const badList = [];
  for (const X of partitionsHas1(s)) {
    const n = X.length, z = s - 3, cap = s + z + n - 2;
    const g = isGeneric(X);
    let start;
    if (g) { start = s + 1 + (s % 2); gen++; }
    else { const m = Math.min(...X.filter(t => t > 1)); start = s + 1 + m - ((m + s) % 2); oth++; }
    const expect = blockFrom(start, s);
    const dev = [];
    for (let R = 0; R <= cap; R++) { pts++; if (H(R, X, z) !== H(R, [s - 1, 1], z)) dev.push(R); }
    fams++;
    if (dev.length === expect.length && dev.every((r, i) => r === expect[i])) ok++;
    else badList.push({ X: X.join(','), s, generic: g, start, dev: dev.slice(0, 8) });
  }
  out['s' + s] = { fams, pts, generic: gen, other: oth, ok, badList: badList.slice(0, 10) };
  console.log('s=' + s, JSON.stringify(out['s' + s]));
  if (!(ok === fams)) FAIL = true;
}
out.verdict = FAIL ? 'FAIL' : 'ALL-PASS';
require('fs').writeFileSync(__dirname + '/output/edge-spot-s15-16.json', JSON.stringify(out, null, 1));
console.log(FAIL ? 'VERdict: FAIL' : 'VERdict: ALL-PASS');
if (FAIL) process.exit(1);
