// modpigeon.mjs — multi-modulus pigeonhole for saturated sets on board [-n,n].
// Lemma (residue pigeonhole): if T (|T|=k) is safe-free... (any T) saturated on
// board [-n,n], then for every modulus q and residue r:
//   #{p in board\T : p ≡ r (mod q)}  <=  #{3-subsets of T with sum ≡ -r (mod q)}
// Proof: each exterior point p needs a 3-subset with sum EXACTLY -p, hence
// ≡ -r (mod q); distinct exterior points need distinct subsets (different sums).
// Consequence: if for some q NO residue distribution c (sum c_r = k, c_r <=
// board count B_r) satisfies all residue inequalities, then NO saturated k-set
// exists on board [-n,n] at all (k impossible at n), unconditionally.
// This refines the plain pigeonhole m-k <= C(k,3) (which is the q=1 case).
// Usage: node modpigeon.mjs <k> <nmin> <nmax> [qmax]
// Output: for each n, the set of moduli q in 2..qmax that are infeasible
// (any one implies k impossible), or "feasible-all-q" with the witness
// distribution counts.
function C(a, b) { if (b < 0 || b > a) return 0; let r = 1; for (let i = 0; i < b; i++) r = r * (a - i) / (i + 1); return Math.round(r); }

function boardResidueCounts(n, q) {
  const B = new Array(q).fill(0);
  for (let p = -n; p <= n; p++) B[((p % q) + q) % q]++;
  return B;
}
// count 3-subsets of T by sum residue, given residue counts c
function tripleCounts(c, q) {
  const tri = new Array(q).fill(0);
  const k = c.reduce((a, b) => a + b, 0);
  // enumerate 3-subsets of residues (a<=b<=d) with multiplicity of element subsets
  for (let a = 0; a < q; a++) {
    if (c[a] < 1) continue;
    for (let b = a; b < q; b++) {
      if (c[b] < 1 || (b === a && c[a] < 2)) continue;
      for (let d = b; d < q; d++) {
        if (c[d] < 1) continue;
        if (d === b && b === a) { if (c[a] < 3) continue; }
        else if (d === b && b !== a) { if (c[b] < 2) continue; }
        else if (b === a && b !== d) { if (c[a] < 2) continue; }
        let mult;
        if (a === b && b === d) mult = C(c[a], 3);
        else if (a === b) mult = C(c[a], 2) * c[d];
        else if (b === d) mult = c[a] * C(c[b], 2);
        else mult = c[a] * c[b] * c[d];
        tri[(a + b + d) % q] += mult;
      }
    }
  }
  return tri;
}
// all distributions of k into q parts with c_r <= B_r
function* distributions(k, q, B) {
  const c = new Array(q).fill(0);
  function* rec(idx, rem) {
    if (idx === q - 1) {
      if (rem <= B[idx]) { c[idx] = rem; yield [...c]; c[idx] = 0; }
      return;
    }
    for (let v = 0; v <= Math.min(rem, B[idx]); v++) { c[idx] = v; yield* rec(idx + 1, rem - v); }
    c[idx] = 0;
  }
  yield* rec(0, k);
}
function feasibleAtQ(n, k, q) {
  const B = boardResidueCounts(n, q);
  let nFeas = 0, one = null;
  const total = B.reduce((a, b) => a + b, 0);
  if (total - k > C(k, 3)) return { feasible: false, nFeas: 0, witness: null, reason: 'plain-pigeonhole' };
  for (const c of distributions(k, q, B)) {
    const tri = tripleCounts(c, q);
    let ok = true;
    for (let r = 0; r < q; r++) {
      const ext = B[r] - c[r];
      const need = tri[(-r + 2 * q) % q];
      if (ext > need) { ok = false; break; }
    }
    if (ok) { nFeas++; if (!one) one = [...c]; }
  }
  return { feasible: nFeas > 0, nFeas, witness: one };
}

const [, , KArg, NMinArg, NMaxArg, QArg] = process.argv;
const K = parseInt(KArg, 10);
const NMin = parseInt(NMinArg, 10);
const NMax = parseInt(NMaxArg, 10);
const QMax = parseInt(QArg || '13', 10);
console.log(`# multi-modulus pigeonhole scan: k=${K}, n=${NMin}..${NMax}, q=2..${QMax}`);
for (let n = NMin; n <= NMax; n++) {
  const infeasibleQ = [];
  let feasibleAll = true;
  let minFeas = Infinity;
  for (let q = 2; q <= QMax; q++) {
    const r = feasibleAtQ(n, K, q);
    if (!r.feasible) { infeasibleQ.push(q); feasibleAll = false; break; }
    if (r.nFeas < minFeas) minFeas = r.nFeas;
  }
  if (!feasibleAll) {
    console.log(`n=${n} k=${K}: IMPOSSIBLE (infeasible at q=${infeasibleQ[0]})`);
  } else {
    console.log(`n=${n} k=${K}: counting-feasible for all q=2..${QMax} (min feasible distributions ${minFeas})`);
  }
}
// sanity: the published 9-point n=32 witness must pass every q
const w32 = [-20,-10,-7,-4,-3,-1,1,19,32];
console.log('# sanity: published n=32 9-point witness residue distributions:');
for (let q = 2; q <= QMax; q++) {
  const B = boardResidueCounts(32, q);
  const c = new Array(q).fill(0);
  for (const x of w32) c[((x % q) + q) % q]++;
  const tri = tripleCounts(c, q);
  let ok = true;
  for (let r = 0; r < q; r++) {
    const ext = B[r] - c[r];
    if (ext > tri[(-r + 2 * q) % q]) { ok = false; }
  }
  console.log(`   q=${q} c=[${c}] feasible-for-witness=${ok}`);
}
