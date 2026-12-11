// e19 deltas vs e15_block_flat.js (pin fc195572..., R6a): exactly two, both
// probe-validated or additive-undefined-guarded:
//   (E19a) e15JudgeAlgebra short-circuits events=0 cycles (byte-identical S1,
//           e19-probe-s1-{base,shortcircuit}.log pair, 2026-12-11T03:02Z);
//   (E19b) e15CPat takes the cyc.CPpi map path when present (e19 re-walk cycles;
//           undefined for all e15WalkCycleMatch cycles so S1/e17 output is unchanged).
// ============================================================================
// e15_block.js — out-of-scope CF 判定機（BigInt 共有周期代数）
// e13CF の歩行部分を BigInt 化し、周期 1 回の歩行を全クラスで共有する。
//   phase A/B1: クラス毎 BigInt 歩行（μ≤2 を実測済み、≤66+cap steps）
//   cycle walk: 入力状態ごとに 1 回だけ BigInt で λ 歩行。イベント (j,σ)・
//               T（全周期積）・stride prefix積 CP と状態スナップショットを記録。
//   per class:  v = CP_j · T^{k+wrap} · CP_π^{-1} · v_r（mod ℓ）で原始性、
//               発火 (j,σ,k) ± parity で hit。e13CF の λ≤256 直接歩行も BigInt 化して維持。
//   メモリ設計（amendment）: a-sequence 全列保持 (aMod=Int32Array(λ)×np) は
//               多周期大 λ 分岐（neg(252601,127513): 6周期・np=5・λ=15.6M で
//               ~1.5GB）で cgroup OOM するため廃止。strideCP[t][k]=CP_{k·1024}
//               と整列した snapP/snapQ[k]（位置 k·1024 の CF 状態、index 0 =
//               入口状態の初期 push）から、e15CPat が末尾 ≤1023 歩を BigInt
//               再歩行で復元する。メモリ O(λ/1024)。
// ============================================================================
const E15_NUMMAX = 9007199254740992n; // 2^53（スコープ判定は e12/e13 と同じ）
const E15_CYCLES = 2;
const E15_STRIDE = 1024;
const E15_MU_CAP = 400000000;
const E15_DIRECT_LAM = 256;          // λ≤この値は e13CF 準拠の直接歩行
const E15_CONSTR_CAP = 25000;        // e13 の E13_SWEEP_CONSTR_CAP と同じ

function e15FloorDiv(a, b) { const q = a / b, r = a % b; return (r !== 0n && ((a < 0n) !== (b < 0n))) ? q - 1n : q; }

// 行列積 mod ℓ（行優先 [t0 t1; t2 t3]、ベクトル (A,B) 列）
function e15MatVec(t, uA, uB, l) { return [ (t[0]*uA + t[1]*uB) % l, (t[2]*uA + t[3]*uB) % l ]; }
function e15MatMul(x, y, l) { return [ (x[0]*y[0]+x[1]*y[2])%l, (x[0]*y[1]+x[1]*y[3])%l, (x[2]*y[0]+x[3]*y[2])%l, (x[2]*y[1]+x[3]*y[3])%l ]; }
function e15MatInv(t, l) { // det = ±1（ステップ行列 A(a) の det = −1 の積）
  const det = ((t[0]*t[3] - t[1]*t[2]) % l + l) % l;
  let invDet;
  if (det === 1) invDet = 1; else if (det === l-1) invDet = l-1; else { check(false, 'e15: det not ±1 mod l'); invDet = 1; }
  return [ (t[3]*invDet)%l, ((l-t[1])*invDet)%l, ((l-t[2])*invDet)%l, (t[0]*invDet)%l ];
}

// ---- 1 クラス分: phase A + B1（BigInt、e13CF 準拠の hit 検出つき）----
function e15WalkToReduced(D, N, z, prims, qmA, qmB) {
  const s = isqrtB(D);
  const np = prims.length;
  let Pb = -z, Qb = N, iA = 0, swIdx = -1;
  let hits = 0, primHits = 0, firstHit = -1, firstPrimHit = -1;
  for (let t = 0; t < np; t++) { qmA[t] = 0; qmB[t] = 1 % prims[t]; }
  while (iA < 64) {
    if (Qb > 0n && Qb <= 2n * s + 2n && (Pb < 0n ? -Pb : Pb) <= 4n * s + 2n) { swIdx = iA; break; }
    const a = Qb > 0n ? e15FloorDiv(Pb + s, Qb) : -e15FloorDiv(Pb + s, -Qb) - 1n;
    for (let t = 0; t < np; t++) {
      const l = prims[t], lB = BigInt(l);
      const am = Number(((a % lB) + lB) % lB);
      const qn = (am * qmA[t] + qmB[t]) % l;
      qmB[t] = qmA[t]; qmA[t] = qn;
    }
    const Pn = a * Qb - Pb; const Qn = (D - Pn * Pn) / Qb; Pb = Pn; Qb = Qn; iA++;
    if (Qb === (iA % 2 === 0 ? 1n : -1n)) {
      hits++; if (firstHit < 0) firstHit = iA - 1;
      let prim = true;
      for (let t = 0; t < np; t++) if (qmA[t] === 0) { prim = false; break; }
      if (prim) { primHits++; if (firstPrimHit < 0) firstPrimHit = iA - 1; }
    }
  }
  if (swIdx < 0) return { unresolved: true, reason: 'switch' };
  const redHi = 2n * s + 1n;
  let hp = Pb, hq = Qb, hare = swIdx, mu = 0;
  const isRed = () => hq >= 1n && hq <= redHi && hp + hq >= s + 1n && hp <= s && hp + s >= hq;
  if (!isRed()) {
    for (;;) {
      const a = hq > 0n ? e15FloorDiv(hp + s, hq) : -e15FloorDiv(hp + s, -hq) - 1n;
      for (let t = 0; t < np; t++) {
        const l = prims[t], lB = BigInt(l);
        const am = Number(((a % lB) + lB) % lB);
        const qn = (am * qmA[t] + qmB[t]) % l;
        qmB[t] = qmA[t]; qmA[t] = qn;
      }
      const Pn = a * hq - hp; const Qn = (D - Pn * Pn) / hq; hp = Pn; hq = Qn; hare++; mu++;
      if (hq === (hare % 2 === 0 ? 1n : -1n)) {
        hits++; if (firstHit < 0) firstHit = hare - 1;
        let prim = true;
        for (let t = 0; t < np; t++) if (qmA[t] === 0) { prim = false; break; }
        if (prim) { primHits++; if (firstPrimHit < 0) firstPrimHit = hare - 1; }
      }
      if (isRed()) break;
      if (mu > E15_MU_CAP) return { unresolved: true, reason: 'redwalk' };
    }
  }
  return { unresolved: false, swIdx, mu, r: hare, hp, hq, hits, primHits, firstHit, firstPrimHit };
}

// CP_π を stride キャッシュ + 状態スナップショットから構築（π > 0）
// strideCP[t][k] = CP_{k·1024} と整列した snapP/snapQ[k] = 位置 k·1024 の CF 状態
// （index 0 = 入口状態の初期 push）から末尾 ≤1023 歩を BigInt 再歩行で復元する。
// （旧実装の aMod=Int32Array(λ) 全列保持は多周期大 λ で OOM するため廃止）
function e15CPat(cyc, t, pi) {
  // (E19b) e19 re-walk path: cyc.CPpi is a Map from matched pi to the flat
  // np*4 residues of CP_pi, precomputed by the e19 driver's single targeted
  // re-walk of the closed eventful cycle. Replaces the stride reconstruction
  // entirely (strideCP/snapP/snapQ are null for e19 cycles). e15CPat is only
  // called with pi > 0 and the map holds every matched pi > 0 of the cycle.
  if (cyc.CPpi !== undefined && cyc.CPpi !== null) {
    const flat0 = cyc.CPpi.get(pi);
    return [flat0[t * 4], flat0[t * 4 + 1], flat0[t * 4 + 2], flat0[t * 4 + 3]];
  }
  const l = cyc.primList[t];
  const lB = BigInt(l);
  const base = Math.floor(pi / E15_STRIDE);
  const s4 = base * 4, scFlat = cyc.strideCP[t];
  let m = [scFlat[s4], scFlat[s4 + 1], scFlat[s4 + 2], scFlat[s4 + 3]];
  let hp = BigInt(cyc.snapP[base]), hq = BigInt(cyc.snapQ[base]);
  const s = cyc.snapS, D = cyc.snapD;
  for (let j = base * E15_STRIDE; j < pi; j++) {
    const a = hq > 0n ? e15FloorDiv(hp + s, hq) : -e15FloorDiv(hp + s, -hq) - 1n;
    const am = Number(((a % lB) + lB) % lB);
    m = e15MatMul([am, 1, 1, 0], m, l);
    const Pn = a * hq - hp; const Qn = (D - Pn * Pn) / hq; hp = Pn; hq = Qn;
  }
  return m;
}

// ---- 代数パス（λ > E15_DIRECT_LAM）: 1 クラス分の窓判定 ----
// clsIdx: クラスの prims の union 内 index。v = CP_j · T^{k+wrap} · CP_π^{-1} · v_r（mod ℓ）
function e15JudgeAlgebra(cyc, pi, r, clsIdx, vA, vB, hitsIn, primIn, fhIn, fphIn) {
  // PROBE(e19-design short-circuit): for events=0 cycles, skip ALL stride/CP work and return
  // exactly what the event loop below would produce with zero events (hits unchanged from
  // phase A, window = r + 2*lam + 128). Byte-identical S1 vs the base bundle proves the
  // e19 interleaved design's free-judgment path for events=0 cycles.
  if (cyc.events !== undefined && cyc.events.length === 0) {
    const lam0 = cyc.lam;
    const win0 = r + E15_CYCLES * lam0 + 128;
    return { unresolved: false, principal: hitsIn > 0, hits: hitsIn, primHits: primIn, firstHit: fhIn, firstPrimHit: fphIn, lam: lam0, mu: undefined, swIdx: undefined, window: win0 };
  }
  const lam = cyc.lam;
  const window = r + E15_CYCLES * lam + 128;
  let hits = hitsIn, primHits = primIn, firstHit = fhIn, firstPrimHit = fphIn;
  const n = clsIdx.length;
  const primList = cyc.primList;
  const w = new Array(n);
  for (let e2 = 0; e2 < n; e2++) {
    const t = clsIdx[e2], l = primList[t];
    const cpPi = pi === 0 ? [1, 0, 0, 1] : e15CPat(cyc, t, pi);
    const inv = e15MatInv(cpPi, l);
    w[e2] = e15MatVec(inv, vA[e2], vB[e2], l);
  }
  let ops = 0;
  for (let e = 0; e < cyc.events.length; e++) {
    const j = cyc.events[e].j, sg = cyc.events[e].sigma;
    const wrap = j < pi ? 1 : 0;
    const d = j === pi ? lam : ((j - pi + lam) % lam);
    const absB2 = r + d;
    const k0 = j === pi ? 1 : 0;
    const u = new Array(n);
    for (let e2 = 0; e2 < n; e2++) {
      const t = clsIdx[e2], l = primList[t];
      let ua = w[e2][0], ub = w[e2][1];
      for (let k = 0; k < k0 + wrap; k++) { const nv = e15MatVec(cyc.T[t], ua, ub, l); ua = nv[0]; ub = nv[1]; ops++; }
      u[e2] = [ua, ub];
    }
    if (sg === (absB2 % 2 === 0 ? 1 : -1)) {
      hits++; if (firstHit < 0 || absB2 - 1 < firstHit) firstHit = absB2 - 1;
      let prim = true;
      for (let e2 = 0; e2 < n; e2++) {
        const t = clsIdx[e2], l = primList[t], cpj = cyc.CPev[t][e];
        if ((cpj[0]*u[e2][0] + cpj[1]*u[e2][1]) % l === 0) { prim = false; break; }
      }
      if (prim) { primHits++; if (firstPrimHit < 0 || absB2 - 1 < firstPrimHit) firstPrimHit = absB2 - 1; }
    }
    let idx = absB2 + lam;
    while (idx <= window) {
      for (let e2 = 0; e2 < n; e2++) { const t = clsIdx[e2], l = primList[t]; const nv = e15MatVec(cyc.T[t], u[e2][0], u[e2][1], l); u[e2] = [nv[0], nv[1]]; ops++; }
      if (sg === (idx % 2 === 0 ? 1 : -1)) {
        hits++; if (firstHit < 0 || idx - 1 < firstHit) firstHit = idx - 1;
        let prim = true;
        for (let e2 = 0; e2 < n; e2++) {
          const t = clsIdx[e2], l = primList[t], cpj = cyc.CPev[t][e];
          if ((cpj[0]*u[e2][0] + cpj[1]*u[e2][1]) % l === 0) { prim = false; break; }
        }
        if (prim) { primHits++; if (firstPrimHit < 0 || idx - 1 < firstPrimHit) firstPrimHit = idx - 1; }
      }
      idx += lam;
      if (ops > 10000000) return { unresolved: true, reason: 'algcap' };
    }
  }
  return { unresolved: false, principal: hits > 0, hits, primHits, firstHit, firstPrimHit, lam, mu: undefined, swIdx: undefined, window };
}

// ---- 直接パス（λ ≤ E15_DIRECT_LAM）: e13CF 準拠の B2+窓歩行（BigInt）----
function e15JudgeDirect(D, prims, hp0, hq0, r, qmA, qmB, swIdx, mu, hitsIn, primIn, fhIn, fphIn) {
  const s = isqrtB(D);
  const np = prims.length;
  let hp = hp0, hq = hq0, hare = r, steps = 0;
  let hits = hitsIn, primHits = primIn, firstHit = fhIn, firstPrimHit = fphIn;
  const Pr = hp0, Qr = hq0;
  const evP = [], evS = [];
  if (hq === 1n || hq === -1n) { evP.push(r); evS.push(Number(hq)); }
  let lam = 0;
  for (;;) {
    const a = hq > 0n ? e15FloorDiv(hp + s, hq) : -e15FloorDiv(hp + s, -hq) - 1n;
    for (let t = 0; t < np; t++) {
      const l = prims[t], lB = BigInt(l);
      const am = Number(((a % lB) + lB) % lB);
      const qn = (am * qmA[t] + qmB[t]) % l;
      qmB[t] = qmA[t]; qmA[t] = qn;
    }
    const Pn = a * hq - hp; const Qn = (D - Pn * Pn) / hq; hp = Pn; hq = Qn; hare++; steps++;
    if (hq === (hare % 2 === 0 ? 1n : -1n)) {
      hits++; if (firstHit < 0) firstHit = hare - 1;
      let prim = true;
      for (let t = 0; t < np; t++) if (qmA[t] === 0) { prim = false; break; }
      if (prim) { primHits++; if (firstPrimHit < 0) firstPrimHit = hare - 1; }
    }
    if (hp === Pr && hq === Qr) { lam = hare - r; break; }
    if (hq === 1n || hq === -1n) { evP.push(hare); evS.push(Number(hq)); }
    if (steps > E15_MU_CAP) return { unresolved: true, reason: 'cycle' };
  }
  const window = r + E15_CYCLES * lam + 128;
  // 窓まで直接歩行（e13CF の λ≤256 パスと同一範囲）
  while (hare < window) {
    const a = hq > 0n ? e15FloorDiv(hp + s, hq) : -e15FloorDiv(hp + s, -hq) - 1n;
    for (let t = 0; t < np; t++) {
      const l = prims[t], lB = BigInt(l);
      const am = Number(((a % lB) + lB) % lB);
      const qn = (am * qmA[t] + qmB[t]) % l;
      qmB[t] = qmA[t]; qmA[t] = qn;
    }
    const Pn = a * hq - hp; const Qn = (D - Pn * Pn) / hq; hp = Pn; hq = Qn; hare++; steps++;
    if (hq === (hare % 2 === 0 ? 1n : -1n)) {
      hits++; if (firstHit < 0) firstHit = hare - 1;
      let prim = true;
      for (let t = 0; t < np; t++) if (qmA[t] === 0) { prim = false; break; }
      if (prim) { primHits++; if (firstPrimHit < 0) firstPrimHit = hare - 1; }
    }
    if (steps > E15_MU_CAP) return { unresolved: true, reason: 'window' };
  }
  return { unresolved: false, principal: hits > 0, hits, primHits, firstHit, firstPrimHit, lam, mu, swIdx, window, evP, evS };
}

// ---- 構成（純 BigInt、e13ConstructAt の out-of-scope 対応版）----
function e15ConstructAt(D, N, z, iTarget, swIdx) {
  const s = isqrtB(D);
  let P = -z, Q = N;
  let pm2 = 0n, pm1 = 1n, qm2 = 1n, qm1 = 0n;
  let i = 0;
  for (; i < swIdx && i <= iTarget; i++) {
    const a = Q > 0n ? e15FloorDiv(P + s, Q) : -e15FloorDiv(P + s, -Q) - 1n;
    const p = a * pm1 + pm2, q = a * qm1 + qm2;
    pm2 = pm1; pm1 = p; qm2 = qm1; qm1 = q;
    const Pn = a * Q - P; const Qn = (D - Pn * Pn) / Q; P = Pn; Q = Qn;
  }
  for (; i <= iTarget; i++) {
    const a = Q > 0n ? e15FloorDiv(P + s, Q) : -e15FloorDiv(P + s, -Q) - 1n;
    const p = a * pm1 + pm2, q = a * qm1 + qm2;
    pm2 = pm1; pm1 = p; qm2 = qm1; qm1 = q;
    const Pn = a * Q - P; const Qn = (D - Pn * Pn) / Q; P = Pn; Q = Qn;
  }
  return { alpha: N * pm1 + z * qm1, gamma: qm1 };
}
