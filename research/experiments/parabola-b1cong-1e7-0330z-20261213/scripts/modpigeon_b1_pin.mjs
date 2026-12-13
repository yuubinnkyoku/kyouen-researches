// modpigeon_b1.mjs — moment-constrained exact-accounting residue pigeonhole
// for BUDGET-1 boards (0200z session, 2026-12-13).
//
// Combines three necessary conditions for a saturated k-set T on a budget-1
// board (#ext = C(k,3)-1, i.e. k != 1 mod 4 and n = n_max(k)):
//
// (1) budget-1 moment lemma (K2226, paper): with S = sum(T),
//     sum(u) = S*k(k-3)/2 for the unique unused triple u, and
//     sum(t^2) = 2n(n+1)(2n+1)/(3D) + 2*S^2*[k^2(k-3)^2/4-(k-2)]/D,
//     D = k^2-5k+8. Only S values in |S| <= 6n/(k(k-3)) making sum(t^2)
//     integral are possible (b1moment.mjs enumerates them).
// (2) residue moment constraints: T's residue distribution c must satisfy
//     sum_r c_r*r      = S      (mod q)
//     sum_r c_r*r^2    = sum(t^2) (mod q)
// (3) EXACT accounting (stronger than the K2224/K2225 inequality): the used
//     triples' sums are EXACTLY {-p : p exterior} (bijection), and all
//     triples = used + u, so for every residue s:
//         tri[s] = ext[-s mod q] + [s == sum(u) mod q]
//     where tri = 3-subset sum-residue counts of T, ext = exterior residue
//     counts. The K2224/K2225 lemma is the inequality tri >= ext obtained by
//     dropping the exact bookkeeping.
//
// If for some q no distribution c (with moment-consistent S) satisfies all
// three, the board is KILLED (paper lemmas + finite complete enumeration).
//
// Pruning: a joint DP over residues precomputes reachable (sumMod, sqMod)
// pairs for every suffix, so the DFS only walks moment-consistent
// distributions (~1/q^2 of all), making q up to ~18 tractable for k=16..19.
//
// Usage: node modpigeon_b1.mjs <k> [qmax]   (n = n_max(k) automatically)
//        node modpigeon_b1.mjs <k> <n> <qmax> <S1,S2,...> <sumsq>  (manual)
'use strict';

const C3 = (k) => (BigInt(k) * BigInt(k - 1) * BigInt(k - 2)) / 6n;

function momentCandidates(k, n) {
  const D = k * k - 5 * k + 8;
  const A = (k * k * (k - 3) * (k - 3)) / 4 - (k - 2);
  const N = (2n * BigInt(n) * BigInt(n + 1) * BigInt(2 * n + 1)) / 3n;
  const Smax = Math.floor((6 * n) / (k * (k - 3)));
  const out = [];
  for (let S = 0; S <= Smax; S++) {
    const num = N + 2n * BigInt(A) * BigInt(S) * BigInt(S);
    if (num % BigInt(D) === 0n) {
      const sq = num / BigInt(D);
      // parity: sum(t^2) = S (mod 2)
      if (((sq % 2n) + 2n) % 2n === BigInt(((S % 2) + 2) % 2)) out.push({ S, sq });
    }
  }
  return out; // S >= 0 only; +-S both possible (sq depends on S^2)
}

function boardResidueCounts(n, q) {
  // closed form: #p in [-n, n] with p === r (mod q), computed O(q) not O(n)
  // (the naive loop was the bottleneck for k=7887, n ~ 4.1e10)
  const B = new Array(q).fill(0);
  for (let r = 0; r < q; r++) {
    const nonneg = Math.floor((n - r) / q) + 1; // p = r, r+q, ... <= n
    const rr = (q - r) % q; // x with -x === r (mod q)
    const neg = rr === 0 ? Math.floor(n / q) : Math.floor((n - rr) / q) + 1;
    B[r] = nonneg + neg;
  }
  return B;
}
function C(a, b) { if (b < 0 || b > a) return 0; let r = 1; for (let i = 0; i < b; i++) r = r * (a - i) / (i + 1); return Math.round(r); }
function tripleCounts(c, q) {
  const tri = new Array(q).fill(0);
  for (let a = 0; a < q; a++) {
    if (c[a] < 1) continue;
    for (let b = a; b < q; b++) {
      if (c[b] < 1 || (b === a && c[a] < 2)) continue;
      for (let d = b; d < q; d++) {
        if (c[d] < 1) continue;
        if (d === b && b === a) { if (c[a] < 3) continue; }
        else if (d === b) { if (c[b] < 2) continue; }
        else if (b === a) { if (c[a] < 2) continue; }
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

// exact-accounting + moment check of one distribution
function distOK(c, q, B, Smod, sqMod, suMod) {
  // moment constraints
  let sm = 0, sqm = 0;
  for (let r = 0; r < q; r++) { sm = (sm + c[r] * r) % q; sqm = (sqm + c[r] * ((r * r) % q)) % q; }
  if (sm !== Smod || sqm !== sqMod) return false;
  // exact accounting: tri[s] = ext[-s] + [s == su]
  const tri = tripleCounts(c, q);
  for (let s = 0; s < q; s++) {
    const ext = B[(q - s) % q] - c[(q - s) % q];
    const want = ext + (s === suMod ? 1 : 0);
    if (tri[s] !== want) return false;
  }
  return true;
}

// enumerate all distributions passing (1)-(3) for a given S candidate
function countFeasible(n, k, q, B, S, sq) {
  const Smod = ((S % q) + q) % q;
  const sqMod = Number(((sq % BigInt(q)) + BigInt(q)) % BigInt(q));
  const suMod = Number((((BigInt(S) * BigInt(k * (k - 3) / 2)) % BigInt(q)) + BigInt(q)) % BigInt(q));
  // joint DP: reach[idx] = array over cnt of Uint8Array(q*q) of reachable (sm, sqm)
  // build from idx = q-1 down
  const reach = new Array(q + 1);
  reach[q] = new Array(k + 1);
  for (let cnt = 0; cnt <= k; cnt++) {
    reach[q][cnt] = new Uint8Array(q * q);
    if (cnt === 0) reach[q][cnt][0] = 1;
  }
  for (let idx = q - 1; idx >= 0; idx--) {
    reach[idx] = new Array(k + 1);
    for (let cnt = 0; cnt <= k; cnt++) {
      const cur = new Uint8Array(q * q);
      const cap = Math.min(cnt, B[idx]);
      for (let v = 0; v <= cap; v++) {
        const tail = reach[idx + 1][cnt - v];
        const smAdd = (v * idx) % q, sqAdd = (v * ((idx * idx) % q)) % q;
        for (let s1 = 0; s1 < q; s1++) {
          const base1 = s1 * q;
          for (let s2 = 0; s2 < q; s2++) {
            if (tail[base1 + s2]) {
              cur[((s1 + smAdd) % q) * q + ((s2 + sqAdd) % q)] = 1;
            }
          }
        }
      }
      reach[idx][cnt] = cur;
    }
  }
  // DFS with pruning
  const c = new Array(q).fill(0);
  let count = 0, one = null;
  const total = B.reduce((a, b) => a + b, 0);
  if (total - k !== C(k, 3) - 1) return { count: -1, one: null }; // not budget-1
  function rec(idx, cnt, sm, sqm) {
    if (idx === q) {
      if (cnt !== k) return;
      if (sm !== Smod || sqm !== sqMod) return;
      if (distOK(c, q, B, Smod, sqMod, suMod)) { count++; if (!one) one = [...c]; }
      return;
    }
    const cap = Math.min(k - cnt, B[idx]);
    for (let v = 0; v <= cap; v++) {
      const ncnt = cnt + v;
      const nsm = (sm + v * idx) % q;
      const nsqm = (sqm + v * ((idx * idx) % q)) % q;
      // prune: remaining residues idx+1..q-1 must reach (Smod - nsm, sqMod - nsqm) with k - ncnt
      const tail = reach[idx + 1][k - ncnt];
      const need1 = ((Smod - nsm) % q + q) % q, need2 = ((sqMod - nsqm) % q + q) % q;
      if (!tail[need1 * q + need2]) continue;
      c[idx] = v;
      rec(idx + 1, ncnt, nsm, nsqm);
      c[idx] = 0;
    }
  }
  rec(0, 0, 0, 0);
  return { count, one };
}

const args = process.argv.slice(2);
let k, n, qmax, cands;
if (args.length <= 2) {
  k = parseInt(args[0], 10);
  qmax = parseInt(args[1] || '16', 10);
  n = Number((C3(k) + BigInt(k) - 2n) / 2n);
  cands = momentCandidates(k, n);
  console.log(`# modpigeon_b1: k=${k} n=${n} (budget-1) q=2..${qmax}`);
  console.log(`# moment S-candidates (S>=0): ${cands.map(c => `S=±${c.S} sumsq=${c.sq}`).join(', ') || 'NONE -> integrality kill'}`);
} else {
  k = parseInt(args[0], 10); n = parseInt(args[1], 10);
  qmax = parseInt(args[2], 10);
  const Ss = args[3].split(',').map(Number);
  const sq = BigInt(args[4]);
  cands = Ss.map(S => ({ S: Math.abs(S), sq }));
  console.log(`# modpigeon_b1: k=${k} n=${n} q=2..${qmax} manual S=${args[3]} sumsq=${args[4]}`);
}
if (cands.length === 0) {
  console.log(`RESULT: k=${k} n=${n}: KILLED by moment integrality (no S candidate)`);
  process.exit(0);
}
let killed = false;
for (let q = 2; q <= qmax && !killed; q++) {
  const B = boardResidueCounts(n, q);
  let tot = 0, witnesses = [];
  for (const cand of cands) {
    const r = countFeasible(n, k, q, B, cand.S, cand.sq);
    if (r.count < 0) { console.log(`q=${q}: NOT budget-1?!`); process.exit(1); }
    tot += r.count;
    if (r.one) witnesses.push(`S=${cand.S >= 0 ? (cand.S === 0 ? '0' : '±' + cand.S) : cand.S}:${r.one.join(',')}`);
  }
  console.log(`q=${q}: moment+exact feasible distributions = ${tot}${witnesses.length ? ' e.g. ' + witnesses[0] : ''}`);
  if (tot === 0) {
    console.log(`RESULT: k=${k} n=${n}: KILLED at q=${q} (moment-constrained exact accounting)`);
    killed = true;
  }
}
if (!killed) console.log(`RESULT: k=${k} n=${n}: survives moment+exact accounting for all q=2..${qmax} (counting-feasible, NOT an existence claim)`);
