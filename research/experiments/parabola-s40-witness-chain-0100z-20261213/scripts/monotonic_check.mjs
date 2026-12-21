// monotonic_check.mjs — machine checks for the monotonicity remark in K2200 §4.
// (a) Fitting lemma: T safe+saturated on board N and T ⊂ [-n,n] (n<=N)
//     => T saturated on board n. Check downward saturation for all published
//     witnesses on all fitting boards.
// (b) Restriction can break saturation: witness on board N with an element at
//     +-N; its restriction to N-1 may fail saturation (shows the collapse
//     "s(bigger)=k => s(smaller)=k" needs the fitting hypothesis).
// (c) Sticky-out existence among published witnesses: how many use +-N.
import { readFileSync } from 'fs';
import { safe, covers, maxSat, uncovered } from './core.mjs';
const seeds = JSON.parse(readFileSync('./seeds.json','utf8'));
const all = [...seeds.published_witnesses, ...seeds.greedy_witnesses,
  {tag:'W40', t:[-24,-15,-12,-4,-1,0,1,6,32,34], maxSat_pub:40},
  {tag:'W41', t:[-24,-12,-11,-6,-3,-1,0,1,32,40], maxSat_pub:41},
  {tag:'W42', t:[-27,-20,-12,-6,-3,-1,0,1,37,41], maxSat_pub:42}];
let fitOK = 0, fitBad = 0, restrictBroken = [], restrictIntact = [], sticky = [];
for (const w of all) {
  const t = w.t;
  const ms = maxSat(t);
  const maxAbs = Math.max(...t.map(Math.abs));
  // (a) downward saturation on fitting boards [maxAbs, ms]
  for (let n = maxAbs; n <= ms; n++) {
    if (covers(t, n)) fitOK++; else { fitBad++; console.log('FIT-FAIL', w.tag, n); }
  }
  // (b) restriction to board maxAbs-1 (if witness sticks out to maxAbs)
  if (maxAbs >= 1) {
    const rest = t.filter(x => Math.abs(x) <= maxAbs - 1);
    const sat = covers(rest, maxAbs - 1);
    if (!sat) restrictBroken.push({tag: w.tag, n: maxAbs, restSize: rest.length, uncovered: uncovered(rest, maxAbs-1).length});
    else restrictIntact.push({tag: w.tag, n: maxAbs});
  }
  // (c) sticky-out at the maxSat board edge
  if (maxAbs === ms) sticky.push(w.tag);
}
console.log(`(a) fitting downward-saturation: OK=${fitOK} BAD=${fitBad}`);
console.log(`(b) restriction to edge-1 board breaks saturation: ${restrictBroken.length}/${restrictBroken.length+restrictIntact.length}`);
for (const r of restrictBroken) console.log('   BROKEN:', r.tag, 'restrict to n='+(r.n-1), 'size', r.restSize, 'uncovered', r.uncovered);
for (const r of restrictIntact) console.log('   intact :', r.tag, 'restrict to n='+(r.n-1));
console.log(`(c) witnesses touching the saturated board edge (+-maxSat): ${sticky.length}/${all.length}: ${sticky.join(',')}`);
