#!/usr/bin/env node
// whyks.js — diagnostic stage tracer for verifyTB. Identical to the published
// ksolve.js v2 (research/experiments/mncase-1100z-20261226/scripts/ksolve.js, K3432/K3433)
// except for the added whyTB() function and its 'why' CLI mode, which report the FIRST
// failing verification stage (window/parity/A1-odd/primitivity/disc/y3-order/roster/
// classSize/wantMatch/D-identity) for a candidate (h,t,b). No published behavior changed.
// Original header follows.
//
// Reduction chain (universal, hand-proven; see README of the published kit):
//   kernel-side k=3 class with D = h at q0 = 2h, standard configuration
//   -> h-gap family pair (t, b), t = y2-y1, b = y2+y1, t > h, b > t, t === b (mod 2)
//   -> A1 = tb + h^2, A2 = tb - h^2, A3 = A1 - 2h(y2+y3), A1 - A3 = B2 + B3
//   -> master quadratic in y3: 2h*y3^2 + (2h*y2 - P - h^2)*y3 + hP - y2(P+h^2) = 0
//   -> disc = [(t+h)(b+h)]^2 - 8h^2*tb must be a square
//   -> (m,n) system: m + n = (t+h)(b+h), mn = 2h^2*tb  (disc = (n-m)^2 automatic)
//   -> k-parametrization (k = tb/m integer, all verified witnesses so far):
//      m = tb/k, n = 2k*h^2, ((k-1)t + kh)((k-1)b + kh) = k*h^2*(2k^2-2k+1)
//   -> Case-A m-scan (COMPLETE for m < 2h^2*t/(t+h), any b): for each
//      1 <= m < 2h^2 the admissible t form a finite window (t_-, t_+) where
//      t_+- = [mh +- sqrt(m((m-h^2)^2 + h^4))]/(2h^2 - m), and
//      b = m(h(t+h) - m) / ((2h^2 - m)t - mh).
//
// Verification is factorization-based and exact at any size: factor
// M = (t^2+h^2)(b^2+h^2) (Pollard rho), build the Gaussian prime
// factorization, enumerate ALL representations, extract the complete
// good-pair roster (o odd, B = 2h*y), and require the target class to have
// EXACTLY the 3 constructed points with shape (z,Dx,Dy) = (-h,h,0), D = h,
// primitivity, and both D identities (Dpred = Dabs = D).
'use strict';

function gcd(a, b) { a = Math.abs(a); b = Math.abs(b); while (b) { [a, b] = [b, a % b]; } return a; }
function gcdBig(a, b) { while (b) { [a, b] = [b, a % b]; } return a; }
function bigAbs(n) { return n < 0n ? -n : n; }

// ---- Miller-Rabin + Pollard-Brent rho (BigInt) ----------------------------
function millerRabin(n) {
  if (n < 2n) return false;
  for (const p of [2n, 3n, 5n, 7n, 11n, 13n, 17n, 19n, 23n, 29n, 31n, 37n]) {
    if (n === p) return true;
    if (n % p === 0n) return false;
  }
  let d = n - 1n, r = 0n;
  while (d % 2n === 0n) { d /= 2n; r++; }
  for (const a of [2n, 3n, 5n, 7n, 11n, 13n, 17n, 19n, 23n, 29n, 31n, 37n]) {
    let x = 1n, e = d, base = a % n;
    while (e > 0n) { if (e & 1n) x = x * base % n; base = base * base % n; e >>= 1n; }
    if (x === 1n || x === n - 1n) continue;
    let ok = false;
    for (let i = 1n; i < r; i++) { x = x * x % n; if (x === n - 1n) { ok = true; break; } }
    if (!ok) return false;
  }
  return true;
}
function pollardBrent(n) {
  if (n % 2n === 0n) return 2n;
  if (n % 3n === 0n) return 3n;
  let seed = 1n;
  while (true) {
    let y = 2n, x, c = seed, m = 128n, g = 1n, r = 1n, q = 1n, ys;
    while (g === 1n) {
      x = y;
      for (let i = 0n; i < r; i++) y = (y * y + c) % n;
      for (let i = 0n, j = 0n; j < r && g === 1n;) {
        ys = y;
        const lim = m < r - j ? m : r - j;
        for (i = 0n; i < lim; i++) { y = (y * y + c) % n; q = q * bigAbs(x - y) % n; }
        g = gcdBig(q, n);
        j += m;
      }
      r <<= 1n;
    }
    if (g === n) { g = 1n; y = ys; while (g === 1n) { y = (y * y + c) % n; g = gcdBig(bigAbs(x - y), n); } }
    if (g !== n) return g;
    seed++;
  }
}
function factorBig(n) {
  const n0 = n;
  const f = new Map();
  const push = (p, e) => f.set(p, (f.get(p) || 0) + e);
  for (const p of [2n, 3n, 5n, 7n, 11n, 13n]) { while (n % p === 0n) { push(p, 1); n /= p; } }
  const stack = n > 1n ? [n] : [];
  while (stack.length) {
    const v = stack.pop();
    if (v === 1n) continue;
    if (millerRabin(v)) { push(v, 1); continue; }
    const g = pollardBrent(v);
    stack.push(g, v / g);
  }
  let prod = 1n; for (const [p, e] of f) prod *= p ** BigInt(e);
  if (prod !== n0) throw new Error('factorBig mismatch ' + n0);
  return f;
}

// ---- Gaussian prime over p === 1 (mod 4) ---------------------------------
function sqrtMinus1(p) {
  for (let g = 2n; g < p; g++) {
    let x = 1n, e = (p - 1n) / 4n, base = g % p;
    while (e > 0n) { if (e & 1n) x = x * base % p; base = base * base % p; e >>= 1n; }
    if ((x * x) % p === p - 1n) return x;
  }
  throw new Error('no sqrt(-1) for ' + p);
}
function gaussianPrime(p) {
  const x = sqrtMinus1(p);
  let r0 = [p, 0n], r1 = [x % p, 1n];
  let guard = 0;
  while (guard++ < 200) {
    const n1 = r1[0] * r1[0] + r1[1] * r1[1];
    if (n1 === p) return r1;
    const num0 = r0[0] * r1[0] + r0[1] * r1[1];
    const num1 = -r0[0] * r1[1] + r0[1] * r1[0];
    const q0 = num0 / n1, q1 = num1 / n1;
    const qq0 = num0 - q0 * n1 > n1 / 2n ? q0 + 1n : q0;
    const qq1 = num1 - q1 * n1 > n1 / 2n ? q1 + 1n : q1;
    const r2 = [r0[0] - qq0 * r1[0] + qq1 * r1[1], r0[1] - qq0 * r1[1] - qq1 * r1[0]];
    const n2 = r2[0] * r2[0] + r2[1] * r2[1];
    if (n2 >= n1 || n2 === 0n) break; // fall through to brute search
    r0 = r1; r1 = r2;
  }
  for (let a = 1n; a * a < p; a++) { const b2 = p - a * a; const b = isqrtN(b2); if (b * b === b2) return [a, b]; }
  throw new Error('gaussianPrime fail ' + p);
}
function gmul(a, b) { return [a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0]]; }
function isqrtN(n) {
  if (n < 0n) return -1n;
  if (n < 2n) return n;
  let x = n, y = (n + 1n) / 2n;
  while (y < x) { x = y; y = (x + n / x) / 2n; }
  return x;
}

// ---- full rep roster of M = (t^2+h^2)(b^2+h^2) ----------------------------
function repRoster(h, t, b) {
  const fa = factorBig(BigInt(t) * BigInt(t) + BigInt(h * h));
  const fb = factorBig(BigInt(b) * BigInt(b) + BigInt(h * h));
  const fall = new Map();
  for (const [p, e] of fa) fall.set(p, (fall.get(p) || 0) + e);
  for (const [p, e] of fb) fall.set(p, (fall.get(p) || 0) + e);
  let inertBase = 1n;
  const splitPow = [];
  let combos = 1;
  for (const [p, e] of fall) {
    const pr = Number(p % 4n); // exact residue even for primes > 2^53
    if (pr === 3) {
      if (e % 2 !== 0) return { reps: [], inertOdd: true };
      inertBase *= p ** BigInt(e / 2);
    } else if (pr === 1) {
      const pi = gaussianPrime(p);
      const powers = [];
      const pib = [pi[0], -pi[1]];
      let pij = [1n, 0n];
      for (let j = 0; j <= e; j++) {
        let r = [1n, 0n], cnt = e - j, pb = [pib[0], pib[1]];
        while (cnt > 0) { if (cnt & 1) r = gmul(r, pb); pb = gmul(pb, pb); cnt >>= 1; }
        powers.push(gmul(pij, r));
        pij = gmul(pij, pi);
      }
      splitPow.push({ p, e, pi, powers });
      combos *= (e + 1);
      if (combos > 200000) return { reps: [], tooMany: true };
    } else throw new Error('prime 2 in M (impossible: M odd)');
  }
  const reps = [];
  const idx = splitPow.map(() => 0);
  while (true) {
    let re = inertBase, im = 0n;
    for (let s = 0; s < splitPow.length; s++) {
      const g = splitPow[s].powers[idx[s]];
      const nre = re * g[0] - im * g[1];
      const nim = re * g[1] + im * g[0];
      re = nre; im = nim;
    }
    reps.push([re, im]);
    let s = splitPow.length - 1;
    while (s >= 0) { idx[s]++; if (idx[s] <= splitPow[s].e) break; idx[s] = 0; s--; }
    if (s < 0) break;
  }
  return { reps, splitPow, inertBase };
}

function goodPairsFromRoster(roster, h) {
  const q0 = BigInt(2 * h);
  const seen = new Set();
  const out = [];
  for (const [re, im] of roster.reps) {
    for (const u of [[1n, 0n], [0n, 1n], [-1n, 0n], [0n, -1n]]) {
      const g = gmul(u, [re, im]);
      const A = g[0], B = g[1];
      if (B <= 0n) continue;
      if ((bigAbs(A)) % 2n !== 1n) continue;
      if (B % q0 !== 0n) continue;
      const y = B / q0;
      if (y < 1n) continue;
      const o = bigAbs(A);
      const key = o.toString() + '/' + y.toString();
      if (seen.has(key)) continue;
      seen.add(key);
      out.push([o, y]);
    }
  }
  return out;
}

// ---- exact BigInt shape analysis -----------------------------------------
function analyzeB(pts) { // pts: [[BigInt, BigInt], ...]
  const xs = pts.map(p => p[0]), ys = pts.map(p => p[1]);
  const X = bigMax(xs) - bigMin(xs);
  const T = bigMax(ys) + bigSecond(ys);
  const S = X > T ? X : T;
  const b = xs.map((x, i) => x + ys[i]);
  const a = xs.map((x, i) => x - ys[i]);
  const Ufull = bigMax(b) - bigMin(a);
  const D = 2n * S - Ufull;
  let pi = 0; for (let i = 1; i < 3; i++) if (b[i] > b[pi]) pi = i;
  let qi = 0; for (let i = 1; i < 3; i++) if (a[i] < a[qi]) qi = i;
  const Dx = X - (xs[pi] - xs[qi]);
  const Dy = T - (ys[pi] + ys[qi]);
  const z = a[pi] - b[qi];
  const Dpred = 2n * (Dy > Dx + z ? Dy : Dx + z) - z;
  const Dabs = bigAbs(X - T) + Dx + Dy;
  return { X, T, D, Dx, Dy, z, Dpred, Dabs, Ufull };
}
function bigMax(v) { let m = v[0]; for (let i = 1; i < v.length; i++) if (v[i] > m) m = v[i]; return m; }
function bigMin(v) { let m = v[0]; for (let i = 1; i < v.length; i++) if (v[i] < m) m = v[i]; return m; }
function bigSecond(v) { let m = v[0], s = v[1]; if (s > m) { [m, s] = [s, m]; } for (let i = 2; i < v.length; i++) if (v[i] > s) { if (v[i] > m) { s = m; m = v[i]; } else s = v[i]; } return s; }

// ---- full verification of one (t, b, h); returns [] or list of hits -------
function verifyTB(h, t, b) {
  const q0 = 2 * h, q0n = BigInt(q0);
  if (t <= h || b <= t) return [];
  if ((t - b) % 2 !== 0) return [];
  const P = BigInt(t) * BigInt(b);
  const A1 = P + BigInt(h * h);
  if (A1 % 2n !== 1n) return [];
  const kx = Number(A1 % q0n);
  if (kx === 0 || gcd(kx, q0) !== 1) return [];
  const y1 = BigInt((b - t) / 2), y2 = BigInt((b + t) / 2);
  const U = BigInt(t + h) * BigInt(b + h);
  const disc = U * U - 8n * BigInt(h) * BigInt(h) * P;
  if (disc < 0n) return [];
  const s = isqrtN(disc);
  if (s * s !== disc) return [];
  const m = (U - s) / 2n, n = (U + s) / 2n;
  const results = [];
  for (const sgn of [1n, -1n]) {
    const num = P + BigInt(h * h) - BigInt(h) * (BigInt(b) + BigInt(t)) + sgn * s;
    if (num % BigInt(4 * h) !== 0n) continue;
    const y3 = num / BigInt(4 * h);
    if (y3 <= y1 || y3 === y2 || y3 === y1) continue;
    const A3 = A1 - BigInt(2 * h) * (y2 + y3);
    const A2 = P - BigInt(h * h);
    if (A3 >= A2) continue;
    if (y3 < y2 && 2n * y3 <= BigInt(h)) continue;
    const roster = repRoster(h, t, b);
    if (roster.inertOdd || roster.tooMany) continue;
    const pairs = goodPairsFromRoster(roster, h);
    const inClass = pairs.filter(([o]) => {
      const r = Number(o % q0n);
      return r === kx || r === (q0 - kx) % q0;
    });
    if (inClass.length !== 3) continue;
    const want = new Set([`${A1}/${y1}`, `${A2}/${y2}`, `${bigAbs(A3)}/${y3}`]);
    const got = new Set(inClass.map(([o, y]) => `${o}/${y}`));
    if (want.size !== got.size) continue;
    let okSet = true;
    for (const w of want) if (!got.has(w)) okSet = false;
    if (!okSet) continue;
    const w0x = BigInt((q0 - kx) % q0);
    const pts = inClass.map(([o, y]) => {
      const A = (o % q0n === BigInt(kx)) ? o : -o;
      return [(A + w0x) / q0n, y];
    });
    const an = analyzeB(pts);
    if (an.Dx > 0n && an.D === BigInt(h) && an.Dpred === an.D && an.Dabs === an.D &&
        an.z === BigInt(-h) && an.Dx === BigInt(h) && an.Dy === 0n) {
      results.push({ h, t, b, y1: Number(y1), y2: Number(y2), y3: y3.toString(),
        A1: A1.toString(), A2: A2.toString(), A3: A3.toString(), kx, w0x: Number(w0x),
        pts: pts.map(p => [p[0].toString(), p[1].toString()]),
        M: (A1 * A1 + q0n * q0n * y1 * y1).toString(),
        m: m.toString(), n: n.toString(), nGoodPairsTotal: pairs.length,
        X: an.X.toString(), T: an.T.toString(), D: Number(an.D),
        Dx: Number(an.Dx), Dy: Number(an.Dy), z: Number(an.z),
        Dpred: Number(an.Dpred), Dabs: Number(an.Dabs), Ufull: an.Ufull.toString() });
    }
  }
  return results;
}

// ---- Case-A m-scan (complete for m < 2h^2*t/(t+h), any b) ------------------
function mscan(h, opts = {}) {
  const hits = [];
  const H2 = h * h;
  let tested = 0, skippedBig = 0;
  for (let m = 1; m < 2 * H2; m++) {
    const den0 = 2 * H2 - m;
    const rad = Math.sqrt(m * ((m - H2) * (m - H2) + H2 * H2));
    const tp = (m * h + rad) / den0, tm = (m * h - rad) / den0;
    let tlo = Math.max(h + 1, Math.floor(m * h / den0) + 1, Math.floor(tm) + 1);
    let thi = Math.ceil(tp) - 1;
    for (let t = tlo; t <= thi; t++) {
      const den = den0 * t - m * h;
      const num = m * (h * (t + h) - m);
      if (num <= 0 || den <= 0) continue;
      if (num % den !== 0) continue;
      const b = num / den;
      if (b <= t) continue;
      if ((b - t) % 2 !== 0) continue;
      tested++;
      if (opts.BCAP && b > opts.BCAP) { skippedBig++; continue; }
      const v = verifyTB(h, t, b);
      if (v.length) hits.push(...v);
    }
  }
  return { hits, tested, skippedBig };
}

// ---- k-scan (m | tb subspace) ---------------------------------------------
function kscan(h, KMAX) {
  const hits = [];
  for (let k = 2; k <= KMAX; k++) {
    const V = k * h * h * (2 * k * k - 2 * k + 1);
    if (V > 4e15) break;
    const rV = Math.round(Math.sqrt(V));
    const tMax = Math.floor((rV - k * h) / (k - 1));
    for (let t = h + 1; t <= tMax; t++) {
      const X = (k - 1) * t + k * h;
      if (V % X !== 0) continue;
      const Y = V / X;
      if (Y <= X) continue;
      if ((Y - k * h) % (k - 1) !== 0) continue;
      const b = (Y - k * h) / (k - 1);
      if (b <= t) continue;
      if ((t * b) % k !== 0) continue;
      hits.push(...verifyTB(h, t, b));
    }
  }
  return hits;
}

// ---- general (t, b) scan, no structural assumption ------------------------
function gscan(h, TMAX) {
  const hits = [];
  for (let t = h + 1; t <= TMAX; t++) {
    for (let b = t + 2; b <= TMAX; b += 2) {
      hits.push(...verifyTB(h, t, b));
    }
  }
  return hits;
}

function dedupe(hits) {
  const seen = new Set(); const uniq = [];
  for (const r of hits) { const key = r.M + ':' + r.kx; if (!seen.has(key)) { seen.add(key); uniq.push(r); } }
  uniq.sort((p, q) => (p.M < q.M ? -1 : p.M > q.M ? 1 : 0));
  return uniq;
}


function whyTB(h, t, b) {
  const q0 = 2 * h, q0n = BigInt(q0);
  const diag = { h, t, b };
  if (t <= h || b <= t) { diag.stage = 'window'; return diag; }
  if ((t - b) % 2 !== 0) { diag.stage = 'parity'; return diag; }
  const P = BigInt(t) * BigInt(b);
  const A1 = P + BigInt(h * h);
  if (A1 % 2n !== 1n) { diag.stage = 'A1-odd'; return diag; }
  const kx = Number(A1 % q0n);
  if (kx === 0 || gcd(kx, q0) !== 1) { diag.stage = 'primitivity'; diag.kx = kx; return diag; }
  const y1 = BigInt((b - t) / 2), y2 = BigInt((b + t) / 2);
  const U = BigInt(t + h) * BigInt(b + h);
  const disc = U * U - 8n * BigInt(h) * BigInt(h) * P;
  if (disc < 0n) { diag.stage = 'disc<0'; return diag; }
  const s = isqrtN(disc);
  if (s * s !== disc) { diag.stage = 'disc-square'; return diag; }
  diag.branches = [];
  for (const sgn of [1n, -1n]) {
    const num = P + BigInt(h * h) - BigInt(h) * (BigInt(b) + BigInt(t)) + sgn * s;
    const br = { sgn: sgn.toString() };
    if (num % BigInt(4 * h) !== 0n) { br.stage = 'y3-int'; diag.branches.push(br); continue; }
    const y3 = num / BigInt(4 * h);
    br.y3 = y3.toString();
    if (y3 <= y1 || y3 === y2 || y3 === y1) { br.stage = 'y3-order'; diag.branches.push(br); continue; }
    const A3 = A1 - BigInt(2 * h) * (y2 + y3);
    const A2 = P - BigInt(h * h);
    if (A3 >= A2) { br.stage = 'A3<A2'; diag.branches.push(br); continue; }
    if (y3 < y2 && 2n * y3 <= BigInt(h)) { br.stage = 'y3<half'; diag.branches.push(br); continue; }
    const roster = repRoster(h, t, b);
    if (roster.inertOdd) { br.stage = 'inertOdd'; diag.branches.push(br); continue; }
    if (roster.tooMany) { br.stage = 'tooMany'; diag.branches.push(br); continue; }
    const pairs = goodPairsFromRoster(roster, h);
    br.nGoodPairsTotal = pairs.length;
    const inClass = pairs.filter(([o]) => {
      const r = Number(o % q0n);
      return r === kx || r === (q0 - kx) % q0;
    });
    br.inClass = inClass.length;
    if (inClass.length !== 3) { br.stage = 'classSize'; diag.branches.push(br); continue; }
    const want = new Set([`${A1}/${y1}`, `${A2}/${y2}`, `${bigAbs(A3)}/${y3}`]);
    const got = new Set(inClass.map(([o, y]) => `${o}/${y}`));
    if (want.size !== got.size) { br.stage = 'wantSet'; diag.branches.push(br); continue; }
    let okSet = true;
    for (const w of want) if (!got.has(w)) okSet = false;
    if (!okSet) { br.stage = 'wantMatch'; diag.branches.push(br); continue; }
    br.stage = 'PASS-roster';
    const w0x = BigInt((q0 - kx) % q0);
    const pts = inClass.map(([o, y]) => {
      const A = (o % q0n === BigInt(kx)) ? o : -o;
      return [(A + w0x) / q0n, y];
    });
    const an = analyzeB(pts);
    br.analyze = { D: an.D.toString(), Dx: an.Dx.toString(), Dy: an.Dy.toString(), z: an.z.toString(), Dpred: an.Dpred.toString(), Dabs: an.Dabs.toString() };
    if (!(an.Dx > 0n && an.D === BigInt(h) && an.Dpred === an.D && an.Dabs === an.D &&
        an.z === BigInt(-h) && an.Dx === BigInt(h) && an.Dy === 0n)) { br.stage = 'D-identity'; diag.branches.push(br); continue; }
    br.stage = 'WITNESS';
    diag.branches.push(br);
  }
  return diag;
}

function main() {
  const mode = process.argv[2] || 'mscan';
  const J = (o) => console.log(JSON.stringify(o));
  if (mode === 'why') {
    const h = +process.argv[3], t = +process.argv[4], b = +process.argv[5];
    J(whyTB(h, t, b)); return;
  }
  if (mode === 'verify') {
    const h = +process.argv[3], t = +process.argv[4], b = +process.argv[5];
    J(verifyTB(h, t, b)); return;
  }
  if (mode === 'kscan') {
    const HMIN = +process.argv[3] || 4, HMAX = +process.argv[4] || 60, KMAX = +process.argv[5] || 5000;
    const res = { mode: 'kscan', HMIN, HMAX, KMAX, perH: [], missing: [] };
    for (let h = HMIN; h <= HMAX; h++) {
      const t0 = Date.now();
      const uniq = dedupe(kscan(h, KMAX));
      if (!uniq.length) res.missing.push(h);
      res.perH.push({ h, nHits: uniq.length, ms: Date.now() - t0,
        hits: uniq.map(r => ({ M: r.M, t: r.t, b: r.b, kx: r.kx, nGP: r.nGoodPairsTotal })) });
      console.error(`h=${h}: ${uniq.length} hits ${uniq.length ? `minM=${uniq[0].M}` : 'MISSING'} ${Date.now() - t0}ms`);
    }
    J(res); return;
  }
  if (mode === 'mscan') {
    const HMIN = +process.argv[3] || 4, HMAX = +process.argv[4] || 60;
    const BCAP = +process.argv[5] || 0;
    const res = { mode: 'mscan', HMIN, HMAX, BCAP, perH: [], missing: [] };
    for (let h = HMIN; h <= HMAX; h++) {
      const t0 = Date.now();
      const { hits, tested, skippedBig } = mscan(h, { BCAP });
      const uniq = dedupe(hits);
      if (!uniq.length) res.missing.push(h);
      res.perH.push({ h, nHits: uniq.length, tested, skippedBig, ms: Date.now() - t0,
        hits: uniq.map(r => {
          const tb = BigInt(r.t) * BigInt(r.b), mm = BigInt(r.m);
          const kint = tb % mm === 0n;
          return { M: r.M, k: kint ? (tb / mm).toString() : (tb * 10000n / mm).toString() + "/1e4", kInt: kint,
            t: r.t, b: r.b, y: [r.y1, r.y2, r.y3], A: [r.A1, r.A2, r.A3], kx: r.kx,
            m: r.m, n: r.n, nGP: r.nGoodPairsTotal, pts: r.pts,
            shape: `z=${r.z},Dx=${r.Dx},Dy=${r.Dy},D=${r.D}` };
        }) });
      console.error(`h=${h}: ${uniq.length} hits tested=${tested} skipped=${skippedBig} ${uniq.length ? `minM=${uniq[0].M}` : 'MISSING'} ${Date.now() - t0}ms`);
    }
    J(res); return;
  }
  if (mode === 'gscan') {
    const h = +process.argv[3], TMAX = +process.argv[4] || 3000;
    const uniq = dedupe(gscan(h, TMAX));
    J({ mode: 'gscan', h, TMAX, nHits: uniq.length,
      hits: uniq.map(r => ({ M: r.M, t: r.t, b: r.b, y: [r.y1, r.y2, r.y3], kx: r.kx })) });
    return;
  }
  console.error('unknown mode'); process.exit(1);
}
main();
