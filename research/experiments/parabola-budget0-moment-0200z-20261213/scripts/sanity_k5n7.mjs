// sanity_k5n7.mjs — brute-force check of the moment lemma at the ONE budget-0
// board where the integrality condition does NOT kill: k=5, n=7 (sumsq=70).
// Enumerates ALL 5-subsets of [-7,7]; for each safe one (no zero-sum 4-subset)
// checks saturation (every exterior point blocked by a triple summing to -p).
// For every SATURATED set found, verifies: sum(T)=0 and sum(t^2)=70
// (the moment-lemma predictions at budget-0 boards).
// Also reports the value of s(7) evidence: whether any saturated 5-set exists.
const n = 7, k = 5;
const board = []; for (let p = -n; p <= n; p++) board.push(p);
const combos = (arr, r) => {
  const out = [];
  const rec = (start, cur) => {
    if (cur.length === r) { out.push([...cur]); return; }
    for (let i = start; i < arr.length; i++) { cur.push(arr[i]); rec(i + 1, cur); cur.pop(); }
  };
  rec(0, []); return out;
};
const subsets = combos(board, k);
let safe = 0, saturated = [];
for (const T of subsets) {
  const Tset = new Set(T);
  let isSafe = true;
  for (const q of combos(T, 4)) if (q.reduce((a, b) => a + b, 0) === 0) { isSafe = false; break; }
  if (!isSafe) continue;
  safe++;
  let isSat = true;
  for (const p of board) {
    if (Tset.has(p)) continue;
    let blocked = false;
    for (const tri of combos(T, 3)) if (tri.reduce((a, b) => a + b, 0) === -p) { blocked = true; break; }
    if (!blocked) { isSat = false; break; }
  }
  if (isSat) saturated.push(T);
}
console.log(`# k=5 n=7 brute force: C(15,5)=3003 subsets, safe=${safe}, saturated=${saturated.length}`);
for (const T of saturated) {
  const S = T.reduce((a, b) => a + b, 0);
  const Q = T.reduce((a, b) => a + b * b, 0);
  console.log(`  T=[${T}] sum=${S} (lemma: 0) sumsq=${Q} (lemma: 70) ${S === 0 && Q === 70 ? 'MATCH' : '*** MISMATCH ***'}`);
}
