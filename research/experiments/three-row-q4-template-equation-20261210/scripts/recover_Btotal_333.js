// recover_Btotal_233.js: staircase reconstruction of the (3,3,3) family
// trajectory from the directly measured per-visit span table B_total(s)
// (sum over the 3 perm keys), plus algebraic recovery of B_total(s) for
// s beyond direct measurement from the published heavy-verifier totals
// (ie_tier_analysis.py CLASS_COUNTS['3,3,3'], m=4..26).
//
// Identities used (both are the staircase T(m) = sum_s (m-s) B_total(s)
// in disguise; B_total is m-independent, machine-checked by counter233):
//   T(m) - T(m-1) = sum_{s=2}^{m-2} B_total(s) + B_total(m-1)
//   => B_total(m-1) = T(m) - T(m-1) - sum_{s=2}^{m-2} B_total(s)
// so with B_total(2..S) direct we recover B_total(S+1..25) from PUB(15..26)
// one by one, then cross-check that the recovered table reproduces every
// PUB value exactly (round-trip), and finally predict T(27) and the
// s<=25 partial sums needed for the m=32/33 extrapolation discussion.
//
// Usage: node recover_Btotal_233.js < counter233_span_log
//   (feed the part of the counter233 log from '# (3,3,3) span table' on)
'use strict';

const PUB = { 4: 2070, 5: 14324, 6: 46456, 7: 118782, 8: 258824, 9: 544388, 10: 1069150, 11: 1875004, 12: 3093974, 13: 4801392, 14: 7292324, 15: 10694352, 16: 15343170, 17: 21439918, 18: 29555712, 19: 40193552, 20: 53813608, 21: 70635972, 22: 92237910, 23: 118425210, 24: 150234362, 25: 188683346, 26: 234647506 };

function main() {
  // parse span lines: span s -> n=... B=c0,c1,c2,c3 c0,c1,c2,c3 c0,c1,c2,c3
  const Btot = new Map(); // s -> [c0..c3] summed over keys
  const nCls = new Map();
  let lines = require('fs').readFileSync(0, 'utf8').split('\n');
  for (const ln of lines) {
    const mm = ln.match(/^span (\d+) -> n=(\d+) B=(.*)$/);
    if (!mm) continue;
    const s = parseInt(mm[1], 10);
    nCls.set(s, parseInt(mm[2], 10));
    const keys = mm[3].trim().split(' ');
    const tot = [0, 0, 0, 0];
    for (const k of keys) {
      if (k === '-') continue;
      const v = k.split(',').map(Number);
      for (let c = 0; c < 4; c++) tot[c] += v[c];
    }
    Btot.set(s, tot);
  }
  const S = Math.max(...Array.from(Btot.keys()));
  console.log('# direct B_total(s) from counter233 span table, s=2..' + S);
  for (const s of Array.from(Btot.keys()).sort((a, b) => a - b)) {
    const t = Btot.get(s);
    console.log('B_total(' + s + ') = [' + t.join(',') + ']  sum=' + (t[0] + t[1] + t[2] + t[3]) + '  n(s)=' + nCls.get(s));
  }
  // cumulative sums of B_total
  const cum = new Map(); cum.set(1, 0);
  let acc = 0;
  for (let s = 2; s <= 40; s++) { if (Btot.has(s)) acc += Btot.get(s).reduce((a, b) => a + b, 0); cum.set(s, acc); }
  // verify T(m) = sum (m-s) B_total(s) for m where all needed s are direct
  let allOk = true;
  for (let m = 4; m <= S + 1; m++) {
    let t = 0;
    for (let s = 2; s <= m - 1; s++) t += (m - s) * (Btot.get(s) ? Btot.get(s).reduce((a, b) => a + b, 0) : 0);
    const ok = t === PUB[m];
    if (!ok) allOk = false;
    console.log('staircase T(' + m + ') = ' + t + ' vs PUB ' + PUB[m] + ' ' + (ok ? 'EXACT' : 'FAIL'));
  }
  // recover B_total(S+1 .. 25) from PUB differences
  for (let m = S + 2; m <= 26; m++) {
    const prev = m - 1;
    const b = PUB[m] - PUB[prev] - cum.get(prev - 1);
    // store
    const cur = Btot.get(prev) ? Btot.get(prev) : null;
    console.log('recovered B_total(' + prev + ') [scalar] = ' + b);
    cum.set(prev, cum.get(prev - 1) + b);
    // round-trip: T(m) from cum table
    let t = 0;
    for (let s = 2; s <= m - 1; s++) t += (m - s) * cumdiff(cum, s);
    const ok = t === PUB[m];
    if (!ok) allOk = false;
    console.log('round-trip T(' + m + ') = ' + t + ' vs PUB ' + PUB[m] + ' ' + (ok ? 'EXACT' : 'FAIL'));
  }
  // predictions
  let t27 = 0;
  for (let s = 2; s <= 26; s++) t27 += (27 - s) * cumdiff(cum, s);
  console.log('predicted T(27) (needs B(26), unknown yet): partial s<=25 = ' + t27 + ' + 1*B_total(26)');
  console.log(allOk ? 'RECOVERY ALL CONSISTENT' : 'RECOVERY INCONSISTENT');
}
function cumdiff(cum, s) { return cum.has(s) && cum.has(s - 1) ? cum.get(s) - cum.get(s - 1) : 0; }
main();
