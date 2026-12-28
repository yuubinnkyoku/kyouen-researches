// Exhaustive repair search from min-conflict k=20 sets.
// 2-swap: remove 2, add 2 (C(20,2)*C(80,2) candidates, filtered to removals
// containing >=1 point of a conflicted support when conflicts>0 -- complete
// for reaching 0 conflicts). Reports any candidate with fewer conflicts.
'use strict';
const fs = require('fs');
const sup = JSON.parse(fs.readFileSync('/home/user/work/kyouen-fast/output/supports.json', 'utf8'));
const supports = sup.lines4.concat(sup.circles4.map(c => c[1]));
const NS = supports.length;
const adj = Array.from({length: 100}, () => []);
supports.forEach((s, si) => { for (const p of s) adj[p].push(si); });

function conflictsOf(setArr) {
  const cnt = new Int16Array(NS);
  for (const p of setArr) for (const si of adj[p]) cnt[si]++;
  let conf = 0; const confList = [];
  for (let si = 0; si < NS; si++) if (cnt[si] >= 4) { conf++; confList.push(si); }
  return { conf, confList };
}

const setStr = process.argv[2];
const S0 = setStr.split(',').map(Number);
const mode = process.argv[3] || '2swap';
const { conf, confList } = conflictsOf(S0);
console.log(JSON.stringify({ input: S0, conflicts: conf, conflictedSupports: confList.map(si => supports[si]) }));

const inS = new Uint8Array(100);
for (const p of S0) inS[p] = 1;
let best = conf; let witness = null; let checked = 0;
const t0 = Date.now();

function tryCand(cand) {
  checked++;
  const { conf: cc } = conflictsOf(cand);
  if (cc < best) { best = cc; console.error(`improve: ${cc} @${checked} ${cand.join(',')}`); }
  if (cc === 0) { witness = cand.slice().sort((a,b)=>a-b); return true; }
  return false;
}

if (mode === '1swap') {
  for (let i = 0; i < S0.length; i++) {
    for (let q = 0; q < 100; q++) {
      if (inS[q]) continue;
      const cand = S0.slice(); cand[i] = q;
      if (tryCand(cand)) break;
    }
    if (witness) break;
  }
} else {
  const confPts = new Set();
  for (const si of confList) for (const p of supports[si]) if (inS[p]) confPts.add(p);
  const others = [];
  for (let i = 0; i < 100; i++) if (!inS[i]) others.push(i);
  outer:
  for (let i = 0; i < S0.length; i++) {
    for (let j = i + 1; j < S0.length; j++) {
      if (conf > 0 && !confPts.has(S0[i]) && !confPts.has(S0[j])) continue;
      for (let a = 0; a < others.length; a++) {
        for (let b = a + 1; b < others.length; b++) {
          const cand = [];
          for (let t = 0; t < S0.length; t++) if (t !== i && t !== j) cand.push(S0[t]);
          cand.push(others[a], others[b]);
          if (tryCand(cand)) break outer;
        }
      }
    }
  }
}
console.log(JSON.stringify({ mode, checked, best, witness, ms: Date.now() - t0 }));
