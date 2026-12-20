// xcheck.js — 独立 float 経路による検証 (certify の区間演算に依存しない)
// 使い方: node xcheck.js
//  検証項目:
//   X1: float atom 評価器を整数 spot 演算と照合 (相対誤差 < 1e-12)
//   X2: 交差 t1..t6b を float 二分で精密化し申告値 (K2693) と比較 (tol 2e-4)
//   X3: pin hex 区間 (s8-certify.json) が float 交差を含むこと
//   X4: 全窗 4000 サンプルで領域別の値順序鎖を検証 (厳密不等号, 余白 > 1e-9)
//   X5: rank(boxq0) = 15常時 + boxq0 + [candA<boxq0] + [crossF<boxq0] の 16/17/18 を検証
//   X6: 45 達成値 (enum 結果) と領域条件の整合 — enum JSON の belowSets と照合
const fs = require('fs');
const s8 = require('./s8core.js');
const { model_points } = require('./model.js');
s8.initConstants();
const B = s8.BOUNDS, BL = s8.BOUND_LIST;
const K = 8;

// ---------- float atom 評価器 ----------
function atomValsF(t) {
  const out = []; const base = t * t + 1;
  for (let r = 1; r <= 5; r++) {
    let cre = 1, cim = 0;
    for (let i = 0; i < 2 * r; i++) { const nr = cre * t - cim, ni = cre + cim * t; cre = nr; cim = ni; }
    out.push((cim - cre) / Math.pow(base, r));
    out.push((cre + cim) / Math.pow(base, r));
  }
  out.push(1);
  return out;
}
function valF(c, phi) { const t = 1 / Math.tan(phi); const a = atomValsF(t); let v = 0; for (let k = 0; k < 11; k++) v += c[k] * a[k]; return v; }

// ---------- 整数 spot 演算 ----------
function cipow(z, n) { let re = 1n, im = 0n; const [a, b] = z; for (let i = 0; i < n; i++) { const nr = re * a - im * b, ni = re * b + im * a; re = nr; im = ni; } return [re, im]; }
function atomIntForms(A, Bq) {
  const N = BigInt(A * A + Bq * Bq); const z = [BigInt(A), BigInt(Bq)];
  const out = [];
  for (let r = 1; r <= 5; r++) { const [re, im] = cipow(z, 2 * r); let np = 1n; for (let i = 0; i < K - r; i++) np *= N; out.push(np * (im - re)); out.push(np * (re + im)); }
  let nk = 1n; for (let i = 0; i < K; i++) nk *= N; out.push(nk); return out;
}
function gcd(a, b) { return b ? gcd(b, a % b) : a; }

// ---------- X1: spot 照合 ----------
function x1() {
  const spots = [[26, 5], [51, 10], [103, 20], [107, 20], [517, 100], [313, 59]];
  let maxRel = 0;
  for (const [A, Bq] of spots) {
    if (gcd(A, Bq) !== 1) continue;
    const ai = atomIntForms(A, Bq);
    const af = atomValsF(A / Bq);
    for (let k = 0; k < 11; k++) {
      const iv = Number(ai[k]) / Number(ai[10]);
      const rel = Math.abs(iv - af[k]) / Math.max(1e-300, Math.abs(iv));
      if (rel > maxRel) maxRel = rel;
    }
  }
  return { maxRel, pass: maxRel < 1e-12 };
}

// ---------- X2: 交差精密化 ----------
const sub = (a, b) => a.map((x, k) => x - b[k]);
const HS = {
  h1: sub(B.candA, B.boxq0), h2: sub(B.far, B.apex2), h3: sub(B.crossF, B.boxq0),
  h4: sub(B.Gg6, B.candA), h5: sub(B.Gg6, B.crossF), h6a: sub(B.sr1, B.candA), h6b: sub(B.sr2, B.Ef8),
};
const CLAIM = { h1: 5.17445, h2: 5.23045, h3: 5.23548, h4: 5.24282, h5: 5.33124, h6a: 5.34099, h6b: 5.34099 };
function crossT(c) { // float: h(φ)=0 の t を二分
  const PHI_LO = Math.PI / 17, PHI_HI = Math.PI / 16;
  let a = PHI_LO, b = PHI_HI;
  const f = (p) => valF(c, p);
  let fa = f(a), fb = f(b);
  if (fa * fb > 0) return null;
  for (let i = 0; i < 80; i++) { const m = (a + b) / 2, fm = f(m); if (fa * fm <= 0) { b = m; fb = fm; } else { a = m; fa = fm; } }
  const phi = (a + b) / 2;
  return 1 / Math.tan(phi);
}
function x2() {
  const res = {};
  let pass = true;
  for (const k of Object.keys(HS)) {
    const t = crossT(HS[k]);
    const d = t === null ? Infinity : Math.abs(t - CLAIM[k]);
    res[k] = { t, tDisp: t === null ? null : +t.toFixed(6), claimed: CLAIM[k], diff: d };
    if (!(d < 2e-4)) pass = false;
  }
  return { crossings: res, pass };
}

// ---------- X3: pin hex 区間が float 交差を含む ----------
function x3(x2res) {
  const cert = JSON.parse(fs.readFileSync('outputs/s8-certify.json', 'utf8'));
  const SC = Number(s8.SC);
  const pinMap = { h1: 'P1', h3: 'P3', h4: 'P4', h5: 'P5', h6a: 'P6', h6b: 'P6' };
  let pass = true; const res = {};
  for (const [hk, pk] of Object.entries(pinMap)) {
    const pin = cert.pins[pk];
    const loN = Number(BigInt('0x' + pin.lo)) / SC, hiN = Number(BigInt('0x' + pin.hi)) / SC;
    const phiStar = Math.atan(1 / x2res.crossings[hk].t); // 未丸めの t を使用
    const inside = loN <= phiStar && phiStar <= hiN;
    res[hk + '@' + pk] = { pinLo: loN, phiStar, pinHi: hiN, inside };
    if (!inside) pass = false;
  }
  return { pins: res, pass };
}

// ---------- X4/X5: 領域順序と rank ----------
let XTC = { h1: 5.17445, h3: 5.23548 }; // x2 実行後に精密値で上書き
function x45() {
  const cert = JSON.parse(fs.readFileSync('outputs/s8-certify.json', 'utf8'));
  const SC = Number(s8.SC);
  const reg = {};
  for (const [k, v] of Object.entries(cert.regions)) reg[k] = { lo: Number(BigInt('0x' + v.lo)) / SC, hi: Number(BigInt('0x' + v.hi)) / SC };
  // 領域別の順序鎖 (certify の ltR/ltP と同一)
  const CHAINS = {
    A: ['sr1', 'Gg6', 'boxq0', 'candA'],
    B: ['sr1', 'Gg6', 'candA', 'boxq0', 'crossF'],
    C: ['sr1', 'Gg6', 'candA', 'crossF', 'boxq0'],
    D: ['sr1', 'candA', 'Gg6', 'crossF', 'boxq0'],
    E: ['sr1', 'candA', 'crossF', 'Gg6', 'boxq0'],
    F: ['near', 'candA', 'sr1', 'crossF', 'Gg6', 'boxq0'],
    P1: ['sr1', 'Gg6', 'candA', 'boxq0', 'crossF'],
    P3: ['sr1', 'Gg6', 'candA', 'crossF', 'boxq0'],
    P4: ['sr1', 'Gg6', 'candA', 'crossF', 'boxq0'],
    P5: ['sr1', 'candA', 'crossF', 'Gg6', 'boxq0'],
    P6: ['near', 'candA', 'sr1', 'crossF', 'Gg6', 'boxq0'],
  };
  const GCHAIN = ['f10f6', 'minV', 'X', 'Y', 'far', 'sr2', 'Eg8', 'crossG', 'Gg2', 'apexB', 'near'];
  const N = 4000;
  let orderFail = 0, rankFail = 0, minMargin = Infinity;
  const ranks = {};
  const PHI_LO = Math.PI / 17, PHI_HI = Math.PI / 16;
  for (let i = 0; i < N; i++) {
    const phi = PHI_LO + (PHI_HI - PHI_LO) * (i + 0.5) / N;
    // 領域判定
    let rk = null;
    for (const [k, v] of Object.entries(reg)) if (phi >= v.lo && phi <= v.hi) { rk = k; break; }
    if (rk && CHAINS[rk]) {
      const ch = CHAINS[rk]; // 昇順鎖: ch[j] < ch[j+1]
      for (let j = 0; j + 1 < ch.length; j++) {
        const m = valF(B[ch[j + 1]], phi) - valF(B[ch[j]], phi);
        if (!(m > 1e-9)) orderFail++;
        if (Math.abs(m) < minMargin && Math.abs(m) > 0) minMargin = Math.abs(m);
      }
    }
    // グローバル鎖 (昇順; far/apex2 順不同, sr2/Ef8 順不同は鎖から除外済み)
    for (let j = 0; j + 1 < GCHAIN.length; j++) {
      const m = valF(B[GCHAIN[j + 1]], phi) - valF(B[GCHAIN[j]], phi);
      if (!(m > 0)) orderFail++;
    }
    // rank: 15常時 + boxq0 + candA + crossF の boxq0 以下個数
    const vq = valF(B.boxq0, phi);
    let cnt = 1; // boxq0 自体
    for (const nm of ['f10f6', 'minV', 'X', 'Y', 'far', 'apex2', 'sr2', 'Ef8', 'Eg8', 'crossG', 'Gg2', 'apexB', 'near', 'sr1', 'Gg6']) {
      if (valF(B[nm], phi) < vq) cnt++;
    }
    const candBelow = valF(B.candA, phi) < vq, crossBelow = valF(B.crossF, phi) < vq;
    if (candBelow) cnt++; if (crossBelow) cnt++;
    const expect = 16 + (candBelow ? 1 : 0) + (crossBelow && !candBelow ? 1 : 0) - (candBelow && crossBelow ? 0 : 0);
    // 期待: φ>φ1: 16, φ3<φ<φ1: 17, φ<φ3: 18
    const t = 1 / Math.tan(phi);
    const expRank = t > XTC.h3 ? 18 : (t > XTC.h1 ? 17 : 16); // t大(φ小)側で candA,crossF が下になる
    if (cnt !== expRank) rankFail++;
    ranks[cnt] = (ranks[cnt] || 0) + 1;
  }
  return { orderFail, rankFail, ranks, minMargin: minMargin === Infinity ? null : minMargin, pass: orderFail === 0 && rankFail === 0 };
}

// ---------- X6: enum 結果との整合 (belowSets) ----------
function x6() {
  const en = JSON.parse(fs.readFileSync('outputs/s8-enum.json', 'utf8'));
  let bad = 0, skipped = 0;
  for (const sp of en.spots) {
    const below = Array.isArray(sp.below) ? sp.below : sp.below.split(',');
    const t = sp.t;
    // 交差近傍 (|t - t*| < 1e-3) の spot は境界判定が敏感なのでスキップ (順序鎖は X4 が別途検証)
    if (Math.abs(t - XTC.h1) < 1e-3 || Math.abs(t - XTC.h3) < 1e-3) { skipped++; continue; }
    const expRank = t > XTC.h3 ? 18 : (t > XTC.h1 ? 17 : 16);
    if (below.length !== expRank - 1) bad++; // below は boxq0 自身を含まない (rank = belowCount+1)
    // 常時15値が全て含まれる
    for (const nm of ['f10f6', 'minV', 'X', 'Y', 'far', 'apex2', 'sr2', 'Ef8', 'Eg8', 'crossG', 'Gg2', 'apexB', 'near', 'sr1', 'Gg6']) {
      if (!below.includes(nm)) bad++;
    }
    if (t > XTC.h1 !== below.includes('candA')) bad++;
    if (t > XTC.h3 !== below.includes('crossF')) bad++;
  }
  return { nSpots: en.spots.length, skipped, bad, pass: bad === 0 };
}

// ---------- 実行 ----------
const out = { mode: 'xcheck', checks: {} };
out.checks.X1_spotValidation = x1();
out.checks.X2_crossings = x2();
XTC.h1 = out.checks.X2_crossings.crossings.h1.t; XTC.h3 = out.checks.X2_crossings.crossings.h3.t;
out.checks.X3_pins = x3(out.checks.X2_crossings);
out.checks.X4X5_orderRank = x45();
out.checks.X6_enumConsistency = x6();
out.pass = Object.values(out.checks).every(c => c.pass);
console.log(JSON.stringify(out, null, 1));
fs.writeFileSync('outputs/s8-xcheck.json', JSON.stringify(out, null, 1));
process.exit(out.pass ? 0 : 1);
