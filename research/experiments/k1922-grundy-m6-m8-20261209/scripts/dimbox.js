'use strict';
// dimbox.js — 3D曲線q=4ゲームの箱センサス（全マスク列挙版・n≤28点）。
//
// 入力: gen_quads.py（dim_maximal_dfs.py と同一のFraction禁止述語）が出力した
//   quads JSON（box/points/forbidden_quads/quad_masks）。
// 出力: 安全局面数・極大サイズ別ヒストグラム・s・容量・Grundy分布・g(∅)・
//   パリティ公式・拡大一意性・guardセンサス（size×ρ・G_hist・τ_hist・b_hist・
//   二分法検証・ρ=2/3/4証人）をJSONでstdout。
//
// 安全判定: unsafe[m] = 1 iff m は禁止4点組を含む。昇順パスで
//   unsafe[m] = unsafe[m ^ highbit(m)] OR (∃禁止組 Q⊆m, max(Q)=highbit(m))。
// Grundy: 降順パス g[m] = mex{ g[m+p] : p∉m, m+p安全 }（m+p > m なので降順で確定）。
//   極大は g=0。maxext/minext も同じ降順パスでDP。
// guard: 各極大Sの各空点p（極大性により全てブロック点）について
//   triples = {Q\{p} : Q禁止組, p∈Q, 他3点∈S}、b=|triples|、G=∩triples、
//   τ=最小hitting size（G≠∅なら1、不然2..6の全数探索）、ρ(S)=max τ。
//   二分法: |G|∈{0,1,3}・τ=1⟺G≠∅・τ≥2⟹G=∅。
// 検証: (2,2,5)は dim_census5.json（安全63,463・極大{7:1352,8:3704,9:160}・
//   g_hist・パリティbad 30701・mixed 34187）および dim_pairing_guard.json
//   box_2_2_5（size_x_rho・G_hist{0:18312,1:16888,3:28584}）と完全一致要。
//   (2,2,6)は maximal_2_2_6.json・guard_226_234.json と完全一致要。

const fs = require('fs');

const qpath = process.argv[2];
const q = JSON.parse(fs.readFileSync(qpath, 'utf8'));
const n = q.points;
if (n > 28) throw new Error('n too large for mask mode: ' + n);
const quads = q.quad_masks;
const N = 1 << n;

// popcount table (16 bit)
const pc16 = new Uint8Array(1 << 16);
for (let i = 1; i < (1 << 16); i++) pc16[i] = pc16[i >> 1] + (i & 1);
const popcount = (m) => pc16[m & 0xFFFF] + pc16[(m >>> 16) & 0xFFFF];

// quads by highest bit; quads through each point
const byHigh = Array.from({ length: n }, () => []);
const at = Array.from({ length: n }, () => []);
for (const m of quads) {
  byHigh[31 - Math.clz32(m)].push(m);
  for (let p = 0; p < n; p++) if ((m >>> p) & 1) at[p].push(m);
}

const t0 = Date.now();

// ---- Pass 1: unsafe[] (ascending) ----
const unsafe = new Uint8Array(N);
for (let m = 1; m < N; m++) {
  const h = 31 - Math.clz32(m);
  if (unsafe[m ^ (1 << h)]) { unsafe[m] = 1; continue; }
  const bh = byHigh[h];
  for (let i = 0; i < bh.length; i++) {
    if ((bh[i] & m) === bh[i]) { unsafe[m] = 1; break; }
  }
}
let safeCount = 0;
for (let m = 0; m < N; m++) if (!unsafe[m]) safeCount++;
console.error(`pass1 unsafe done t=${((Date.now() - t0) / 1000).toFixed(1)}s safe=${safeCount}`);

// ---- Pass 2: g / maxext / minext (descending) + maximal collection ----
const g = new Uint8Array(N);
const maxext = new Uint8Array(N);
const minext = new Uint8Array(N);
const gHist = new Float64Array(n + 2);
const maximalHist = new Float64Array(n + 1);
const maximalMasks = [];
let parityOk = 0, parityBad = 0, extSame = 0, extMixed = 0;
for (let m = N - 1; m >= 0; m--) {
  if (unsafe[m]) continue;
  let seen = 0, mx = 0, mn = n, isMax = true;
  for (let p = 0; p < n; p++) {
    if ((m >>> p) & 1) continue;
    const cm = m | (1 << p);
    if (unsafe[cm]) continue;
    isMax = false;
    seen |= 1 << g[cm];
    const e = maxext[cm]; if (e > mx) mx = e;
    const f = minext[cm]; if (f < mn) mn = f;
  }
  const s = popcount(m);
  if (isMax) {
    g[m] = 0; maxext[m] = s; minext[m] = s;
    maximalHist[s]++;
    maximalMasks.push(m);
  } else {
    let v = 0; while ((seen >>> v) & 1) v++;
    g[m] = v; maxext[m] = mx; minext[m] = mn;
  }
  gHist[g[m]]++;
  if (g[m] === ((maxext[m] - s) & 1)) parityOk++; else parityBad++;
  if (maxext[m] === minext[m]) extSame++; else extMixed++;
}
console.error(`pass2 grundy done t=${((Date.now() - t0) / 1000).toFixed(1)}s maximal=${maximalMasks.length} g_empty=${g[0]}`);

// ---- Pass 3: guard census over maximal masks ----
function guardCensus(masks) {
  let dichOk = true;
  const cross = {};
  const Ghist = {};
  const tauHist = {};
  const bHist = {};
  const wit = {}; // `rho${tau}` first witness per size
  let blockPts = 0;
  const full = n === 32 ? (-1 >>> 0) : ((1 << n) - 1);
  for (const Sm of masks) {
    const s = popcount(Sm);
    let rho = 0;
    for (let p = 0; p < n; p++) {
      if ((Sm >>> p) & 1) continue;
      const ap = at[p];
      const triples = [];
      for (let i = 0; i < ap.length; i++) {
        const rest = ap[i] ^ (1 << p);
        if ((rest & Sm) === rest) triples.push(rest);
      }
      const b = triples.length;
      if (b === 0) { dichOk = false; continue; } // 極大なら起こらない
      blockPts++;
      let Gm = full;
      for (let i = 0; i < b; i++) Gm &= triples[i];
      const gpop = popcount(Gm);
      if (gpop !== 0 && gpop !== 1 && gpop !== 3) dichOk = false;
      let tau = 0;
      if (Gm !== 0) {
        tau = 1;
      } else {
        let stonesM = 0;
        for (let i = 0; i < b; i++) stonesM |= triples[i];
        const stones = [];
        for (let p2 = 0; p2 < n; p2++) if ((stonesM >>> p2) & 1) stones.push(1 << p2);
        const L = stones.length;
        outer:
        for (let r = 2; r <= Math.min(L, 6); r++) {
          if (r === 2) {
            for (let a = 0; a < L; a++) for (let c = a + 1; c < L; c++) {
              const hm = stones[a] | stones[c];
              let hit = true;
              for (let i = 0; i < b; i++) if (!(hm & triples[i])) { hit = false; break; }
              if (hit) { tau = 2; break outer; }
            }
          } else if (r === 3) {
            for (let a = 0; a < L; a++) for (let c = a + 1; c < L; c++) for (let d = c + 1; d < L; d++) {
              const hm = stones[a] | stones[c] | stones[d];
              let hit = true;
              for (let i = 0; i < b; i++) if (!(hm & triples[i])) { hit = false; break; }
              if (hit) { tau = 3; break outer; }
            }
          } else if (r === 4) {
            for (let a = 0; a < L; a++) for (let c = a + 1; c < L; c++) for (let d = c + 1; d < L; d++) for (let e = d + 1; e < L; e++) {
              const hm = stones[a] | stones[c] | stones[d] | stones[e];
              let hit = true;
              for (let i = 0; i < b; i++) if (!(hm & triples[i])) { hit = false; break; }
              if (hit) { tau = 4; break outer; }
            }
          } else {
            // r = 5, 6: bitmask combination enumeration over stones (rare path)
            const combos = kCombos(L, r);
            for (const cb of combos) {
              let hm = 0;
              for (const idx of cb) hm |= stones[idx];
              let hit = true;
              for (let i = 0; i < b; i++) if (!(hm & triples[i])) { hit = false; break; }
              if (hit) { tau = r; break outer; }
            }
          }
        }
        if (tau === 0) tau = 7; // τ≥7 marker (b>0 かつ全数探索 r≤6 で不見つかり)
      }
      if (tau === 1 && Gm === 0) dichOk = false;
      if (tau > 1 && Gm !== 0) dichOk = false;
      Ghist[gpop] = (Ghist[gpop] || 0) + 1;
      tauHist[tau] = (tauHist[tau] || 0) + 1;
      bHist[b] = (bHist[b] || 0) + 1;
      if (tau > rho) rho = tau;
      const wk = 'rho' + tau;
      if (tau >= 2) {
        if (!wit[wk]) wit[wk] = {};
        if (!wit[wk]['size' + s]) {
          wit[wk]['size' + s] = { S: maskToPoints(Sm), p: idxToPoint(p), b, G: maskToPoints(Gm) };
        }
      }
    }
    const key = s + ',' + rho;
    cross[key] = (cross[key] || 0) + 1;
  }
  return { maximal_sets: masks.length, block_points: blockPts,
    size_x_rho: cross, G_hist: Ghist, tau_hist: tauHist, b_hist: bHist,
    dichotomy_pass: dichOk, witnesses: wit };
}
function kCombos(L, r) {
  const res = [];
  const cur = [];
  (function rec(start, left) {
    if (left === 0) { res.push(cur.slice()); return; }
    for (let i = start; i <= L - left; i++) { cur.push(i); rec(i + 1, left - 1); cur.pop(); }
  })(0, r);
  return res;
}
const [A, B, C] = q.box;
function idxToPoint(i) { const x = Math.floor(i / (B * C)); const rem = i % (B * C); return [x, Math.floor(rem / C), rem % C]; }
function maskToPoints(m) { const r = []; for (let i = 0; i < n; i++) if ((m >>> i) & 1) r.push(idxToPoint(i)); return r; }

const guard = guardCensus(maximalMasks);
console.error(`pass3 guard done t=${((Date.now() - t0) / 1000).toFixed(1)}s block_points=${guard.block_points}`);

// ---- assemble output ----
const maximalSizes = {};
for (let s = 0; s <= n; s++) if (maximalHist[s] > 0) maximalSizes[s] = maximalHist[s];
const gHistO = {};
for (let v = 0; v <= n; v++) if (gHist[v] > 0) gHistO[v] = gHist[v];
const sizes = Object.keys(maximalSizes).map(Number);
const out = {
  box: q.box, points: n, forbidden_quads: q.forbidden_quads,
  safe_positions: safeCount,
  maximal_sizes: maximalSizes,
  s: Math.min(...sizes), capacity: Math.max(...sizes),
  g_empty: g[0], g_hist: gHistO, max_g: Math.max(...Object.keys(gHistO).map(Number)),
  parity_formula_g_equals_maxext_parity: { ok: parityOk, bad: parityBad },
  extension_uniqueness: { all_ext_same_size: extSame, mixed_ext_sizes: extMixed },
  guard,
  runtime_s: +((Date.now() - t0) / 1000).toFixed(1),
};
console.log(JSON.stringify(out));
