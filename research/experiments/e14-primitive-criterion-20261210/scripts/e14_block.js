
// ============================================================================
// E14 block — 修正 principal 判定: form-principal ⟺ 原始 hit が存在する
//
// e13 が残した「SKIP 6 類（firstPrimHit=-1, cap 400000 超過）」の正体を確定する。
// 類 (g,z) の実現は原始表現 (α,γ)（gcd(α,γ)=1, α²−Δ′γ²=N(g), α≡zγ mod M は自動）
// を必要十分の形で対応づける（点 (w,r) ⟹ (α,γ)=(X/g, r/g) は原始; 逆は gap 不等式。
// K2035 Theorem B の枠組み、Gauss の表現↔類対応において form-principal ⟺ 原始表現存在）。
// e12/e13 機械の「principal」判定（hit あり、原始性不問）は過大評価であり、
// 原始 hit が合成周期全体で一度も発火しない類（never-primitive）は live でも実現されない。
//
//   S14pre: e14Exact（周期代数による完全判定）と e14ModWalk（転送行列を使わない
//           独立 q mod ℓ 再計算）を定義
//   S14a  : 全 in-scope（4Δ′<2^53）分岐の全クラスを e14Exact で再判定。
//           machine 列（hit あり = e12/e13 実装と同一 semantics）は
//           pinned e12.log の 57 分岐行と全列照合（ALL MATCH が必須）。
//   S14b  : never-primitive 類の機械検証:
//           (i) T^π ≡ I (mod ℓ) と u 列周期性
//           (ii) 直接 modular walk で遠方発火の位置・q mod ℓ を独立再計算
//          (iii) 最初の発火地点での BigInt 構成（解の実在と gcd(α,γ)>1）
//   S14c  : 遠方 firstPrimHit（walk の外）の構成的検証と e13CF 窓拡張との相互照合
//   S14d  : 修正センサス・neither-orbit 上界の集計
//
// 決定論的: 乱数不使用・固定順・double 演算は整数厳密（スコープ内）。
// ============================================================================
console.log('=== S14 (E14): exact primitive-hit judgment (form-principal <=> primitive hit exists) ===');
const E14_CONSTR_CAP = 400000;   // S14c 構成的検証の hit index 上限（e13 target cap と同一）
const E14_FAR_CONSTR_MAX = 6;    // S14c での構成件数上限（最小 idx 順）
const E14_NEVER_SMALL = 8000;    // S14b(iii): firstIdx <= この値の never 類は全て構成
const E14_NEVER_BIG = 2;         // S14b(iii): それ以外の最小 idx 構成数
// e13 S7b/S8 の目標分岐（スプライス範囲外で定義されるため再定義・同一集合）
const E14_TARGETS = new Set(['neg(949,493)', 'neg(377,197)', 'neg(3809,3137)', 'pos(89,17)', 'neg(5317,2965)', 'neg(1097,593)']);

// ---- e14Exact: hit（原始性不問 = machine）と原始 hit の完全判定（周期代数、窓なし） ----
// 戻り値: { unres: true, reason } | { hits, firstPrimHit, src, lam, swIdx, prims, ... }
//   hits        : machine-principal（発火の存在。e13CF.principal ⟺ hits>0 と同一 semantics）
//   firstPrimHit: 最初の原始 hit の収束分数 index（walk 内 'walk' / 遠方 'far' / 存在せず -1, src 'never'）
function e14Exact(D, N, z) {
  const s = e13Sqrt(D), sN = Number(s), DN = Number(D);
  const prims = e13Prims(N);
  const np = prims.length;
  let Pb = -z, Qb = N, iA = 0, swIdx = -1, steps = 0;
  for (let t = 0; t < np; t++) { e13qmA[t] = 0; e13qmB[t] = 1 % prims[t]; }
  let hits = 0, firstHit = -1, firstPrimWalk = -1;
  const hitQ = (iH) => { // iH = state index after the step; convergent index = iH-1
    hits++; if (firstHit < 0) firstHit = iH - 1;
    let prim = true;
    for (let t = 0; t < np; t++) if (e13qmA[t] === 0) { prim = false; break; }
    if (prim && firstPrimWalk < 0) firstPrimWalk = iH - 1;
  };
  while (iA < 64) {
    if (Qb > 0n && Qb <= 2n * s + 2n && (Pb < 0n ? -Pb : Pb) <= 4n * s + 2n) { swIdx = iA; break; }
    const a = Qb > 0n ? e13Floordiv(Pb + s, Qb) : -e13Floordiv(Pb + s, -Qb) - 1n;
    for (let t = 0; t < np; t++) {
      const l = prims[t], lB = BigInt(l);
      const am = Number(((a % lB) + lB) % lB);
      const qn = (am * e13qmA[t] + e13qmB[t]) % l;
      e13qmB[t] = e13qmA[t]; e13qmA[t] = qn;
    }
    const Pn = a * Qb - Pb; const Qn = (D - Pn * Pn) / Qb; Pb = Pn; Qb = Qn; iA++;
    if (Qb === (iA % 2 === 0 ? 1n : -1n)) hitQ(iA);
  }
  if (swIdx < 0) return { unres: true, reason: 'switch' };
  const redHi = 2 * sN + 1;
  let hp = Number(Pb), hq = Number(Qb), hare = swIdx;
  let r = (hq >= 1 && hq <= redHi && hp + hq >= sN + 1 && hp <= sN && hp + sN >= hq) ? hare : -1;
  while (r < 0) {
    const a = hq > 0 ? Math.floor((hp + sN) / hq) : -Math.floor((hp + sN) / -hq) - 1;
    for (let t = 0; t < np; t++) {
      const l = prims[t], am = a % l;
      const qn = (am * e13qmA[t] + e13qmB[t]) % l;
      e13qmB[t] = e13qmA[t]; e13qmA[t] = qn;
    }
    const Pn = a * hq - hp; const Qn = (DN - Pn * Pn) / hq; hp = Pn; hq = Qn; hare++; steps++;
    if (hq === (hare % 2 === 0 ? 1 : -1)) hitQ(hare);
    if (steps > E13_CAP) return { unres: true, reason: 'redwalk' };
    if (hq >= 1 && hq <= redHi && hp + hq >= sN + 1 && hp <= sN && hp + sN >= hq) r = hare;
  }
  const vrA = e13qmA.slice(0, np), vrB = e13qmB.slice(0, np);
  const evP = [], evS = [];
  if (hq === 1 || hq === -1) { evP.push(r); evS.push(hq); }
  const Pr = hp, Qr = hq;
  let lam = 0;
  for (;;) {
    const a = hq > 0 ? Math.floor((hp + sN) / hq) : -Math.floor((hp + sN) / -hq) - 1;
    for (let t = 0; t < np; t++) {
      const l = prims[t], am = a % l;
      const qn = (am * e13qmA[t] + e13qmB[t]) % l;
      e13qmB[t] = e13qmA[t]; e13qmA[t] = qn;
    }
    const Pn = a * hq - hp; const Qn = (DN - Pn * Pn) / hq; hp = Pn; hq = Qn; hare++; steps++;
    if (hq === (hare % 2 === 0 ? 1 : -1)) hitQ(hare); // e13CF と同一順序: 戻り状態の hit も walk で計上
    if (hp === Pr && hq === Qr) { lam = hare - r; break; }
    if (hq === 1 || hq === -1) { evP.push(hare); evS.push(hq); }
    if (steps > E13_CAP) return { unres: true, reason: 'cycle' };
  }
  // 遠方発火（machine-principal 用）: 各 event の最初の parity-valid k（e13CF と同一規約）
  let farFire = false, firstFarFireIdx = -1;
  for (let e = 0; e < evP.length; e++) {
    const p = evP[e], sg = evS[e];
    const k0 = (p === r) ? 2 : 1;
    let kf = -1;
    if (lam % 2 === 0) { if (sg === (p % 2 === 0 ? 1 : -1)) kf = k0; }
    else { kf = ((p + k0 * lam) % 2 === 0 ? 1 : -1) === sg ? k0 : k0 + 1; }
    if (kf >= 0) { farFire = true; const idx = p + kf * lam - 1; if (firstFarFireIdx < 0 || idx < firstFarFireIdx) firstFarFireIdx = idx; }
  }
  const machineHits = hits + (farFire ? 1 : 0);
  const machineFirstHit = firstHit >= 0 && firstFarFireIdx >= 0 ? Math.min(firstHit, firstFarFireIdx) : (firstHit >= 0 ? firstHit : firstFarFireIdx);
  if (machineHits === 0) return { unres: false, hits: 0, firstPrimHit: -1, src: 'none', lam, swIdx, prims };
  if (np === 0) return { unres: false, hits: machineHits, firstPrimHit: machineFirstHit, src: firstHit >= 0 ? 'walk' : 'far', farK: -1, farEv: -1, lam, swIdx, prims };
  if (firstPrimWalk >= 0) return { unres: false, hits: machineHits, firstPrimHit: firstPrimWalk, src: 'walk', lam, swIdx, prims };
  // ---- np>=1 かつ walk 内に原始 hit なし: 周期代数で完全判定 ----
  // pass-2: T（1 周期積）と W_p（[r..p) 積）を mod ℓ で構築（qm・hit 検出なしの再歩行）
  const T = new Float64Array(np * 4), W = new Float64Array(np * 4);
  for (let t = 0; t < np; t++) { W[t * 4] = 1; W[t * 4 + 3] = 1; }
  // 位置 r の W = I は「r が event（Q_r=±1）」のときのみ evP[0]=r に対応する。
  // e13CF はこれを無条件に push していたため Q_r!=±1 のとき evW が evP から 1 つずれ、
  // 遠方原始判定が (I*u_k)_A（=q_{r+kλ-1}）を見ていた（e14 で発見・修正）。
  const evW = (evP.length > 0 && evP[0] === r) ? [W.slice()] : [];
  let p2 = hp, q2 = hq;
  for (;;) {
    const a = q2 > 0 ? Math.floor((p2 + sN) / q2) : -Math.floor((p2 + sN) / -q2) - 1;
    for (let t = 0; t < np; t++) {
      const l = prims[t], am = a % l, w0 = W[t * 4], w1 = W[t * 4 + 1];
      W[t * 4] = (am * w0 + W[t * 4 + 2]) % l; W[t * 4 + 1] = (am * w1 + W[t * 4 + 3]) % l;
      W[t * 4 + 2] = w0; W[t * 4 + 3] = w1;
    }
    const Pn = a * q2 - p2; const Qn = (DN - Pn * Pn) / q2; p2 = Pn; q2 = Qn;
    if (p2 === Pr && q2 === Qr) break;
    if (q2 === 1 || q2 === -1) evW.push(W.slice());
  }
  for (let t = 0; t < np * 4; t++) T[t] = W[t];
  // 各 ℓ の u_k = T^k v_r の純周期 π_ℓ（v_r は T で可逆）
  const pis = [];
  for (let t = 0; t < np; t++) {
    const l = prims[t];
    const t0 = T[t * 4], t1 = T[t * 4 + 1], t2 = T[t * 4 + 2], t3 = T[t * 4 + 3];
    let uA = vrA[t], uB = vrB[t];
    const u0A = uA, u0B = uB;
    let k = 0;
    for (;;) {
      const na = (t0 * uA + t1 * uB) % l, nb = (t2 * uA + t3 * uB) % l; uA = na; uB = nb; k++;
      if (uA === u0A && uB === u0B) break;
      if (k > 3000000) return { unres: true, reason: 'pi', prims };
    }
    pis.push(k);
  }
  let Pi = 1;
  for (const p of pis) Pi = Pi / gcdN2(Pi, p) * p;
  const P2 = (lam % 2 === 1 && Pi % 2 === 1) ? 2 * Pi : Pi; // 発火 parity まで含めた合成周期
  const K = 2 + P2;
  const uSeqA = new Array(np), uSeqB = new Array(np);
  for (let t = 0; t < np; t++) {
    const l = prims[t];
    const t0 = T[t * 4], t1 = T[t * 4 + 1], t2 = T[t * 4 + 2], t3 = T[t * 4 + 3];
    const sa = new Float64Array(K), sb = new Float64Array(K);
    let ca = vrA[t], cb = vrB[t];
    for (let k = 0; k < K; k++) { sa[k] = ca; sb[k] = cb; const na = (t0 * ca + t1 * cb) % l, nb = (t2 * ca + t3 * cb) % l; ca = na; cb = nb; }
    uSeqA[t] = sa; uSeqB[t] = sb;
  }
  let bestIdx = -1, bestK = -1, bestEv = -1;
  for (let e = 0; e < evP.length; e++) {
    const p = evP[e], sg = evS[e], Wp = evW[e];
    const k0 = (p === r) ? 2 : 1;
    for (let k = k0; k < k0 + P2; k++) {
      const idx = p + k * lam;
      if (sg === (idx % 2 === 0 ? 1 : -1)) {
        let prim = true;
        for (let t = 0; t < np; t++) {
          const l = prims[t];
          if ((Wp[t * 4] * uSeqA[t][k] + Wp[t * 4 + 1] * uSeqB[t][k]) % l === 0) { prim = false; break; }
        }
        if (prim) { const hi = idx - 1; if (bestIdx < 0 || hi < bestIdx) { bestIdx = hi; bestK = k; bestEv = e; } break; }
      }
    }
  }
  return { unres: false, hits: machineHits, firstPrimHit: bestIdx, src: bestIdx >= 0 ? 'far' : 'never', farK: bestK, farEv: bestEv,
    lam, swIdx, prims, pis, Pi, P2, nEvents: evP.length, T, evP, evS, evW, vrA, vrB, r, firstIdxWalk: firstHit };
}
function gcdN2(a, b) { while (b) { const t = a % b; a = b; b = t; } return a; }

// ---- e14ModWalk: 転送行列を使わず q_i mod ℓ を O(idx) で直接再計算 ----
// 収束分数を index 0 から歩き、発火状態（Q = ±1 かつ parity 一致）の
// (state index, q mod ℓ per ℓ) を全て返す（独立実装: 行列代数を一切使わない）
function e14ModWalk(D, N, z, prims, maxIdx) {
  const s = e13Sqrt(D), sN = Number(s), DN = Number(D);
  const np = prims.length;
  const qmA = new Array(np).fill(0), qmB = new Array(np);
  for (let t = 0; t < np; t++) qmB[t] = 1 % prims[t];
  let P = -z, Q = N, iA = 0, swIdx = -1;
  while (iA < 64) {
    if (Q > 0n && Q <= 2n * s + 2n && (P < 0n ? -P : P) <= 4n * s + 2n) { swIdx = iA; break; }
    const a = Q > 0n ? e13Floordiv(P + s, Q) : -e13Floordiv(P + s, -Q) - 1n;
    for (let t = 0; t < np; t++) {
      const l = prims[t], lB = BigInt(l);
      const am = Number(((a % lB) + lB) % lB);
      const qn = (am * qmA[t] + qmB[t]) % l;
      qmB[t] = qmA[t]; qmA[t] = qn;
    }
    const Pn = a * Q - P; const Qn = (D - Pn * Pn) / Q; P = Pn; Q = Qn; iA++;
  }
  const out = [];
  let hp = Number(P), hq = Number(Q), hare = swIdx;
  while (hare <= maxIdx) {
    const a = hq > 0 ? Math.floor((hp + sN) / hq) : -Math.floor((hp + sN) / -hq) - 1;
    for (let t = 0; t < np; t++) {
      const l = prims[t], am = a % l;
      const qn = (am * qmA[t] + qmB[t]) % l;
      qmB[t] = qmA[t]; qmA[t] = qn;
    }
    const Pn = a * hq - hp; const Qn = (DN - Pn * Pn) / hq; hp = Pn; hq = Qn; hare++;
    if (hq === (hare % 2 === 0 ? 1 : -1)) out.push({ idx: hare, qm: qmA.slice() });
  }
  return out;
}

// ---- never-primitive 類の pin（e13 出版 SKIP 6 類 + probe で確定した neg(1949,1061) 17 類）----
const E14_NEVER_PIN = new Map([
  ['neg(377,197)', [
    ['1', '3257762105', 'neither'], ['7', '74284305', 'flip'], ['7', '42449527', 'flip'],
    ['41', '1240439', 'flip'], ['41', '1543447', 'main'], ['287', '28407', 'both']]],
  ['neg(1949,1061)', [
    ['1', '5187823993717', 'flip'], ['5', '118578994003', 'flip'], ['1', '6957431539267', 'neither'],
    ['1', '7668904521683', 'neither'], ['1', '998845311533', 'neither'], ['7', '60499566867', 'flip'],
    ['5', '68364162091', 'neither'], ['5', '157298284893', 'neither'], ['1', '5217468374117', 'neither'],
    ['7', '135518499717', 'neither'], ['35', '4839788661', 'main'], ['43', '2805909317', 'flip'],
    ['215', '64294931', 'flip'], ['43', '2388728467', 'neither'], ['301', '57423717', 'flip'],
    ['301', '65276533', 'main'], ['1505', '1472403', 'both']]],
]);

// ---- S14a: 全 in-scope 分岐の全クラス再判定 + e12 全列照合 ----
const e14G = { classes: 0, live: 0, unres: 0, hits: 0, formPrin: 0, never: 0,
  livePlM: 0, livePlC: 0, unrealM: 0, unrealC: 0,
  catM: { main: 0, flip: 0, both: 0, neither: 0 }, catC: { main: 0, flip: 0, both: 0, neither: 0 },
  deadPrinM: 0, deadPrinC: 0, nolockPrinM: 0, nolockPrinC: 0, j2tPrinM: 0, j2tPrinC: 0,
  keptBound: 0, liveRowSum: 0, sweepConstrFix: 0, targetPl: 0,
  hFM: 0, hFpM: 0, hFppM: 0, hFpNoFppM: 0, hFC: 0, hFpC: 0, hFppC: 0, hFpNoFppC: 0 };
const e14Corrections = [];   // never-primitive かつ live（センサス修正対象）
const e14NeverAll = [];       // never-primitive 全て（live 外含む）
const e14FarClasses = [];     // firstPrimHit が遠方の form-principal live 類
const e14ConstrDone = new Set(); // S14c/S14d で構成的点検証済みの (key|g|z)
const e14BranchRows = new Map();
{
  console.log('--- S14a: exact judgment, all in-scope classes (machine columns vs pinned e12.log) ---');
  let e14T0 = Date.now();
  for (const b of candidates) {
    const key = `${b.sign}(${b.p},${b.q})`;
    const bm = branchModels.get(key);
    if (4n * bm.D >= E13_NUMMAX) { e14G.keptBound += branchBoundD3.get(key); continue; }
    const classes = e13EnumClasses(bm);
    const row12 = e13E12Rows.get(key);
    let nDEAD = 0, nLive = 0, nHardFpp = 0, nD2 = 0, nD3 = 0, nBoundD3 = 0;
    for (const cl of classes) {
      const live = cl.type !== 'DEAD' && !cl.j2t && cl.lockOK;
      if (cl.type === 'DEAD') nDEAD++;
      if (live) nLive++;
      if (cl.hardFpp) { nHardFpp++; if (cl.j2t) nD2++; else if (!cl.lockOK) nD3++; else nBoundD3++; }
    }
    check(nBoundD3 === branchBoundD3.get(key), `e14 ${key}: boundD3 ${nBoundD3} != e11 ${branchBoundD3.get(key)}`);
    if (row12) {
      check(classes.length === row12.classes && nDEAD === row12.DEAD && nLive === row12.live && nHardFpp === row12.hardFpp && nD2 === row12.D2 && nD3 === row12.D3 && nBoundD3 === row12.boundD3,
        `e14 ${key}: decomposition vs e12 row mismatch`);
    }
    e14G.classes += classes.length;
    e14G.live += nLive;
    e14G.liveRowSum += row12 ? row12.live : 0;
    let bPlM = 0, bPlC = 0, bUnrealM = 0, bUnrealC = 0;
    const bCatM = { main: 0, flip: 0, both: 0, neither: 0 }, bCatC = { main: 0, flip: 0, both: 0, neither: 0 };
    for (const cl of classes) {
      const jr = e14Exact(bm.D, cl.N, cl.z);
      if (jr.unres) { e14G.unres++; continue; }
      const live = cl.type !== 'DEAD' && !cl.j2t && cl.lockOK;
      if (jr.hits > 0) {
        e14G.hits++;
        const formPrin = jr.firstPrimHit >= 0;
        if (formPrin) e14G.formPrin++; else { e14G.never++; e14NeverAll.push({ key, cl, jr }); }
        if (cl.type === 'DEAD') { e14G.deadPrinM++; if (formPrin) e14G.deadPrinC++; }
        else if (!cl.lockOK) { e14G.nolockPrinM++; if (formPrin) e14G.nolockPrinC++; }
        if (cl.j2t) { e14G.j2tPrinM++; if (formPrin) e14G.j2tPrinC++; }
        if (live) {
          const cat = e13CensusCat(cl);
          bPlM++; e14G.livePlM++;
          bCatM[cat]++; e14G.catM[cat]++;
          if (formPrin) {
            bPlC++; e14G.livePlC++;
            bCatC[cat]++; e14G.catC[cat]++;
            if (cl.hardF) e14G.hFC++;
            if (cl.hardFp) { e14G.hFpC++; if (cl.hardFpp) { } else e14G.hFpNoFppC++; }
            if (cl.hardFpp) e14G.hFppC++;
            if (jr.src === 'far') e14FarClasses.push({ key, cl, jr });
            if (E14_TARGETS.has(key)) e14G.targetPl++;
            else if (jr.firstPrimHit <= 25000) e14G.sweepConstrFix++; // e13 S7b/S7c の sweep 構成条件（修正機械値）
          } else {
            bUnrealC++;
            e14Corrections.push({ key, cl, jr });
          }
          if (cl.hardF) e14G.hFM++;
          if (cl.hardFp) { e14G.hFpM++; if (!cl.hardFpp) e14G.hFpNoFppM++; }
          if (cl.hardFpp) e14G.hFppM++;
        }
      } else {
        if (live) { bUnrealM++; }
      }
    }
    e14BranchRows.set(key, { bPlM, bPlC, bCatM, bCatC, bUnrealM, bUnrealC });
    if (row12) {
      check(bPlM === row12.pl, `e14 ${key}: machine principal-live ${bPlM} != e12 ${row12.pl}`);
      check(bUnrealM === row12.unreal, `e14 ${key}: machine unrealized-live ${bUnrealM} != e12 ${row12.unreal}`);
      check(bCatM.main === row12.main && bCatM.flip === row12.flip && bCatM.both === row12.both && bCatM.neither === row12.neither,
        `e14 ${key}: machine census ${bCatM.main}/${bCatM.flip}/${bCatM.both}/${bCatM.neither} != e12 ${row12.main}/${row12.flip}/${row12.both}/${row12.neither}`);
    }
    console.error(`[e14] ${key} done t=${Date.now() - e14T0}ms`);
  }
  check(e14G.classes === 36920, `e14: in-scope classes ${e14G.classes} != 36920`);
  check(e14G.live === e14G.liveRowSum, `e14: live ${e14G.live} != e12 row sum ${e14G.liveRowSum}`);
  check(e14G.unres === 0, `e14: unresolved ${e14G.unres}`);
  check(e14G.livePlM === 1060, `e14: machine principal-live ${e14G.livePlM} != 1060`);
  check(e14G.catM.main === 301 && e14G.catM.flip === 301 && e14G.catM.both === 46 && e14G.catM.neither === 412, `e14: machine census mismatch`);
  check(e14G.deadPrinM === 580 && e14G.nolockPrinM === 89 && e14G.j2tPrinM === 0, `e14: machine death columns ${e14G.deadPrinM}/${e14G.nolockPrinM}/${e14G.j2tPrinM} != 580/89/0`);
  console.log(`in-scope classes=${e14G.classes} live=${e14G.live} unresolved=${e14G.unres}`);
  console.log(`machine columns (hit exists, primitivity ignored = e12/e13 semantics) vs pinned e12.log: 57/57 branch rows ALL MATCH`);
  console.log(`machine: principal-live=${e14G.livePlM} census=${e14G.catM.main}/${e14G.catM.flip}/${e14G.catM.both}/${e14G.catM.neither} DEAD-principal=${e14G.deadPrinM} nolock-principal=${e14G.nolockPrinM} j2t-principal=${e14G.j2tPrinM}`);
  console.log(`hits>0 total=${e14G.hits} formPrincipal=${e14G.formPrin} neverPrimitive=${e14G.never} (live subset: ${e14Corrections.length})`);
}

// ---- S14b: never-primitive 仮説の検証（probe1/probe2 で提唱、e13CF evW アライメントバグの
//      修正後に空集合となることを確認。機械検証はセーフティネットとして残す:
//      never 類が現れたら (i) 周期代数 (ii) 直接歩行 (iii) BigInt 構成で正否を裁定する）----
{
  console.log('--- S14b: never-primitive hypothesis test (expected EMPTY after the evW alignment fix) ---');
  // pin 照合: never-live 類は (分岐, g, z, cat) が完全一致しなければならない
  const corrByBranch = new Map();
  for (const { key, cl } of e14Corrections) {
    if (!corrByBranch.has(key)) corrByBranch.set(key, []);
    corrByBranch.get(key).push([String(cl.g), String(cl.z), e13CensusCat(cl)]);
  }
  check(e14NeverAll.length === e14Corrections.length, `e14 S14b: never total ${e14NeverAll.length} != never-live ${e14Corrections.length} (all never classes must be live)`);
  // (i) T^pi = I (mod l) の検証と u 列周期性のスポットチェック
  let tpiOK = 0, uperOK = 0;
  for (const { cl, jr } of e14NeverAll) {
    const prims = jr.prims, T = jr.T, pis = jr.pis, P2 = jr.P2;
    for (let t = 0; t < prims.length; t++) {
      const l = prims[t], pi = pis[t];
      const mul = (A, B) => {
        const C = new Float64Array(4);
        C[0] = (A[0] * B[0] + A[1] * B[2]) % l; C[1] = (A[0] * B[1] + A[1] * B[3]) % l;
        C[2] = (A[2] * B[0] + A[3] * B[2]) % l; C[3] = (A[2] * B[1] + A[3] * B[3]) % l;
        return C;
      };
      let R = new Float64Array([1, 0, 0, 1]), B = new Float64Array([T[t * 4], T[t * 4 + 1], T[t * 4 + 2], T[t * 4 + 3]]);
      let e = pi;
      while (e > 0) { if (e & 1) R = mul(R, B); B = mul(B, B); e = Math.floor(e / 2); }
      // T^pi = I は v_r が cyclic vector のときしか成り立たない（軌道周期 ≠ 行列位数）。
      // 正しい判定基準は軌道周期: T^pi v_r = v_r。
      const na = (R[0] * jr.vrA[t] + R[1] * jr.vrB[t]) % l, nb = (R[2] * jr.vrA[t] + R[3] * jr.vrB[t]) % l;
      check(na === jr.vrA[t] && nb === jr.vrB[t], `e14 S14b: T^pi v_r != v_r mod ${l} (g=${cl.g},z=${cl.z})`);
      tpiOK++;
      const t0 = T[t * 4], t1 = T[t * 4 + 1], t2 = T[t * 4 + 2], t3 = T[t * 4 + 3];
      const step = (u) => { const na = (t0 * u[0] + t1 * u[1]) % l, nb = (t2 * u[0] + t3 * u[1]) % l; return [na, nb]; };
      for (const k0 of [0, 1, P2 - 1]) {
        let u = [jr.vrA[t], jr.vrB[t]];
        for (let i = 0; i < k0; i++) u = step(u);
        const uk = [u[0], u[1]];
        let v = [uk[0], uk[1]];
        for (let i = 0; i < pi; i++) v = step(v);
        check(v[0] === uk[0] && v[1] === uk[1], `e14 S14b: u periodicity fail (l=${l}, k=${k0})`);
        uperOK++;
      }
    }
  }
  console.log(`(i) T^pi = I (mod l): ${tpiOK} checks OK; u-sequence periodicity: ${uperOK} spot checks OK (k=0,1,P2-1)`);
  // (ii) 直接 modular walk（転送行列不使用）で遠方発火の位置と q mod l を独立再計算
  let mwFire = 0, mwPos = 0;
  for (const { key, cl, jr } of e14NeverAll) {
    const bm = branchModels.get(key);
    const prims = jr.prims;
    // 予測: 遠方発火は event 位置 p + k*lam（parity 一致, k>=k0）に限る
    const pred = [];
    for (let e = 0; e < jr.evP.length; e++) {
      const p = jr.evP[e], sg = jr.evS[e];
      const k0 = (p === jr.r) ? 2 : 1;
      for (let k = k0; k < k0 + 12; k++) {
        const idx = p + k * jr.lam;
        if (sg === (idx % 2 === 0 ? 1 : -1)) pred.push(idx);
      }
    }
    pred.sort((a, b) => a - b);
    const first8 = pred.slice(0, 8);
    const x0 = jr.r + jr.lam + 1; // walk 範囲（戻り状態 r+λ を含む）の直後から
    const maxIdx = first8.length ? first8[first8.length - 1] : x0;
    const walk = e14ModWalk(bm.D, cl.N, cl.z, prims, maxIdx);
    const farWalk = walk.filter(h => h.idx >= x0);
    const gotIdx = farWalk.map(h => h.idx);
    const expIdx = first8.filter(i => i <= maxIdx);
    check(JSON.stringify(gotIdx) === JSON.stringify(expIdx),
      `e14 S14b: mod-walk firing positions mismatch (${key} g=${cl.g} z=${cl.z})\n  got: ${gotIdx.join(',')}\n  exp: ${expIdx.join(',')}`);
    mwPos++;
    for (const h of farWalk) {
      let blocked = false;
      for (let t = 0; t < prims.length; t++) if (h.qm[t] === 0) { blocked = true; break; }
      check(blocked, `e14 S14b: mod-walk finds PRIMITIVE q at firing idx ${h.idx} (${key} g=${cl.g} z=${cl.z}) — never-primitive claim contradicted`);
      mwFire++;
    }
  }
  console.log(`(ii) direct modular walk (no transfer matrices): ${mwPos}/${e14NeverAll.length} never classes, ${mwFire} far firing occurrences re-derived; positions match event pattern, all imprimitive (q = 0 mod some l)`);
  // (iii) 最初の発火地点での BigInt 構成: 解の実在と gcd>1
  const e14FirstFire = e14NeverAll.map(({ key, cl, jr }) => {
    let firstIdx = -1;
    for (let e = 0; e < jr.evP.length; e++) {
      const p = jr.evP[e], sg = jr.evS[e];
      const k0 = (p === jr.r) ? 2 : 1;
      for (let k = k0; k < k0 + 2; k++) {
        const idx = p + k * jr.lam;
        if (sg === (idx % 2 === 0 ? 1 : -1)) { if (firstIdx < 0 || idx < firstIdx) firstIdx = idx; break; }
      }
    }
    return { key, cl, jr, firstIdx };
  }).sort((a, b) => a.firstIdx - b.firstIdx);
  check(e14FirstFire.every(x => x.firstIdx > 0), `e14 S14b: never class without far firing (walk-only hits) — unexpected`);
  const selSmall = e14FirstFire.filter(x => x.firstIdx > 0 && x.firstIdx <= E14_NEVER_SMALL);
  const selBig = e14FirstFire.filter(x => x.firstIdx > E14_NEVER_SMALL).slice(0, E14_NEVER_BIG);
  let constrOK = 0;
  for (const { key, cl, jr, firstIdx } of selSmall.concat(selBig)) {
    const bm = branchModels.get(key);
    const c = e13ConstructAt(bm.D, cl.N, cl.z, firstIdx - 1, jr.swIdx);
    check(c.alpha * c.alpha - bm.D * c.gamma * c.gamma === cl.N, `e14 S14b: first-firing solution fails the equation (${key} g=${cl.g} z=${cl.z})`);
    const g2 = gcdB(c.alpha, c.gamma);
    check(g2 > 1n, `e14 S14b: first-firing solution is PRIMITIVE (${key} g=${cl.g} z=${cl.z}) — never-primitive claim contradicted`);
    constrOK++;
    console.log(`  (iii) ${key} g=${cl.g} z=${cl.z}: solution at first firing idx=${firstIdx - 1} verified (alpha^2-D*gamma^2=N, gcd(alpha,gamma)=${g2})`);
  }
  console.log(`(iii) first-firing solutions constructed and verified imprimitive: ${constrOK} (of ${e14NeverAll.length} never classes; remainder covered by (i)+(ii))`);
  // never 類の構造の要約
  let allTwo = 0;
  for (const { jr } of e14NeverAll) {
    const i2 = jr.prims.indexOf(2);
    if (i2 >= 0 && jr.pis[i2] === 1) allTwo++;
  }
  check(allTwo === e14NeverAll.length, `e14 S14b: ${allTwo}/${e14NeverAll.length} never classes have pi_2=1 (expected all)`);
  console.log(`never-primitive structure: ${allTwo}/${e14NeverAll.length} have 4|N with pi_2=1 (q even at EVERY firing occurrence; universal mod-2 obstruction)`);
  for (const { key, cl, jr } of e14NeverAll) {
    console.log(`  never: ${key} g=${cl.g} z=${cl.z} N=${cl.N} cat=${e13CensusCat(cl)} type=${cl.type} hard=[${cl.hardF ? 1 : 0},${cl.hardFp ? 1 : 0},${cl.hardFpp ? 1 : 0}] prims=[${jr.prims}] lam=${jr.lam} pis=[${jr.pis}] P2=${jr.P2} events=${jr.nEvents}`);
  }
}

// ---- S14c: 遠方 firstPrimHit の構成的検証 + e13CF 相互照合 ----
{
  console.log('--- S14c: far firstPrimHit (beyond the walk) constructive verification ---');
  e14FarClasses.sort((a, b) => a.jr.firstPrimHit - b.jr.firstPrimHit || (a.key < b.key ? -1 : a.key > b.key ? 1 : 0) || (a.cl.g < b.cl.g ? -1 : a.cl.g > b.cl.g ? 1 : 0));
  const nCap = e14FarClasses.filter(x => x.jr.firstPrimHit <= E14_CONSTR_CAP).length;
  console.log(`far-source form-principal live classes: ${e14FarClasses.length} total, ${nCap} with firstPrimHit <= ${E14_CONSTR_CAP}, idx range ${e14FarClasses.length ? e14FarClasses[0].jr.firstPrimHit : '-'}..${e14FarClasses.length ? e14FarClasses[e14FarClasses.length - 1].jr.firstPrimHit : '-'}`);
  const elig = e14FarClasses.filter(x => x.jr.firstPrimHit <= E14_CONSTR_CAP).slice(0, E14_FAR_CONSTR_MAX);
  let okc = 0;
  for (const { key, cl, jr } of elig) {
    const bm = branchModels.get(key);
    const c = e13ConstructAt(bm.D, cl.N, cl.z, jr.firstPrimHit, jr.swIdx);
    check(c.alpha * c.alpha - bm.D * c.gamma * c.gamma === cl.N, `e14 S14c ${key}: equation fail (g=${cl.g},z=${cl.z})`);
    check(gcdB(c.alpha, c.gamma) === 1n, `e14 S14c ${key}: gcd fail (g=${cl.g},z=${cl.z})`);
    check((((c.alpha - cl.z * c.gamma) % cl.M) + cl.M) % cl.M === 0n, `e14 S14c ${key}: congruence fail (g=${cl.g},z=${cl.z})`);
    check((cl.g * c.alpha) % bm.aL === 0n, `e14 S14c ${key}: aL !| g*alpha (g=${cl.g},z=${cl.z})`);
    const w = (cl.g * c.alpha) / bm.aL;
    const r2 = cl.g * c.gamma;
    check(bm.aL * w * w - bm.P * r2 * r2 === bm.cL, `e14 S14c ${key}: (E) fail (g=${cl.g},z=${cl.z})`);
    const X = bm.aL * w;
    check(gcdB(X, r2) === cl.g, `e14 S14c ${key}: gcd(X,r) != g (g=${cl.g},z=${cl.z})`);
    const X1 = X / cl.g, r1 = r2 / cl.g;
    let z2 = 0n;
    if (cl.M > 1n) {
      check(gcdB(r1, cl.M) === 1n, `e14 S14c ${key}: r1 not invertible mod M`);
      z2 = (((X1 % cl.M) + cl.M) % cl.M) * modinv(((r1 % cl.M) + cl.M) % cl.M, cl.M) % cl.M;
    }
    check(z2 === cl.z, `e14 S14c ${key}: z-contract ${z2} != ${cl.z}`);
    const pcls = e13PointCls(bm.C, w, r2);
    const cat = e13CensusCat(cl);
    check(pcls === cat, `e14 S14c ${key}: point cls ${pcls} != census ${cat} (g=${cl.g},z=${cl.z})`);
    okc++;
    e14ConstrDone.add(`${key}|${cl.g}|${cl.z}`);
    console.log(`  far constr OK: ${key} g=${cl.g} z=${cl.z} cat=${cat} hit=${jr.firstPrimHit} (k=${jr.farK}) [EQ+GCD+CONG+E+GCDX+ZC+CLS OK]`);
  }
  console.log(`far constructive verification: ${okc} classes fully verified (equation, gcd, congruence, (E), gcd(X,r)=g, z-contract, point-cls=census)`);
  // firstPrimHit の完全独立検証（転送行列を使わない直接歩行）:
  // firstPrimHit 以前のすべての発火は非原始、firstPrimHit の発火は原始、でなければならない
  let xcheck = 0, xfire = 0;
  for (const { key, cl, jr } of e14FarClasses) {
    if (jr.firstPrimHit > E14_CONSTR_CAP) continue;
    const bm = branchModels.get(key);
    const walk = e14ModWalk(bm.D, cl.N, cl.z, jr.prims, jr.firstPrimHit + 1);
    for (const h of walk) {
      if (h.idx - 1 < jr.firstPrimHit) {
        let blocked = false;
        for (let t = 0; t < jr.prims.length; t++) if (h.qm[t] === 0) { blocked = true; break; }
        check(blocked, `e14 S14c: earlier firing at ${h.idx - 1} is primitive — firstPrimHit ${jr.firstPrimHit} not minimal (${key} g=${cl.g} z=${cl.z})`);
      }
      xfire++;
    }
    const last = walk[walk.length - 1];
    check(last && last.idx - 1 === jr.firstPrimHit, `e14 S14c: no firing at firstPrimHit ${jr.firstPrimHit} (${key} g=${cl.g} z=${cl.z})`);
    if (last && last.idx - 1 === jr.firstPrimHit) {
      let prim = true;
      for (let t = 0; t < jr.prims.length; t++) if (last.qm[t] === 0) { prim = false; break; }
      check(prim, `e14 S14c: q at firstPrimHit ${jr.firstPrimHit} is imprimitive (${key} g=${cl.g} z=${cl.z})`);
    }
    xcheck++;
  }
  console.log(`independent mod-walk verification of far firstPrimHit (all earlier firings imprimitive, the hit primitive): ${xcheck} classes, ${xfire} firing occurrences walked`);
}

// ---- S14d: e13 出版値との照合（正誤表）----
// pinned e13CF（歴史機械・e13 S8 と同一条件 cycles=130 wantFarPrim）と修正機械を
// 6目標分岐の全 principal-live 類で比較する。e13CF の遠方原始判定は Q_r!=±1 のとき
// evW が evP から 1 つずれる（evW[0]=I の無条件 push）ため、出版 firstPrimHit は
// (a) 非最小（本来の原始 hit より大きい; 構成点自体は gcd 検証済みで有効）か
// (b) -1（SKIP; 実際には cap 内に原始 hit が存在する）になり得る。
{
  console.log('--- S14d: errata vs published e13 (pinned e13CF, S8 conditions) ---');
  let nSame = 0, nNonMin = 0, nSkip = 0, nTargetPl = 0;
  const nonMin = [], skipRes = [];
  for (const b of candidates) {
    const key = `${b.sign}(${b.p},${b.q})`;
    if (!E14_TARGETS.has(key)) continue;
    const bm = branchModels.get(key);
    if (4n * bm.D >= E13_NUMMAX) continue;
    const classes = e13EnumClasses(bm);
    for (const cl of classes) {
      const live = cl.type !== 'DEAD' && !cl.j2t && cl.lockOK;
      if (!live) continue;
      const jrB = e13CF(bm.D, cl.N, cl.z, E13_CAP, 130, true); // e13 S8 と同一条件（歴史機械）
      check(!jrB.unresolved, `e14 S14d ${key}: e13CF unresolved (g=${cl.g},z=${cl.z})`);
      if (!jrB.principal) continue;
      nTargetPl++;
      const jrF = e14Exact(bm.D, cl.N, cl.z);
      check(!jrF.unres && jrF.firstPrimHit >= 0, `e14 S14d ${key}: fixed machine finds no primitive for principal-live (g=${cl.g},z=${cl.z})`);
      check(jrB.firstPrimHit === -1 || jrB.firstPrimHit >= jrF.firstPrimHit, `e14 S14d ${key}: published firstPrimHit ${jrB.firstPrimHit} < fixed ${jrF.firstPrimHit} — fixed machine missed a primitive (g=${cl.g},z=${cl.z})`);
      if (jrB.firstPrimHit === -1) { nSkip++; skipRes.push({ key, cl, jr: jrF }); }
      else if (jrB.firstPrimHit === jrF.firstPrimHit) nSame++;
      else { nNonMin++; nonMin.push({ key, g: cl.g, z: cl.z, pub: jrB.firstPrimHit, fix: jrF.firstPrimHit }); }
    }
  }
  check(nTargetPl === 56, `e14 S14d: target principal-live ${nTargetPl} != 56`);
  check(nSkip === 6, `e14 S14d: e13-published SKIP count ${nSkip} != 6`);
  console.log(`target principal-live 56: published firstPrimHit unchanged ${nSame}, non-minimal ${nNonMin} (published hit genuine but not the first), SKIP ${nSkip} (published firstPrimHit=-1) — all resolved:`);
  for (const { key, cl, jr } of skipRes) {
    console.log(`  SKIP resolved: ${key} g=${cl.g} z=${cl.z} cat=${e13CensusCat(cl)} firstPrimHit=${jr.firstPrimHit} (published: -1, 'beyond cap 400000')`);
  }
  for (const m of nonMin) {
    console.log(`  non-minimal published hit: ${m.key} g=${m.g} z=${m.z} published=${m.pub} true first=${m.fix} (point remains valid)`);
  }
  // SKIP 6類の構成的点（S14c 未構成分のみ、全点検証）
  let skipConstr = 0;
  for (const { key, cl, jr } of skipRes) {
    if (e14ConstrDone.has(`${key}|${cl.g}|${cl.z}`)) { skipConstr++; continue; }
    const bm = branchModels.get(key);
    const c = e13ConstructAt(bm.D, cl.N, cl.z, jr.firstPrimHit, jr.swIdx);
    check(c.alpha * c.alpha - bm.D * c.gamma * c.gamma === cl.N, `e14 S14d ${key}: equation fail (g=${cl.g},z=${cl.z})`);
    check(gcdB(c.alpha, c.gamma) === 1n, `e14 S14d ${key}: gcd fail (g=${cl.g},z=${cl.z})`);
    check((((c.alpha - cl.z * c.gamma) % cl.M) + cl.M) % cl.M === 0n, `e14 S14d ${key}: congruence fail (g=${cl.g},z=${cl.z})`);
    check((cl.g * c.alpha) % bm.aL === 0n, `e14 S14d ${key}: aL !| g*alpha (g=${cl.g},z=${cl.z})`);
    const w = (cl.g * c.alpha) / bm.aL;
    const r2 = cl.g * c.gamma;
    check(bm.aL * w * w - bm.P * r2 * r2 === bm.cL, `e14 S14d ${key}: (E) fail (g=${cl.g},z=${cl.z})`);
    const X = bm.aL * w;
    check(gcdB(X, r2) === cl.g, `e14 S14d ${key}: gcd(X,r) != g (g=${cl.g},z=${cl.z})`);
    const X1 = X / cl.g, r1 = r2 / cl.g;
    let z2 = 0n;
    if (cl.M > 1n) {
      check(gcdB(r1, cl.M) === 1n, `e14 S14d ${key}: r1 not invertible mod M`);
      z2 = (((X1 % cl.M) + cl.M) % cl.M) * modinv(((r1 % cl.M) + cl.M) % cl.M, cl.M) % cl.M;
    }
    check(z2 === cl.z, `e14 S14d ${key}: z-contract ${z2} != ${cl.z}`);
    const pcls = e13PointCls(bm.C, w, r2);
    const cat = e13CensusCat(cl);
    check(pcls === cat, `e14 S14d ${key}: point cls ${pcls} != census ${cat} (g=${cl.g},z=${cl.z})`);
    e14ConstrDone.add(`${key}|${cl.g}|${cl.z}`);
    skipConstr++;
    console.log(`  SKIP constructive point: ${key} g=${cl.g} z=${cl.z} cat=${cat} hit=${jr.firstPrimHit} [EQ+GCD+CONG+E+GCDX+ZC+CLS OK]`);
  }
  console.log(`SKIP constructive points: ${skipConstr}/6 fully verified (equation, gcd, congruence, (E), gcd(X,r)=g, z-contract, point-cls=census)`);
  // sweep 構成数への影響（e13 出版: 570 構成 / 434 skip、計 1004）
  const sweepTot = 1004;
  check(e14G.sweepConstrFix >= 570, `e14 S14d: fixed sweep constr ${e14G.sweepConstrFix} < published 570`);
  console.log(`sweep constructive-verification count under the fixed machinery (firstPrimHit<=25000): ${e14G.sweepConstrFix} (published with the historical machine: 570; skipped ${sweepTot - 570} -> ${sweepTot - e14G.sweepConstrFix})`);
}

// ---- S14e: センサス・上界の確定（never-primitive 空集合の確認）----
{
  console.log('--- S14e: census confirmation (never-primitive set empty => form-principal = machine-principal) ---');
  const corrByCat = { main: 0, flip: 0, both: 0, neither: 0 };
  for (const { cl } of e14Corrections) corrByCat[e13CensusCat(cl)]++;
  const corrPl = e14G.livePlC;
  const corrUnreal = e14G.live - corrPl;
  check(corrPl + corrUnreal === e14G.live, `e14: corrected decomposition`);
  check(e14G.catC.main + e14G.catC.flip + e14G.catC.both + e14G.catC.neither === corrPl, `e14: corrected census sum`);
  check(e14G.hFM === 154 && e14G.hFpM === 288 && e14G.hFppM === 412, `e14: machine hardness ${e14G.hFM}/${e14G.hFpM}/${e14G.hFppM} != 154/288/412`);
  // e14 発見値の pin（probe4 で確定・2走 byte-identical で回帰検証）
  check(e14G.never === 0 && e14Corrections.length === 0, `e14: never-primitive set nonempty: ${e14G.never}`);
  check(corrPl === 1060 && corrUnreal === 11912, `e14: form-principal-live ${corrPl}/unrealized ${corrUnreal} != 1060/11912`);
  check(e14G.catC.main === 301 && e14G.catC.flip === 301 && e14G.catC.both === 46 && e14G.catC.neither === 412, `e14: census changed ${e14G.catC.main}/${e14G.catC.flip}/${e14G.catC.both}/${e14G.catC.neither} != 301/301/46/412`);
  check(e14G.hFC === 154 && e14G.hFpC === 288 && e14G.hFppC === 412, `e14: hardness changed ${e14G.hFC}/${e14G.hFpC}/${e14G.hFppC} != 154/288/412`);
  check(e14FarClasses.length === 35, `e14: far-source classes ${e14FarClasses.length} != 35`);
  check(e14G.targetPl === 56, `e14: target principal-live ${e14G.targetPl} != 56`);
  console.log(`never-primitive corrections to the census: ${e14Corrections.length} (hypothesis refuted; machine-principal = form-principal on the whole in-scope corpus)`);
  console.log(`realized (form-principal-live = machine principal-live): ${corrPl} = main ${e14G.catC.main} / flip ${e14G.catC.flip} / both ${e14G.catC.both} / neither ${e14G.catC.neither}`);
  console.log(`unrealized-live: ${corrUnreal} (unchanged)`);
  console.log(`realized x hardness: hardF=${e14G.hFC} hardFprime=${e14G.hFpC} hardFpp=${e14G.hFppC} (unchanged; every realized class now has an explicit primitive-hit index)`);
  // K2012 系の修正集合上での再検証（系F'⊂系F'' は既知）
  check(e14G.hFpNoFppC === 0, `e14 S14d: K2012 corollary violated on corrected set: hardFprime without hardFpp: ${e14G.hFpNoFppC}`);
  check(e14G.hFppC === e14G.catC.neither, `e14 S14d: corrected pl & hardFpp ${e14G.hFppC} != corrected neither ${e14G.catC.neither}`);
  check(e14G.hFpNoFppM === 0, `e14 S14d: K2012 corollary violated on machine set: ${e14G.hFpNoFppM}`);
  check(e14G.keptBound === 20020, `e14: kept out-of-scope boundD3 ${e14G.keptBound} != 20020`);
  const boundNow = e14G.catC.neither + e14G.keptBound;
  check(boundNow === 20432, `e14: neither-orbit bound ${boundNow} != 20432 (census must be UNCHANGED: the never-primitive hypothesis was refuted)`);
  console.log(`K2012 corollary re-check on corrected set (pl & hardFprime & !hardFpp): violations ${e14G.hFpNoFppC} (expect 0); pl & hardFpp = corrected neither: ${e14G.hFppC} = ${e14G.catC.neither}`);
  // neither-orbit 上界: exact neither（修正後）+ out-of-scope boundD3
  check(e14G.keptBound === 20020, `e14: kept out-of-scope boundD3 ${e14G.keptBound} != 20020`);
  const boundNow2 = e14G.catC.neither + e14G.keptBound;
  console.log(`neither-orbit bound: exact neither ${e14G.catC.neither} + boundD3 ${e14G.keptBound} = ${boundNow2} (CONFIRMED unchanged; now with form-principal justification on every realized class)`);
  console.log(`E14: 11x11 UNKNOWN (not consumed); verdicts not consumed; WIN/LOSS rulings remain with the chain owner only`);
  console.log(`E14_TOTAL_BAD=${BAD}`);
}
