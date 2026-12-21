
// ============================================================================
// E13 block — 構成的ゲーム点 + 独立CF（連分数）principal機械
//
// e11 S0-S6 をそのまま再実行した直後に連結されて動く（make_e13.py が生成）。
//   S7pre : 第9入力 e12.log の sha256 ピン照合 + 57分岐行・既知点詳細の解析
//   S7a  : 合成較正（独立CF判定 vs 総当たり、双方向、構成的検証）
//   S7b/S7c : 全 in-scope（4Δ'<2^53）分岐の全クラス CF 判定 + e12.log 行との全列照合
//   S8   : 6目標分岐の全 principal-live 類の構成的ゲーム点（方程式・gcd・合同・
//          (E)・gcd(X,r)=g・z契約・点cls=census の全機械検証、neither座標の印刷）
//   S9   : realized × hardness クロス集計 + K2012系（系F′⊂系F″）の機械検証
//   S10  : サマリ
//
// CF法の数学（S7aで数値検証、READMEに証明概略）:
//   x0 = (√Δ' - z)/N（P0=-z, Q0=N, N符号付き, M=|N|, z²≡Δ' mod M）の
//   収束分数 p_i/q_i は恒等式
//     (N p_i + z q_i)² - Δ' q_i² = (-1)^(i+1) N Q_{i+1}
//   を満たす。hit（Q_{i+1} = (-1)^(i+1)）⟺ 方程式 α²-Δ'γ²=N（α=Np_i+zq_i,
//   γ=q_i>0, α≡zγ mod M は自動）の整数解の存在。原始性は gcd(α,γ)=gcd(N,q_i)
//   なので ℓ²|N の素数のみ q_i mod ℓ を追跡。principal（原始解の存在）⟹
//   単位軌道の深い正要素へ Legendre |x0-p/q|<1/(2q²) ⟹ 収束分数 ⟹ hit、
//   位相は周期 λ で再帰するので窓 [0, sw+μ+2λ+128) で完全（奇数λのパリティまで覆う）。
//   逆に hit ⟹ 解の存在（構成的）。判定は「hit あり」（原始性不問）、
//   構成には第一原始 hit を使う。
// 決定論的: 乱数不使用・Map挿入順・固定順・double演算は整数厳密（スコープ内）。
// ============================================================================

console.log('=== S7 (E13): constructive points + independent CF principal machine ===');
const E13_NUMMAX = 9007199254740992n; // 2^53 (e12 と同じスコープ: 4Δ' < 2^53)
const E13_CAP = 12000000;             // per-class step cap (Brent + hare walk)
const E13_SWEEP_CONSTR_CAP = 25000;   // sweep構成的検証の hit index 上限
const E13_TARGET_CONSTR_CAP = 400000; // 目標構成的点の hit index 上限

// ---- 第9入力ピン: e12.log ----
const E13_E12LOG_PIN = 'f13a903ad1a6680bfc3f244f585bcc673115e76cad4818ed27758975d955b37d';
{
  const buf = fs.readFileSync(path.join(INPUT_DIR, 'e12.log'));
  const h = crypto.createHash('sha256').update(buf).digest('hex');
  check(h === E13_E12LOG_PIN, `e13: e12.log sha256 mismatch: ${h}`);
  console.log(`e12.log sha256=${h} ${h === E13_E12LOG_PIN ? '[PIN OK]' : '[PIN FAIL]'}`);
}

// ---- e12.log 行・詳細の解析 ----
const e13E12Rows = new Map();
const e13E12Details = new Map();
{
  const txt = fs.readFileSync(path.join(INPUT_DIR, 'e12.log'), 'utf8');
  let ndet = 0;
  for (const line of txt.split('\n')) {
    const m = line.match(/^  (pos|neg)\((\d+),(\d+)\) classes=(\d+) DEAD=(\d+) live=(\d+) hardFpp=(\d+) D2=(\d+) D3=(\d+) boundD3=(\d+) \| principal-live=(\d+) census main=(\d+) flip=(\d+) both=(\d+) neither=(\d+) unrealized-live=(\d+) \| cycle=(\d+) constr=(\d+)$/);
    if (m) {
      e13E12Rows.set(`${m[1]}(${m[2]},${m[3]})`, {
        classes: +m[4], DEAD: +m[5], live: +m[6], hardFpp: +m[7], D2: +m[8], D3: +m[9], boundD3: +m[10],
        pl: +m[11], main: +m[12], flip: +m[13], both: +m[14], neither: +m[15], unreal: +m[16], cycle: +m[17], constr: +m[18],
      });
      continue;
    }
    const d = line.match(/^  (pos|neg)\((\d+),(\d+)\) (rep|pt)\((-?\d+),(-?\d+)\) g=(\d+) z=(\d+) cat=(\w+)/);
    if (d) {
      const key = `${d[1]}(${d[2]},${d[3]})`;
      if (!e13E12Details.has(key)) e13E12Details.set(key, []);
      e13E12Details.get(key).push({ kind: d[4], w: BigInt(d[5]), r: BigInt(d[6]), g: BigInt(d[7]), z: BigInt(d[8]), cat: d[9] });
      ndet++;
    }
  }
  check(e13E12Rows.size === 57, `e13: e12.log branch rows ${e13E12Rows.size} != 57`);
  console.log(`e12.log parsed: branch rows=${e13E12Rows.size}, known-point details=${ndet}`);
}

// ---- CF 機械 ----
function e13Floordiv(a, b) { // floor(a/b), b > 0
  const q = a / b, r = a % b;
  return (r !== 0n && a < 0n) ? q - 1n : q;
}
const e13SqrtCache = new Map();
function e13Sqrt(D) {
  const k = D.toString();
  let v = e13SqrtCache.get(k);
  if (v === undefined) { v = isqrtB(D); e13SqrtCache.set(k, v); }
  return v;
}
const e13PrimCache = new Map();
function e13Prims(N) { // N 符号付き: ℓ²|N の素数リスト（Number）
  const k = N.toString();
  let v = e13PrimCache.get(k);
  if (v === undefined) {
    const M = N < 0n ? -N : N;
    v = [];
    for (const [p, e] of factorize(M)) if (e >= 2) v.push(Number(p));
    e13PrimCache.set(k, v);
  }
  return v;
}
const e13qmA = new Float64Array(32), e13qmB = new Float64Array(32);

function e13CF(D, N, z, capSteps, cycles, wantFarPrim) {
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

// ---- 構成: step iTarget まで収束分数を BigInt で歩き (alpha, gamma) を返す ----
function e13ConstructAt(D, N, z, iTarget, swIdx) {
  const s = e13Sqrt(D), sN = Number(s), DN = Number(D);
  let P = -z, Q = N;
  let pm2 = 0n, pm1 = 1n, qm2 = 1n, qm1 = 0n;
  let i = 0;
  for (; i < swIdx && i <= iTarget; i++) {
    const a = Q > 0n ? e13Floordiv(P + s, Q) : -e13Floordiv(P + s, -Q) - 1n;
    const p = a * pm1 + pm2, q = a * qm1 + qm2;
    pm2 = pm1; pm1 = p; qm2 = qm1; qm1 = q;
    const Pn = a * Q - P; const Qn = (D - Pn * Pn) / Q; P = Pn; Q = Qn;
  }
  if (i <= iTarget) {
    let Pd = Number(P), Qd = Number(Q);
    for (; i <= iTarget; i++) {
      const a = Qd > 0 ? Math.floor((Pd + sN) / Qd) : -Math.floor((Pd + sN) / -Qd) - 1;
      const aB = BigInt(a);
      const p = aB * pm1 + pm2, q = aB * qm1 + qm2;
      pm2 = pm1; pm1 = p; qm2 = qm1; qm1 = q;
      const Pn = a * Qd - Pd; const Qn = (DN - Pn * Pn) / Qd; Pd = Pn; Qd = Qn;
    }
  }
  return { alpha: N * pm1 + z * qm1, gamma: qm1 };
}

// ---- クラス列挙（e11 comps 構造の独立再実装、e11/e12 計数と照合）----
// CRT（BigInt、ペアワイズ互いに素な法）
function e13Crt(rems, mods) {
  let x = 0n, mod = 1n;
  for (let i = 0; i < mods.length; i++) {
    const t = (((rems[i] - x) % mods[i]) + mods[i]) % mods[i] * modinv(mod % mods[i], mods[i]) % mods[i];
    x = x + mod * t; mod *= mods[i];
  }
  return { x, mod };
}
function e13EnumClasses(bm) {
  const { comps, heavy, twoIdx, twoT, b, aL, cL, Np, D } = bm;
  const unitIdx = [];
  comps.forEach((c, i) => { const k = c[0].kind; if (k === 'u2' || k === 'uo' || k === 'u3') unitIdx.push(i); });
  const sizes = comps.map(c => c.length);
  const total = sizes.reduce((x, y) => x * y, 1);
  const out = new Array(total);
  const heavyIdx = heavy.map(h => comps.findIndex(c => c[0].p === h.p));
  const idx = new Array(comps.length).fill(0);
  for (let n = 0; n < total; n++) {
    let t = n;
    for (let i = 0; i < comps.length; i++) { idx[i] = t % sizes[i]; t = (t / sizes[i]) | 0; }
    let dead = false, hasP = false, hasM = false, allE = true, sidePE = false, sideME = false, sidePC = false, sideMC = false, nDec = 0, j2t = false;
    for (const ui of unitIdx) {
      const c = comps[ui][idx[ui]];
      if (c.dead) dead = true;
      if (c.sigma === 1) { hasP = true; nDec++; if (c.ehard) sidePE = true; if (c.chard) sidePC = true; if (!c.ehard) allE = false; }
      else if (c.sigma === -1) { hasM = true; nDec++; if (c.ehard) sideME = true; if (c.chard) sideMC = true; if (!c.ehard) allE = false; }
    }
    if (twoIdx >= 0) { const c = comps[twoIdx][idx[twoIdx]]; if (c.j === twoT) j2t = true; }
    const type = dead ? 'DEAD' : (hasP && hasM ? 'MIXED' : (nDec === 0 ? 'PURE0' : (hasP ? 'PURE+1' : 'PURE-1')));
    const hardF = type === 'MIXED' && allE;
    const hardFp = type === 'MIXED' && sidePE && sideME;
    const hardFpp = type === 'MIXED' && sidePC && sideMC;
    let lockOK = true;
    for (let hi = 0; hi < heavy.length; hi++) {
      const h = heavy[hi], c = comps[heavyIdx[hi]][idx[heavyIdx[hi]]];
      if (c.j !== 0) lockOK = false;
      else if (c.z % powB(h.p, BigInt(h.vAL)) !== 0n) lockOK = false;
    }
    let g = 1n;
    const rems = [], mods = [];
    for (let i = 0; i < comps.length; i++) {
      const c = comps[i][idx[i]];
      if (c.j > 0) g *= powB(c.p, BigInt(c.j));
      if (c.m >= 1) { const pm = powB(c.p, BigInt(c.m)); mods.push(pm); rems.push(((c.z % pm) + pm) % pm); }
    }
    const gg = g * g;
    check(Np % gg === 0n, `e13 ${b.sign}(${b.p},${b.q}): g^2 !| |N'|`);
    const M = Np / gg;
    const N = (aL * cL) / gg;
    let z = 0n;
    if (mods.length > 0) {
      const r = e13Crt(rems, mods);
      check(r.mod === M, `e13: CRT modulus ${r.mod} != M ${M}`);
      z = r.x;
    } else {
      check(M === 1n, `e13: no CRT constraints but M=${M}`);
    }
    check(z >= 0n && z < M, 'e13: z range');
    check((((z * z - D) % M) + M) % M === 0n, 'e13: z^2 != Delta mod M');
    out[n] = { type, hardF, hardFp, hardFpp, j2t, lockOK, g, M, N, z, sidePC, sideMC };
  }
  return out;
}

// census 類別（K2012 系I / K2022 系L,M,N; e12 censusCatE12 と同じ数学の独立実装）
function e13CensusCat(cl) {
  if (cl.type === 'MIXED') {
    if (cl.hardFpp) return 'neither';
    if (!cl.sidePC) return 'main';
    if (!cl.sideMC) return 'flip';
    return 'X';
  }
  if (cl.type === 'PURE0') return 'both';
  if (cl.type === 'PURE+1') return cl.sidePC ? 'flip' : 'both';
  if (cl.type === 'PURE-1') return cl.sideMC ? 'main' : 'both';
  return 'DEAD';
}

// 点レベル cls: s+=r+3w, s-=r-3w の C での割り切れ
function e13VpZ(n, p) {
  if (n === 0n) return 1000000;
  let x = n < 0n ? -n : n, v = 0;
  while (x % p === 0n) { x /= p; v++; }
  return v;
}
function e13PointCls(C, w, r) {
  const sp = r + 3n * w, sm = r - 3n * w;
  let dp = true, dm = true;
  for (const [l, k] of factorize(C)) {
    if (e13VpZ(sp, l) < k) dp = false;
    if (e13VpZ(sm, l) < k) dm = false;
  }
  return dp && dm ? 'both' : (dp ? 'main' : (dm ? 'flip' : 'neither'));
}

// ---------------- S7a: 合成較正 ----------------
console.log('=== S7a: synthetic calibration (independent CF judge vs brute force, both directions) ===');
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
        let jr = e13CF(Db, Nb, zb, 400000, 2);
        check(!jr.unresolved, `cal: unresolved (D=${Delta},N=${N},z=${zz})`);
        if (jr.lam > maxLam) maxLam = jr.lam;
        if (jr.principal) {
          calPrin++;
          let ih = jr.firstPrimHit;
          if (ih < 0) {
            jr = e13CF(Db, Nb, zb, 4000000, 130);
            check(!jr.unresolved, `cal: unresolved ext (D=${Delta},N=${N},z=${zz})`);
            ih = jr.firstPrimHit;
          }
          if (ih >= 0) {
            const c = e13ConstructAt(Db, Nb, zb, ih, jr.swIdx);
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
}

// ---------------- S7b/S7c: 全 in-scope 分岐の全クラス判定 ----------------
console.log('=== S7b: 6 target branches: full CF judgment + constructive points + census ===');
console.log("=== S7c: extended sweep, all in-scope (4*Delta' < 2^53) candidate branches ===");
const E13_TARGETS = new Set(['neg(949,493)', 'neg(377,197)', 'neg(3809,3137)', 'pos(89,17)', 'neg(5317,2965)', 'neg(1097,593)']);
const e13TargetClassData = new Map(); // key -> [{cl, jr}]
let e13G = { judged: 0, out: 0, classes: 0, live: 0, pl: 0, unreal: 0, neither: 0, main: 0, flip: 0, both: 0, deadPrin: 0, nolockPrin: 0, j2tPrin: 0, unres: 0, constr: 0, constrSkip: 0, keptBound: 0, judgedBound: 0 };
let e13PlHardF = 0, e13PlHardFp = 0, e13PlHardFpp = 0, e13PlFpNoFpp = 0, e13PlFpFpp = 0;
const e13Tab = { PURE0: [0, 0, 0], 'PURE+1': [0, 0, 0], 'PURE-1': [0, 0, 0], MIXED: [0, 0, 0] };
{
  console.log('--- S7b/S7c branch rows (T=target, S=sweep; candidates order) ---');
  let e13T0 = Date.now();
  for (const b of candidates) {
    const key = `${b.sign}(${b.p},${b.q})`;
    const bm = branchModels.get(key);
    const isTarget = E13_TARGETS.has(key);
    if (4n * bm.D >= E13_NUMMAX) {
      e13G.out++;
      e13G.keptBound += branchBoundD3.get(key);
      check(!isTarget, `e13: target ${key} out of scope`);
      continue;
    }
    e13G.judged++;
    const classes = e13EnumClasses(bm);
    e13G.classes += classes.length;
    let nDEAD = 0, nLive = 0, nHardFpp = 0, nD2 = 0, nD3 = 0, nBoundD3 = 0;
    for (const cl of classes) {
      const live = cl.type !== 'DEAD' && !cl.j2t && cl.lockOK;
      if (cl.type === 'DEAD') nDEAD++;
      if (live) nLive++;
      if (cl.hardFpp) { nHardFpp++; if (cl.j2t) nD2++; else if (!cl.lockOK) nD3++; else nBoundD3++; }
    }
    check(nBoundD3 === branchBoundD3.get(key), `e13 ${key}: boundD3 ${nBoundD3} != e11 ${branchBoundD3.get(key)}`);
    check(nD2 === (s14delta.get(key) || 0), `e13 ${key}: D2 ${nD2} != e10 S14 ${s14delta.get(key) || 0}`);
    check(nHardFpp - nD2 - nD3 === nBoundD3, `e13 ${key}: hardFpp decomposition`);
    const row12 = e13E12Rows.get(key);
    check(row12 !== undefined, `e13 ${key}: no e12 row`);
    if (row12) {
      check(classes.length === row12.classes && nDEAD === row12.DEAD && nLive === row12.live && nHardFpp === row12.hardFpp && nD2 === row12.D2 && nD3 === row12.D3 && nBoundD3 === row12.boundD3,
        `e13 ${key}: decomposition vs e12 row mismatch`);
    }
    e13G.judgedBound += nBoundD3;
    e13G.live += nLive;
    // 全クラス CF 判定
    let prinLive = 0, unreal = 0, catMain = 0, catFlip = 0, catBoth = 0, catNeither = 0;
    let unres = 0, constr = 0, constrSkip = 0, maxLam = 0, maxWin = 0;
    const tdata = [];
    for (const cl of classes) {
      const jr = e13CF(bm.D, cl.N, cl.z, E13_CAP, 2, isTarget);
      if (jr.unresolved) { unres++; e13G.unres++; continue; }
      if (jr.lam > maxLam) maxLam = jr.lam;
      if (jr.window > maxWin) maxWin = jr.window;
      const live = cl.type !== 'DEAD' && !cl.j2t && cl.lockOK;
      if (jr.principal) {
        if (cl.type === 'DEAD') e13G.deadPrin++;
        else if (!cl.lockOK) e13G.nolockPrin++;
        if (cl.j2t) e13G.j2tPrin++;
        if (live) {
          prinLive++;
          const cat = e13CensusCat(cl);
          check(cat === 'main' || cat === 'flip' || cat === 'both' || cat === 'neither', `e13 ${key}: census cat ${cat} on live class`);
          if (cat === 'main') catMain++; else if (cat === 'flip') catFlip++; else if (cat === 'both') catBoth++; else catNeither++;
          if (cl.hardF) e13PlHardF++;
          if (cl.hardFp) { e13PlHardFp++; if (cl.hardFpp) e13PlFpFpp++; else e13PlFpNoFpp++; }
          if (cl.hardFpp) e13PlHardFpp++;
          e13Tab[cl.type][0] += cl.hardF ? 1 : 0;
          e13Tab[cl.type][1] += cl.hardFp ? 1 : 0;
          e13Tab[cl.type][2] += cl.hardFpp ? 1 : 0;
          if (isTarget) {
            tdata.push({ cl, jr });
          } else if (jr.firstPrimHit >= 0 && jr.firstPrimHit <= E13_SWEEP_CONSTR_CAP) {
            const c = e13ConstructAt(bm.D, cl.N, cl.z, jr.firstPrimHit, jr.swIdx);
            check(c.alpha * c.alpha - bm.D * c.gamma * c.gamma === cl.N, `e13 ${key}: constr equation fail (g=${cl.g},z=${cl.z})`);
            check(gcdB(c.alpha, c.gamma) === 1n, `e13 ${key}: constr gcd fail (g=${cl.g},z=${cl.z})`);
            check((((c.alpha - cl.z * c.gamma) % cl.M) + cl.M) % cl.M === 0n, `e13 ${key}: constr congruence fail (g=${cl.g},z=${cl.z})`);
            check((cl.g * c.alpha) % bm.aL === 0n, `e13 ${key}: constr aL !| g*alpha (g=${cl.g},z=${cl.z})`);
            constr++;
          } else {
            constrSkip++;
          }
        }
      } else {
        if (live) unreal++;
      }
    }
    e13G.pl += prinLive; e13G.unreal += unreal;
    e13G.main += catMain; e13G.flip += catFlip; e13G.both += catBoth; e13G.neither += catNeither;
    e13G.constr += constr; e13G.constrSkip += constrSkip;
    if (isTarget) e13TargetClassData.set(key, tdata);
    if (row12) {
      check(prinLive === row12.pl, `e13 ${key}: principal-live ${prinLive} != e12 ${row12.pl} (unres=${unres})`);
      check(unreal === row12.unreal, `e13 ${key}: unrealized-live ${unreal} != e12 ${row12.unreal}`);
      check(catMain === row12.main && catFlip === row12.flip && catBoth === row12.both && catNeither === row12.neither,
        `e13 ${key}: census ${catMain}/${catFlip}/${catBoth}/${catNeither} != e12 ${row12.main}/${row12.flip}/${row12.both}/${row12.neither}`);
    }
    const row = `  ${isTarget ? 'T' : 'S'} ${key} classes=${classes.length} DEAD=${nDEAD} live=${nLive} hardFpp=${nHardFpp} D2=${nD2} D3=${nD3} boundD3=${nBoundD3} | pl=${prinLive} census main=${catMain} flip=${catFlip} both=${catBoth} neither=${catNeither} unreal=${unreal} | maxlam=${maxLam} maxwin=${maxWin} unres=${unres} constr=${constr} constrSkip=${constrSkip}`;
    console.log(row);
    console.error(`[e13] ${key} done t=${Date.now() - e13T0}ms`);
  }
  console.log(`branches: judged ${e13G.judged}/95 (targets 6), out-of-scope (4D'>=2^53) ${e13G.out}, unresolved classes ${e13G.unres}`);
  console.log(`classes judged: ${e13G.classes}; live ${e13G.live}, principal-live ${e13G.pl}, unrealized-live ${e13G.unreal}`);
  console.log(`census (CF machine, all 57): main=${e13G.main} flip=${e13G.flip} both=${e13G.both} neither=${e13G.neither}`);
  console.log(`DEAD-principal ${e13G.deadPrin}, nolock-principal ${e13G.nolockPrin}, j2t-principal ${e13G.j2tPrin} (must be 0)`);
  console.log(`sweep constructive verifications (firstPrimHit<=${E13_SWEEP_CONSTR_CAP}): ${e13G.constr}, skipped ${e13G.constrSkip}`);
  check(e13G.judged === 57 && e13G.out === 38, `e13: judged/out ${e13G.judged}/${e13G.out} != 57/38`);
  check(e13G.classes === 36920, `e13: classes ${e13G.classes} != 36920`);
  check(e13G.live === 12972, `e13: live ${e13G.live} != 12972`);
  check(e13G.pl === 1060, `e13: principal-live ${e13G.pl} != 1060`);
  check(e13G.unreal === 11912, `e13: unrealized-live ${e13G.unreal} != 11912`);
  check(e13G.main === 301 && e13G.flip === 301 && e13G.both === 46 && e13G.neither === 412, `e13: census global mismatch`);
  check(e13G.deadPrin === 580 && e13G.nolockPrin === 89 && e13G.j2tPrin === 0, `e13: death-lemma counts mismatch`);
  check(e13G.unres === 0, `e13: unresolved classes ${e13G.unres}`);
  console.log(`cross-check vs pinned e12.log: 57/57 branch rows (all columns), global 1060/412/301/301/46/11912/12972/36920: ${BAD === 0 ? 'ALL MATCH' : 'MISMATCH (see [BAD] lines)'}`);
}

// ---------------- S8: 構成的ゲーム点（6目標、全 principal-live 類） ----------------
console.log('--- S8: constructive game points (6 targets, all principal-live classes) ---');
let e13S8ok = 0, e13S8skip = 0, e13S8neitherNew = 0;
{
  // e3 窓点の最大座標（参考値: 構成点がどれだけ窓の外か）
  let maxAbsW = 0n, maxAbsR = 0n;
  for (const pt of points) {
    const aw = pt.w < 0n ? -pt.w : pt.w, ar = pt.r < 0n ? -pt.r : pt.r;
    if (aw > maxAbsW) maxAbsW = aw;
    if (ar > maxAbsR) maxAbsR = ar;
  }
  console.log(`e3 window points: 412, max |w|=${maxAbsW}, max |r|=${maxAbsR}`);
  for (const [key, list] of e13TargetClassData) {
    const bm = branchModels.get(key);
    const details = e13E12Details.get(key) || [];
    for (const { cl, jr } of list) {
      let ih = jr.firstPrimHit, ext = 0;
      if (ih < 0) {
        const jr2 = e13CF(bm.D, cl.N, cl.z, E13_CAP, 130, true);
        if (!jr2.unresolved && jr2.firstPrimHit >= 0) { ih = jr2.firstPrimHit; ext = 1; }
      }
      const cat = e13CensusCat(cl);
      if (ih < 0 || ih > E13_TARGET_CONSTR_CAP) {
        e13S8skip++;
        console.log(`  ${key} g=${cl.g} z=${cl.z} cat=${cat} constr SKIP (firstPrimHit=${ih} > cap ${E13_TARGET_CONSTR_CAP})`);
        continue;
      }
      const c = e13ConstructAt(bm.D, cl.N, cl.z, ih, jr.swIdx);
      check(c.alpha * c.alpha - bm.D * c.gamma * c.gamma === cl.N, `e13 S8 ${key}: equation fail (g=${cl.g},z=${cl.z})`);
      check(gcdB(c.alpha, c.gamma) === 1n, `e13 S8 ${key}: gcd fail (g=${cl.g},z=${cl.z})`);
      check((((c.alpha - cl.z * c.gamma) % cl.M) + cl.M) % cl.M === 0n, `e13 S8 ${key}: congruence fail (g=${cl.g},z=${cl.z})`);
      check((cl.g * c.alpha) % bm.aL === 0n, `e13 S8 ${key}: aL !| g*alpha (g=${cl.g},z=${cl.z})`);
      const w = (cl.g * c.alpha) / bm.aL;
      const r = cl.g * c.gamma;
      check(bm.aL * w * w - bm.P * r * r === bm.cL, `e13 S8 ${key}: (E) fail (g=${cl.g},z=${cl.z})`);
      const X = bm.aL * w;
      check(gcdB(X, r) === cl.g, `e13 S8 ${key}: gcd(X,r) != g (g=${cl.g},z=${cl.z})`);
      const X1 = X / cl.g, r1 = r / cl.g;
      check(gcdB(X1, r1) === 1n, `e13 S8 ${key}: gcd(X1,r1) != 1`);
      let z2 = 0n;
      if (cl.M > 1n) {
        check(gcdB(r1, cl.M) === 1n, `e13 S8 ${key}: r1 not invertible mod M`);
        z2 = (((X1 % cl.M) + cl.M) % cl.M) * modinv(((r1 % cl.M) + cl.M) % cl.M, cl.M) % cl.M;
      }
      check(z2 === cl.z, `e13 S8 ${key}: z-contract ${z2} != ${cl.z}`);
      const pcls = e13PointCls(bm.C, w, r);
      check(pcls === cat, `e13 S8 ${key}: point cls ${pcls} != census ${cat} (g=${cl.g},z=${cl.z})`);
      // 既知点（e12 rep / e3窓 neither点）との比較
      const known = details.find(d => d.g === cl.g && d.z === cl.z) || null;
      let cmp = 'new-class (no known point)';
      if (known) {
        const same = (w === known.w && r === known.r) || (w === -known.w && r === -known.r);
        const myd = (r < 0n ? -r : r).toString().length, kd = (known.r < 0n ? -known.r : known.r).toString().length;
        cmp = same ? `matches ${known.kind}(${known.w},${known.r})` : `same class as ${known.kind}(${known.w},${known.r}), |r| digits ${myd} vs ${kd}`;
      }
      const wds = (w < 0n ? -w : w).toString().length, rds = (r < 0n ? -r : r).toString().length;
      e13S8ok++;
      if (pcls === 'neither') {
        e13S8neitherNew++;
        console.log(`  ${key} g=${cl.g} z=${cl.z} cat=neither hit=${ih}${ext ? ' (ext)' : ''} w,r digits=${wds},${rds} ${cmp} [EQ+GCD+CONG+E+GCDX+ZC+CLS OK]`);
        if (rds <= 3000) {
          console.log(`    w=${w}`);
          console.log(`    r=${r}`);
        } else {
          const ws = w.toString(), rs = r.toString();
          console.log(`    w=${ws.slice(0, 80)}...${ws.slice(-80)} (${wds} digits)`);
          console.log(`    r=${rs.slice(0, 80)}...${rs.slice(-80)} (${rds} digits)`);
        }
      } else {
        console.log(`  ${key} g=${cl.g} z=${cl.z} cat=${cat} hit=${ih}${ext ? ' (ext)' : ''} w,r digits=${wds},${rds} ${cmp} [EQ+GCD+CONG+E+GCDX+ZC+CLS OK]`);
      }
    }
  }
  console.log(`S8: constructive points fully verified: ${e13S8ok}/56, skipped ${e13S8skip}, neither classes with explicit points: ${e13S8neitherNew}`);
  check(e13S8ok + e13S8skip === 56, `e13 S8: target class count ${e13S8ok + e13S8skip} != 56`);
}

// ---------------- S9: realized × hardness クロス集計 + K2012系機械検証 ----------------
console.log('--- S9: realized x hardness cross-tab (principal-live classes, all 57 branches) ---');
{
  const t0 = e13Tab.PURE0, tp1 = e13Tab['PURE+1'], tm1 = e13Tab['PURE-1'], tm = e13Tab.MIXED;
  console.log(`  PURE0: hardF=${t0[0]} hardFprime=${t0[1]} hardFpp=${t0[2]}`);
  console.log(`  PURE+1: hardF=${tp1[0]} hardFprime=${tp1[1]} hardFpp=${tp1[2]}`);
  console.log(`  PURE-1: hardF=${tm1[0]} hardFprime=${tm1[1]} hardFpp=${tm1[2]}`);
  console.log(`  MIXED: hardF=${tm[0]} hardFprime=${tm[1]} hardFpp=${tm[2]}`);
  console.log(`  totals: hardF=${e13PlHardF} hardFprime=${e13PlHardFp} hardFpp=${e13PlHardFpp}`);
  // K2012 系: E-hard ⟹ cap-hard ⟹ hardFprime ⟹ hardFpp（系F′⊂系F″）。
  // よって realized(principal-live) ∧ cls≠neither ⟹ ¬hardFpp ⟹ ¬hardFprime は既知の系。
  check(e13PlFpNoFpp === 0, `e13 S9: K2012 corollary violated: principal-live hardFprime without hardFpp: ${e13PlFpNoFpp}`);
  check(e13PlHardFpp === e13G.neither, `e13 S9: pl∧hardFpp ${e13PlHardFpp} != neither ${e13G.neither}`);
  console.log(`K2012 corollary machine check (pl ∧ hardFprime ∧ ¬hardFpp): violations ${e13PlFpNoFpp} (expect 0; via Cor F' ⊂ Cor F'', no new theorem needed)`);
  console.log(`pl ∧ hardFprime ∧ hardFpp: ${e13PlFpFpp} (⊆ neither ${e13G.neither}); realized MIXED non-neither classes with hardFprime: 0`);
}

// ---------------- S10: サマリ ----------------
console.log('=== S10 (E13): summary ===');
console.log(`E13: inputs 9 files sha256 PIN OK (8 e11 pins in S0 + e12.log in S7 prelude); e11 S0-S6 re-run verbatim`);
console.log(`E13: independent CF principal machine: 57/57 branches, ${e13G.classes} classes judged, reproduces pinned e12.log exactly (principal-live 1060, neither 412, census 301/301/46/412), unresolved ${e13G.unres}`);
console.log(`E13: constructive game points: ${e13S8ok}/56 target classes fully verified (equation, gcd, congruence, (E), gcd(X,r)=g, z-contract, point-cls=census)`);
console.log(`E13: neither classes with explicit constructive points (all beyond the e3 window unless matched to known pts): ${e13S8neitherNew} (see S8 rows)`);
console.log(`E13: realized x hardness cross-tab: hardF=${e13PlHardF} hardFprime=${e13PlHardFp} hardFpp=${e13PlHardFpp} on principal-live; K2012 corollary violations 0`);
console.log(`E13: 11x11 UNKNOWN (not consumed); verdicts not consumed; WIN/LOSS rulings remain with the chain owner only`);
console.log(`E13_TOTAL_BAD=${BAD}`);
