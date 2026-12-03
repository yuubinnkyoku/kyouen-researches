// w85 bf_k7.js: fully independent brute-force verification of N_k(PGL(2,q)) / N_k(PSL(2,q))
// by enumerating ALL normalized matrix representatives of PGL(2,q) (q odd prime) and
// summing, over each group element, the number of k-subsets of PG(1,q) it fixes.
// No conjugacy-class formula is used anywhere; cycle structure is computed per element.
//
// Normalization: every invertible 2x2 matrix over F_q has a != 0 or b != 0 (else det = 0),
// so each PGL element has exactly ONE representative with (a=1) or (a=0, b=1).
// PSL membership: [M] in PSL iff det(M) is a square in F_q^x (invariant under scaling).
// Usage: node bf_k7.js <prime q> [k]   (default k = 7)

'use strict';
const q = Number(process.argv[2]);
const k = Number(process.argv[3] || 7);
if (!q || q % 2 === 0) { console.error('need odd prime q'); process.exit(1); }

// inverse table mod q (q prime)
const inv = new Int32Array(q);
for (let x = 1; x < q; x++) {
  let r = 1, b = x, e = q - 2;
  while (e) { if (e & 1) r = r * b % q; b = b * b % q; e >>= 1; }
  inv[x] = r;
}
const isSq = new Uint8Array(q);
for (let x = 1; x < q; x++) isSq[x * x % q] = 1;

// Ctab[m*129 + c] = C(c, m) for m <= 7, c <= 128 (exact in Float64: C(128,7) < 2^53)
const Ctab = new Float64Array(8 * 129);
for (let m = 0; m <= k; m++) for (let c = 0; c <= 128; c++) {
  let r = 1;
  for (let i = 0; i < m; i++) { r = r * (c - i) / (i + 1); if (r === 0) break; }
  Ctab[m * 129 + c] = r;
}

const N = q + 1;
const perm = new Int32Array(N);
const vis = new Int32Array(N);
const cyc = new Int32Array(k + 1);
const dp0 = new Float64Array(k + 1), dp1 = new Float64Array(k + 1);
let stamp = 0;
let cnt = 0, cntSL = 0, S = 0, SSL = 0;

function proc(a, b, c, d) {
  const det = (a * d - b * c) % q;
  if (det === 0) return;
  cnt++;
  stamp++;
  // build the permutation of PG(1,q): points 0..q-1 finite, q = infinity
  if (a === 1) {
    for (let x = 0; x < q; x++) {
      const den = (c * x + d) % q;
      perm[x] = den === 0 ? q : (x + b) * inv[den] % q;
    }
    perm[q] = c === 0 ? q : inv[c];          // inf -> a/c = 1/c
  } else { // a = 0, b = 1
    for (let x = 0; x < q; x++) {
      const den = (c * x + d) % q;
      perm[x] = den === 0 ? q : inv[den];    // 1/(cx+d)
    }
    perm[q] = c === 0 ? q : 0;               // inf -> a/c = 0 (c != 0 since det = -c != 0)
  }
  // cycle length census
  for (let i = 0; i <= k; i++) cyc[i] = 0;
  for (let i = 0; i < N; i++) {
    if (vis[i] === stamp) continue;
    let len = 0, j = i;
    do { vis[j] = stamp; j = perm[j]; len++; } while (j !== i);
    if (len <= k) cyc[len]++;
  }
  // DP: number of k-subsets that are unions of cycles
  dp0[0] = 1; for (let j = 1; j <= k; j++) dp0[j] = 0;
  let cur = dp0, nxt = dp1;
  for (let L = 1; L <= k; L++) {
    const cL = cyc[L];
    if (!cL) continue;
    for (let j = 0; j <= k; j++) {
      let v = 0;
      for (let m = 0; m * L <= j; m++) v += cur[j - m * L] * Ctab[m * 129 + cL];
      nxt[j] = v;
    }
    const t = cur; cur = nxt; nxt = t;
  }
  const fix = cur[k];
  S += fix;
  const detsq = isSq[(det + q) % q];
  if (detsq) { cntSL++; SSL += fix; }
}

// case a = 1: (1, b, c, d)
for (let b = 0; b < q; b++) for (let c = 0; c < q; c++) for (let d = 0; d < q; d++) proc(1, b, c, d);
// case a = 0, b = 1: (0, 1, c, d)
for (let c = 0; c < q; c++) for (let d = 0; d < q; d++) proc(0, 1, c, d);

const G = q * (q * q - 1);
console.log('q=' + q + ' k=' + k + ': reps=' + cnt + ' (expect |PGL|=' + G + ')  PSLreps=' + cntSL + ' (expect ' + G / 2 + ')');
console.log('SPGL=' + S + '  N_k(PGL)=' + S / G);
console.log('SPSL=' + SSL + '  N_k(PSL)=' + (2 * SSL) / G);
if (cnt !== G || cntSL !== G / 2 || S % G !== 0 || (2 * SSL) % G !== 0) { console.log('FAIL: non-integer or count mismatch'); process.exit(1); }
console.log('OK: both counts integral');
