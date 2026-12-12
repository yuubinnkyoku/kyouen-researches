// unused_sums.js — budget usage analysis for the 20 capacity witnesses.
// For each witness: used pair-sums, unused sums in [1, 2m-3], and the
// slack-1 parity check. All-k3 slack-1 witnesses must have odd u because
// S_used = 2*sum(z) is even and budget*(budget+1)/2 is odd when budget=37.
// Usage: node unused_sums.js  (writes output/unused_sums.json)
'use strict';
const fs = require('fs');
const caps = {1:6,2:10,3:13,4:15,5:18,6:20,7:22,8:24,9:25,10:26,11:27,12:28,13:29,14:30,15:31,16:32,17:33,18:34,19:35,20:36};
const out = [];
for (let m = 1; m <= 20; m++) {
  const cap = caps[m];
  const w = JSON.parse(fs.readFileSync(`output/witnesses/w${m}_${cap}.json`));
  const { k, cols } = w.witness;
  const budget = Math.max(0, 2 * m - 3);
  const used = new Set();
  let Sused = 0;
  for (let c = 0; c < cols.length; c++) {
    const hs = [];
    for (let h = 0; h < m; h++) if (cols[c] & (1 << h)) hs.push(h);
    for (let i = 0; i < hs.length; i++) for (let j = i + 1; j < hs.length; j++) {
      used.add(hs[i] + hs[j]); Sused += hs[i] + hs[j];
    }
  }
  const unused = [];
  for (let s = 1; s <= budget; s++) if (!used.has(s)) unused.push(s);
  const total = budget * (budget + 1) / 2;
  const su = unused.reduce((a, b) => a + b, 0);
  if (total - Sused !== su) throw new Error(`m=${m}: parity bookkeeping mismatch`);
  const k2 = k.filter(x => x === 2).length, k3 = k.filter(x => x === 3).length;
  out.push({ m, N: cap, budget, pairs: used.size,
    budgetPerfect: used.size === budget && unused.length === 0,
    slack1: unused.length === 1, unusedSums: unused, u: unused.length === 1 ? unused[0] : null,
    uParity: unused.length === 1 ? (unused[0] % 2 ? 'odd' : 'even') : null,
    allK3: k2 === 0 && k3 === cols.length, k2cols: k2, k3cols: k3,
    allK3Slack1ParityCheck: (k2 === 0 && k3 === cols.length && unused.length === 1)
      ? (unused[0] % 2 === 1 ? 'PASS (odd as proven)' : 'FAIL') : null });
}
fs.writeFileSync('output/unused_sums.json', JSON.stringify(out, null, 1));
console.log('wrote output/unused_sums.json:', out.length, 'entries');
for (const e of out) console.log(`m=${String(e.m).padStart(2)} u=${e.u===null?'-':e.u} ${e.budgetPerfect?'PERFECT':e.slack1?'slack-1 '+e.uParity:''} ${e.allK3Slack1ParityCheck||''}`);
