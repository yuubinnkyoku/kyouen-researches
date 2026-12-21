// h10win_scan.js — memory-efficient windowed survivor-class scan for the
// {1,2,5} Pell crossing H=10 structure (K1724/K1725 line), 145th host.
//
// This is a re-engineering of the 144th host's h10_structure.js v2 scan:
// the mathematical content (periods A_M/B_M, per-modulus membership filters
// okX/okG, ancestor-descendant windowed lifting, lcm class lattice) is
// UNCHANGED; only the data representation and the modulus processing order
// differ:
//   * class reps are stored as 64-bit unsigned pairs in Uint32Arrays
//     (lo[], hi[]) instead of BigInt objects (8 bytes/class vs ~50+),
//   * the n-side and m-side scans run in separate passes,
//   * the modulus order is configurable: 'natural' (M=2..K, reproduces the
//     144th stage trajectory) or 'greedy' (picks the modulus minimizing the
//     expected class-count multiplier f_M * d_M first; the final survivor
//     set is order-independent, so this is a pure memory optimization).
//
// Window soundness (inherited verbatim from the 144th argument): when the
// class lattice grows from Lam to Lam' = lcm(Lam, A_M), the children of a
// class s are exactly s + t*Lam, t in [0, Lam'/Lam); children reps are
// >= parent reps, so every survivor with rep <= W has all ancestors <= W.
// Hence a window scan computes exactly the surviving classes with rep <= W,
// for ANY modulus order.
//
// Usage: node h10win_scan.js SIDE ORDER KMAX W OUTJSON
//   SIDE  = n | m
//   ORDER = natural | greedy
//   KMAX  = max modulus M (moduli 2..KMAX)
//   W     = window, decimal, must be < 2^63
'use strict';
const fs = require('fs');

const SIDE = process.argv[2] || 'n';
const ORDER = process.argv[3] || 'natural';
const KMAX = parseInt(process.argv[4] || '300', 10);
const WARG = process.argv[5] || '1000000000000000';
const OUTPATH = process.argv[6];

// ---------- BigInt helpers ----------
function bgcd(a, b) { while (b) { const t = a % b; a = b; b = t; } return a; }
function blcm(a, b) { return (a / bgcd(a, b)) * b; }

// ---------- per-modulus precompute (Number arithmetic, exact: values < 6*M) ----------
function periodNum(u0, u1, c, M) { // period of the state (u_t, u_{t+1}) mod M
  let p = u0 % M, q = u1 % M;
  const p0 = p, q0 = q;
  let t = 0;
  const CAP = 20000000;
  do {
    let r = (c * q - p) % M; if (r < 0) r += M;
    p = q; q = r; t++;
    if (t > CAP) throw new Error('period cap exceeded for M=' + M);
  } while (!(p === p0 && q === q0));
  return t;
}
function residuesNum(u0, u1, c, M, T) { // u_0..u_{T-1} mod M
  const out = new Array(T);
  let p = u0 % M, q = u1 % M;
  for (let t = 0; t < T; t++) { out[t] = p; let r = (c * q - p) % M; if (r < 0) r += M; p = q; q = r; }
  return out;
}

// Precompute all moduli M in [2, KMAX]: period and ok-table for the given side.
// n-side: keep a with x_a mod M in imG_M (Lucas image).
// m-side: keep b with g_b mod M in imX_M (Pell image).
function precompute(K) {
  const mods = [];
  for (let M = 2; M <= K; M++) {
    const A = periodNum(1, 3, 6, M); // period of x_n mod M
    const B = periodNum(2, 3, 3, M); // period of g_m mod M
    const X = residuesNum(1, 3, 6, M, A);
    const G = residuesNum(2, 3, 3, M, B);
    const imG = new Set(G);
    const imX = new Set(X);
    const okX = new Uint8Array(A); // n-side filter over a in [0,A)
    let cntX = 0;
    for (let a = 0; a < A; a++) { if (imG.has(X[a])) { okX[a] = 1; cntX++; } }
    const okG = new Uint8Array(B); // m-side filter over b in [0,B)
    let cntG = 0;
    for (let b = 0; b < B; b++) { if (imX.has(G[b])) { okG[b] = 1; cntG++; } }
    mods.push({ M, A, B, okX, okG, dX: cntX / A, dG: cntG / B });
  }
  return mods;
}

// ---------- 64-bit window helpers ----------
function parseU64(dec) { // decimal string -> {lo, hi}; W must be < 2^63 so that
  // in the lifting branch (Lam <= W) no rep + Lam can wrap 2^64.
  const v = BigInt(dec);
  if (v < 0n || v >= (1n << 63n)) throw new Error('W out of safe range (<2^63): ' + dec);
  return { lo: Number(v & 0xffffffffn), hi: Number(v >> 32n) };
}

// ---------- the scan ----------
// Buffers: pairs of Uint32Array (lo, hi). grow() doubles capacity.
function makeBuf(cap) { return { lo: new Uint32Array(cap), hi: new Uint32Array(cap), cap, n: 0 }; }
function growBuf(b, need, validLen) {
  if (need <= b.cap) return;
  let cap = b.cap; while (cap < need) cap *= 2;
  const lo = new Uint32Array(cap), hi = new Uint32Array(cap);
  lo.set(b.lo.subarray(0, validLen)); hi.set(b.hi.subarray(0, validLen));
  b.lo = lo; b.hi = hi; b.cap = cap;
}

function scan(side, orderName, mods, W) {
  const isN = side === 'n';
  // order
  let order = mods.slice();
  const orderInfo = [];
  if (orderName === 'greedy') {
    const remaining = mods.slice();
    order = [];
    let Lam = 1n;
    while (remaining.length) {
      let best = -1, bestMult = 0;
      for (let i = 0; i < remaining.length; i++) {
        const m = remaining[i];
        const per = isN ? m.A : m.B;
        const d = isN ? m.dX : m.dG;
        const f = Number(BigInt(per) / bgcd(BigInt(per), Lam));
        const mult = f * d;
        if (best < 0 || mult < bestMult) { best = i; bestMult = mult; }
      }
      const m = remaining.splice(best, 1)[0];
      order.push(m);
      Lam = blcm(Lam, BigInt(isN ? m.A : m.B));
      orderInfo.push({ M: m.M, multiplier: bestMult });
    }
  }
  // state
  let Lam = 1n;
  const cur = makeBuf(1 << 16);
  cur.lo[0] = 0; cur.hi[0] = 0; cur.n = 1;
  const Wlo = W.lo, Whi = W.hi;
  const stageInfo = [];
  let peak = 1;
  let liftStages = 0, filterStages = 0;
  for (const m of order) {
    const per = BigInt(isN ? m.A : m.B);
    const ok = isN ? m.okX : m.okG;
    const A = isN ? m.A : m.B;
    const newLam = blcm(Lam, per);
    if (newLam === Lam) {
      // in-place filter (children set = {s})
      let j = 0;
      const lo = cur.lo, hi = cur.hi;
      const pow32 = Number((1n << 32n) % BigInt(A));
      for (let i = 0; i < cur.n; i++) {
        const l = lo[i], h = hi[i];
        const r = ((h % A) * pow32 + (l % A)) % A;
        if (ok[r]) { lo[j] = l; hi[j] = h; j++; }
      }
      cur.n = j;
      filterStages++;
    } else {
      // Lam <= 2^64 and Lam <= W is possible, or Lam <= W < newLam etc.
      // If Lam > W (as u64): only t=0 children survive the window -> in-place.
      // Compare Lam (BigInt) with W as BigInt:
      const Wbig = (BigInt(Whi) << 32n) | BigInt(Wlo);
      if (Lam > Wbig) {
        let j = 0;
        const lo = cur.lo, hi = cur.hi;
        const pow32 = Number((1n << 32n) % BigInt(A));
        for (let i = 0; i < cur.n; i++) {
          const l = lo[i], h = hi[i];
          const r = ((h % A) * pow32 + (l % A)) % A;
          if (ok[r]) { lo[j] = l; hi[j] = h; j++; }
        }
        cur.n = j;
        filterStages++;
      } else {
        // lifting: children s + t*Lam, t in [0, tMax) with tMax = newLam/Lam,
        // AND rep <= W. Since s + t*Lam < newLam  <=>  t < tMax (because s < Lam),
        // both caps unify to: c < cap where cap = min(newLam, W+1) as u64
        // (newLam > W  =>  cap = W+1 <= 2^63;  newLam <= W  =>  cap = newLam <= W < 2^63).
        const capBig = newLam <= Wbig ? newLam : Wbig + 1n;
        const CapLo = Number(capBig & 0xffffffffn), CapHi = Number(capBig >> 32n);
        const Llo = Number(Lam & 0xffffffffn), Lhi = Number(Lam >> 32n);
        const pow32 = Number((1n << 32n) % BigInt(A));
        const out = makeBuf(Math.max(1 << 16, Math.min(cur.n * 4, 1 << 26)));
        const clo = cur.lo, chi = cur.hi;
        let olo = out.lo, ohi = out.hi;
        let j = 0;
        for (let i = 0; i < cur.n; i++) {
          let l = clo[i], h = chi[i];
          for (;;) {
            // rep < cap ?
            if (h < CapHi || (h === CapHi && l < CapLo)) {
              const r = ((h % A) * pow32 + (l % A)) % A;
              if (ok[r]) {
                if (j >= out.cap) { growBuf(out, j + 1, j); olo = out.lo; ohi = out.hi; }
                olo[j] = l; ohi[j] = h; j++;
              }
            } else break;
            // c += Lam (l,Llo < 2^32, sum < 2^33 fits in double; h stays < 2^32 because c+Lam <= 2W < 2^64)
            const sum = l + Llo;
            if (sum > 0xffffffff) { l = (sum - 0x100000000) >>> 0; h = (h + Lhi + 1) >>> 0; }
            else { l = sum >>> 0; h = (h + Lhi) >>> 0; }
            // loop back: the rep<cap check at the top handles termination
          }
        }
        out.n = j;
        cur.lo = out.lo; cur.hi = out.hi; cur.cap = out.cap; cur.n = out.n;
        liftStages++;
      }
    }
    Lam = newLam;
    if (process.env.H10WIN_DUMP) {
      const arr = [];
      for (let i = 0; i < cur.n; i++) arr.push(((BigInt(cur.hi[i]) << 32n) | BigInt(cur.lo[i])).toString());
      arr.sort((a, b) => (a.length - b.length) || (a < b ? -1 : 1));
      console.error('  after M=' + m.M + ' Lam=' + Lam.toString() + ' classes=[' + arr.join(',') + ']');
    }
    if (cur.n > peak) peak = cur.n;
    stageInfo.push({ M: m.M, A: m.A, B: m.B, Lam: Lam.toString(), count: cur.n });
    if (process.env.H10WIN_PROGRESS) {
      console.error(`M=${m.M} count=${cur.n} Lam=${Lam.toString().length}d`);
    }
  }
  // final: sort survivors ascending (convert to BigInt; final counts are small)
  const survivors = [];
  for (let i = 0; i < cur.n; i++) {
    survivors.push((BigInt(cur.hi[i]) << 32n) | BigInt(cur.lo[i]));
  }
  survivors.sort((a, b) => (a < b ? -1 : a > b ? 1 : 0));
  const minGe2 = survivors.find((c) => c >= 2n);
  return {
    side, order: orderName, kmax: KMAX, W: ((BigInt(Whi) << 32n) | BigInt(Wlo)).toString(),
    Lam: Lam.toString(),
    survivor_count: survivors.length,
    survivors: survivors.map(String),
    min_surviving_ge2: minGe2 === undefined ? null : minGe2.toString(),
    poisoned_class_present: survivors.map(String).includes('1'),
    peak_class_count: peak,
    stage_count: stageInfo.length,
    lift_stages: liftStages,
    filter_stages: filterStages,
    greedy_order: orderName === 'greedy' ? orderInfo.map((o) => o.M) : undefined,
    stage_info: stageInfo,
  };
}

// ---------- main ----------
function main() {
  const t0 = Date.now();
  const mods = precompute(KMAX);
  // verify periods against the published v3 table if present (K=300 run)
  const W = parseU64(WARG);
  const res = scan(SIDE, ORDER, mods, W);
  res.elapsed_ms = Date.now() - t0;
  res.generated_by = 'h10win_scan.js';
  if (OUTPATH) fs.writeFileSync(OUTPATH, JSON.stringify(res, null, 1));
  else console.log(JSON.stringify({ ...res, stage_info: undefined, greedy_order: undefined }, null, 1));
  console.error(`done side=${SIDE} order=${ORDER} K=${KMAX} W=${WARG} survivors=${res.survivor_count} peak=${res.peak_class_count} elapsed=${res.elapsed_ms}ms`);
}
main();
