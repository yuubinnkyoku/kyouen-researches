'use strict';
const fs = require('fs');
let s = fs.readFileSync('absearch2.js', 'utf8');
const NL = String.fromCharCode(10);
function rep(oldStr, newStr) {
  const n = s.split(oldStr).length - 1;
  if (n !== 1) { console.error('PATCH FAIL (' + n + ' matches): ' + oldStr.slice(0, 60)); process.exit(1); }
  s = s.replace(oldStr, newStr);
}
rep('const coverageLeaf = (slack === 0 || slack === 1);',
`const coverageLeaf = (slack === 0 || slack === 1);
// ---- FORCE-U mode: prescribe the single unused pair-sum value (slack-1 only) ----
const forceU = process.env.ABSEARCH_FORCE_U ? +process.env.ABSEARCH_FORCE_U : 0;
const forcedU = forceU > 0;
if (forcedU && (slack !== 1 || forceU < 1 || forceU > W)) {
  const result = { a, b, m, found: false, slack, uParity, forcedU: forceU, reason: 'FORCE-U requires slack-1 and 1 <= u <= W=2m-3', nodes: 0, trials: 0, timeout: false, ms: Date.now() - t0, seed, prefixLen: 0 };
  const s2 = JSON.stringify(result);
  if (outPath) fs.writeFileSync(outPath, s2 + "\\n"); else console.log(s2);
  process.exit(0);
}
if (forcedU && (forceU % 2) !== uParity) {
  const result = { a, b, m, found: false, slack, uParity, forcedU: forceU, reason: 'UNSAT: forced u parity != uParity (K2151 theorem 2 slack-1 parity)', nodes: 0, trials: 0, timeout: false, ms: Date.now() - t0, seed, prefixLen: 0 };
  const s2 = JSON.stringify(result);
  if (outPath) fs.writeFileSync(outPath, s2 + "\\n"); else console.log(s2);
  process.exit(0);
}`);
rep('  const oddsUsed = nOdd - (slack === 1 && uParity === 1 ? 1 : 0);',
    '  const oddsUsed = forcedU ? (nOdd - (forceU % 2)) : (nOdd - (slack === 1 && uParity === 1 ? 1 : 0));');
rep(`  const rem = remainingValues();
  const out = [];
  if (slack === 0) {`,
`  const rem = remainingValues();
  const out = [];
  if (forcedU) {
    // u is pre-marked used, so the last column must consume exactly the 3 remaining values
    if (rem.length !== 3) return out;
    const oi = tripleToOpt.get(rem.join(','));
    if (oi >= 0) out.push(oi);
  } else if (slack === 0) {`);
rep('let gLo = 0, gHi = 0;',
`let gLo = 0, gHi = 0;
if (forcedU) { if (forceU <= 31) gLo |= (1 << forceU); else gHi |= (1 << (forceU - 32)); }`);
rep(`const result = {
  a, b, m, found, slack, uParity,`,
`const result = {
  a, b, m, found, slack, uParity, forcedU: forcedU ? forceU : 0,`);
fs.writeFileSync('absearch2_u.js', s);
console.log('written', s.length);
