// h10win_scanw.js — wide (128-bit) windowed survivor-class scan for the
// {1,2,5} Pell crossing H=10 structure (K1724/K1725 line), 145th host.
//
// Same mathematical content as h10win_scan.js (which is the 64-bit version):
// periods A_M/B_M, per-modulus membership filters, ancestor-descendant
// windowed lifting over the lcm class lattice, arbitrary modulus order
// ('natural' or 'greedy'). Class reps are stored as 4x32-bit words in
// Uint32Arrays (16 bytes/class), so the window W may be any value < 2^127
// (in practice memory is the limit, not the word width).
//
// Cross-validation contract with h10win_scan.js: for any W < 2^63 both
// scripts must produce byte-identical survivor sets and identical final Lam.
//
// Usage: node h10win_scanw.js SIDE ORDER KMAX W OUTJSON
'use strict';
const fs = require('fs');

const SIDE = process.argv[2] || 'n';
const ORDER = process.argv[3] || 'greedy';
const KMAX = parseInt(process.argv[4] || '300', 10);
const WARG = process.argv[5] || '1000000000000000000';
const OUTPATH = process.argv[6];

function bgcd(a, b) { while (b) { const t = a % b; a = b; b = t; } return a; }
function blcm(a, b) { return (a / bgcd(a, b)) * b; }

function periodNum(u0, u1, c, M) {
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
function residuesNum(u0, u1, c, M, T) {
  const out = new Array(T);
  let p = u0 % M, q = u1 % M;
  for (let t = 0; t < T; t++) { out[t] = p; let r = (c * q - p) % M; if (r < 0) r += M; p = q; q = r; }
  return out;
}
function precompute(K) {
  const mods = [];
  for (let M = 2; M <= K; M++) {
    const A = periodNum(1, 3, 6, M);
    const B = periodNum(2, 3, 3, M);
    const X = residuesNum(1, 3, 6, M, A);
    const G = residuesNum(2, 3, 3, M, B);
    const imG = new Set(G);
    const imX = new Set(X);
    const okX = new Uint8Array(A);
    let cntX = 0;
    for (let a = 0; a < A; a++) { if (imG.has(X[a])) { okX[a] = 1; cntX++; } }
    const okG = new Uint8Array(B);
    let cntG = 0;
    for (let b = 0; b < B; b++) { if (imX.has(G[b])) { okG[b] = 1; cntG++; } }
    mods.push({ M, A, B, okX, okG, dX: cntX / A, dG: cntG / B });
  }
  return mods;
}

// ---------- wide helpers: little-endian NWx32 words (NW set from W) ----------
let NW = 4; // words per rep; set in main() from the window size
function bigToWords(v) { // v >= 0, v < 2^(32*NW)
  const w = new Array(NW).fill(0);
  for (let i = 0; i < NW; i++) { w[i] = Number((v >> BigInt(32 * i)) & 0xffffffffn); }
  return w;
}
function wordsToBig(w) {
  let v = 0n;
  for (let i = NW - 1; i >= 0; i--) v = (v << 32n) | BigInt(w[i]);
  return v;
}

function makeBuf(cap) {
  const b = { cap, n: 0, w: [] };
  for (let i = 0; i < NW; i++) b.w[i] = new Uint32Array(cap);
  return b;
}
function growBuf(b, need, validLen) {
  if (need <= b.cap) return;
  let cap = b.cap; while (cap < need) cap *= 2;
  for (let i = 0; i < NW; i++) {
    const a = new Uint32Array(cap);
    a.set(b.w[i].subarray(0, validLen));
    b.w[i] = a;
  }
  b.cap = cap;
}

function scan(side, orderName, mods, Wbig) {
  const isN = side === 'n';
  // order
  let order = mods.slice();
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
    }
  }
  let Lam = 1n;
  const cur = makeBuf(1 << 16);
  for (let i = 0; i < NW; i++) cur.w[i][0] = 0;
  cur.n = 1;
  const Ww = bigToWords(Wbig);
  const stageInfo = [];
  let peak = 1;
  let liftStages = 0, filterStages = 0;
  for (const m of order) {
    const per = BigInt(isN ? m.A : m.B);
    const ok = isN ? m.okX : m.okG;
    const A = isN ? m.A : m.B;
    const newLam = blcm(Lam, per);
    if (newLam === Lam || Lam > Wbig) {
      // in-place filter (children set = {s}; t>=1 children exceed W)
      let j = 0;
      const w = cur.w;
      const powMods = [];
      for (let k = 0; k < NW; k++) powMods.push(Number((1n << BigInt(32 * k)) % BigInt(A)));
      for (let i = 0; i < cur.n; i++) {
        let acc = 0;
        for (let k = NW - 1; k >= 0; k--) acc = (acc + (w[k][i] % A) * powMods[k]);
        const r = acc % A;
        if (ok[r]) {
          for (let k = 0; k < NW; k++) w[k][j] = w[k][i];
          j++;
        }
      }
      cur.n = j;
      filterStages++;
    } else {
      // lifting: children s + t*Lam, t in [0, tMax), AND rep <= W;
      // unified cap: c < cap = min(newLam, W+1)   (< 2^128 by construction)
      const capBig = newLam <= Wbig ? newLam : Wbig + 1n;
      const capW = bigToWords(capBig);
      const Lw = bigToWords(Lam);
      const powMods = [];
      for (let k = 0; k < NW; k++) powMods.push(Number((1n << BigInt(32 * k)) % BigInt(A)));
      const out = makeBuf(Math.max(1 << 16, Math.min(cur.n * 4, 1 << 26)));
      let ow = out.w;
      const cw = cur.w;
      let j = 0;
      const cw0 = cw[0];
      for (let i = 0; i < cur.n; i++) {
        // current child words
        const wr = new Array(NW);
        for (let k = 0; k < NW; k++) wr[k] = cw[k][i];
        for (;;) {
          // rep < cap ? (compare from the top word down)
          let cmp = 0;
          for (let k = NW - 1; k >= 0; k--) {
            if (wr[k] < capW[k]) { cmp = -1; break; }
            if (wr[k] > capW[k]) { cmp = 1; break; }
          }
          if (cmp >= 0) break;
          let acc = 0;
          for (let k = NW - 1; k >= 0; k--) acc = (acc + (wr[k] % A) * powMods[k]);
          const r = acc % A;
          if (ok[r]) {
            if (j >= out.cap) { growBuf(out, j + 1, j); ow = out.w; }
            for (let k = 0; k < NW; k++) ow[k][j] = wr[k];
            j++;
          }
          // c += Lam (schoolbook NW-word add)
          let carry = 0;
          for (let k = 0; k < NW; k++) {
            const s = wr[k] + Lw[k] + carry;
            wr[k] = s >>> 0;
            carry = s > 0xffffffff ? 1 : 0;
          }
          // no overflow possible: c + Lam <= cap <= 2^(32*NW)
        }
      }
      out.n = j;
      cur.w = out.w; cur.cap = out.cap; cur.n = out.n;
      liftStages++;
    }
    Lam = newLam;
    if (cur.n > peak) peak = cur.n;
    stageInfo.push({ M: m.M, A: m.A, B: m.B, Lam: Lam.toString(), count: cur.n });
    if (process.env.H10WIN_PROGRESS) {
      console.error(`M=${m.M} count=${cur.n} Lam=${Lam.toString().length}d`);
    }
  }
  const survivors = [];
  for (let i = 0; i < cur.n; i++) {
    const w = new Array(NW);
    for (let k = 0; k < NW; k++) w[k] = cur.w[k][i];
    survivors.push(wordsToBig(w));
  }
  survivors.sort((a, b) => (a < b ? -1 : a > b ? 1 : 0));
  const minGe2 = survivors.find((c) => c >= 2n);
  return {
    side, order: orderName, kmax: KMAX, W: Wbig.toString(),
    Lam: Lam.toString(),
    survivor_count: survivors.length,
    survivors: survivors.map(String),
    min_surviving_ge2: minGe2 === undefined ? null : minGe2.toString(),
    poisoned_class_present: survivors.map(String).includes('1'),
    peak_class_count: peak,
    stage_count: stageInfo.length,
    lift_stages: liftStages,
    filter_stages: filterStages,
    greedy_order: orderName === 'greedy' ? order.map((o) => o.M) : undefined,
    stage_info: stageInfo,
  };
}

function main() {
  const t0 = Date.now();
  const mods = precompute(KMAX);
  const W = BigInt(WARG);
  if (W < 0n || W >= (1n << 127n)) throw new Error('W out of range');
  NW = Math.ceil((W.toString(2).length + 1) / 32) + 1; // cap = W+1 and Lam <= W must fit
  const res = scan(SIDE, ORDER, mods, W);
  res.elapsed_ms = Date.now() - t0;
  res.generated_by = 'h10win_scanw.js';
  if (OUTPATH) fs.writeFileSync(OUTPATH, JSON.stringify(res, null, 1));
  console.error(`done side=${SIDE} order=${ORDER} K=${KMAX} W=${WARG} survivors=${res.survivor_count} peak=${res.peak_class_count} elapsed=${res.elapsed_ms}ms`);
}
main();
