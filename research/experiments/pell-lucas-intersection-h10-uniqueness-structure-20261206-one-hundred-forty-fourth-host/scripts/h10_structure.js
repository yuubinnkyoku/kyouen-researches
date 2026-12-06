// h10_structure.js — H=10 uniqueness structure for the {1,2,5} Pell crossing of K1724.
//
// Setting {1,2,5} (K1724): H = u1^2 + 1, u2^2 = 2(u1^2 - 1), u5^2 = 5(u1^2 - 4).
// All positive solutions of u1^2 - 2 v^2 = 1 are u1 + v*sqrt(2) = (3+2sqrt(2))^n,
// so u1 = x_n with x_0=1, x_1=3, x_{k+1} = 6 x_k - x_{k-1}.
// u5^2 = 5(u1^2-4) square  <=>  u1^2 - 5 w^2 = 4  <=>  u1 = L_{2m}, w = F_{2m} for some m>=1,
// where g_m := L_{2m} satisfies g_0=2, g_1=3, g_{m+1} = 3 g_m - g_{m-1}.
// Known solution: n=1, m=1 (x_1 = g_1 = 3, H=10, u=(3,4,5)).
// Uniqueness conjecture (K1724, Thue-type): no solution with n >= 2.
//
// Modes (all deterministic, no Date/random):
//   v1  : extended direct search, x_n <= 10^1000 and g_m <= 10^1000
//   v2  : per-side survivor class sets moduli M in [2, KMAX], index lower bounds
//   v3  : period table + poisoned-class demonstration
//   v4  : 2-adic valuation formulas (exact + mod-2^64 scan)
//   all : run everything, write JSON outputs
'use strict';
const fs = require('fs');
const path = require('path');

const MODE = process.argv[2] || 'all';
const KMAX = parseInt(process.argv[3] || '120', 10);
const OUT = path.join(__dirname, '..', 'output');

// ---------- BigInt helpers ----------
function bitLen(s) { return s.toString(2).length; }
function isqrt(S) {
  if (S < 2n) return S;
  let x = 1n << BigInt(Math.floor(bitLen(S) / 2) + 1);
  for (;;) {
    const y = (x + S / x) >> 1n;
    if (y >= x) return x;
    x = y;
  }
}
function v2BigInt(N) { // N > 0
  let v = 0;
  while ((N & 1n) === 0n) { N >>= 1n; v++; }
  return v;
}
function gcd(a, b) { while (b) { const t = a % b; a = b; b = t; } return a; }
function lcm(a, b) { return (a / gcd(a, b)) * b; }

// ---------- sequences ----------
function pellXs(nMax) { // x_0..x_nMax
  const xs = [1n, 3n];
  for (let k = 1; k < nMax; k++) xs.push(6n * xs[k] - xs[k - 1]);
  return xs;
}
function lucasGs(mMax) { // g_0..g_mMax (g_m = L_{2m})
  const gs = [2n, 3n];
  for (let k = 1; k < mMax; k++) gs.push(3n * gs[k] - gs[k - 1]);
  return gs;
}

// ---------- V1: extended direct search ----------
function v1() {
  const LIMIT = 10n ** 1000n;
  const xs = [1n, 3n];
  const sols = [];
  let n = 1;
  let v1maxN = 0;
  while (true) {
    const x = xs[n];
    if (x > LIMIT) break;
    const S = 5n * (x * x - 4n);
    const w = isqrt(S);
    if (w * w === S) sols.push({ n, x: x.toString(), w: w.toString(), H: (x * x + 1n).toString() });
    v1maxN = n;
    xs.push(6n * xs[n] - xs[n - 1]);
    n++;
  }
  // m-side: g_m <= 10^1000, check (g^2-1)/2 square (Pell condition)
  const gs = [2n, 3n];
  const solsM = [];
  let m = 0;
  let v1maxM = 0;
  while (true) {
    const g = gs[m];
    if (g > LIMIT) break;
    if (m >= 1) {
      const T = (g * g - 1n) / 2n;
      const v = isqrt(T);
      if (v * v === T) solsM.push({ m, g: g.toString(), v: v.toString() });
    }
    v1maxM = m;
    if (m >= 1) gs.push(3n * gs[m] - gs[m - 1]);
    m++;
  }
  // K1724 cross-check: u1 <= 10^40 => 52 terms, unique solution n=1
  let k1724Terms = 0;
  for (let k = 1; xs[k] <= 10n ** 40n; k++) k1724Terms = k;
  return {
    limit: '10^1000',
    n_side: { v1maxN, solutions: sols, count: sols.length },
    m_side: { v1maxM, solutions: solsM, count: solsM.length },
    k1724_crosscheck: { termsBelow1e40: k1724Terms, uniqueSolutionN1: sols.length === 1 && sols[0].n === 1 },
  };
}

// ---------- V3: periods mod M ----------
function periodOf(u0, u1, c, M) { // sequence u_{k+1} = c u_k - u_{k-1} mod M; state (u_{t}, u_{t+1})
  M = BigInt(M);
  const cB = BigInt(c);
  let p = BigInt(u0) % M, q = BigInt(u1) % M;
  const p0 = p, q0 = q;
  let t = 0;
  const CAP = 20000000;
  do {
    let r = (cB * q - p) % M; if (r < 0n) r += M;
    p = q; q = r; t++;
    if (t > CAP) throw new Error('period cap exceeded for M=' + M);
  } while (!(p === p0 && q === q0));
  return t;
}
function residuesOf(u0, u1, c, M, T) { // u_0..u_{T-1} mod M
  M = BigInt(M);
  const cB = BigInt(c);
  const out = [];
  let p = BigInt(u0) % M, q = BigInt(u1) % M;
  for (let t = 0; t < T; t++) { out.push(p); let r = (cB * q - p) % M; if (r < 0n) r += M; p = q; q = r; }
  return out;
}
function v3(moduli) {
  const table = [];
  for (const M of moduli) {
    const A = periodOf(1, 3, 6, M);       // x_n mod M
    const B = periodOf(2, 3, 3, M);       // g_m mod M
    const X = residuesOf(1, 3, 6, M, A);
    const G = residuesOf(2, 3, 3, M, B);
    // poisoned-class demonstration: x_{1+A} = 3 mod M, g_{1+B} = 3 mod M
    const xPoison = X[(1 + A) % A] === 3n % BigInt(M) || X[1 % A] === X[(1 + A) % A];
    // exact check: recompute x_{1+A} mod M directly
    let p = 1n % BigInt(M), q = 3n % BigInt(M);
    for (let t = 0; t < 1 + A; t++) { let r = (6n * q - p) % BigInt(M); if (r < 0n) r += BigInt(M); p = q; q = r; }
    const xOnePlusA = p; // = x_{1+A}
    let p2 = 2n % BigInt(M), q2 = 3n % BigInt(M);
    for (let t = 0; t < 1 + B; t++) { let r = (3n * q2 - p2) % BigInt(M); if (r < 0n) r += BigInt(M); p2 = q2; q2 = r; }
    const gOnePlusB = p2;
    // genuine solution identity 3^2 - 5*1^2 = 4 holds exactly, so x=3 passes every modulus
    table.push({
      M, A, B,
      x_1plusA_modM: xOnePlusA.toString(), equals_x1: xOnePlusA === 3n % BigInt(M),
      g_1plusB_modM: gOnePlusB.toString(), equals_g1: gOnePlusB === 3n % BigInt(M),
    });
  }
  return table;
}

// ---------- V2: survivor class sets (windowed, per-class enumeration) ----------
// For each modulus M in [2,K]: A = period of x_n mod M, B = period of g_m mod M.
// n-side: keep classes a mod LambdaA with x_a mod M in imG_M for ALL M.
// m-side: keep classes b mod LambdaB with g_b mod M in imX_M for ALL M.
// Classes are residues in [0, Lambda); children of class s when Lambda grows to
// Lambda' are exactly c = s + t*Lambda for t in [0, Lambda'/Lambda) (one per new
// class), and c >= s, so ancestor reps never exceed descendant reps. A window W
// therefore computes exactly the surviving classes with rep <= W: any survivor
// f <= W has all ancestors <= f <= W (kept), and any class dropped (> W) has only
// descendants > W. Sound in both directions.
function v2(moduli, Wn, Wm) {
  Wn = BigInt(Wn);
  Wm = BigInt(Wm);
  const info = [];
  let LamA = 1n, Sn = [0n];
  let LamB = 1n, Sm = [0n];
  const CAP = 15000000;
  for (const M of moduli) {
    const A = periodOf(1, 3, 6, M);
    const B = periodOf(2, 3, 3, M);
    const X = residuesOf(1, 3, 6, M, A);
    const G = residuesOf(2, 3, 3, M, B);
    const imG = new Set(G.map(Number));
    const imX = new Set(X.map(Number));
    const okXn = new Array(A); for (let a = 0; a < A; a++) okXn[a] = imG.has(Number(X[a]));
    const okGm = new Array(B); for (let b = 0; b < B; b++) okGm[b] = imX.has(Number(G[b]));
    const AB = BigInt(A), BB = BigInt(B);
    // n-side
    const newLamA = lcm(LamA, AB);
    const next = [];
    if (newLamA === LamA) {
      for (const s of Sn) if (okXn[Number(s % AB)]) next.push(s);
    } else {
      const tMax = newLamA / LamA; // children per class (one per new class)
      for (const s of Sn) {
        let c = s;
        for (let t = 0n; t < tMax; t++) {
          if (c > Wn) break;
          if (okXn[Number(c % AB)]) next.push(c);
          c += LamA;
        }
      }
    }
    Sn = next; LamA = newLamA;
    // m-side
    const newLamB = lcm(LamB, BB);
    const nextB = [];
    if (newLamB === LamB) {
      for (const s of Sm) if (okGm[Number(s % BB)]) nextB.push(s);
    } else {
      const tMax = newLamB / LamB;
      for (const s of Sm) {
        let c = s;
        for (let t = 0n; t < tMax; t++) {
          if (c > Wm) break;
          if (okGm[Number(c % BB)]) nextB.push(c);
          c += LamB;
        }
      }
    }
    Sm = nextB; LamB = newLamB;
    info.push({ M, A, B, LamA: LamA.toString(), LamB: LamB.toString(), sn: Sn.length, sm: Sm.length });
    if (process.env.H10_PROGRESS) console.error('M=' + M + ' sn=' + Sn.length + ' sm=' + Sm.length + ' LamA=' + LamA.toString().length + 'd LamB=' + LamB.toString().length + 'd');
    if (Sn.length > CAP || Sm.length > CAP) {
      return { error: 'survivor blowup', at: M, info };
    }
  }
  Sn.sort((a, b) => (a < b ? -1 : a > b ? 1 : 0));
  Sm.sort((a, b) => (a < b ? -1 : a > b ? 1 : 0));
  const snArr = Sn.map(String), smArr = Sm.map(String);
  const minSn = Sn.find((c) => c >= 2n);
  const minSm = Sm.find((c) => c >= 2n);
  return {
    info, Wn: Wn.toString(), Wm: Wm.toString(),
    LamA: LamA.toString(), LamB: LamB.toString(),
    Sn_count: snArr.length, Sm_count: smArr.length,
    Sn: snArr, Sm: smArr,
    min_surviving_n_ge2: minSn === undefined ? null : minSn.toString(),
    min_surviving_m_ge2: minSm === undefined ? null : minSm.toString(),
    poisoned_class_n_present: snArr.includes('1'),
    poisoned_class_m_present: smArr.includes('1'),
  };
}

// ---------- V4: 2-adic valuations ----------
function v4() {
  // Lemma A (n-side): odd n>=3: v2(x_n - 3) = v2(n-1) + v2(n+1) + 2
  const exactN = [];
  const xs = [1n, 3n];
  let mismatchesA = 0;
  const N_EXACT = 3000;
  for (let n = 1; n <= N_EXACT; n++) { xs.push(6n * xs[n] - xs[n - 1]); }
  for (let n = 3; n <= N_EXACT; n += 2) {
    const d = xs[n] - 3n;
    const v = v2BigInt(d);
    const v2 = (k) => { let c = 0; while (k % 2 === 0) { k /= 2; c++; } return c; };
    const pred = v2(n - 1) + v2(n + 1) + 2;
    if (v !== pred) { mismatchesA++; if (exactN.length < 20) exactN.push({ n, v, pred }); }
  }
  // mod-2^64 scan for odd n <= 1e6
  const MOD = 1n << 64n;
  let p = 1n, q = 3n;
  let mismatchesA64 = 0;
  let firstBad64 = null;
  for (let n = 1; n <= 1000000; n++) {
    // advance to x_{n+1}
    if (n >= 3 && (n % 2) === 1) {
      let d = (q - 3n) % MOD; if (d < 0n) d += MOD;
      if (d !== 0n) {
        let v = 0n; let dd = d;
        while ((dd & 1n) === 0n) { dd >>= 1n; v++; }
        const v2 = (k) => { let c = 0; while (k % 2 === 0) { k /= 2; c++; } return c; };
        const pred = v2(n - 1) + v2(n + 1) + 2;
        if (v !== BigInt(pred)) { mismatchesA64++; if (!firstBad64) firstBad64 = { n, v: v.toString(), pred }; }
      }
    }
    const r = (6n * q - p) % MOD; p = q; q = r;
  }
  // Lemma B (m-side): v2(g_m - 3) = 0 if 3|m; 2+v2(m-1) if m≡1 mod 3; 2+v2(m+1) if m≡2 mod 3
  const gs = [2n, 3n];
  for (let k = 1; k <= N_EXACT; k++) gs.push(3n * gs[k] - gs[k - 1]);
  let mismatchesB = 0;
  const exactM = [];
  for (let m = 1; m <= N_EXACT; m++) {
    const d = gs[m] - 3n;
    if (d === 0n) continue; // m=1 known solution
    const v = v2BigInt(d);
    const v2 = (k) => { let c = 0; while (k % 2 === 0) { k /= 2; c++; } return c; };
    let pred;
    if (m % 3 === 0) pred = 0;
    else if (m % 3 === 1) pred = 2 + v2(m - 1);
    else pred = 2 + v2(m + 1);
    if (v !== pred) { mismatchesB++; if (exactM.length < 20) exactM.push({ m, v, pred }); }
  }
  return {
    lemmaA: { range: 'odd n in [3,' + N_EXACT + ']', mismatches: mismatchesA, samples: exactN,
      scan64: { range: 'odd n in [3, 999999]', mismatches: mismatchesA64, firstBad: firstBad64 } },
    lemmaB: { range: 'm in [2,' + N_EXACT + ']', mismatches: mismatchesB, samples: exactM },
  };
}


// ---------- VW: witnesses ----------
// For a given n, find the smallest M in [2,K] with x_n mod M not in imG_M
// (i.e. the congruence obstruction that kills n as a Lucas candidate).
function killWitnessN(n, K) {
  for (let M = 2; M <= K; M++) {
    const A = periodOf(1, 3, 6, M);
    const B = periodOf(2, 3, 3, M);
    const X = residuesOf(1, 3, 6, M, A);
    const G = residuesOf(2, 3, 3, M, B);
    const imG = new Set(G.map(Number));
    const aMod = Number(BigInt(n) % BigInt(A));
    if (!imG.has(Number(X[aMod]))) return M;
  }
  return null;
}
function killWitnessM(m, K) {
  for (let M = 2; M <= K; M++) {
    const A = periodOf(1, 3, 6, M);
    const B = periodOf(2, 3, 3, M);
    const X = residuesOf(1, 3, 6, M, A);
    const G = residuesOf(2, 3, 3, M, B);
    const imX = new Set(X.map(Number));
    const bMod = Number(BigInt(m) % BigInt(B));
    if (!imX.has(Number(G[bMod]))) return M;
  }
  return null;
}
function vw(cases, K) {
  return cases.map((c) => {
    const w = c.side === 'n' ? killWitnessN(c.index, K) : killWitnessM(c.index, K);
    return { side: c.side, index: c.index, killed_by_M: w };
  });
}

// ---------- main ----------
function main() {
  const moduli = [];
  for (let M = 2; M <= KMAX; M++) moduli.push(M);
  const result = { mode: MODE, kmax: KMAX, generated_by: 'h10_structure.js' };
  if (MODE === 'v1' || MODE === 'all') result.v1 = v1();
  if (MODE === 'v3' || MODE === 'all') result.v3 = v3(moduli);
  const WARG = process.argv[4] || '1000000000000000';
  const WMARG = process.argv[5] || WARG;
  if (MODE === 'v2' || MODE === 'all') result.v2 = v2(moduli, WARG, WMARG);
  if (MODE === 'v4' || MODE === 'all') result.v4 = v4();
  if (MODE === 'vw') result.vw = vw([
    { side: 'n', index: 53721359 },
    { side: 'n', index: 65031119 },
    { side: 'm', index: 460933199 },
    { side: 'm', index: 1077148799 },
  ], KMAX);
  fs.mkdirSync(OUT, { recursive: true });
  const outName = MODE === 'all' ? 'h10_all.json' : 'h10_' + MODE + '.json';
  fs.writeFileSync(path.join(OUT, outName), JSON.stringify(result, null, 1));
  console.log('written', outName);
}
main();