// fm.js — Complete first-member solver for the 4-row q=8 family equation (any signature).
//
// Slope (A,B,cs): P = A^2-B^2, Q = (cs===3 ? A^2-9B^2 : (A^2-9B^2)/9), D = P*Q, N = 8Q.
// Family equation: Q M^2 - P L^2 = 8.  Substitute X = Q*M, Y = L:  X^2 - D Y^2 = N.
//
// Complete class enumeration (z-root method):
//   Every solution with X,Y>0 has lambda = gcd(X,Y), lambda^2 | N; primitive (X',Y') solves
//   X'^2 - D Y'^2 = N' := N/lambda^2 with gcd(X',Y')=1 (hence gcd(Y',N')=1 automatically).
//   z := X' Y'^{-1} mod N'  satisfies z^2 = D (mod N'), and w := (X'-zY')/N' gives
//   F_z(Y',w) = s'Y'^2 + 2zY'w + N'w^2 = 1,  s' = (z^2-D)/N'.
//   Sign split (exact): z < sqrt(D) (s'<0): all solutions have w>0, x/y -> (z+sqrt D)/(-s');
//                        z > sqrt(D) (s'>0): all have w<0; with w'=-w>0, G=s'x^2-2zxy+N'y^2=1,
//                        x/y -> (z+sqrt D)/s'.  (s'=1 special: (Y',w)=(1,0), X'=z.)
//   F (resp. G) is the state form of the CF of alpha=(z+sqrt D)/(-s') (resp. (z+sqrt D)/s'):
//   for convergents p_i/q_i, g(p_i,q_i) = (-1)^{i+1} d_{i+1}  (state-denominator identity),
//   and for semiconvergents (m p_i + p_{i-1}, m q_i + q_{i-1}), 1<=m<=a_{i+1}:
//   g = (-1)^i (d_i + 2 m m_{i+1} - m^2 d_{i+1}).  Hits (|g|=1) are therefore detected from
//   CF states alone (pure Number arithmetic); BigInt reconstruction (product tree over the
//   a-sequence) happens at hit positions only.  Semiconvergents are included so that the
//   Legendre edge case (z within 2 of sqrt(D), where solutions need not be convergents) is
//   still covered.  Scan window: pre-period + 2 periods (state-repeat detection).
//   Each candidate is reduced to its orbit minimum with the fundamental unit of x^2-Dy^2=1
//   (M_k>0 along the whole orbit; L_k convex with a single positive-to-negative crossing,
//   so greedy reduction reaches the smallest positive L) and deduplicated by (M,L).

'use strict';

// ---------- helpers ----------
function factorize(n) {
  const f = {}; let m = n;
  for (let p = 2; p * p <= m; p += (p === 2 ? 1 : 2)) {
    while (m % p === 0) { f[p] = (f[p] || 0) + 1; m = Math.floor(m / p); }
  }
  if (m > 1) f[m] = (f[m] || 0) + 1;
  return f;
}
function powMod(b, e, m) { let r = 1, b2 = ((b % m) + m) % m; while (e > 0) { if (e & 1) r = (r * b2) % m; b2 = (b2 * b2) % m; e = Math.floor(e / 2); } return r; }
function modInverse(a, m) { a = ((a % m) + m) % m; const g = xgcd(a, m); if (g[2] !== 1) throw new Error('no inverse ' + a + ' mod ' + m); return ((g[0] % m) + m) % m; }
function xgcd(a, b) { if (b === 0) return [1, 0, a]; const g = xgcd(b, a % b); return [g[1], g[0] - Math.floor(a / b) * g[1], g[2]]; }
function isqrt(n) { if (n < 0) throw new Error('neg isqrt'); let x = Math.floor(Math.sqrt(n)); while (x * x > n) x--; while ((x + 1) * (x + 1) <= n) x++; return x; }
function isqrtBig(n) { if (n < 0n) throw new Error('neg isqrt'); if (n < 2n**32n) return BigInt(isqrt(Number(n))); let x = BigInt(isqrt(Number(n))) << BigInt(String(n).length/2); // rough
  // Newton
  while (true) { const y = (x + n / x) >> 1n; if (y >= x) break; x = y; }
  while (x * x > n) x--; while ((x + 1n) * (x + 1n) <= n) x++; return x; }

function tonelli(a, p) { // sqrt of a mod odd prime p, or null
  a = ((a % p) + p) % p;
  if (a === 0) return 0;
  if (powMod(a, (p - 1) / 2, p) !== 1) return null;
  if (p % 4 === 3) return powMod(a, (p + 1) / 4, p);
  let c = 2; while (powMod(c, (p - 1) / 2, p) !== p - 1) c++;
  let q = p - 1, s = 0; while (q % 2 === 0) { q /= 2; s++; }
  let z = powMod(c, q, p), x = powMod(a, (q + 1) / 2, p), b = powMod(a, q, p), m = s;
  while (b !== 1) {
    let i = 0, bb = b;
    while (bb !== 1) { bb = bb * bb % p; i++; }
    const t = powMod(z, 1 << (m - i - 1), p);
    x = x * t % p; z = t * t % p; b = b * z % p; m = i;
  }
  return x;
}
// roots of z^2 = D mod p^e
function rootsModPrimePower(D, p, e) {
  const pe = Math.pow(p, e);
  const Dr = ((D % pe) + pe) % pe;
  let v = 0, t = Dr; while (t % p === 0 && v < e) { v++; t = Math.floor(t / p); } // v = v_p(Dr), capped by e
  if (v >= e) { // z^2 = 0 mod p^e  <=>  p^ceil(e/2) | z
    const step = Math.pow(p, Math.ceil(e / 2)); const res = [];
    for (let z = 0; z < pe; z += step) res.push(z); return res;
  }
  if (v % 2 === 1) return [];
  const D0 = Math.floor(Dr / Math.pow(p, v)); // p !| D0
  const tt = e - v;
  const pt = Math.pow(p, tt);
  let ws; // roots of w^2 = D0 mod p^tt
  if (p === 2) {
    if (tt === 1) ws = [1];
    else if (tt === 2) ws = (D0 % 4 === 1) ? [1, 3] : [];
    else {
      if (D0 % 8 !== 1) return [];
      ws = [1, 3, 5, 7];
      let pk = 8;
      while (pk < pt) { ws = ws.flatMap(w => ((w * w - D0) % (2 * pk) === 0) ? [w, w + pk] : []); pk *= 2; }
    }
  } else {
    let w0;
    if (p <= 200000) { w0 = -1; for (let z = 0; z < p; z++) { if ((z * z - D0) % p === 0) { w0 = z; break; } } }
    else w0 = tonelli(D0, p);
    if (w0 === null || w0 < 0) return [];
    ws = (w0 === 0) ? [0] : [w0, p - w0];
    // Hensel lift each to mod p^tt
    ws = ws.map(w0l => {
      let w = w0l, pk = p;
      for (let k = 1; k < tt; k++) {
        const diff = Math.floor((D0 - w * w) / pk); // exact: p^k | (D0 - w^2)
        const inv = modInverse((2 * w) % p, p);
        const j = (((diff % p) + p) % p) * inv % p;
        w = w + j * pk; pk *= p;
      }
      return w % pt;
    });
  }
  if (!ws.length) return [];
  const ph = Math.pow(p, v / 2);
  const res = [];
  for (const w of ws) for (let z = (ph * w) % pe; z < pe; z += ph * pt) res.push(z);
  return res;
}
// all z in [0,N') with z^2 = D mod N'
function allZroots(D, Np) {
  if (Np === 1) return [0];
  const fac = factorize(Np);
  let acc = [0], accMod = 1;
  for (const pStr of Object.keys(fac)) {
    const p = +pStr, e = fac[pStr], pe = Math.pow(p, e);
    const rs = rootsModPrimePower(D, p, e);
    if (rs.length === 0) return [];
    const inv = modInverse(accMod % pe, pe);
    const next = [];
    for (const a of acc) for (const r of rs) {
      const t = ((((r - a) % pe) + pe) % pe) * inv % pe;
      next.push(a + accMod * t);
    }
    acc = next; accMod *= pe;
    if (acc.length > 500000) throw new Error('too many z roots: ' + acc.length);
  }
  return acc.map(z => z % Np);
}

// ---------- CF machinery ----------
function fdivExact(x, y) { const m = x % y; return (x - m) / y; }
// floor((m + sqrt D)/d), D non-square; exact integer arithmetic
function floorQuotient(m, d, isq) {
  const num = m + isq;
  if (d > 0) return fdivExact(num, d);
  return -(fdivExact(num, -d) + 1); // irrational => never an integer
}
// CF of alpha=(m0+sqrt D)/d0; scan pre-period + 2 periods; hits at |g|=1 (convergent and semiconvergent)
function cfScan(m0, d0, D, isq, maxsteps) {
  const seen = new Map();
  const a = [];
  const hits = []; // {i, m} : convergent i (m=null) or semiconvergent (i, m) between conv i-1..i? convention below
  let m = m0, d = d0, i = 0;
  let preLen = -1, period = -1, stepsAfter = -1;
  let pm = 0, pd = 1; // previous state (m_{i-1}, d_{i-1}); dummies for i=0
  while (i < maxsteps) {
    if (preLen < 0) {
      const key = m + ',' + d;
      if (seen.has(key)) { preLen = seen.get(key); period = i - preLen; stepsAfter = period; }
      else seen.set(key, i);
    } else { stepsAfter--; if (stepsAfter < 0) break; }
    const ai = floorQuotient(m, d, isq);
    a.push(ai);
    // semiconvergents between convergent i-1 and i: (m' p_{i-1} + p_{i-2}, m' q_{i-1} + q_{i-2}), m' in [1, a_i]
    // value: (-1)^{i-1} (d_{i-1} + 2 m' m_i - m'^2 d_i)  [state form g]
    if (i >= 1 && ai >= 1 && Math.abs(m) < 1e8 && Math.abs(d) < 1e8 && Math.abs(pd) < 1e8) {
      for (const s of [1, -1]) {
        // equation: d_prev + 2 m' m - m'^2 d = s
        // => d m'^2 - 2 m m' + (s - d_prev) = 0
        const A = d, B = -2 * m, C = s - pd;
        if (A === 0) continue;
        const disc = B * B - 4 * A * C;
        if (disc < 0) continue;
        const sq = isqrt(disc);
        if (sq * sq !== disc) continue;
        for (const num of [-B + sq, -B - sq]) {
          if (num % (2 * A) !== 0) continue;
          const mm = num / (2 * A);
          if (mm >= 1 && mm <= ai) hits.push({ i: i - 1, m: mm });
        }
      }
    }
    const u = ai * d - m;
    const d2 = (D - u * u) / d;
    if (!Number.isInteger(d2)) throw new Error('CF invariant broken at ' + m + ',' + d);
    if (Math.abs(d2) === 1) hits.push({ i, m: null });
    pm = m; pd = d;
    m = u; d = d2;
    i++;
  }
  if (preLen < 0) return { a, hits, preLen: -1, period: -1, capped: true };
  return { a, hits, preLen, period, capped: false, steps: i };
}
// [p_i, p_{i-1}; q_i, q_{i-1}] = M(a0)...M(ai) via product tree (BigInt)
function convMatrix(a, i) {
  function matMul(X, Y) {
    return [
      [X[0][0] * Y[0][0] + X[0][1] * Y[1][0], X[0][0] * Y[0][1] + X[0][1] * Y[1][1]],
      [X[1][0] * Y[0][0] + X[1][1] * Y[1][0], X[1][0] * Y[0][1] + X[1][1] * Y[1][1]],
    ];
  }
  function prod(lo, hi) {
    if (lo === hi) return [[BigInt(a[lo]), 1n], [1n, 0n]];
    const mid = Math.floor((lo + hi) / 2);
    return matMul(prod(lo, mid), prod(mid + 1, hi));
  }
  return prod(0, i);
}
function fundUnit(D) {
  const isq = isqrt(D);
  if (isq * isq === D) return null;
  // walk CF of sqrt(D) with Number states; period ends when (m,d) = (isq,1).
  let m = 0, d = 1, a = isq;
  const aarr = [a];
  let L = 0;
  for (let t = 0; t < 50000000; t++) {
    m = d * a - m;
    d = (D - m * m) / d;
    a = fdivExact(isq + m, d);
    aarr.push(a);
    L++;
    if (m === isq && d === 1) break;
  }
  if (m !== isq || d !== 1) return null;
  // eps = p_{L-1} + q_{L-1} sqrt(D) via product tree; norm = (-1)^L
  const Mx = convMatrix(aarr, L - 1);
  let p = Mx[0][0], q = Mx[1][0];
  const nrm = p * p - BigInt(D) * q * q;
  if (nrm === 1n) return { U: p, V: q };
  if (nrm === -1n) return { U: p * p + BigInt(D) * q * q, V: 2n * p * q };
  throw new Error('fundUnit norm unexpected: ' + nrm);
}

// ---------- main solver ----------
function solveSlopeComplete(A, B, cs, opts) {
  opts = opts || {};
  const maxsteps = opts.maxsteps || 3000000;
  const P = A * A - B * B;
  const Q = cs === 3 ? A * A - 9 * B * B : (A * A - 9 * B * B) / 9;
  if (!Number.isInteger(Q) || Q <= 0) throw new Error('bad Q for ' + A + '/' + B + '/' + cs);
  const D = P * Q, N = 8 * Q;
  const isq = isqrt(D);
  if (isq * isq === D) throw new Error('D square not supported: ' + A + '/' + B);
  const eps = fundUnit(D);
  if (!eps) throw new Error('no fundamental unit');
  const Abi = BigInt(A), Bbi = BigInt(B), Pbi = BigInt(P), Qbi = BigInt(Q);
  const A3 = cs === 2 ? BigInt(A / 3) : null;

  const facN = factorize(N);
  const primes = Object.keys(facN).map(Number);
  const lamList = [];
  (function rec(idx, val) {
    if (idx === primes.length) { lamList.push(val); return; }
    const p = primes[idx], e = facN[primes[idx]];
    for (let k = 0; 2 * k <= e; k++) rec(idx + 1, val * Math.pow(p, k));
  })(0, 1);
  lamList.sort((x, y) => x - y);

  const cand = new Map();
  let nZtotal = 0, nScan = 0, capped = 0;

  function addCandidate(X, Y, lam, z, pos, branch) {
    if (X <= 0n || Y <= 0n) return;
    if (X % Qbi !== 0n) return;
    const M = X / Qbi, L = Y;
    if (Qbi * M * M - Pbi * L * L !== 8n) return;
    let Mr = M, Lr = L, guard = 0;
    while (guard++ < 200000) {
      const M2 = Mr * eps.U - Pbi * Lr * eps.V;
      const L2 = Lr * eps.U - Qbi * Mr * eps.V;
      if (L2 <= 0n || M2 <= 0n || L2 >= Lr) break;
      if (Qbi * M2 * M2 - Pbi * L2 * L2 !== 8n) break;
      Mr = M2; Lr = L2;
    }
    const key = Mr.toString() + '/' + Lr.toString();
    if (!cand.has(key)) cand.set(key, { M: Mr, L: Lr, lam, z, pos, branch });
  }

  for (const lam of lamList) {
    const Np = N / (lam * lam);
    const zroots = allZroots(D, Np);
    nZtotal += zroots.length;
    for (const z of zroots) {
      const sp = (z * z - D) / Np;
      if (!Number.isInteger(sp)) throw new Error("s' not integer");
      if (sp === 1) addCandidate(BigInt(lam) * BigInt(z), BigInt(lam), lam, z, -1, 'w0');
      let m0, d0, branch;
      if (z < isq) { if (sp >= 0) throw new Error('branch mismatch F'); m0 = z; d0 = -sp; branch = 'F'; }
      else { if (sp <= 0) throw new Error('branch mismatch G'); m0 = z; d0 = sp; branch = 'G'; }
      const sc = cfScan(m0, d0, D, isq, maxsteps);
      nScan++;
      if (sc.capped) { capped++; continue; }
      const spb = BigInt(sp), zb = BigInt(z), Npb = BigInt(Np);
      for (const h of sc.hits) {
        let p, q;
        if (h.m === null) { const Mx = convMatrix(sc.a, h.i); p = Mx[0][0]; q = Mx[1][0]; }
        else {
          const Mx = convMatrix(sc.a, h.i); // convergent h.i
          p = BigInt(h.m) * Mx[0][0] + Mx[0][1];
          q = BigInt(h.m) * Mx[1][0] + Mx[1][1];
        }
        if (p <= 0n || q <= 0n) continue;
        let val, Xp;
        if (branch === 'F') { val = spb * p * p + 2n * zb * p * q + Npb * q * q; Xp = zb * p + Npb * q; }
        else { val = spb * p * p - 2n * zb * p * q + Npb * q * q; Xp = zb * p - Npb * q; }
        if (val !== 1n) continue;
        if (Xp <= 0n) continue;
        addCandidate(BigInt(lam) * Xp, BigInt(lam) * p, lam, z, h.m === null ? h.i : ('s' + h.i + ':' + h.m), branch);
      }
    }
  }

  const classes = [];
  // chord-a positivity: a = AL - 3BM (case 3) / AL - BM (case 2). Since M/L = sqrt(P/Q + 8/(QL^2)) > sqrt(P/Q)
  // and decreases along the orbit (L increasing), validity (a>0) is a SUFFIX property per orbit.
  // sqrt(P/Q) < A/(3B) (case3) / A/B (case2)  <=>  A^4 - 18A^2B^2 + 9B^4 > 0  <=>  A/B > 2+sqrt(5).
  // If A/B <= 2+sqrt(5): every solution has a<=0 -> orbit entirely invalid -> drop (slope unrealized).
  // Else: walk forward (multiply by eps) from the orbit-minimal element to the FIRST VALID element.
  const realizable = A * A * A * A - 18 * A * A * B * B + 9 * B * B * B * B > 0;
  let nDropped = 0;
  for (const v of cand.values()) {
    let { M, L } = v;
    let walked = 0;
    // forward step: multiply by eps: M' = M*U + P*L*V, L' = L*U + Q*M*V
    const aOf = (Mr, Lr) => cs === 3 ? Abi * Lr - 3n * Bbi * Mr : Abi * Lr - Bbi * Mr;
    if (aOf(M, L) <= 0n) {
      if (!realizable) { nDropped++; continue; }
      let guard = 0;
      while (aOf(M, L) <= 0n && guard++ < 200000) {
        const M2 = M * eps.U + Pbi * L * eps.V;
        const L2 = L * eps.U + Qbi * M * eps.V;
        M = M2; L = L2; walked++;
      }
      if (aOf(M, L) <= 0n) throw new Error('walk did not reach valid element: ' + A + '/' + B + '/' + cs);
      if (Qbi * M * M - Pbi * L * L !== 8n) throw new Error('walk broke family equation: ' + A + '/' + B + '/' + cs);
    }
    let a, b, c, d;
    if (cs === 3) { a = Abi * L - 3n * Bbi * M; b = Abi * M - Bbi * L; c = Abi * M + Bbi * L; d = Abi * L + 3n * Bbi * M; }
    else { a = Abi * L - Bbi * M; b = A3 * M - Bbi * L; c = A3 * M + Bbi * L; d = Abi * L + Bbi * M; }
    if (a <= 0n || b <= 0n || c <= 0n || d <= 0n) throw new Error('internal: nonpositive chord after walk ' + A + '/' + B + '/' + cs);
    const mx = a > b ? (a > c ? (a > d ? a : d) : (c > d ? c : d)) : (b > c ? (b > d ? b : d) : (c > d ? c : d));
    const m27 = x => ((x % 27n) + 27n) % 27n;
    classes.push({ M, L, lam: v.lam, z: v.z, pos: v.pos, branch: v.branch, walked, a, b, c, d, maxchord: mx, sig27: [m27(a * a), m27(b * b), m27(c * c), m27(d * d)] });
  }
  classes.sort((x, y) => (x.L < y.L ? -1 : x.L > y.L ? 1 : 0));
  return { A, B, case: cs, P, Q, D, N, nLam: lamList.length, nZ: nZtotal, nScan, cappedScans: capped, nDropped, classes };
}

// ---------- brute force (verification) ----------
function bruteForce(A, B, cs, LMAX) {
  const P = A * A - B * B, Q = cs === 3 ? A * A - 9 * B * B : (A * A - 9 * B * B) / 9;
  const res = [];
  const residues = [];
  for (let r = 0; r < Q; r++) { if ((P * (r * r % Q) + 8) % Q === 0) residues.push(r); }
  const Pbi = BigInt(P), Qbi = BigInt(Q), Abi = BigInt(A), Bbi = BigInt(B), A3 = cs === 2 ? BigInt(A / 3) : null;
  for (const r0 of residues) for (let L = (r0 === 0 ? Q : r0); L <= LMAX; L += Q) {
    const mf = Math.sqrt((P * L * L + 8) / Q);
    const rr = Math.round(mf);
    let M = -1;
    for (let c = rr - 2; c <= rr + 2; c++) { if (c < 1) continue; if (Qbi * BigInt(c) * BigInt(c) - Pbi * BigInt(L) * BigInt(L) === 8n) { M = c; break; } }
    if (M < 0) continue;
    const Lb = BigInt(L), Mb = BigInt(M);
    let a, b, cc, d;
    if (cs === 3) { a = Abi * Lb - 3n * Bbi * Mb; b = Abi * Mb - Bbi * Lb; cc = Abi * Mb + Bbi * Lb; d = Abi * Lb + 3n * Bbi * Mb; }
    else { a = Abi * Lb - Bbi * Mb; b = A3 * Mb - Bbi * Lb; cc = A3 * Mb + Bbi * Lb; d = Abi * Lb + Bbi * Mb; }
    if (a <= 0n || b <= 0n || cc <= 0n || d <= 0n) continue;
    res.push({ M: Mb, L: Lb });
  }
  return res;
}

// ---------- modes ----------
const mode = process.argv[2] || 'cal';
if (require.main === module) {
if (mode === 'cal') {
  const cal = [{ A: 9, B: 1, cs: 2 }, { A: 47, B: 6, cs: 3 }, { A: 53, B: 12, cs: 3 }];
  for (const s of cal) {
    const t0 = Date.now();
    const r = solveSlopeComplete(s.A, s.B, s.cs);
    const dt = ((Date.now() - t0) / 1000).toFixed(1);
    console.log('=== slope ' + s.A + '/' + s.B + ' (case ' + s.cs + ') P=' + r.P + ' Q=' + r.Q + ' D=' + r.D + ' lam=' + r.nLam + ' z=' + r.nZ + ' scans=' + r.nScan + ' capped=' + r.cappedScans + ' [' + dt + 's]');
    for (const c of r.classes) console.log('  L=' + c.L + ' M=' + c.M + ' lam=' + c.lam + ' z=' + c.z + ' pos=' + c.pos + ' br=' + c.branch + ' maxchord=' + c.maxchord + ' sig27=' + c.sig27.join(',') + ' chords=' + [c.a, c.b, c.c, c.d].join(','));
  }
} else if (mode === 'one') {
  const [A, B, cs] = process.argv.slice(3, 6).map(Number);
  const r = solveSlopeComplete(A, B, cs);
  console.log(JSON.stringify({ A, B, cs, nclasses: r.classes.length, capped: r.cappedScans, classes: r.classes.map(c => ({ L: c.L.toString(), M: c.M.toString(), lam: c.lam, z: c.z, pos: String(c.pos), maxchord: c.maxchord.toString(), sig27: c.sig27 })) }));
}

}
module.exports = { solveSlopeComplete, bruteForce, fundUnit, factorize, allZroots, cfScan, isqrtBig };
