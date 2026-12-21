// e13CF 差分テスト: 旧 Brent 実装 vs 新 (Galois reduced + 周期代数) 実装
// 両者の出す全フィールド (principal/firstHit/firstPrimHit/mu/lam/swIdx/window/hits/primHits) が
// 多様な (D,N,z,cycles) で一致することを検証する。wantFarPrim は常に true（完全セマンティクス）。
const E13_SWEEP_CONSTR_CAP = 25000;
function isqrtB(n) { // BigInt isqrt
  if (n < 0n) throw new Error('neg');
  if (n < 2n) return n;
  let x = 1n << (BigInt(n.toString(2).length) / 2n + 1n);
  for (;;) { const y = (x + n / x) >> 1n; if (y >= x) break; x = y; }
  return x;
}
function factorize(n) { // Number -> [[p,e],...]
  const out = []; let m = n;
  for (let p = 2; p * p <= m; p++) { let e = 0; while (m % p === 0) { m /= p; e++; } if (e) out.push([p, e]); }
  if (m > 1) out.push([m, 1]);
  return out;
}
function e13Floordiv(a, b) { const q = a / b, r = a % b; return (r !== 0n && a < 0n) ? q - 1n : q; }
const e13SqrtCache = new Map();
function e13Sqrt(D) { const k = D.toString(); let v = e13SqrtCache.get(k); if (v === undefined) { v = isqrtB(D); e13SqrtCache.set(k, v); } return v; }
const e13PrimCache = new Map();
function e13Prims(N) {
  const k = N.toString(); let v = e13PrimCache.get(k);
  if (v === undefined) { const M = N < 0n ? -N : N; v = []; for (const [p, e] of factorize(Number(M))) if (e >= 2) v.push(p); e13PrimCache.set(k, v); }
  return v;
}
const e13qmA = new Float64Array(32), e13qmB = new Float64Array(32);
function e13CF_old(D, N, z, capSteps, cycles) {
  // D: BigInt Δ'（4D<2^53）, N: BigInt 符号付き≠0, z: BigInt in [0,M), z²≡D mod M
  // 戻り値: { unresolved, principal, firstHit, firstPrimHit, mu, lam, swIdx, window, hits, primHits }
  const s = e13Sqrt(D), sN = Number(s), DN = Number(D);
  const prims = e13Prims(N);
  const np = prims.length;
  // ---- phase A: BigInt walk [0, swIdx) + hit 検出 ----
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
  // ---- phase B: Brent（うさぎは連続歩行なので qm 追跡・hit 検出を兼ねる）----
  let hp = Number(Pb), hq = Number(Qb);
  let tp = hp, tq = hq;
  let power = 1, lamc = 1, hare = swIdx, steps = 0;
  const stepH = () => {
    const a = hq > 0 ? Math.floor((hp + sN) / hq) : -Math.floor((hp + sN) / -hq) - 1;
    for (let t = 0; t < np; t++) {
      const l = prims[t], am = a % l;
      const qn = (am * e13qmA[t] + e13qmB[t]) % l;
      e13qmB[t] = e13qmA[t]; e13qmA[t] = qn;
    }
    const Pn = a * hq - hp; const Qn = (DN - Pn * Pn) / hq; hp = Pn; hq = Qn; hare++;
    if (hq === (hare % 2 === 0 ? 1 : -1)) {
      hits++; if (firstHit < 0) firstHit = hare - 1;
      let prim = true;
      for (let t = 0; t < np; t++) if (e13qmA[t] === 0) { prim = false; break; }
      if (prim) { primHits++; if (firstPrimHit < 0) firstPrimHit = hare - 1; }
    }
  };
  stepH(); steps++;
  while (!(hp === tp && hq === tq)) {
    if (power === lamc) { tp = hp; tq = hq; power *= 2; lamc = 0; }
    stepH(); lamc++; steps++;
    if (steps > capSteps) return { unresolved: true, reason: 'brent' };
  }
  const lam = lamc;
  // mu 探索（状態のみ、qm 不要: 範囲はうさぎ歩行と重複）
  let p2 = Number(Pb), q2 = Number(Qb), p1 = p2, q1 = q2;
  for (let k = 0; k < lam; k++) {
    const a = q1 > 0 ? Math.floor((p1 + sN) / q1) : -Math.floor((p1 + sN) / -q1) - 1;
    const Pn = a * q1 - p1; q1 = (DN - Pn * Pn) / q1; p1 = Pn;
  }
  let mu = 0;
  while (!(p1 === p2 && q1 === q2)) {
    { const a = q2 > 0 ? Math.floor((p2 + sN) / q2) : -Math.floor((p2 + sN) / -q2) - 1;
      const Pn = a * q2 - p2; q2 = (DN - Pn * Pn) / q2; p2 = Pn; }
    { const a = q1 > 0 ? Math.floor((p1 + sN) / q1) : -Math.floor((p1 + sN) / -q1) - 1;
      const Pn = a * q1 - p1; q1 = (DN - Pn * Pn) / q1; p1 = Pn; }
    mu++; steps++;
    if (steps > capSteps) return { unresolved: true, reason: 'brent-mu' };
  }
  // ---- 窓までうさぎ歩行を継続 ----
  const window = swIdx + mu + cycles * lam + 128;
  while (hare < window) {
    stepH(); steps++;
    if (steps > capSteps) return { unresolved: true, reason: 'window' };
  }
  return { unresolved: false, principal: hits > 0, firstHit, firstPrimHit, mu, lam, swIdx, window, hits, primHits };
}
function e13CF_new(D, N, z, capSteps, cycles, wantFarPrim) {
  // D: BigInt Δ'（4D<2^53）, N: BigInt 符号付き≠0, z: BigInt in [0,M), z²≡D mod M
  // 戻り値: { unresolved, principal, firstHit, firstPrimHit, mu, lam, swIdx, window, hits, primHits }
  const s = e13Sqrt(D), sN = Number(s), DN = Number(D);
  const prims = e13Prims(N);
  const np = prims.length;
  // ---- phase A: BigInt walk [0, swIdx) + hit 検出 ----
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
  // ---- phase B1: swIdx から最初の reduced 状態 r まで（qm・hit 検出つき歩行）----
  // Galois: reduced ⟹ 純周期。よって μ = r（最初の reduced index）、λ = S_r への最初の戻り。
  // reduced (Q>0): 1<=Q<=2s+1, P+Q>=s+1, P<=s, P+s>=Q（最後は x>1。index>=1 の状態では自動）
  const redHi = 2 * sN + 1;
  let hp = Number(Pb), hq = Number(Qb), hare = swIdx, steps = 0;
  let r = (hq >= 1 && hq <= redHi && hp + hq >= sN + 1 && hp <= sN && hp + sN >= hq) ? hare : -1;
  while (r < 0) {
    const a = hq > 0 ? Math.floor((hp + sN) / hq) : -Math.floor((hp + sN) / -hq) - 1;
    for (let t = 0; t < np; t++) {
      const l = prims[t], am = a % l;
      const qn = (am * e13qmA[t] + e13qmB[t]) % l;
      e13qmB[t] = e13qmA[t]; e13qmA[t] = qn;
    }
    const Pn = a * hq - hp; const Qn = (DN - Pn * Pn) / hq; hp = Pn; hq = Qn; hare++; steps++;
    if (hq === (hare % 2 === 0 ? 1 : -1)) {
      hits++; if (firstHit < 0) firstHit = hare - 1;
      let prim = true;
      for (let t = 0; t < np; t++) if (e13qmA[t] === 0) { prim = false; break; }
      if (prim) { primHits++; if (firstPrimHit < 0) firstPrimHit = hare - 1; }
    }
    if (steps > capSteps) return { unresolved: true, reason: 'redwalk' };
    if (hq >= 1 && hq <= redHi && hp + hq >= sN + 1 && hp <= sN && hp + sN >= hq) r = hare;
  }
  // v_r（qm 対）と、cycle 上の |Q|=1 イベント位置表（(p, σ) のみ。qm は歩行中のものを使う）
  const vrA = e13qmA.slice(0, np), vrB = e13qmB.slice(0, np);
  const evP = [], evS = [];
  if (hq === 1 || hq === -1) { evP.push(r); evS.push(hq); }
  // ---- phase B2: cycle 歩行 [r, r+λ): qm・k=0/戻り状態の hit 検出・イベント記録 ----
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
    if (hq === (hare % 2 === 0 ? 1 : -1)) {
      hits++; if (firstHit < 0) firstHit = hare - 1;
      let prim = true;
      for (let t = 0; t < np; t++) if (e13qmA[t] === 0) { prim = false; break; }
      if (prim) { primHits++; if (firstPrimHit < 0) firstPrimHit = hare - 1; }
    }
    if (hp === Pr && hq === Qr) { lam = hare - r; break; }
    if (hq === 1 || hq === -1) { evP.push(hare); evS.push(hq); }
    if (steps > capSteps) return { unresolved: true, reason: 'cycle' };
  }
  const mu = r - swIdx;
  const window = swIdx + mu + cycles * lam + 128;
  if (lam <= 256) {
    // ---- 窓まで直接歩行（検出範囲 [swIdx+1, window] は旧実装と同一）----
    while (hare < window) {
      const a = hq > 0 ? Math.floor((hp + sN) / hq) : -Math.floor((hp + sN) / -hq) - 1;
      for (let t = 0; t < np; t++) {
        const l = prims[t], am = a % l;
        const qn = (am * e13qmA[t] + e13qmB[t]) % l;
        e13qmB[t] = e13qmA[t]; e13qmA[t] = qn;
      }
      const Pn = a * hq - hp; const Qn = (DN - Pn * Pn) / hq; hp = Pn; hq = Qn; hare++; steps++;
      if (hq === (hare % 2 === 0 ? 1 : -1)) {
        hits++; if (firstHit < 0) firstHit = hare - 1;
        let prim = true;
        for (let t = 0; t < np; t++) if (e13qmA[t] === 0) { prim = false; break; }
        if (prim) { primHits++; if (firstPrimHit < 0) firstPrimHit = hare - 1; }
      }
      if (steps > capSteps) return { unresolved: true, reason: 'window' };
    }
  } else {
    // ---- 周期代数（firing）: k>=1 出現の発火判定は qm 不要 ----
    // (p=r, k=1) は戻り状態として B2 で歩行検出済み。検出範囲 idx <= window は旧実装と同一。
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
      // 原始性は自明（すべて原始的）: firstPrimHit = firstHit, primHits = hits
      if (firstPrimHit < 0 && firstHit >= 0) firstPrimHit = firstHit;
      primHits = hits;
    } else if (wantFarPrim || lam <= E13_SWEEP_CONSTR_CAP) {
      // ---- 遠方出現の原始性: v_{p+kλ} = W_p·T^k·v_r（mod ℓ）。pass-2 で T/W_p を構築 ----
      // pass-2: 現在位置は S_r。W（[r..p) 積）を累積し r+λ まで再歩行（qm・hit 検出なし）
      const T = new Float64Array(np * 4), W = new Float64Array(np * 4);
      for (let t = 0; t < np; t++) { W[t * 4] = 1; W[t * 4 + 3] = 1; }
      const evW = [W.slice()]; // 位置 r の W = I
      let p2 = hp, q2 = hq; // = S_r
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

// ---- 差分テスト駆動 v2: 厳密窓参照実装との比較 ----
// 参照: phase A (旧と同一) + [swIdx+1, window] を全歩行して hit 検出（ドキュメントされた窓 semantics）。
// 検証: (1) 新旧の mu/lam/swIdx/window は完全一致 (2) 新は参照に全フィールドで完全一致
//       (3) 旧は参照以上（Brent の衝突点まで歩くための overshoot は想定内: 参照との差を報告のみ）
function refCF(D, N, z, capSteps, cycles, mu, lam, swIdx) {
  const s = isqrtB(D), sN = Number(s), DN = Number(D);
  const prims = e13Prims(N); const np = prims.length;
  let Pb = -z, Qb = N, iA = 0, sw = -1;
  let hits = 0, primHits = 0, firstHit = -1, firstPrimHit = -1;
  for (let t = 0; t < np; t++) { e13qmA[t] = 0; e13qmB[t] = 1 % prims[t]; }
  while (iA < 64) {
    if (Qb > 0n && Qb <= 2n * s + 2n && (Pb < 0n ? -Pb : Pb) <= 4n * s + 2n) { sw = iA; break; }
    const a = Qb > 0n ? e13Floordiv(Pb + s, Qb) : -e13Floordiv(Pb + s, -Qb) - 1n;
    for (let t = 0; t < np; t++) { const l = prims[t], lB = BigInt(l); const am = Number(((a % lB) + lB) % lB); const qn = (am * e13qmA[t] + e13qmB[t]) % l; e13qmB[t] = e13qmA[t]; e13qmA[t] = qn; }
    const Pn = a * Qb - Pb; const Qn = (D - Pn * Pn) / Qb; Pb = Pn; Qb = Qn; iA++;
    if (Qb === (iA % 2 === 0 ? 1n : -1n)) {
      hits++; if (firstHit < 0) firstHit = iA - 1;
      let prim = true;
      for (let t = 0; t < np; t++) if (e13qmA[t] === 0) { prim = false; break; }
      if (prim) { primHits++; if (firstPrimHit < 0) firstPrimHit = iA - 1; }
    }
  }
  if (sw < 0) return { unresolved: true };
  const window = sw + mu + cycles * lam + 128;
  let hp = Number(Pb), hq = Number(Qb), hare = sw;
  while (hare < window) {
    const a = hq > 0 ? Math.floor((hp + sN) / hq) : -Math.floor((hp + sN) / -hq) - 1;
    for (let t = 0; t < np; t++) { const l = prims[t], am = a % l; const qn = (am * e13qmA[t] + e13qmB[t]) % l; e13qmB[t] = e13qmA[t]; e13qmA[t] = qn; }
    const Pn = a * hq - hp; const Qn = (DN - Pn * Pn) / hq; hp = Pn; hq = Qn; hare++;
    if (hq === (hare % 2 === 0 ? 1 : -1)) {
      hits++; if (firstHit < 0) firstHit = hare - 1;
      let prim = true;
      for (let t = 0; t < np; t++) if (e13qmA[t] === 0) { prim = false; break; }
      if (prim) { primHits++; if (firstPrimHit < 0) firstPrimHit = hare - 1; }
    }
  }
  return { unresolved: false, principal: hits > 0, firstHit, firstPrimHit, hits, primHits, window, mu, lam, swIdx };
}
let tested = 0, bigLam = 0, newMism = 0, structMism = 0, oldOver = 0, oldMism = 0, capTested = 0, capMism = 0;
const Ms = [97, 101, 77, 125, 64, 45];
const Ns = [1n, -1n, 5n, -5n, 25n, 245n, -49n, 8n, 97n, 3n];
for (const M of Ms) {
  for (let zi = 0; zi < 4; zi++) {
    const z = BigInt((zi * 37 + 11) % M);
    for (const N of Ns) {
      for (let k = 1; k <= 5; k++) {
        const D = z * z + N * BigInt(M) * BigInt(k * 977);
        if (D <= 0n) continue;
        const s = isqrtB(D); if (s * s === D) continue;
        if (4n * D >= 9007199254740992n) continue;
        for (const cycles of [2, 130]) {
          const jn = e13CF_new(D, N, z, 3000000, cycles, true);
          const jo = e13CF_old(D, N, z, 3000000, cycles);
          tested++;
          if (jn.unresolved !== jo.unresolved) { structMism++; console.log(`STRUCT-UNRES D=${D} N=${N} z=${z}`); continue; }
          if (jn.unresolved) continue;
          if (jn.mu !== jo.mu || jn.lam !== jo.lam || jn.swIdx !== jo.swIdx || jn.window !== jo.window) {
            structMism++; if (structMism <= 8) console.log(`STRUCT D=${D} N=${N} z=${z} cyc=${cycles} new=${jn.mu},${jn.lam},${jn.swIdx},${jn.window} old=${jo.mu},${jo.lam},${jo.swIdx},${jo.window}`);
          }
          if (jn.lam > 256) bigLam++;
          const rf = refCF(D, N, z, 3000000, cycles, jn.mu, jn.lam, jn.swIdx);
          const okNew = jn.principal === rf.principal && jn.firstHit === rf.firstHit && jn.firstPrimHit === rf.firstPrimHit && jn.hits === rf.hits && jn.primHits === rf.primHits;
          if (!okNew) { newMism++; if (newMism <= 12) console.log(`NEW-vs-REF D=${D} N=${N} z=${z} cyc=${cycles} lam=${jn.lam}\n  new=${JSON.stringify(jn)}\n  ref=${JSON.stringify(rf)}`); }
          if (jo.hits > rf.hits || jo.primHits > rf.primHits) oldOver++;
          const okOld = jo.principal === rf.principal && jo.firstHit === rf.firstHit && (jo.firstPrimHit === rf.firstPrimHit || jo.firstPrimHit > rf.window);
          if (!okOld) { oldMism++; if (oldMism <= 8) console.log(`OLD-ANOM D=${D} N=${N} z=${z} cyc=${cycles}\n  old=${JSON.stringify(jo)}\n  ref=${JSON.stringify(rf)}`); }
          // wantFarPrim=false の掃き出しパス: cap 意味論のみ比較
          const jf = e13CF_new(D, N, z, 3000000, cycles, false);
          capTested++;
          const capSem = jr => (jr.firstPrimHit >= 0 && jr.firstPrimHit <= E13_SWEEP_CONSTR_CAP);
          const fullEq = jf.principal === rf.principal && jf.firstHit === rf.firstHit && jf.mu === rf.mu && jf.lam === rf.lam && jf.swIdx === rf.swIdx && jf.window === rf.window && jf.hits === rf.hits && jf.unresolved === rf.unresolved;
          if (!fullEq || capSem(jf) !== capSem(rf)) { capMism++; if (capMism <= 12) console.log(`CAP-MISMATCH D=${D} N=${N} z=${z} cyc=${cycles} lam=${jn.lam} far=${JSON.stringify(jf)}\n  ref=${JSON.stringify(rf)}`); }
        }
      }
    }
  }
}
console.log(`e13CF diff v2: tested=${tested} (lam>256: ${bigLam})`);
console.log(`structural (mu/lam/swIdx/window) mismatches: ${structMism}`);
console.log(`NEW vs strict-window reference: mismatches=${newMism}`);
console.log(`OLD overshoot cases (hits beyond window): ${oldOver}; OLD anomalies vs ref: ${oldMism}`);
console.log(`wantFarPrim=false path: tested=${capTested} cap-semantics+full-firing mismatches=${capMism}`);
