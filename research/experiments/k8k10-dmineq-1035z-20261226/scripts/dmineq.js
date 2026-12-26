#!/usr/bin/env node
// dmineq.js — universal per-band classification of the open-core kernel shape
// (-h, h, 0) at q0 = 2h, for every h >= 2 (KERNEL-DMIN-EQ lane).
//
// THEOREM (finiteness, universal per band): for each fixed h, the set of
// primitive triples with shape (-h, h, 0) (z = -h, Dx = h, Dy = 0, D = h)
// at q0 = 2h is FINITE and explicitly enumerable. This generalizes the
// K3421 h = 3 core (where the enumeration yields exactly 5 triples, all
// k >= 4, proving KERNEL-Q6-D4).
//
// Derivation (generalization of the K3421 R1-R7 reduction; all identities
// below are verified numerically against the K3421 h=3 candidates):
//   R1: Dabs identity D = |X-T| + Dx + Dy with D = h, Dx = h, Dy = 0
//       forces X = T.
//   R2: A = 2h*x - w0x, B = 2h*y. A-spread = 2h*X = 2h*T = 2h*(y2+y3)
//       = 2h^2*tau, tau = (y2+y3)/h integer (x-gap law EQ-GAP2-GEN,
//       K3418: A-gaps = 0 mod 2h^2), tau >= 2 (tau = 1 => g = 0 => same
//       point).
//   R3: Dx = h => A_p - A_q = 2h^2*(tau-1) = 2h^2*g, g >= 1; the third
//       point sits exactly 2h^2 outside [A_q, A_p]: Case L A_1 = A_q-2h^2,
//       Case R A_1 = A_p + 2h^2 (Case R is the A-mirror of Case L).
//   R4: Dy = 0 => {p,q} = top-2 y points. Case L argmin gives
//       y_q >= y_1 + h (u >= h). delta = y3-y2 = 0 dies: B_p = B_q =>
//       A_p = -A_q = h^2*g, divisible by h => gcd(kx,2h) > 1.
//   R5: point-1 circle equations: Case L + corr- and Case R + corr+
//       force delta <= h-1 (finite subcase grid); the main surviving case
//       is Case L + corr+ (p = point 3, q = point 2).
//   R6 (main case, corr+): s = u+v = 2y_q = h*tau - delta,
//       uv = h^2 - A_q (point-1-vs-q circle), A_q = -h*delta*tau/g - h^2*g,
//       so uv = h*tau*(h*g+delta)/g, and with
//       m := h(s-h)/g = h^2 - h*delta/g in {1,...,h^2-1} (integer iff
//       g | h*delta; m = h^2 would be delta = 0, dead; m >= 1 since
//       s >= 2h+2), h | g*m, s = h + g*m/h even, delta = g*(h^2-m)/h,
//       tau = g+1, uv = tau*(2h^2-m), the discriminant
//       w^2 = s^2 - 4uv (w = v-u) reduces EXACTLY to the difference of
//       squares
//         (2m^2*g + h^2*(6m-8h^2))^2 - (2*m*h*w)^2 = K_m,
//         K_m = h^4*(6m-8h^2)^2 - 4m^2h^2*(4m-7h^2) > 0
//       (4m-7h^2 < 0 always since m <= h^2-1 < 7h^2/4, so K_m > 0 and the
//       K_m = 0 degenerate case is impossible). Full factor-pair
//       enumeration of K_m gives ALL solutions (g,w), hence finiteness.
//       Circle checks for points p and 1 are IDENTITIES of the
//       parametrization (verified: the g^2/linear/constant terms of
//       A_p^2 + 4h^2*y_p^2 - M and A_1^2 + 4h^2*y_1^2 - M vanish), kept as
//       safety filters. The whole shape (X=T, Dx=h, Dy=0, z=-h) is an
//       identity of the parametrization; the only arg-condition filter is
//       u >= h; primitivity gcd(kx, 2h) = 1 with kx = A_q mod 2h.
//   R6' (subcase, corr-, delta <= h-1): s = h*tau + delta,
//       uv = h*tau*(h*g-delta)/g, A_q = h*delta*tau/g - h^2*g, finite grid
//       delta in {1..h-1}, g | h*delta; w^2 = s^2 - 4uv checked directly.
//   R7: filters (integrality, parity, u >= h, v > u, y >= 1, primitivity,
//       x-integrality, analyze() shape, x-gap law) then class size.
//
// Modes:
//   node dmineq.js class <h>     — full classification for one h -> JSON
//   node dmineq.js sweep <hmin> <hmax> — per-h summary -> JSON
//   node dmineq.js bf <h> <MMAX> — independent bruteforce: all primitive
//         k=3 classes at q0=2h, M <= MMAX, report kernel D == h classes
//   node dmineq.js regress       — h = 2..12 regression against
//         K3418/K3419/K3421 published witnesses -> JSON
//
// Deterministic; Node stdlib only. analyze() is the verbatim K3328/K3418/
// K3421 one. BigInt is used for M and the circle checks (candidate A
// values can exceed 2^53 for large h); Number is used everywhere the
// values provably stay < 2^53 (g, m, s, w, u, v, y, K_m at h <= 24).

'use strict';

function analyze(pts) {
  const xs = pts.map(p => p[0]), ys = pts.map(p => p[1]);
  const X = Math.max(...xs) - Math.min(...xs);
  const ysort = ys.slice().sort((a, b) => b - a);
  const T = ysort[0] + ysort[1];
  const S = Math.max(X, T);
  const b = xs.map((x, i) => x + ys[i]);
  const a = xs.map((x, i) => x - ys[i]);
  const Ufull = Math.max(...b) - Math.min(...a);
  const D = 2 * S - Ufull;
  let pi = 0; for (let i = 1; i < 3; i++) if (b[i] > b[pi]) pi = i;
  let qi = 0; for (let i = 1; i < 3; i++) if (a[i] < a[qi]) qi = i;
  const Dx = X - (xs[pi] - xs[qi]);
  const Dy = T - (ys[pi] + ys[qi]);
  const z = a[pi] - b[qi];
  const Dpred = 2 * Math.max(Dy, Dx + z) - z;
  const Dabs = Math.abs(X - T) + Dx + Dy;
  return { X, T, D, Dx, Dy, z, Dpred, Dabs, Ufull };
}

function gcd(a, b) { a = Math.abs(a); b = Math.abs(b); while (b) { [a, b] = [b, a % b]; } return a; }

function divisors(n) {
  const d = [];
  for (let i = 1; i * i <= n; i++) if (n % i === 0) { d.push(i); if (i !== n / i) d.push(n / i); }
  return d;
}

// class size at q0 = 2h for primitive class kx and M (BigInt).
// k = #{ y >= 1 : o^2 = M - 4h^2 y^2 is a positive perfect square and
//       o mod 2h in {kx, (2h-kx) mod 2h} }  (each such y contributes one
//       class point; mirror class (2h-kx) has the same size).
// Returns -1 if M is too large to scan (cap).
const SCAN_CAP = 5e6;
function classSize(h, kx, Mb) {
  const h2 = h * h, q0 = 2 * h;
  const Mnum = Number(Mb);
  if (Mnum <= 8e15) {
    const ymax = Math.floor(Math.sqrt(Mnum - 1) / q0);
    if (ymax > SCAN_CAP) return -1;
    let k = 0;
    for (let y = 1; y <= ymax; y++) {
      const r = Mnum - 4 * h2 * y * y;
      const o = Math.round(Math.sqrt(r));
      if (o >= 1 && o * o === r) {
        const om = ((o % q0) + q0) % q0;
        if (om === kx || om === ((q0 - kx) % q0)) k++;
      }
    }
    return k;
  }
  // BigInt scan for 8e15 < M
  const ymax = Number(Mb / BigInt(4 * h2)); // ~ sqrt(M)/(2h) upper bound
  if (ymax > SCAN_CAP) return -1;
  let k = 0;
  const fourH2 = BigInt(4 * h2);
  for (let y = 1; y <= ymax; y++) {
    const r = Mb - fourH2 * BigInt(y * y);
    if (r <= 0n) break;
    const o = bigintSqrt(r);
    if (o >= 1n && o * o === r) {
      const om = Number(o % BigInt(q0));
      if (om === kx || om === ((q0 - kx) % q0)) k++;
    }
  }
  return k;
}
function bigintSqrt(n) {
  if (n < 2n) return n;
  let x = BigInt(Math.floor(Math.sqrt(Number(n)))) + 1n;
  while (x * x > n) x = (x + n / x) / 2n;
  return x;
}

// ---- main case (Case L, corr+) for band h
function mainCase(h) {
  const h2 = h * h, h4 = h2 * h2, q0 = 2 * h;
  const out = [];
  for (let m = 1; m <= h2 - 1; m++) {
    const Km = h4 * (6 * m - 8 * h2) ** 2 - 4 * m * m * h2 * (4 * m - 7 * h2);
    if (Km <= 0 || !Number.isSafeInteger(Km)) { out.push({ m, KmBad: true }); continue; }
    const c2 = h2 * (6 * m - 8 * h2); // X = 2m^2 g + c2
    for (const p of divisors(Km)) for (const sgn of [1, -1]) {
      const P = p, Q = sgn * (Km / p);
      const X2 = P + Q; if (X2 % 2 !== 0) continue;
      const X = X2 / 2;
      const Y2 = Q - P;               // Y = Y2/2
      const numG = X - c2;
      if (numG % (2 * m * m) !== 0) continue;
      const g = numG / (2 * m * m);
      if (g < 1) continue;
      if ((g * m) % h !== 0) continue;           // h | g*m
      const s = h + (g * m) / h;                 // u+v
      if (s % 2 !== 0) continue;
      const Ya = Math.abs(Y2);                  // |2Y| = 2*m*h*(2w)
      if (Ya % 2 !== 0) continue;
      if (Ya % (4 * m * h) !== 0) continue;      // w = |Q-P|/(4mh) = |Y|/(2mh)
      const w = Ya / (4 * m * h);
      if (w % 2 !== 0) continue;                  // u integer (s even)
      const u = (s - w) / 2, v = (s + w) / 2;
      if (u < h || v <= u) continue;             // R4 argmin gap; y1 >= 1
      const tau = g + 1, delta = (g * (h2 - m)) / h;
      if (delta < 1 || delta > h * g) continue;
      if (u * v !== tau * (2 * h2 - m)) continue; // safety identity
      const Aq = m * tau - 2 * h2 * g - h2;
      const Ap = Aq + 2 * h2 * g, A1 = Aq - 2 * h2;
      const y1 = w / 2, yq = s / 2, yp = yq + delta;
      if (y1 < 1 || yq < 1) continue;
      const kx = ((Aq % q0) + q0) % q0;
      if (gcd(kx, q0) !== 1) continue;
      out.push({ src: 'main', m, g, tau, delta, s, w, u, v, kx, A: [A1, Aq, Ap], y: [y1, yq, yp] });
    }
  }
  return out;
}

// ---- subcase (Case L, corr-, delta <= h-1) for band h
function subCase(h) {
  const h2 = h * h, q0 = 2 * h;
  const out = [];
  for (let delta = 1; delta <= h - 1; delta++) {
    for (let g = 1; g <= h * delta; g++) {
      if ((h * delta) % g !== 0) continue;
      const tau = g + 1, s = h * tau + delta;
      if (s % 2 !== 0) continue;
      const uv = (h * tau * (h * g - delta)) / g;
      if (!Number.isInteger(uv) || uv <= 0) continue;
      const disc = s * s - 4 * uv;
      if (disc < 0) continue;
      const w = Math.round(Math.sqrt(disc));
      if (w * w !== disc || w % 2 !== 0) continue;
      const u = (s - w) / 2, v = (s + w) / 2;
      if (u < h || v <= u) continue;
      const Aq = (h * delta * tau) / g - h2 * g;
      const Ap = Aq + 2 * h2 * g, A1 = Aq - 2 * h2;
      const y1 = w / 2, yq = s / 2, yp = yq - delta; // corr-: p = point 2
      if (y1 < 1 || yq < 1 || yp < 1) continue;
      const kx = ((Aq % q0) + q0) % q0;
      if (gcd(kx, q0) !== 1) continue;
      out.push({ src: 'sub', delta, g, tau, s, w, u, v, kx, A: [A1, Aq, Ap], y: [y1, yq, yp] });
    }
  }
  return out;
}

// ---- full band classification with dedupe, checks, class sizes
function classifyBand(h) {
  const q0 = 2 * h;
  const raw = [...mainCase(h), ...subCase(h)];
  const cands = [];
  for (const c of raw) {
    const [A1, Aq, Ap] = c.A, [y1, yq, yp] = c.y;
    // BigInt circle + M
    const AqB = BigInt(Aq), yqB = BigInt(yq);
    const fourH2 = BigInt(4 * h * h);
    const M = AqB * AqB + fourH2 * yqB * yqB;
    const okP = BigInt(Ap) * BigInt(Ap) + fourH2 * BigInt(yp) * BigInt(yp) === M;
    const ok1 = BigInt(A1) * BigInt(A1) + fourH2 * BigInt(y1) * BigInt(y1) === M;
    if (!okP || !ok1) { cands.push({ src: c.src, circleFail: true, M: M.toString() }); continue; }
    const w0x = (q0 - c.kx) % q0;
    const pts = [[(Ap + w0x) / q0, yp], [(Aq + w0x) / q0, yq], [(A1 + w0x) / q0, y1]];
    if (!pts.every(p => Number.isInteger(p[0]))) { cands.push({ src: c.src, xintFail: true }); continue; }
    let xgapOK = true;
    for (let i = 0; i < 3; i++) for (let j = i + 1; j < 3; j++)
      if (Math.abs(pts[i][0] - pts[j][0]) % h !== 0) xgapOK = false;
    const an = analyze(pts);
    const shapeOK = an.Dx === h && an.Dy === 0 && an.z === -h && an.D === h &&
      an.Dpred === h && an.Dabs === h;
    const k = classSize(h, c.kx, M);
    // exact-triple dedupe key (Case L holds exactly one member of each
    // A-mirror pair: the mirror of Case L corr+/- is Case R corr-/+)
    const key = M.toString() + '|' + pts.map(p => p[1] + ',' + p[0]).sort().join(';');
    cands.push({
      src: c.src, m: c.m, g: c.g, tau: c.tau, delta: c.delta, s: c.s, w: c.w,
      u: c.u, v: c.v, kx: c.kx, A: c.A, y: c.y, M: M.toString(),
      shapeOK, xgapOK, analyze: { X: an.X, T: an.T, Dx: an.Dx, Dy: an.Dy, z: an.z, D: an.D },
      classSize: k, isK3: k === 3, key,
    });
  }
  // dedupe by exact-triple key, keeping shapeOK+xgapOK instances
  const byKey = new Map();
  for (const c of cands) {
    if (c.circleFail || c.xintFail || !c.key) continue; // record failures separately
    if (!c.shapeOK || !c.xgapOK) continue;             // safety: must pass all
    if (!byKey.has(c.key)) byKey.set(c.key, c);
  }
  const list = [...byKey.values()];
  const k3 = list.filter(c => c.isK3);
  const kUnknown = list.filter(c => c.classSize < 0);
  return {
    h, q0,
    nRaw: raw.length, nDedup: list.length, nK3: k3.length, nClassSizeUnknown: kUnknown.length,
    minMK3: k3.length ? k3.reduce((a, c) => (BigInt(c.M) < BigInt(a.M) ? c : a)).M : null,
    candidates: list,
  };
}

// ---- modes
const mode = process.argv[2] || '';
if (mode === 'class') {
  const h = parseInt(process.argv[3], 10);
  console.log(JSON.stringify(classifyBand(h), null, 1));
} else if (mode === 'sweep') {
  const hmin = parseInt(process.argv[3], 10), hmax = parseInt(process.argv[4], 10);
  const rows = [];
  for (let h = hmin; h <= hmax; h++) {
    const r = classifyBand(h);
    rows.push({
      h, q0: r.q0, nDedup: r.nDedup, nK3: r.nK3, nUnknown: r.nClassSizeUnknown,
      minMK3: r.minMK3,
      k3Ms: r.candidates.filter(c => c.isK3).map(c => c.M),
    });
  }
  console.log(JSON.stringify({ mode: 'sweep', hmin, hmax, rows }, null, 1));
} else if (mode === 'bf') {
  // independent bruteforce: all primitive k=3 classes at q0 = 2h, M <= MMAX,
  // report every kernel-side D == h class (shape (-h,h,0) is equivalent to
  // kernel D = h: D = h forces Dx = h, Dy = 0, X = T, z = -h).
  // Must equal the classification's k3 candidates with M <= MMAX.
  const h = parseInt(process.argv[3], 10);
  const MMAX = parseInt(process.argv[4], 10);
  const q0 = 2 * h, h2 = h * h;
  const SEG = 25 * 1000 * 1000;
  const found = [];
  let nK3 = 0, nM = 0;
  const nSeg = Math.ceil(MMAX / SEG);
  for (let s = 0; s < nSeg; s++) {
    const lo = s * SEG + 1, hi = Math.min((s + 1) * SEG, MMAX);
    const byM = new Map();
    for (let y = 1; 4 * h2 * y * y < hi; y++) {
      const y2 = 4 * h2 * y * y;
      let o = (y2 < lo) ? Math.ceil(Math.sqrt(lo - y2)) : 1;
      if (o < 1) o = 1;
      if (o % 2 === 0) o++;
      const oMax = Math.floor(Math.sqrt(hi - y2));
      for (; o <= oMax; o += 2) {
        if (gcd(o, q0) !== 1) continue;   // primitive classes only
        const M = o * o + y2;
        if (M < lo || M > hi) continue;
        if (!byM.has(M)) byM.set(M, []);
        byM.get(M).push([o, y]);
      }
    }
    for (const [M, ps] of byM) {
      if (ps.length < 3) continue;
      // group pairs by mirror-pair id (o mod q0 up to sign)
      const groups = new Map();
      for (const [o, y] of ps) {
        let r = ((o % q0) + q0) % q0;
        r = Math.min(r, q0 - r);
        if (!groups.has(r)) groups.set(r, []);
        groups.get(r).push([o, y]);
      }
      for (const [r, g] of groups) {
        if (g.length !== 3) continue;
        const kx = r;                       // representative (mirror same size)
        const w0x = (q0 - kx) % q0;
        const pts = g.map(([o, y]) => {
          const A = (((o % q0) + q0) % q0 === kx) ? o : -o;
          return [(A + w0x) / q0, y];
        });
        if (!pts.every(p => Number.isInteger(p[0]))) continue;
        nK3++;
        const an = analyze(pts);
        if (an.Dx > 0 && an.D === h) {
          found.push({ M, kx, classSize: 3, Dx: an.Dx, Dy: an.Dy, z: an.z, D: an.D });
        }
      }
      nM++;
    }
  }
  console.log(JSON.stringify({ mode: 'bf', h, q0, MMAX, SEG, nM3plusPairs: nM, nK3Classes: nK3, nKernelDh: found.length, kernelDh: found }, null, 1));
} else if (mode === 'regress') {
  // published witnesses: h=3 K3421 five candidates (none k3);
  // h=4 M=166225, h=5 M=331409 (K3418); h=6..12 K3419 sharp witnesses (k3).
  const expect = {
    2: { k3MustBeEmpty: true },
    3: { candM: ['4935457', '118598545', '178023025', '930747025', '17174008945'], k3MustBeEmpty: true },
    4: { k3MustContain: '166225' },
    5: { k3MustContain: '331409' },
    6: { k3MustContain: '83190025' },
    7: { k3MustContain: '210983425' },
    8: { k3MustContain: '42079297' },
    9: { k3MustContain: '12855961' },
    10: { k3MustContain: '9965009' },
    11: { k3MustContain: '3985865' },
    12: { k3MustContain: '126926785' },
  };
  const rows = [];
  let allOK = true;
  for (let h = 2; h <= 12; h++) {
    const r = classifyBand(h);
    const e = expect[h];
    const k3Ms = r.candidates.filter(c => c.isK3).map(c => c.M);
    const candMs = r.candidates.map(c => c.M);
    let ok = true, notes = [];
    if (e.k3MustBeEmpty && k3Ms.length) { ok = false; notes.push('k3 not empty: ' + k3Ms.join(',')); }
    if (e.candM) {
      const got = [...new Set(candMs)].sort();
      const want = [...e.candM].sort();
      if (JSON.stringify(got) !== JSON.stringify(want)) { ok = false; notes.push('candM mismatch: got ' + got.join(',') ); }
    }
    if (e.k3MustContain && !k3Ms.includes(e.k3MustContain)) { ok = false; notes.push('missing k3 witness ' + e.k3MustContain); }
    if (!ok) allOK = false;
    rows.push({ h, nDedup: r.nDedup, nK3: r.nK3, nUnknown: r.nClassSizeUnknown, k3Ms, ok, notes });
  }
  console.log(JSON.stringify({ mode: 'regress', allOK, rows }, null, 1));
} else {
  console.error('modes: class <h> | sweep <hmin> <hmax> | bf <h> <MMAX> | regress');
  process.exit(1);
}
