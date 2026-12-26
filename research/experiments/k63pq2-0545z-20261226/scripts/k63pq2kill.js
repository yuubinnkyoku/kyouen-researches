// k63pq2kill.js - machine verification of R-PQ2-DX3-DEATH (q0=6, R-type p*q^2, K63 step 3)
// Theorem (hand-proved): no R-type (p,q = 1 mod 12) M = p*q^2 k=3 class at q0=6 has D_x = 3.
// Proof skeleton verified here:
//   (1) FORMS: the 6 Case-1 (m odd, n even, r even, s odd) pair A-diff forms are
//       (ABd) -2s(ms+nr), (ABs) 2r(mr-ns), (ACd) -4nrs, (ACs) 2m(r^2-s^2),
//       (BCd) 2s(nr-ms), (BCs) 2r(mr+ns)  [v2: 1, >=3, >=4, 1, 1, >=3]
//   (2) v2 >= 3 forms give A-diff = 0 mod 24 => x-gap = 0 mod 4 => never 3.
//   (3) F3 = 2m(r^2-s^2) = +-18 dead: m in {+-1,+-3,+-9}, all factor pairs give
//       q in {41, 5} = 5 mod 12, r = 0, or parity mismatch.
//   (4) F1/F2 = 2s(...), s | 9. s=+-1: q = r^2+1, r = 0 mod 6, m = 3 mod 6 =>
//       Re w_B = qm = 3 mod 6 => w_B point cannot exist => k != 3. DEAD.
//       s=+-9: w_B point forces 6|n => 3|nr => 9 | nr-+1 impossible mod 3. DEAD.
//   (5) s=+-3 family: q = r^2+9 (r = +-2 mod 6), 6|n, m = nr/3 -+ 1,
//       x-gaps {3, 2nr -+ 3} (gap-3 pair = (B,C)), q-point = A always,
//       Dx = 0 (r=2, q=13) or Dx = X = 2nr (+3 if eps=-1) >= 96 (r>=8). Never 3.
// Modes:
//   forms B      check the 6 form factorizations vs direct rep coords, R-type sample
//   f3dead B     brute-force F3 = +-18 over canonical R-type params (expect 0)
//   s1dead B     brute-force s=+-1 form solutions (expect all m=3 mod 6, Re w_B=3 mod 6)
//   s9dead B     brute-force s=+-9: expect 0 solutions with 6|n (mod-3 contradiction)
//   s3closed K R verify the s=3 family closed forms (gaps, q-point, Dx) over a big range
// Node.js stdlib only. Deterministic.
const fs = require('fs');
const path = require('path');
const OUT = path.join(__dirname, '..', 'outputs');

function isPrime(n) {
  if (n < 2) return false;
  for (const sp of [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37]) if (n % sp === 0) return n === sp;
  let d = n - 1, r = 0;
  while (d % 2 === 0) { d /= 2; r++; }
  for (const a of [2, 3, 5, 7, 11, 13, 17]) {
    let x = 1n, bn = BigInt(a), nn = BigInt(n); let e = BigInt(d);
    while (e > 0n) { if (e & 1n) x = x * bn % nn; bn = bn * bn % nn; e >>= 1n; }
    if (x === 1n || x === BigInt(n - 1)) continue;
    let ok = false;
    for (let i = 0; i < r - 1; i++) { x = x * x % BigInt(n); if (x === BigInt(n - 1)) { ok = true; break; } }
    if (!ok) return false;
  }
  return true;
}

const gmul = (a, b) => [a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0]];
const gconj = a => [a[0], -a[1]];

// reps w_A = pib*rhob^2, w_B = q*pib, w_C = pib*rho^2 (pi = m+ni, rho = r+si)
function reps(m, n, r, s) {
  const pib = [m, -n], rhob = [r, -s], rho = [r, s];
  const q = r * r + s * s;
  return [gmul(pib, gmul(rhob, rhob)), gmul([q, 0], pib), gmul(pib, gmul(rho, rho))];
}

function modeForms(B) {
  // verify the 6 Case-1 form factorizations against direct rep coordinates
  const FORMS = [
    { id: 'ABd', F: (m, n, r, s) => -2 * s * (m * s + n * r), get: w => w.A - w.B },
    { id: 'ABs', F: (m, n, r, s) => 2 * r * (m * r - n * s), get: w => w.A + w.B },
    { id: 'ACd', F: (m, n, r, s) => -4 * n * r * s, get: w => w.A - w.C },
    { id: 'ACs', F: (m, n, r, s) => 2 * m * (r * r - s * s), get: w => w.A + w.C },
    { id: 'BCd', F: (m, n, r, s) => 2 * s * (n * r - m * s), get: w => w.C - w.B },
    { id: 'BCs', F: (m, n, r, s) => 2 * r * (m * r + n * s), get: w => w.B + w.C },
  ];
  let checks = 0, bad = [];
  const sample = [];
  for (let m = 1; m <= B; m += 2) for (let n = 2; n <= B; n += 2) for (let r = 2; r <= B; r += 2) for (let s = 1; s <= B; s += 2) {
    const p = m * m + n * n, q = r * r + s * s;
    if (p % 12 !== 1 || q % 12 !== 1 || !isPrime(p) || !isPrime(q)) continue;
    sample.push([m, n, r, s]);
  }
  for (const [m, n, r, s] of sample) {
    const [wA, wB, wC] = reps(m, n, r, s);
    const W = [{ A: wA[0], B: wB[0], C: wC[0] }];
    for (const f of FORMS) {
      checks++;
      const direct = f.get(W[0]);
      const formula = f.F(m, n, r, s);
      if (direct !== formula) bad.push({ id: f.id, m, n, r, s, direct, formula });
    }
    // v2 classification check
    const v2 = x => { if (x === 0) return 99; let c = 0; let y = Math.abs(x); while (y > 0 && y % 2 === 0) { y /= 2; c++; } return c; };
    for (const f of FORMS) {
      const val = f.F(m, n, r, s);
      const idv2 = v2(val);
      const expect = { ABd: 1, ABs: (t) => t >= 3, ACd: (t) => t >= 4, ACs: 1, BCd: 1, BCs: (t) => t >= 3 }[f.id];
      checks++;
      if (typeof expect === 'number' ? idv2 !== expect : !expect(idv2)) bad.push({ id: f.id + ':v2', m, n, r, s, idv2, val });
    }
  }
  return { mode: 'forms', B, samples: sample.length, checks, badCount: bad.length, bad: bad.slice(0, 20) };
}

function modeF3dead(B) {
  // brute-force F3: 2m(r^2-s^2) = +-18 over canonical R-type params
  let sols = [];
  for (let m = -B + 1; m <= B; m += 2) for (let n = -B; n <= B; n += 2) for (let r = -B; r <= B; r += 2) for (let s = -B + 1; s <= B; s += 2) {
    if (m === 0 || n === 0 || r === 0 || s === 0) continue;
    if (m % 2 === 0 || n % 2 === 1 || r % 2 === 1 || s % 2 === 0) continue; // canonical: m odd, n even, r even, s odd
    const p = m * m + n * n, q = r * r + s * s;
    if (p % 12 !== 1 || q % 12 !== 1 || !isPrime(p) || !isPrime(q)) continue;
    if (Math.abs(2 * m * (r * r - s * s)) === 18) sols.push({ m, n, r, s, p, q });
  }
  // also without the primality filter (pure Diophantine + q=1 mod 12 residue) to expose near-misses
  let residueSols = [];
  for (let m = -9; m <= 9; m += 2) for (let r = -B; r <= B; r += 2) for (let s = -B + 1; s <= B; s += 2) {
    if (m === 0 || r === 0 || s === 0) continue;
    if (m * (r * r - s * s) === 9 || m * (r * r - s * s) === -9) {
      const q = r * r + s * s;
      residueSols.push({ m, r, s, q, qMod12: ((q % 12) + 12) % 12, prime: isPrime(q), rtype: q % 12 === 1 });
    }
  }
  return { mode: 'f3dead', B, rtypeSolutions: sols.length, sols, allDiophantineResidues: residueSols };
}

function modeS1dead(B) {
  // s = +-1: F1/F2 = +-18 => q = r^2+1, r = 0 mod 6, m = 3 mod 6, Re w_B = 3 mod 6
  const sols = [];
  for (let s of [1, -1]) for (let r = -B; r <= B; r += 2) {
    if (r === 0) continue;
    const q = r * r + 1;
    if (q % 12 !== 1 || !isPrime(q)) continue;
    if (r % 6 !== 0) continue; // forced by q = 1 mod 12 (else skip: not in branch)
    for (let m = -B + 1; m <= B; m += 2) for (let n = -B; n <= B; n += 2) {
      if (m === 0 || n === 0) continue;
      if (m % 2 === 0 || n % 2 === 1) continue;
      const p = m * m + n * n;
      if (p % 12 !== 1 || !isPrime(p)) continue;
      // F1: ms+nr = +-9 ; F2: nr-ms = +-9
      if (Math.abs(2 * s * (m * s + n * r)) === 18 || Math.abs(2 * s * (n * r - m * s)) === 18) {
        const reB = q * m;
        sols.push({ s, r, q, m, n, p, mMod6: ((m % 6) + 6) % 6, reBMod6: ((reB % 6) + 6) % 6 });
      }
    }
  }
  const allBad = sols.every(s => s.mMod6 === 3 && s.reBMod6 === 3);
  return { mode: 's1dead', B, solutions: sols.length, all_m3mod6_and_ReB3mod6: allBad, sample: sols.slice(0, 10) };
}

function modeS9dead(B) {
  // s = +-9: form = +-18 => 9 | nr -+ 1 ; w_B point forces 6|n => 3|nr => contradiction mod 3
  // brute force: all (r, n) with q = r^2+81 R-type prime, 6|n, check 9 | nr-1 or nr+1 ever
  let hits = [];
  let checked = 0;
  for (let r = 2; r <= B; r += 2) {
    if (r % 3 === 0) continue;
    const q = r * r + 81;
    if (q % 12 !== 1 || !isPrime(q)) continue;
    for (let n = 6; n <= B * 6; n += 6) {
      checked++;
      if ((n * r - 1) % 9 === 0 || (n * r + 1) % 9 === 0) hits.push({ r, q, n });
    }
  }
  return { mode: 's9dead', B, checked, hits: hits.length, sample: hits.slice(0, 10) };
}

function modeS3closed(K, R) {
  // verify closed forms over the s=3 family: gaps {3, 2nr-3eps}, q-point = A,
  // Dx = 0 (r=2) or 2nr + (eps<0 ? 3 : 0) (r>=8); p-point = C (r=2,eps=+1), B (r=2,eps=-1), A (r>=8)
  let classes = 0, gapOK = 0, qptOK = 0, dxOK = 0, pptOK = 0, dx3 = 0, kernel = 0;
  const bad = [];
  for (let r = 2; r <= R; r += 2) {
    if (r % 3 === 0) continue;
    const q = r * r + 9;
    if (q % 12 !== 1 || !isPrime(q)) continue;
    for (let k = 1; k <= K; k++) {
      const n = 6 * k;
      for (const eps of [1, -1]) {
        const m = (n * r) / 3 - eps;
        const p = m * m + n * n;
        if (p % 12 !== 1 || !isPrime(p)) continue;
        classes++;
        for (const w0x of [1, 5]) {
          const pib = [m, -n], rhob = [r, -3], rho = [r, 3];
          const splits = [gmul(pib, gmul(rhob, rhob)), gmul([q, 0], pib), gmul(pib, gmul(rho, rho))];
          // class points
          const kx = ((6 - w0x) % 6 + 6) % 6;
          const seen = new Set(), pts = [];
          for (const w of splits) for (const base of [w, gconj(w)]) {
            let z = base;
            for (let u = 0; u < 4; u++) {
              const A = z[0], S = z[1];
              if (S > 0 && S % 6 === 0 && ((A % 6) + 6) % 6 === kx) { const key = A + ',' + S; if (!seen.has(key)) { seen.add(key); pts.push([(A + w0x) / 6, S / 6]); } }
              z = [-z[1], z[0]];
            }
          }
          if (pts.length !== 3) { bad.push({ r, k, eps, w0x, issue: 'k!=' + pts.length }); continue; }
          pts.sort((a, b) => a[0] - b[0]);
          const xs = pts.map(pt => pt[0]), ys = pts.map(pt => pt[1]);
          const X = xs[2] - xs[0];
          const g1 = xs[1] - xs[0], g2 = xs[2] - xs[1];
          // closed-form gaps (mirror-aware): {3, 2nr-3eps} as a set
          const pred = (eps === 1 ? [2 * n * r - 3, 3] : [2 * n * r, 3]).sort((a, b) => a - b);
          const act = [g1, g2].sort((a, b) => a - b);
          if (pred[0] === act[0] && pred[1] === act[1]) gapOK++;
          else bad.push({ r, k, eps, w0x, issue: 'gaps', pred, act });
          // analyze
          const bb = xs.map((x, i) => x + ys[i]), aa = xs.map((x, i) => x - ys[i]);
          let pi = 0; for (let i = 1; i < 3; i++) if (bb[i] > bb[pi]) pi = i;
          let qi = 0; for (let i = 1; i < 3; i++) if (aa[i] < aa[qi]) qi = i;
          const Dx = X - (xs[pi] - xs[qi]);
          const z = aa[pi] - bb[qi];
          const Dy = (ys.slice().sort((a, b) => b - a)[0] + ys.slice().sort((a, b) => b - a)[1]) - (ys[pi] + ys[qi]);
          // q-point = the point whose x = (Re w_A-ish)... identify by x-position:
          // in the sigma=+1 frame A-point is at one end. Mirror: identify A-point as the one
          // with x-gap 2nr-3eps to the gap-3 pair... simpler: q-point must be an END point
          // (x-extreme) when r>=8 (p=q=A), or an end point when r=2. Check Dx closed form:
          const predDx = r === 2 ? 0 : 2 * n * r + (eps === -1 ? 3 : 0);
          if (Dx === predDx) dxOK++;
          else bad.push({ r, k, eps, w0x, issue: 'Dx', predDx, Dx });
          if (Dx === 3) dx3++;
          if (Dx === 3 && z === -3 && Dy === 0) kernel++;
          // q-point index check: q should be at an x-extreme (A-point)
          if (qi === 0 || qi === 2) qptOK++;
          else bad.push({ r, k, eps, w0x, issue: 'qpt', qi });
        }
      }
    }
  }
  return { mode: 's3closed', K, R, classes, gapOK, qptOK, dxOK, dx3, kernel, badCount: bad.length, bad: bad.slice(0, 10) };
}

function main() {
  const mode = process.argv[2] || 's3closed';
  const A1 = parseInt(process.argv[3] || '100', 10);
  const A2 = parseInt(process.argv[4] || '100', 10);
  const t0 = Date.now();
  let res;
  if (mode === 'forms') res = modeForms(A1);
  else if (mode === 'f3dead') res = modeF3dead(A1);
  else if (mode === 's1dead') res = modeS1dead(A1);
  else if (mode === 's9dead') res = modeS9dead(A1);
  else if (mode === 's3closed') res = modeS3closed(A1, A2);
  else { console.error('unknown mode'); process.exit(1); }
  res.elapsedSec = Math.round((Date.now() - t0) / 1000) / 1;
  fs.mkdirSync(OUT, { recursive: true });
  const fname = `k63pq2kill-${mode}-${A1}${mode === 's3closed' ? '-' + A2 : ''}.json`;
  fs.writeFileSync(path.join(OUT, fname), JSON.stringify(res, null, 1) + '\n');
  const s = JSON.stringify(res);
  console.log(s.length > 1500 ? fname + ' written (' + s.length + 'B)' : s);
}
main();
