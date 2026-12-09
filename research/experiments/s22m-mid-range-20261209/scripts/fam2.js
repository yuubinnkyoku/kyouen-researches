// fam2.js — s(2,2,m) σ=10 ADJ-X 残りケースの完全列挙（s11高速レーン _s11g・2026-12-09）
//
// ADJ型 (2,2,3,3): A=c00(2) B=c01(2) C=c10(3) D=c11(3)。チャネル表（P1/P2/XOTHER/YOTHER に基づく）:
//   A-x: C∩D≠∅ → B_h。A-y: B∩D≠∅ → C_h。A-sq: B∩C∩D。
//   B-x: C∩D≠∅ → A_h。B-y: A∩C≠∅ → D_h。B-sq: A∩C∩D。
//   S4-x: (A∩B, C∩D)。S4-y: (A∩C, B∩D)。
// ADJ-X = {C∩D≠∅, A∩B=∅}（m≥17 では ADJ-no-x は S4-y矛盾で不可能）。
//   ケース1: B∩D=∅ ∧ A∩C=∅ → 両2列が零ロス被覆（des.js で空確認済み）。
//   ケース2: B∩D≠∅ → S4-y から A∩C=∅。A は C_h で余裕3、B は零ロス。
//   ケース3: A∩C≠∅ → S4-y から B∩D=∅。B は D_h で余裕3、A は零ロス。
//   （B∩D≠∅ ∧ A∩C≠∅ は S4-y 違反。ケース1+2+3 で ADJ-X を完全分割。）
//
// 零ロス側の列 L（オフセット l1<l2）: Bb_L = {p−l1, p−l2 : p ∈ 7ペア和} が
//   T = [0,m−1]∖(A∪B) と一致（14値・全相異・A/B の石高さに非重複）。
//   ⟹ 全ペア和 p について p−l1, p−l2 ∈ T、ペア和間差 |l2−l1| 禁止。
//
// 使用法: node fam2.js M CASE   （CASE = adjx2 | adjx3）
'use strict';

// ---------- 幾何述語・モデル（s22m_mid.js と同一） ----------
const sub = (p, q) => [p[0]-q[0], p[1]-q[1], p[2]-q[2]];
const dot = (u, v) => u[0]*v[0]+u[1]*v[1]+u[2]*v[2];
const cross3 = (u, v) => [u[1]*v[2]-u[2]*v[1], u[2]*v[0]-u[0]*v[2], u[0]*v[1]-u[1]*v[0]];
const zero3 = (u) => u[0]===0 && u[1]===0 && u[2]===0;
function collinear4(p1, p2, p3, p4) {
  const u = sub(p2, p1);
  return zero3(cross3(u, sub(p3, p1))) && zero3(cross3(u, sub(p4, p1)));
}
function coplanar4(p1, p2, p3, p4) {
  return dot(cross3(sub(p2,p1), sub(p3,p1)), sub(p4,p1)) === 0;
}
function concyclic4Exact(p1, p2, p3, p4) {
  if (!coplanar4(p1,p2,p3,p4)) return false;
  const pts = [p1,p2,p3,p4];
  for (let i = 0; i < 4; i++)
    if (zero3(cross3(sub(pts[(i+1)%4], pts[i]), sub(pts[(i+2)%4], pts[i])))) return false;
  const u = sub(p2,p1), v = sub(p3,p1), t = sub(p4,p1);
  const uu = BigInt(dot(u,u)), vv = BigInt(dot(v,v)), uv = BigInt(dot(u,v));
  const tt = BigInt(dot(t,t)), tu = BigInt(dot(t,u)), tv = BigInt(dot(t,v));
  const det = 4n * (uu * vv - uv * uv);
  const alphaN = 2n * vv * (uu - uv), betaN = 2n * uu * (vv - uv);
  return tt * det - 2n * (alphaN * tu + betaN * tv) === 0n;
}
function forbidden(p1, p2, p3, p4) {
  return collinear4(p1,p2,p3,p4) || concyclic4Exact(p1,p2,p3,p4);
}
const COLS = ['00','01','10','11'];
function verifyWitnessGeometric(colsArr, m) {
  const pts = [];
  for (let i = 0; i < 4; i++) for (const t of colsArr[i]) pts.push([+COLS[i][0], +COLS[i][1], t]);
  const n = pts.length;
  for (let i = 0; i < n; i++) for (let j = i+1; j < n; j++)
    for (let a = j+1; a < n; a++) for (let b = a+1; b < n; b++)
      if (forbidden(pts[i], pts[j], pts[a], pts[b])) return { ok: false, why: 'unsafe' };
  for (let ci = 0; ci < 4; ci++) {
    const x = +COLS[ci][0], y = +COLS[ci][1];
    for (let t = 0; t < m; t++) {
      if (colsArr[ci].includes(t)) continue;
      const q = [x, y, t];
      let blocked = false;
      for (let i = 0; i < n && !blocked; i++) for (let j = i+1; j < n && !blocked; j++)
        for (let a = j+1; a < n && !blocked; a++)
          if (forbidden(q, pts[i], pts[j], pts[a])) blocked = true;
      if (!blocked) return { ok: false, why: 'unblocked:' + COLS[ci] + ':' + t };
    }
  }
  return { ok: true };
}
const P1 = [1, 0, 3, 2], P2 = [2, 3, 0, 1], DIAG = [3, 2, 1, 0];
const XOTHER = [[2,3],[2,3],[0,1],[0,1]], YOTHER = [[1,3],[0,2],[1,3],[0,2]];
const popcount = (x) => { let c = 0; while (x) { x &= x - 1; c++; } return c; };
function deficitOf(colsArr, m) {
  const masks = [0,0,0,0];
  for (let i = 0; i < 4; i++) for (const t of colsArr[i]) masks[i] |= (1 << t);
  const full = (1 << m) - 1;
  let def = 0;
  for (let i = 0; i < 4; i++) {
    if (colsArr[i].length === 3) continue;
    const Si = colsArr[i];
    let bmask = 0;
    for (let j = 0; j < 4; j++) {
      if (j === i) continue;
      const Sj = colsArr[j];
      for (let a = 0; a < Sj.length; a++) for (let b = a+1; b < Sj.length; b++) {
        const p = Sj[a] + Sj[b];
        for (const aa of Si) { const v = p - aa; if (v >= 0 && v < m) bmask |= (1 << v); }
      }
    }
    bmask |= masks[P1[i]] & masks[P2[i]] & masks[DIAG[i]];
    if (masks[XOTHER[i][0]] & masks[XOTHER[i][1]]) bmask |= masks[P1[i]];
    if (masks[YOTHER[i][0]] & masks[YOTHER[i][1]]) bmask |= masks[P2[i]];
    def += popcount(full & ~masks[i] & ~bmask);
  }
  return def;
}

// ---------- 列挙 ----------
const M = +process.argv[2] || 18;
const CASE = process.argv[3] || 'adjx2';
const t0 = Date.now();
function subsets(m, k) {
  const res = [], cur = [];
  (function rec(start) {
    if (cur.length === k) { res.push(cur.slice()); return; }
    for (let v = start; v < m; v++) { cur.push(v); rec(v+1); cur.pop(); }
  })(0);
  return res;
}
const S2 = subsets(M, 2), S3 = subsets(M, 3);
const FULL = (1 << M) - 1;
const maskOf = (arr) => arr.reduce((a, t) => a | (1 << t), 0);
const pairsums = (S) => { const r = []; for (let a = 0; a < S.length; a++) for (let b = a+1; b < S.length; b++) r.push(S[a]+S[b]); return r; };
function bbMask(ps, Si) {
  let bm = 0;
  for (const p of ps) for (const a of Si) { const v = p - a; if (v >= 0 && v < M) bm |= (1 << v); }
  return bm;
}

let found = 0, checked = 0;
function tryQuad(cols) {
  const ps = [pairsums(cols[0]), pairsums(cols[1]), pairsums(cols[2]), pairsums(cols[3])];
  for (let a = 0; a < 4; a++) for (let b = a+1; b < 4; b++)
    for (const x of ps[a]) if (ps[b].includes(x)) return;
  checked++;
  if (deficitOf(cols, M) !== 0) return;
  const ver = verifyWitnessGeometric(cols, M);
  if (ver.ok) {
    found++;
    console.log('FAM2 m=' + M + ' case=' + CASE + ' geom=VERIFIED witness=' + JSON.stringify(cols));
  } else {
    console.log('FAM2-GEOMFAIL ' + JSON.stringify(cols) + ' ' + ver.why);
  }
}

// 零ロス条件ヘルパ: 列 L=[l1,l2]、Tmask、ペア和 p が両オフセットで T 内か
function zeroWasteOk(p, L, Tmask) {
  const u = p - L[0], v = p - L[1];
  return u >= 0 && u < M && v >= 0 && v < M && ((Tmask >> u) & 1) === 1 && ((Tmask >> v) & 1) === 1;
}

if (CASE === 'adjx2') {
  // ケース2: {C∩D≠∅, A∩B=∅, B∩D≠∅, A∩C=∅}。B は零ロス、A は余裕3。
  for (const A of S2) {
    const mA = maskOf(A);
    for (const B of S2) {
      if (B.some(t => mA & (1 << t))) continue; // A∩B=∅
      const mB = maskOf(B);
      const Tmask = FULL & ~mA & ~mB; // T = [0,M−1]∖(A∪B)
      const b1 = B[0], b2 = B[1], dB = b2 - b1;
      const pA = pairsums(A)[0];
      if (!zeroWasteOk(pA, B, Tmask)) continue; // P(A) は B の Bb で有効
      for (const D of S3) {
        if (!D.some(t => mB & (1 << t))) continue; // B∩D≠∅
        const pD = pairsums(D);
        let ok = true;
        for (const p of pD) if (!zeroWasteOk(p, B, Tmask)) { ok = false; break; }
        if (!ok) continue;
        // B の Bb ペア和差禁止（P(A)∪P(D) 内）
        for (const p of pD) if (Math.abs(p - pA) === dB) { ok = false; break; }
        if (!ok) continue;
        for (let i = 0; i < pD.length && ok; i++) for (let j = i+1; j < pD.length; j++)
          if (Math.abs(pD[i] - pD[j]) === dB) ok = false;
        if (!ok) continue;
        // A の事前枝刈り: Bb(P(B)∪P(D)) ∪ B_h ∪ C_h(3) で未カバー ≤ 6（C のペア和）
        const covA = bbMask(pairsums(B).concat(pD), A) | mB;
        const uncA = popcount(FULL & ~mA & ~covA);
        if (uncA > 9) continue;
        for (const C of S3) {
          if (!C.some(t => maskOf(D) & (1 << t))) continue; // C∩D≠∅
          if (C.some(t => mA & (1 << t))) continue; // A∩C=∅
          const pC = pairsums(C);
          let ok2 = true;
          for (const p of pC) if (!zeroWasteOk(p, B, Tmask)) { ok2 = false; break; }
          if (!ok2) continue;
          for (const p of pC) if (Math.abs(p - pA) === dB || pD.includes(p)) { ok2 = false; break; }
          if (!ok2) continue;
          for (let i = 0; i < pC.length && ok2; i++) for (let j = i+1; j < pC.length; j++)
            if (Math.abs(pC[i] - pC[j]) === dB) ok2 = false;
          if (!ok2) continue;
          tryQuad([A, B, C, D]);
        }
      }
    }
  }
} else if (CASE === 'adjx3') {
  // ケース3: {C∩D≠∅, A∩B=∅, A∩C≠∅, B∩D=∅}。A は零ロス、B は余裕3（D_h）。
  for (const A of S2) {
    const mA = maskOf(A);
    for (const B of S2) {
      if (B.some(t => mA & (1 << t))) continue; // A∩B=∅
      const mB = maskOf(B);
      const Tmask = FULL & ~mA & ~mB;
      const a1 = A[0], a2 = A[1], dA = a2 - a1;
      const pB = pairsums(B)[0];
      if (!zeroWasteOk(pB, A, Tmask)) continue; // P(B) は A の Bb で有効
      for (const D of S3) {
        if (D.some(t => mB & (1 << t))) continue; // B∩D=∅
        const pD = pairsums(D);
        let ok = true;
        for (const p of pD) if (!zeroWasteOk(p, A, Tmask)) { ok = false; break; }
        if (!ok) continue;
        for (const p of pD) if (Math.abs(p - pB) === dA) { ok = false; break; }
        if (!ok) continue;
        for (let i = 0; i < pD.length && ok; i++) for (let j = i+1; j < pD.length; j++)
          if (Math.abs(pD[i] - pD[j]) === dA) ok = false;
        if (!ok) continue;
        // B の事前枝刈り: Bb(P(A)∪P(D)) ∪ A_h ∪ D_h で未カバー ≤ 6（C のペア和）
        const covB = bbMask([pairsums(A)[0]].concat(pD), B) | mA | maskOf(D);
        const uncB = popcount(FULL & ~mB & ~covB);
        if (uncB > 6) continue;
        for (const C of S3) {
          if (!C.some(t => maskOf(D) & (1 << t))) continue; // C∩D≠∅
          if (!C.some(t => mA & (1 << t))) continue; // A∩C≠∅
          const pC = pairsums(C);
          let ok2 = true;
          for (const p of pC) if (!zeroWasteOk(p, A, Tmask)) { ok2 = false; break; }
          if (!ok2) continue;
          for (const p of pC) if (Math.abs(p - pB) === dA || pD.includes(p)) { ok2 = false; break; }
          if (!ok2) continue;
          for (let i = 0; i < pC.length && ok2; i++) for (let j = i+1; j < pC.length; j++)
            if (Math.abs(pC[i] - pC[j]) === dA) ok2 = false;
          if (!ok2) continue;
          tryQuad([A, B, C, D]);
        }
      }
    }
  }
} else {
  console.log('unknown case: ' + CASE);
  process.exit(1);
}
console.log('FAM2 m=' + M + ' case=' + CASE + ' checked=' + checked + ' found=' + found +
  ' (' + ((Date.now()-t0)/1000).toFixed(1) + 's)');