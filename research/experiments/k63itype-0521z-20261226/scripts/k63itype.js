// k63itype.js - I-type k=3 census at q0=6 (K63 step 4: I-type M-form classification)
// For M odd, 3∤M, all prime factors ≡ 1 (mod 4) (INERT-FREE frame), with ≥1 I-type
// prime (≡ 5 mod 12), enumerate all norm-M Gaussian-integer elements and count class
// points k at q0=6 (w0x ∈ {1,5}) by direct point enumeration (ground truth).
// Mode:
//   census BOUND          all M ≤ BOUND with ≥1 I-type prime: k for both w0x, k=3 forms
//   control              M=12325 (expect k=3, Dx=3, z=-4) and M=116365 (expect k=3)
// Prime subtypes mod 3 (for the goodness theory):
//   R1: p ≡ 1 (mod 12), π ≡ ±1 (mod 3)   [split-independent residue]
//   Ri: p ≡ 1 (mod 12), π ≡ ±i (mod 3)   [residue flips with split parity]
//   D:  p ≡ 5 (mod 12), π ≡ ±1±i (mod 3) [I-type]
// Shape invariants (same as k63pq2 kit): class points at center (w0x/6, 0) are
// (x, y) = ((A+w0x)/6, S/6); for k=3, X = x-range, T = sum of two largest y,
// Dx/Dy/z from the bb/aa extreme pair (see analyze()). kernel 形 = (z, Dx, Dy);
// the q0=6 target kernel is (-3, 3, 0). gaps = x-gaps of the x-sorted points
// (scaled coords).
// formTally: exponent-multiset pattern, exponents sorted ascending,
//   '*' for e=1, '^' for e≥2 (e.g. 5^2*17*29 → (1,1,2) → "**^").
// Node.js stdlib only. Deterministic. All coordinates < 2^53 exact.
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
function repOf(p) {
  for (let a = 1; a * a < p; a++) { const b2 = p - a * a, b = Math.sqrt(b2); if (Number.isInteger(b) && b > 0) return [a, b]; }
  throw new Error('no rep ' + p);
}
function factorize(M) {
  const out = []; let m = M;
  for (let p = 2; p * p <= m; p++) if (m % p === 0) { let e = 0; while (m % p === 0) { m /= p; e++; } out.push({ p, e }); }
  if (m > 1) out.push({ p: m, e: 1 });
  return out;
}

const gmul = (a, b) => [a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0]];
const gconj = a => [a[0], -a[1]];

// all norm-M elements (one per exponent tuple), first-quadrant reps
function allNormM(factors) {
  let ws = [[1, 0]];
  for (const { e, rep } of factors) {
    const next = [];
    let pow = [[1, 0]], powc = [[1, 0]];
    for (let i = 1; i <= e; i++) { pow[i] = gmul(pow[i - 1], rep); powc[i] = gmul(powc[i - 1], gconj(rep)); }
    for (const w of ws) for (let a = 0; a <= e; a++) next.push(gmul(w, gmul(pow[a], powc[e - a])));
    ws = next;
  }
  return ws;
}

// class points at q0=6, center (w0x/6, 0): all norm-M elems w=(A,S), S>0, S=0 mod 6, A ≡ kx mod 6
function classPoints(ws, q0, w0x) {
  const kx = ((q0 - w0x) % q0 + q0) % q0;
  const seen = new Set(), pts = [];
  for (const w of ws) for (const base of [w, gconj(w)]) {
    let z = base;
    for (let u = 0; u < 4; u++) {
      const A = z[0], S = z[1];
      if (S > 0 && S % q0 === 0 && ((A % q0) + q0) % q0 === kx) {
        const key = A + ',' + S;
        if (!seen.has(key)) { seen.add(key); pts.push([(A + w0x) / q0, S / q0, A, S]); }
      }
      z = [-z[1], z[0]];
    }
  }
  pts.sort((a, b) => a[0] - b[0]);
  return pts;
}

// k=3 shape invariants (same formulas as the k63pq2 kit)
function analyze(pts) {
  const xs = pts.map(p => p[0]), ys = pts.map(p => p[1]);
  const X = Math.max(...xs) - Math.min(...xs);
  const ysort = ys.slice().sort((a, b) => b - a);
  const T = ysort[0] + ysort[1];
  const bb = xs.map((x, i) => x + ys[i]);
  const aa = xs.map((x, i) => x - ys[i]);
  let pi = 0; for (let i = 1; i < 3; i++) if (bb[i] > bb[pi]) pi = i;
  let qi = 0; for (let i = 1; i < 3; i++) if (aa[i] < aa[qi]) qi = i;
  return { X, T, Dx: X - (xs[pi] - xs[qi]), Dy: T - (ys[pi] + ys[qi]), z: aa[pi] - bb[qi] };
}

function subtype(p, rep) {
  if (p % 12 === 5) return 'D';
  const r = [((rep[0] % 3) + 3) % 3, ((rep[1] % 3) + 3) % 3];
  if (r[1] === 0) return 'R1'; // π ≡ ±1 (mod 3)
  if (r[0] === 0) return 'Ri'; // π ≡ ±i (mod 3)
  throw new Error('bad subtype ' + p);
}

function censusOne(M) {
  const fac = factorize(M);
  const factors = fac.map(({ p, e }) => ({ p, e, rep: repOf(p) }));
  const ws = allNormM(factors);
  const out = { M, fac, factors };
  for (const w0x of [1, 5]) {
    const pts = classPoints(ws, 6, w0x);
    out['k' + w0x] = pts.length;
    if (pts.length === 3) {
      const an = analyze(pts);
      out['sh' + w0x] = {
        Dx: an.Dx, Dy: an.Dy, z: an.z,
        gaps: [pts[1][0] - pts[0][0], pts[2][0] - pts[1][0]],
      };
    }
  }
  return out;
}

function main() {
  const mode = process.argv[2] || 'census';
  const bound = parseInt(process.argv[3] || '200000', 10);
  const t0 = Date.now();
  if (mode === 'control') {
    const res = { mode: 'control', cases: [] };
    for (const [M, expect] of [[12325, { k: 3, Dx: 3, z: -4 }], [116365, { k: 3 }]]) {
      const c = censusOne(M);
      const pass = c.k1 === expect.k && c.k5 === expect.k &&
        (!expect.Dx || (c.sh1.Dx === expect.Dx && c.sh5.Dx === expect.Dx)) &&
        (!expect.z || (c.sh1.z === expect.z && c.sh5.z === expect.z));
      res.cases.push({ ...c, types: c.factors.map(f => `${subtype(f.p, f.rep)}:${f.e}`).join(' '), pass });
    }
    res.allPass = res.cases.every(c => c.pass);
    fs.mkdirSync(OUT, { recursive: true });
    fs.writeFileSync(path.join(OUT, 'k63itype-control.json'), JSON.stringify(res, null, 1) + '\n');
    console.log(JSON.stringify({ mode: 'control', allPass: res.allPass, cases: res.cases.map(c => ({ M: c.M, k1: c.k1, k5: c.k5, sh1: c.sh1, pass: c.pass })) }));
    return;
  }
  // census: all M ≤ bound with ≥1 I-type prime
  const res = { mode, bound, scanned: 0, kUnequal: 0, k3: [], kTally: {}, typeTally: {}, formTally: {} };
  for (let M = 5; M <= bound; M += 2) {
    if (M % 3 === 0) continue;
    const fac = factorize(M);
    let ok = true, hasI = false;
    for (const { p } of fac) { if (p % 4 !== 1) { ok = false; break; } if (p % 12 === 5) hasI = true; }
    if (!ok || !hasI) continue;
    res.scanned++;
    const c = censusOne(M);
    if (c.k1 !== c.k5) res.kUnequal++;
    const key = c.k1 + '/' + c.k5;
    res.kTally[key] = (res.kTally[key] || 0) + 1;
    if (c.k1 === 3 && c.k5 === 3) {
      const types = c.factors.map(f => `${subtype(f.p, f.rep)}:${f.e}`).join(' ');
      const form = fac.map(f => f.e).sort((a, b) => a - b).map(e => (e === 1 ? '*' : '^')).join('');
      const facStr = fac.map(({ p, e }) => (e === 1 ? `${p}` : `${p}^${e}`)).join('*');
      res.k3.push({ M, fac: facStr, types, k1: c.k1, sh1: c.sh1, k5: c.k5, sh5: c.sh5 });
      res.typeTally[types] = (res.typeTally[types] || 0) + 1;
      res.formTally[form] = (res.formTally[form] || 0) + 1;
    }
  }
  res.elapsedSec = Math.round((Date.now() - t0) / 100) / 10;
  fs.mkdirSync(OUT, { recursive: true });
  fs.writeFileSync(path.join(OUT, `k63itype-${mode}-${bound}.json`), JSON.stringify(res, null, 1) + '\n');
  const brief = { mode, bound, scanned: res.scanned, kUnequal: res.kUnequal, kTally: res.kTally, k3Count: res.k3.length, typeTally: res.typeTally, formTally: res.formTally, elapsedSec: res.elapsedSec };
  console.log(JSON.stringify(brief).slice(0, 1500));
}
main();
