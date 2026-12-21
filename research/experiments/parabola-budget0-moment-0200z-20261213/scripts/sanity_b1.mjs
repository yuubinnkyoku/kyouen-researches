// sanity_b1.mjs — brute-force check: does a saturated k-set exist on board(n)?
// Used to sanity-check the budget-1 moment lemma against small boards where
// the answer may be known (e.g. (6,12): if s(12)=6 the moment kill is wrong).
// Safety: no 4-subset sums to 0. Saturation: every exterior point p has a
// 3-subset of T summing to -p.
// Usage: node sanity_b1.mjs <k> <n>
'use strict';
const [k, n] = process.argv.slice(2).map(Number);
const board = [];
for (let p = -n; p <= n; p++) board.push(p);
const m = board.length;

// enumerate k-subsets with iterative combination, check safety first
const idx = Array.from({ length: k }, (_, i) => i);
let found = 0, checked = 0;
const t0 = Date.now();
outer: for (;;) {
  // safety: no 4-subset sums to 0
  let safe = true;
  const vals = idx.map(i => board[i]);
  // check all 4-subsets
  for (let a = 0; a < k && safe; a++)
    for (let b = a + 1; b < k && safe; b++)
      for (let c = b + 1; c < k && safe; c++)
        for (let d = c + 1; d < k && safe; d++)
          if (vals[a] + vals[b] + vals[c] + vals[d] === 0) safe = false;
  checked++;
  if (safe) {
    // saturation: every exterior point blocked by a 3-subset summing to -p
    const inT = new Set(vals);
    const tripleSums = new Set();
    for (let a = 0; a < k; a++)
      for (let b = a + 1; b < k; b++)
        for (let c = b + 1; c < k; c++)
          tripleSums.add(vals[a] + vals[b] + vals[c]);
    let sat = true;
    for (const p of board) {
      if (inT.has(p)) continue;
      if (!tripleSums.has(-p)) { sat = false; break; }
    }
    if (sat) {
      found++;
      console.log(`SATURATED ${k}-set on board(${n}): [${vals.join(',')}]`);
      if (found >= 3) { console.log('(stopping after 3)'); break; }
    }
  }
  // next combination
  let i = k - 1;
  while (i >= 0 && idx[i] === m - k + i) i--;
  if (i < 0) break;
  idx[i]++;
  for (let j = i + 1; j < k; j++) idx[j] = idx[j - 1] + 1;
  if (checked % 5000000 === 0) console.log(`... ${checked} subsets checked, ${found} found, ${Math.round((Date.now()-t0)/1000)}s`);
}
console.log(`# sanity_b1: k=${k} n=${n}: checked=${checked} saturated-found=${found} (${Math.round((Date.now()-t0)/1000)}s)`);
