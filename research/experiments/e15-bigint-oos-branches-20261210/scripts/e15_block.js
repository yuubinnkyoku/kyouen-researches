// ============================================================================
// e15_block.js — E15: BigInt CF 拡張 (out-of-scope 38 分岐の principal 判定)
// ============================================================================
// e13 (K2037) の CF principal 機械 e13CF は算術に double を使い、整数厳密性の
// 保証が 4Δ′ < 2^53 (in-scope 57 分岐) に限られていた。本ブロックは CF 状態
// (P,Q) の歩行を全て BigInt に置き換えた e15CF を追加し、Δ′ が 52〜95 bit の
// out-of-scope 38 分岐 (4Δ′ ≥ 2^53, boundD3 計 20,020 = neither-orbit 上界
// 20,432 の支配項) まで判定範囲を拡張する。
//
// セクション:
//   S15a : 合成較正 (e13 S7a と同一 scope・brute 総当たり ground truth)
//   S15b : in-scope 差分較正 (e13CF double vs e15CF BigInt・全フィールド)
//   S15c : 判定セット (E15_TIER1) の bound 対象類 (live∧hardFpp) を判定
//          (mode oosb/full)。判定前に live∧hardFpp 計数が e11 boundD3 と
//          一致することを検証。
//   S15d : 大域集計 (neither-orbit 上界 20,432 の直接縮小)
//   probe / lams : first-live λ 実測 (cap 2M / 60M)
//   constr : 判定セットの neither 類の構成的点 (将来用)
//
// 判定 semantics は principal = (hits > 0) のみ。pass-2 (転送行列・遠方原始
// 判定) は pinned e13 から逐語抽出のため K2038 のアライメントバグ
// (evW[0]=I 無条件 push) を共有するが、oosb/S15c の集計は pass-2 の出力
// (primHits/firstPrimHit) を一切使わない (wantFarPrim=false) ので結果への
// 影響なし。S15b の差分較正は両機械が同じ pass-2 を共有する shared-bug
// 照合であり、検証対象は BigInt 移植の算術的忠実性。判定 semantics の
// 正しさは S15a の brute 総当たり較正 (実装独立 ground truth) が担保する。
// ============================================================================

const E15_NUMMAX = 9007199254740992n;  // 2^53 (e13 と同一のスコープ境界)
const E15_CAP = 12000000;             // per-class step cap (e13 と同一)
const E15_TARGET_CONSTR_CAP = 400000; // constr の firstPrimHit 上限 (e13 と同一)
const E15_MODE = process.argv[3] || 'full';

// Judged set (published runs): out-of-scope 分岐のうち推定判定コスト
// (boundD3 × 典型 λ) が小さい 18 分岐 = probe-resolved 15 分岐
// (first-live λ≤2M) + lams-resolved かつ boundD3≤24 の 3 分岐
// (pos(9962,6997) boundD3=4, pos(121138,35369) boundD3=4,
//  pos(46705,24578) boundD3=24)。残り 20 分岐 (boundD3 計 16,374) は本 run の
// 範囲外として旧 boundD3 を保持 (正直な部分結果)。選定根拠は kit README。
const E15_TIER1 = new Set([
  'pos(11629,1369)', 'pos(53353,1405)', 'neg(36037,18721)', 'neg(67076,46693)',
  'pos(53954,5017)', 'neg(128644,98093)', 'neg(8465,8356)', 'pos(28225,1261)',
  'neg(33973,17876)', 'pos(21865,3074)', 'neg(46804,28013)', 'neg(24373,12356)',
  'pos(10933,3265)', 'neg(13108,9113)', 'neg(10996,7877)', 'pos(9962,6997)',
  'pos(121138,35369)', 'pos(46705,24578)',
]);

// ---- e15CF: e13CF の忠実な BigInt 移植 ----
// 差分: phase B1/B2/窓/pass-2 の状態歩行が double → BigInt。
// qm (q_i mod ℓ) 追跡・firing (周期代数)・転送行列 (mod ℓ) は Number のまま
// (ℓ は小素数で D の大きさに非依存)。hit 判定・Galois 純周期性・窓 semantics
// (swIdx+μ+cycles·λ+128) は整数論的で D の大きさに非依存。
function e15CF(D, N, z, capSteps, cycles, wantFarPrim) {
  // D: BigInt Δ′ (任意サイズ), N: BigInt 符号付き≠0, z: BigInt in [0,M), z²≡D mod M
  // 戻り値: { unresolved, principal, firstHit, firstPrimHit, mu, lam, swIdx, window, hits, primHits }
  const s = e13Sqrt(D);
  const prims = e13Prims(N);
  const np = prims.length;
  // ---- phase A: BigInt walk [0, swIdx) + hit 検出 (e13 と同一: 元から BigInt) ----
  let Pb = -z, Qb = N, iA = 0, swIdx = -1;
  let hits = 0, primHits = 0, firstHit = -1, firstPrimHit = -1;
  for (let t = 0; t < np; t++) { e13qmA[t] = 0; e13qmB[t] = 1 % prims[t]; }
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
    if (Qb === (iA % 2 === 0 ? 1n : -1n)) {
      hits++; if (firstHit < 0) firstHit = iA - 1;
      let prim = true;
      for (let t = 0; t < np; t++) if (e13qmA[t] === 0) { prim = false; break; }
      if (prim) { primHits++; if (firstPrimHit < 0) firstPrimHit = iA - 1; }
    }
  }
  if (swIdx < 0) return { unresolved: true, reason: 'switch' };
  // ---- phase B1: swIdx から最初の reduced 状態 r まで (BigInt 歩行 + qm/hit) ----
  // reduced (Q>0): 1<=Q<=2s+1, P+Q>=s+1, P<=s, P+s>=Q
  const redHi = 2n * s + 1n;
  let hare = swIdx, steps = 0;
  let r = (Qb >= 1n && Qb <= redHi && Pb + Qb >= s + 1n && Pb <= s && Pb + s >= Qb) ? hare : -1;
  while (r < 0) {
    const a = Qb > 0n ? e13Floordiv(Pb + s, Qb) : -e13Floordiv(Pb + s, -Qb) - 1n;
    for (let t = 0; t < np; t++) {
      const l = prims[t], lB = BigInt(l);
      const am = Number(((a % lB) + lB) % lB);
      const qn = (am * e13qmA[t] + e13qmB[t]) % l;
      e13qmB[t] = e13qmA[t]; e13qmA[t] = qn;
    }
    const Pn = a * Qb - Pb; const Qn = (D - Pn * Pn) / Qb; Pb = Pn; Qb = Qn; hare++; steps++;
    if (Qb === (hare % 2 === 0 ? 1n : -1n)) {
      hits++; if (firstHit < 0) firstHit = hare - 1;
      let prim = true;
      for (let t = 0; t < np; t++) if (e13qmA[t] === 0) { prim = false; break; }
      if (prim) { primHits++; if (firstPrimHit < 0) firstPrimHit = hare - 1; }
    }
    if (steps > capSteps) return { unresolved: true, reason: 'redwalk' };
    if (Qb >= 1n && Qb <= redHi && Pb + Qb >= s + 1n && Pb <= s && Pb + s >= Qb) r = hare;
  }
  // v_r (qm 対) と cycle 上の |Q|=1 イベント位置表
  const vrA = e13qmA.slice(0, np), vrB = e13qmB.slice(0, np);
  const evP = [], evS = [];
  if (Qb === 1n || Qb === -1n) { evP.push(r); evS.push(Number(Qb)); }
  // ---- phase B2: cycle 歩行 [r, r+λ) (BigInt) ----
  const Pr = Pb, Qr = Qb;
  let lam = 0;
  for (;;) {
    const a = Qb > 0n ? e13Floordiv(Pb + s, Qb) : -e13Floordiv(Pb + s, -Qb) - 1n;
    for (let t = 0; t < np; t++) {
      const l = prims[t], lB = BigInt(l);
      const am = Number(((a % lB) + lB) % lB);
      const qn = (am * e13qmA[t] + e13qmB[t]) % l;
      e13qmB[t] = e13qmA[t]; e13qmA[t] = qn;
    }
    const Pn = a * Qb - Pb; const Qn = (D - Pn * Pn) / Qb; Pb = Pn; Qb = Qn; hare++; steps++;
    if (Qb === (hare % 2 === 0 ? 1n : -1n)) {
      hits++; if (firstHit < 0) firstHit = hare - 1;
      let prim = true;
      for (let t = 0; t < np; t++) if (e13qmA[t] === 0) { prim = false; break; }
      if (prim) { primHits++; if (firstPrimHit < 0) firstPrimHit = hare - 1; }
    }
    if (Pb === Pr && Qb === Qr) { lam = hare - r; break; }
    if (Qb === 1n || Qb === -1n) { evP.push(hare); evS.push(Number(Qb)); }
    if (steps > capSteps) return { unresolved: true, reason: 'cycle' };
  }
  const mu = r - swIdx;
  const window = swIdx + mu + cycles * lam + 128;
  if (lam <= 256) {
    // ---- 窓まで直接歩行 (BigInt) ----
    while (hare < window) {
      const a = Qb > 0n ? e13Floordiv(Pb + s, Qb) : -e13Floordiv(Pb + s, -Qb) - 1n;
      for (let t = 0; t < np; t++) {
        const l = prims[t], lB = BigInt(l);
        const am = Number(((a % lB) + lB) % lB);
        const qn = (am * e13qmA[t] + e13qmB[t]) % l;
        e13qmB[t] = e13qmA[t]; e13qmA[t] = qn;
      }
      const Pn = a * Qb - Pb; const Qn = (D - Pn * Pn) / Qb; Pb = Pn; Qb = Qn; hare++; steps++;
      if (Qb === (hare % 2 === 0 ? 1n : -1n)) {
        hits++; if (firstHit < 0) firstHit = hare - 1;
        let prim = true;
        for (let t = 0; t < np; t++) if (e13qmA[t] === 0) { prim = false; break; }
        if (prim) { primHits++; if (firstPrimHit < 0) firstPrimHit = hare - 1; }
      }
      if (steps > capSteps) return { unresolved: true, reason: 'window' };
    }
  } else {
    // ---- firing (周期代数): k>=1 出現の発火判定は qm 不要 (e13 と同一) ----
    for (let e = 0; e < evP.length; e++) {
      const p = evP[e], sg = evS[e];
      const k0 = (p === r) ? 2 : 1;
      let idx = p + k0 * lam;
      while (idx <= window) {
        if (sg === (idx % 2 === 0 ? 1 : -1)) {
          hits++; if (firstHit < 0 || idx - 1 < firstHit) firstHit = idx - 1;
        }
        idx += lam;
      }
    }
    if (np === 0) {
      // 原始性は自明 (すべて原始的)
      if (firstPrimHit < 0 && firstHit >= 0) firstPrimHit = firstHit;
      primHits = hits;
    } else if (wantFarPrim || lam <= E13_SWEEP_CONSTR_CAP) {
      // ---- pass-2: 遠方出現の原始性 v_{p+kλ} = W_p·T^k·v_r (mod ℓ) ----
      // 注意: 以下は pinned e13 から逐語移植 (K2038 の evW[0]=I 無条件 push を
      // 共有)。本 kit の集計はこの出力を使わない (shared-bug 照合として S15b で
      // 両機械の一致を検証するのみ)。
      const T = new Float64Array(np * 4), W = new Float64Array(np * 4);
      for (let t = 0; t < np; t++) { W[t * 4] = 1; W[t * 4 + 3] = 1; }
      const evW = [W.slice()]; // 位置 r の W = I (K2038: 無条件 push — 共有バグ)
      let p2 = Pb, q2 = Qb; // = S_r
      for (;;) {
        const a = q2 > 0n ? e13Floordiv(p2 + s, q2) : -e13Floordiv(p2 + s, -q2) - 1n;
        for (let t = 0; t < np; t++) {
          const l = prims[t], lB = BigInt(l), am = Number(((a % lB) + lB) % lB);
          const w0 = W[t * 4], w1 = W[t * 4 + 1];
          W[t * 4] = (am * w0 + W[t * 4 + 2]) % l; W[t * 4 + 1] = (am * w1 + W[t * 4 + 3]) % l;
          W[t * 4 + 2] = w0; W[t * 4 + 3] = w1;
        }
        const Pn = a * q2 - p2; const Qn = (D - Pn * Pn) / q2; p2 = Pn; q2 = Qn;
        if (p2 === Pr && q2 === Qr) break;
        if (q2 === 1n || q2 === -1n) evW.push(W.slice());
      }
      for (let t = 0; t < np * 4; t++) T[t] = W[t]; // 全周期積 = T
      for (let e = 0; e < evP.length; e++) {
        const p = evP[e], sg = evS[e], Wp = evW[e];
        let k = (p === r) ? 2 : 1;
        const uA = vrA.slice(), uB = vrB.slice();
        for (let j = 0; j < k; j++) for (let t = 0; t < np; t++) {
          const l = prims[t], t0 = T[t * 4], t1 = T[t * 4 + 1], t2 = T[t * 4 + 2], t3 = T[t * 4 + 3];
          const na = (t0 * uA[t] + t1 * uB[t]) % l, nb = (t2 * uA[t] + t3 * uB[t]) % l;
          uA[t] = na; uB[t] = nb;
        }
        let idx = p + k * lam;
        while (idx <= window) {
          if (sg === (idx % 2 === 0 ? 1 : -1)) {
            let prim = true;
            for (let t = 0; t < np; t++) {
              const l = prims[t];
              if ((Wp[t * 4] * uA[t] + Wp[t * 4 + 1] * uB[t]) % l === 0) { prim = false; break; }
            }
            if (prim) { primHits++; if (firstPrimHit < 0 || idx - 1 < firstPrimHit) firstPrimHit = idx - 1; }
          }
          for (let t = 0; t < np; t++) {
            const l = prims[t], t0 = T[t * 4], t1 = T[t * 4 + 1], t2 = T[t * 4 + 2], t3 = T[t * 4 + 3];
            const na = (t0 * uA[t] + t1 * uB[t]) % l, nb = (t2 * uA[t] + t3 * uB[t]) % l;
            uA[t] = na; uB[t] = nb;
          }
          idx += lam;
        }
      }
    }
  }
  return { unresolved: false, principal: hits > 0, firstHit, firstPrimHit, mu, lam, swIdx, window, hits, primHits };
}

// ---- e15ConstructAt: 構成 (step iTarget までの収束分数歩行・全面 BigInt) ----
// e13ConstructAt の double 境界 (swIdx) を廃した単一 BigInt ループ。
function e15ConstructAt(D, N, z, iTarget) {
  const s = e13Sqrt(D);
  let P = -z, Q = N;
  let pm2 = 0n, pm1 = 1n, qm2 = 1n, qm1 = 0n;
  for (let i = 0; i <= iTarget; i++) {
    const a = Q > 0n ? e13Floordiv(P + s, Q) : -e13Floordiv(P + s, -Q) - 1n;
    const p = a * pm1 + pm2, q = a * qm1 + qm2;
    pm2 = pm1; pm1 = p; qm2 = qm1; qm1 = q;
    const Pn = a * Q - P; const Qn = (D - Pn * Pn) / Q; P = Pn; Q = Qn;
  }
  return { alpha: N * pm1 + z * qm1, gamma: qm1 };
}

// ---------------- S15-0 probe: out-of-scope 38 分岐の boundD3 表 + first-live λ (cap 2M) ----------------
if (E15_MODE === 'probe') {
  console.log('=== S15-0: out-of-scope probe (38 branches: boundD3 table + first-live lambda, cap 2,000,000) ===');
  {
    let nOut = 0, bd3 = 0;
    for (const b of candidates) {
      const key = `${b.sign}(${b.p},${b.q})`;
      const bm = branchModels.get(key);
      if (4n * bm.D < E15_NUMMAX) continue;
      nOut++; bd3 += branchBoundD3.get(key) || 0;
      console.log(`  OUT ${key} Dbits=${bm.D.toString(2).length} 4D=${(4n * bm.D).toString().length}d boundD3=${branchBoundD3.get(key) || 0}`);
    }
    check(nOut === 38, `e15 probe: out-of-scope branches ${nOut} != 38`);
    check(bd3 === 20020, `e15 probe: boundD3 sum ${bd3} != 20020 (e11)`);
    console.log(`probe OUT: ${nOut} branches, boundD3 sum ${bd3} (== e11 kept-bound total)`);
  }
  {
    const CAP = 2000000;
    for (const b of candidates) {
      const key = `${b.sign}(${b.p},${b.q})`;
      const bm = branchModels.get(key);
      if (4n * bm.D < E15_NUMMAX) continue;
      const classes = e13EnumClasses(bm);
      let live = null;
      for (const cl of classes) { if (cl.type !== 'DEAD' && !cl.j2t && cl.lockOK) { live = cl; break; } }
      if (!live) { console.log(`  ${key}: no live class`); continue; }
      const t0 = Date.now();
      const jr = e15CF(bm.D, live.N, live.z, CAP, 2, false);
      const ms = Date.now() - t0;
      if (jr.unresolved) {
        console.log(`  ${key} classes=${classes.length} Dbits=${bm.D.toString(2).length} firstLive g=${live.g} z=${live.z} lam=UNRES(${jr.reason}) steps>=cap ms=${ms}`);
      } else {
        console.log(`  ${key} classes=${classes.length} Dbits=${bm.D.toString(2).length} firstLive g=${live.g} z=${live.z} lam=${jr.lam} steps=${jr.lam + 1} ms=${ms}`);
      }
      console.error(`[e15-probe] ${key} done ms=${ms}`);
    }
  }
  console.log(`E15_PROBE_DONE BAD=${BAD}`);
  process.exit(0);
}

// ---------------- S15-lams: out-of-scope 全 38 分岐の first-live λ (cap 60M) ----------------
if (E15_MODE === 'lams') {
  console.log('=== S15-lams: out-of-scope 38 branches first-live lambda sizing, cap 60,000,000 ===');
  const t0s = Date.now();
  let nDone = 0, nUnres = 0;
  for (const b of candidates) {
    const key = `${b.sign}(${b.p},${b.q})`;
    const bm = branchModels.get(key);
    if (4n * bm.D < E15_NUMMAX) continue;
    const classes = e13EnumClasses(bm);
    let live = null;
    for (const cl of classes) { if (cl.type !== 'DEAD' && !cl.j2t && cl.lockOK) { live = cl; break; } }
    if (!live) { console.log(`  ${key}: no live class`); continue; }
    const t0 = Date.now();
    const jr = e15CF(bm.D, live.N, live.z, 60000000, 2, false);
    const ms = Date.now() - t0;
    if (jr.unresolved) {
      nUnres++;
      console.log(`  ${key} Dbits=${bm.D.toString(2).length} firstLive g=${live.g} z=${live.z} lam>60000000 UNRES(${jr.reason}) ms=${ms}`);
    } else {
      nDone++;
      console.log(`  ${key} Dbits=${bm.D.toString(2).length} firstLive g=${live.g} z=${live.z} lam=${jr.lam} mu=${jr.mu} principal=${jr.principal} ms=${ms}`);
    }
    console.error(`[e15-lams] ${key} done t=${Date.now() - t0s}ms`);
  }
  console.log(`S15-lams: resolved ${nDone}, unresolved-at-60M ${nUnres}`);
  console.log(`E15_TOTAL_BAD=${BAD}`);
  process.exit(0);
}

if (E15_MODE === 'cal' || E15_MODE === 'full' || E15_MODE === 'oosb' || E15_MODE === 'oos1' || E15_MODE === 'oos' || E15_MODE === 'constr') {
  console.log('=== S15 (E15): BigInt CF machine — out-of-scope 38 branches, boundD3 sharpening ===');
}

// ---------------- S15a: 合成較正 (e13 S7a と同一 scope・brute 総当たり ground truth) ----------------
if (E15_MODE === 'cal' || E15_MODE === 'full') {
  console.log('=== S15a: synthetic calibration (BigInt CF judge vs brute force, both directions; same scope as e13 S7a) ===');
  {
    const GAMMA_CAP = 6000;
    function isqrtN(n) { let r = Math.floor(Math.sqrt(n)); while (r * r > n) r--; while ((r + 1) * (r + 1) <= n) r++; return r; }
    function gcdN(a, b) { a = Math.abs(a); b = Math.abs(b); while (b) { const t = a % b; a = b; b = t; } return a; }
    let calDelta = 0, calPairs = 0, calZTot = 0, calPrin = 0, calBrute = 0, calConstr = 0, calBeyond = 0, calNoPrim = 0, calM1 = 0, maxLam = 0;
    for (let Delta = 2; Delta <= 90; Delta++) {
      const Db = BigInt(Delta);
      if (isqrtB(Db) * isqrtB(Db) === Db) continue;
      calDelta++;
      for (let N = -40; N <= 40; N++) {
        if (N === 0) continue;
        calPairs++;
        const Nb = BigInt(N), M = Math.abs(N);
        if (M === 1) calM1++;
        const zset = [];
        for (let zz = 0; zz < M; zz++) if (((zz * zz - Delta) % M + M) % M === 0) zset.push(zz);
        calZTot += zset.length;
        // 総当たり: 原始解 alpha^2 - Delta*gamma^2 = N, |gamma| <= CAP
        const bruteZ = new Set();
        for (let gy = -GAMMA_CAP; gy <= GAMMA_CAP; gy++) {
          if (gy === 0) continue;
          const rhs = N + Delta * gy * gy;
          if (rhs < 0) continue;
          const ax = isqrtN(rhs);
          if (ax * ax !== rhs) continue;
          for (const al of (ax === 0 ? [0] : [ax, -ax])) {
            if (gcdN(al, gy) !== 1) continue;
            check(gcdN(gy, M) === 1, `cal: primitive solution with gcd(gamma,M)>1 (D=${Delta},N=${N})`);
            const zsol = Number((((BigInt(al) * modinv(BigInt(gy), BigInt(M))) % BigInt(M)) + BigInt(M)) % BigInt(M));
            check(zset.includes(zsol), `cal: brute z ${zsol} not in zset (D=${Delta},N=${N})`);
            bruteZ.add(zsol);
          }
        }
        calBrute += bruteZ.size;
        for (const zz of zset) {
          const zb = BigInt(zz);
          let jr = e15CF(Db, Nb, zb, 400000, 2, false);
          check(!jr.unresolved, `cal: unresolved (D=${Delta},N=${N},z=${zz})`);
          if (jr.lam > maxLam) maxLam = jr.lam;
          if (jr.principal) {
            calPrin++;
            let ih = jr.firstPrimHit;
            if (ih < 0) {
              jr = e15CF(Db, Nb, zb, 4000000, 130);
              check(!jr.unresolved, `cal: unresolved ext (D=${Delta},N=${N},z=${zz})`);
              ih = jr.firstPrimHit;
            }
            if (ih >= 0) {
              const c = e15ConstructAt(Db, Nb, zb, ih);
              check(c.alpha * c.alpha - Db * c.gamma * c.gamma === Nb, `cal CONSTRUCTION: alpha^2-D*gamma^2 != N (D=${Delta},N=${N},z=${zz})`);
              check(gcdB(c.alpha, c.gamma) === 1n, `cal CONSTRUCTION: gcd(alpha,gamma) != 1 (D=${Delta},N=${N},z=${zz})`);
              check((((c.alpha - zb * c.gamma) % BigInt(M)) + BigInt(M)) % BigInt(M) === 0n, `cal CONSTRUCTION: alpha != z*gamma mod M (D=${Delta},N=${N},z=${zz})`);
              calConstr++;
            } else {
              calNoPrim++;
              check(false, `cal: principal but no primitive hit in extended window (D=${Delta},N=${N},z=${zz})`);
            }
            if (!bruteZ.has(zz)) calBeyond++;
          } else {
            check(!bruteZ.has(zz), `cal FALSE NEGATIVE: brute-realized z=${zz} judged not principal (D=${Delta},N=${N})`);
          }
        }
      }
    }
    console.log(`calibration: nonsquare Delta in [2,90]: ${calDelta}, (Delta,N) pairs: ${calPairs} (M=1: ${calM1}), z-classes: ${calZTot}`);
    console.log(`calibration: CF-principal: ${calPrin}, brute-realized (|gamma|<=${GAMMA_CAP}): ${calBrute}, all brute-realized judged principal: PASS (false negatives 0)`);
    console.log(`calibration: constructive verifications of CF-principal (equation+gcd+congruence all PASS): ${calConstr}, beyond brute cap: ${calBeyond}, no-primitive-hit: ${calNoPrim}, max cycle: ${maxLam}`);
    const m = calDelta === 81 && calPairs === 6480 && calZTot === 5372 && calPrin === 1901 && calBrute === 1889 && calConstr === 1901 && calBeyond === 12 && calNoPrim === 0 && maxLam === 12;
    console.log(`S15a published-value cross-check (81/6480/5372/1901/1889/1901/12/0/12): ${m ? 'MATCH' : 'MISMATCH'}`);
    check(m, 'e15 S15a: published-value cross-check mismatch');
  }
}

// ---------------- S15b: in-scope 差分較正 (e13CF double vs e15CF BigInt・全フィールド) ----------------
if (E15_MODE === 'cal' || E15_MODE === 'full') {
  console.log('=== S15b: in-scope differential calibration (e13CF double vs e15CF BigInt, all 57 branches, all classes, field-level) ===');
  {
    const g = { branches: 0, classes: 0, live: 0, pl: 0, unreal: 0, main: 0, flip: 0, both: 0, neither: 0, unres: 0, diff: 0 };
    let maxLamG = 0;
    for (const b of candidates) {
      const key = `${b.sign}(${b.p},${b.q})`;
      const bm = branchModels.get(key);
      if (4n * bm.D >= E15_NUMMAX) continue;
      g.branches++;
      const classes = e13EnumClasses(bm);
      g.classes += classes.length;
      let prinLive = 0, unreal = 0, catMain = 0, catFlip = 0, catBoth = 0, catNeither = 0, unres = 0, diff = 0, maxLam = 0;
      for (const cl of classes) {
        const live = cl.type !== 'DEAD' && !cl.j2t && cl.lockOK;
        if (live) g.live++;
        const j1 = e13CF(bm.D, cl.N, cl.z, E15_CAP, 2, false);
        const j2 = e15CF(bm.D, cl.N, cl.z, E15_CAP, 2, false);
        let d = 0;
        if (j1.unresolved !== j2.unresolved) d++;
        if (!j1.unresolved && !j2.unresolved) {
          if (j1.principal !== j2.principal) d++;
          if (j1.mu !== j2.mu) d++;
          if (j1.lam !== j2.lam) d++;
          if (j1.swIdx !== j2.swIdx) d++;
          if (j1.window !== j2.window) d++;
          if (j1.hits !== j2.hits) d++;
          if (j1.firstHit !== j2.firstHit) d++;
          if (j1.firstPrimHit !== j2.firstPrimHit) d++;
          if (j1.primHits !== j2.primHits) d++;
        }
        if (d > 0) {
          diff += d;
          console.log(`  [DIFF] ${key} g=${cl.g} z=${cl.z}: e13CF ${JSON.stringify(j1)} vs e15CF ${JSON.stringify(j2)}`);
        }
        const jr = j2;
        if (jr.unresolved) { unres++; g.unres++; continue; }
        if (jr.lam > maxLam) maxLam = jr.lam;
        if (jr.lam > maxLamG) maxLamG = jr.lam;
        if (jr.principal) {
          if (live) {
            prinLive++;
            const cat = e13CensusCat(cl);
            check(cat === 'main' || cat === 'flip' || cat === 'both' || cat === 'neither', `e15 ${key}: census cat ${cat} on live class`);
            if (cat === 'main') catMain++; else if (cat === 'flip') catFlip++; else if (cat === 'both') catBoth++; else catNeither++;
          }
        } else {
          if (live) unreal++;
        }
      }
      check(diff === 0, `e15 S15b ${key}: field diff ${diff} (e13CF vs e15CF)`);
      const row12 = e13E12Rows.get(key);
      if (row12) {
        check(prinLive === row12.pl, `e15 S15b ${key}: principal-live ${prinLive} != e12 ${row12.pl}`);
        check(unreal === row12.unreal, `e15 S15b ${key}: unrealized-live ${unreal} != e12 ${row12.unreal}`);
        check(catMain === row12.main && catFlip === row12.flip && catBoth === row12.both && catNeither === row12.neither,
          `e15 S15b ${key}: census ${catMain}/${catFlip}/${catBoth}/${catNeither} != e12 ${row12.main}/${row12.flip}/${row12.both}/${row12.neither}`);
      }
      g.pl += prinLive; g.unreal += unreal;
      g.main += catMain; g.flip += catFlip; g.both += catBoth; g.neither += catNeither;
      console.log(`  in ${key} classes=${classes.length} pl=${prinLive} census=${catMain}/${catFlip}/${catBoth}/${catNeither} unreal=${unreal} unres=${unres} diff=${diff}-required`);
      console.error(`[e15-S15b] ${key} done`);
    }
    check(g.branches === 57, `e15 S15b: in-scope branches ${g.branches} != 57`);
    check(g.classes === 36920, `e15 S15b: classes ${g.classes} != 36920`);
    check(g.live === 12972, `e15 S15b: live ${g.live} != 12972`);
    check(g.pl === 1060, `e15 S15b: principal-live ${g.pl} != 1060`);
    check(g.unreal === 11912, `e15 S15b: unrealized-live ${g.unreal} != 11912`);
    check(g.main === 301 && g.flip === 301 && g.both === 46 && g.neither === 412, `e15 S15b: census global ${g.main}/${g.flip}/${g.both}/${g.neither} != 301/301/46/412`);
    check(g.unres === 0, `e15 S15b: unresolved ${g.unres} != 0`);
    check(maxLamG === 1273422, `e15 S15b: global maxlam ${maxLamG} != 1273422`);
    console.log(`S15b: in-scope 57 branches / ${g.classes} classes, e13CF-vs-e15CF field diffs ${g.diff}, e15CF globals: pl=${g.pl} census=${g.main}/${g.flip}/${g.both}/${g.neither} unreal=${g.unreal} unres=${g.unres} maxlam=${maxLamG}`);
    console.log(`S15b cross-check vs pinned e12.log: 57/57 branch rows (pl/census/unrealized), global 1060/301/301/46/412/11912/0/1273422: ${BAD === 0 ? 'ALL MATCH' : 'MISMATCH (see [BAD] lines)'}`);
  }
}

// ---------------- S15c: out-of-scope 38 分岐の判定 ----------------
// mode 'oosb' (published): 判定セット 18 分岐の bound 対象類 (live ∧ hardFpp) のみを
//   判定する。Theorem B (K2036: realized ⟺ live ∧ principal) により、neither-orbit
//   上界の縮小には live ∧ hardFpp 類の principal 判定だけで十分 (これが exact neither
//   計数)。census main/flip/both (非 hardFpp の live 類) は本 mode では判定しない
//   (正直な開示・mode oos1 が将来扱う)。
// mode 'oos1': 判定セットの全 live 類を判定 (census 完全天・将来用)。
// mode 'oos': 全 38 分岐・全 live 類 (探索用・長時間)。
if (E15_MODE === 'oos' || E15_MODE === 'oos1' || E15_MODE === 'oosb' || E15_MODE === 'full') {
  console.log('=== S15c: out-of-scope (4*Delta-prime >= 2^53) 38 branches — BigInt CF judgment ===');
  if (E15_MODE === 'oos1' || E15_MODE === 'oosb' || E15_MODE === 'full') console.log(`S15c judged set: fixed list, ${E15_TIER1.size} branches (probe/lams-justified, see README)`);
  if (E15_MODE === 'oosb') console.log('S15c mode oosb: bound-targeted — only live∧hardFpp classes are judged (census main/flip/both of out-of-scope branches NOT judged this run)');
  const g = { branches: 0, classes: 0, live: 0, liveHardFpp: 0, pl: 0, unreal: 0, main: 0, flip: 0, both: 0, neither: 0, unres: 0, keptBound: 0, judgedBound: 0, judgedClasses: 0 };
  const t0s = Date.now();
  const oosNeither = []; // (key, cl, jr) for constructive follow-up
  for (const b of candidates) {
    const key = `${b.sign}(${b.p},${b.q})`;
    const bm = branchModels.get(key);
    if (4n * bm.D < E15_NUMMAX) continue;
    if ((E15_MODE === 'oos1' || E15_MODE === 'oosb' || E15_MODE === 'full') && !E15_TIER1.has(key)) continue;
    g.branches++;
    const classes = e13EnumClasses(bm);
    g.classes += classes.length;
    let nLive = 0, nLiveHFpp = 0;
    for (const cl of classes) {
      const live = cl.type !== 'DEAD' && !cl.j2t && cl.lockOK;
      if (live) { nLive++; if (cl.hardFpp) nLiveHFpp++; }
    }
    // 判定前検証: live∧hardFpp 計数は e11 boundD3 と一致しなければならない
    check(nLiveHFpp === (branchBoundD3.get(key) || 0), `e15 ${key}: live-hardFpp ${nLiveHFpp} != e11 boundD3 ${branchBoundD3.get(key) || 0}`);
    g.live += nLive; g.liveHardFpp += nLiveHFpp;
    let prinLive = 0, unreal = 0, catMain = 0, catFlip = 0, catBoth = 0, catNeither = 0, unres = 0, unresBound = 0;
    let maxLam = 0, maxWin = 0, judged = 0;
    for (const cl of classes) {
      const live = cl.type !== 'DEAD' && !cl.j2t && cl.lockOK;
      if (!live) continue; // DEAD/nolock/j2t 類は bound・census に寄与しない (未判定と開示)
      if (E15_MODE === 'oosb' || E15_MODE === 'full') {
        if (!cl.hardFpp) continue; // bound-targeted: hardFpp のみ
      }
      judged++;
      const jr = e15CF(bm.D, cl.N, cl.z, E15_CAP, 2, false);
      if (jr.unresolved) {
        unres++; g.unres++;
        if (cl.hardFpp) unresBound++;
        continue;
      }
      if (jr.lam > maxLam) maxLam = jr.lam;
      if (jr.window > maxWin) maxWin = jr.window;
      if (jr.principal) {
        prinLive++;
        const cat = e13CensusCat(cl);
        check(cat === 'main' || cat === 'flip' || cat === 'both' || cat === 'neither', `e15 ${key}: census cat ${cat} on live class`);
        if (cat === 'main') catMain++; else if (cat === 'flip') catFlip++; else if (cat === 'both') catBoth++; else {
          catNeither++;
          oosNeither.push({ key, bm, cl, jr });
        }
      } else {
        unreal++;
      }
    }
    g.judgedClasses += judged;
    const kept = unresBound;
    g.keptBound += kept;
    g.judgedBound += nLiveHFpp - unresBound;
    g.pl += prinLive; g.unreal += unreal; g.main += catMain; g.flip += catFlip; g.both += catBoth; g.neither += catNeither;
    console.log(`  OUT ${key} classes=${classes.length} live=${nLive} liveHFpp=${nLiveHFpp} judged=${judged} | pl=${prinLive} neither=${catNeither} main=${catMain} flip=${catFlip} both=${catBoth} unreal=${unreal} | maxlam=${maxLam} maxwin=${maxWin} unres=${unres} (bound kept ${kept})`);
    console.error(`[e15-S15c] ${key} done t=${Date.now() - t0s}ms`);
  }
  console.log(`S15c: out-of-scope branches ${g.branches}, classes ${g.classes}, live ${g.live}, live-hardFpp ${g.liveHardFpp}, judged ${g.judgedClasses}`);
  console.log(`S15c: principal-live(judged) ${g.pl}, unrealized(judged) ${g.unreal}, neither=${g.neither} main=${g.main} flip=${g.flip} both=${g.both}, unresolved ${g.unres}`);
  if (E15_MODE === 'oos') {
    check(g.branches === 38, `e15 S15c: out-of-scope branches ${g.branches} != 38`);
    check(g.liveHardFpp === 20020, `e15 S15c: live-hardFpp ${g.liveHardFpp} != 20020 (e11 boundD3 sum)`);
  } else {
    check(g.branches === E15_TIER1.size, `e15 S15c: judged-set branches ${g.branches} != ${E15_TIER1.size}`);
  }
  // ---------------- S15d: 大域集計 (上界の直接縮小) ----------------
  console.log('=== S15d: global bound aggregation ===');
  if (E15_MODE === 'oosb') check(g.judgedClasses === g.liveHardFpp, `e15 S15d: oosb judged ${g.judgedClasses} != live-hardFpp ${g.liveHardFpp}`);
  const exactNeitherTotal = 412 + g.neither;
  const newBound = exactNeitherTotal + g.keptBound;
  const unjudgedBranchBound = 20020 - g.judgedBound - g.keptBound;
  console.log(`in-scope exact neither (e12/e13, reproduced in S15b): 412`);
  console.log(`judged out-of-scope exact neither (this run): ${g.neither}`);
  console.log(`out-of-scope unresolved classes (bound kept): ${g.keptBound}`);
  console.log(`out-of-scope unjudged branches (bound kept as boundD3): ${unjudgedBranchBound}`);
  console.log(`neither-orbit bound: 20432 (e12: exact 412 + boundD3 20020) -> ${newBound + unjudgedBranchBound} (exact ${exactNeitherTotal} + kept ${g.keptBound + unjudgedBranchBound}) [judged portion: exact ${g.neither} + kept ${g.keptBound} of ${g.liveHardFpp}]`);
  check(g.unres === 0 || g.keptBound > 0, 'e15 S15d: unresolved classes must keep their bound contribution');
  check(unjudgedBranchBound >= 0, 'e15 S15d: unjudged branch bound negative');
  console.log(`E15_TOTAL_BAD=${BAD}`);
}

// ---------------- constr: 判定セット neither 類の構成的点 (別パス・将来用) ----------------
if (E15_MODE === 'constr') {
  console.log('=== S15-constr: constructive points for out-of-scope neither classes (judged set) ===');
  console.log('(mode constr re-judges judged-set live∧hardFpp classes with wantFarPrim to obtain firstPrimHit, then constructs explicit coordinates)');
  let nOk = 0, nSkip = 0, nTot = 0;
  const t0s = Date.now();
  for (const b of candidates) {
    const key = `${b.sign}(${b.p},${b.q})`;
    const bm = branchModels.get(key);
    if (4n * bm.D < E15_NUMMAX) continue;
    if (!E15_TIER1.has(key)) continue;
    const classes = e13EnumClasses(bm);
    for (const cl of classes) {
      const live = cl.type !== 'DEAD' && !cl.j2t && cl.lockOK;
      if (!live || !cl.hardFpp) continue;
      nTot++;
      const jr = e15CF(bm.D, cl.N, cl.z, E15_CAP, 2, true);
      if (jr.unresolved || !jr.principal) { nSkip++; continue; }
      const cat = e13CensusCat(cl);
      if (cat !== 'neither') { nSkip++; continue; }
      let ih = jr.firstPrimHit;
      if (ih < 0 || ih > E15_TARGET_CONSTR_CAP) { nSkip++; continue; }
      const c = e15ConstructAt(bm.D, cl.N, cl.z, ih);
      check(c.alpha * c.alpha - bm.D * c.gamma * c.gamma === cl.N, `e15 constr ${key}: equation fail (g=${cl.g},z=${cl.z})`);
      check(gcdB(c.alpha, c.gamma) === 1n, `e15 constr ${key}: gcd fail (g=${cl.g},z=${cl.z})`);
      check((((c.alpha - cl.z * c.gamma) % cl.M) + cl.M) % cl.M === 0n, `e15 constr ${key}: congruence fail (g=${cl.g},z=${cl.z})`);
      check((cl.g * c.alpha) % bm.aL === 0n, `e15 constr ${key}: aL !| g*alpha (g=${cl.g},z=${cl.z})`);
      nOk++;
      console.log(`  ${key} g=${cl.g} z=${cl.z}: firstPrimHit=${ih} alpha/gamma digits=${c.alpha.toString().length}/${c.gamma.toString().length} [verified]`);
    }
    console.error(`[e15-constr] ${key} done t=${Date.now() - t0s}ms`);
  }
  console.log(`S15-constr: verified ${nOk}, skipped ${nSkip} (of ${nTot} judged-set live∧hardFpp classes; skips = non-principal / non-neither / firstPrimHit beyond cap — honest disclosure)`);
  console.log(`E15_TOTAL_BAD=${BAD}`);
}
