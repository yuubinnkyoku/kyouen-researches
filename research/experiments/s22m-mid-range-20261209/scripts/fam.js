// fam.js — s(2,2,m) σ=10 構造ファミリー完全列挙（s11高速レーン _s11g・2026-12-09）
//
// {3,3,2,2} 構成の極大安全集合のチャネル構造解析（m=18・各2列は空点 m−2=16 個、
// Bb（型bブロック）は高々14個 ⟹ 各2列は追加ブロック源が必須）:
//
//   隣接型 (2,2,3,3): A=c00(2) B=c01(2) C=c10(3) D=c11(3)
//     ADJ-X:   C∩D≠∅, A∩B=∅（x-チャネル両側。y/正方形は任意）
//     ADJ-NOX: C∩D=∅, B∩D≠∅, A∩D≠∅, A∩C=∅（両2列がy-チャネルのみ）
//   対角型 (2,3,3,2): A=c00(2) B=c01(3) C=c10(3) D=c11(2)
//     DIA-1: C∩D≠∅, A∩C≠∅, A∩B=∅, B∩D=∅（両2列がBの高さ3個を追加ブロックに）
//     DIA-2: C∩D=∅, B∩D≠∅, A∩C=∅, A∩B≠∅（両2列がCの高さ3個を追加ブロックに）
//   （残り4順序は箱の対称性で同型。S3/S4は各ファミリー条件から自動充足。）
//
// 各ファミリーを完全列挙し、モデル極大（deficit=0）+ 幾何検証で証人を探す。
// 負の結果は「そのファミリーに証人なし」を意味する（ファミリー分割の完全性は上記解析による）。
// ADJ-X の y-チャネルなしサブケース（零ロス）は des.js で既に空確認済み。
//
// 使用法: node fam.js M FAMILY   （FAMILY = dia1 | dia2 | adjnox）
'use strict';

// ---------- 幾何述語（s22m_mid.js と同一・verbatim） ----------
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

// ---------- モデル（s22m_mid.js と同一ロジック） ----------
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
const FAM = process.argv[3] || 'dia1';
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
// Bb マスク: ペア和配列 ps と列の石 Si から {p−a} を計算
function bbMask(ps, Si) {
  let bm = 0;
  for (const p of ps) for (const a of Si) { const v = p - a; if (v >= 0 && v < M) bm |= (1 << v); }
  return bm;
}

let found = 0, checked = 0;
const witnesses = [];

function tryQuad(cols) {
  // ペア和の全列間互いに素（S1）
  const ps = [pairsums(cols[0]), pairsums(cols[1]), pairsums(cols[2]), pairsums(cols[3])];
  for (let a = 0; a < 4; a++) for (let b = a+1; b < 4; b++)
    for (const x of ps[a]) if (ps[b].includes(x)) return;
  checked++;
  if (deficitOf(cols, M) !== 0) return;
  const ver = verifyWitnessGeometric(cols, M);
  if (ver.ok) {
    found++;
    console.log('FAM m=' + M + ' fam=' + FAM + ' geom=VERIFIED witness=' + JSON.stringify(cols));
    witnesses.push(cols);
  } else {
    console.log('FAM-GEOMFAIL ' + JSON.stringify(cols) + ' ' + ver.why);
  }
}

if (FAM === 'dia1') {
  // DIA-1: A(2)=c00, B(3)=c01, C(3)=c10, D(2)=c11
  // 条件: C∩D≠∅, A∩C≠∅, A∩B=∅, B∩D=∅。A/D の被覆: Bb ∪ B_h。
  for (const A of S2) {
    const mA = maskOf(A), pA = pairsums(A);
    for (const D of S2) {
      const mD = maskOf(D), pD = pairsums(D);
      if (pA[0] === pD[0]) continue;
      for (const B of S3) {
        if (B.some(t => (mA | mD) & (1 << t))) continue; // A∩B=∅, B∩D=∅
        const pB = pairsums(B);
        if (pB.includes(pA[0]) || pB.includes(pD[0])) continue;
        const mB = maskOf(B);
        // A の事前枝刈り: Bb(P(B)∪P(D)) ∪ B_h で未カバーの空点は C のペア和(≤6値)で埋まる必要
        const covA = bbMask(pB.concat(pD), A) | mB;
        const uncA = popcount(FULL & ~mA & ~covA);
        if (uncA > 6) continue;
        // D の事前枝刈り: Bb(P(A)∪P(B)) ∪ B_h
        const covD = bbMask(pA.concat(pB), D) | mB;
        const uncD = popcount(FULL & ~mD & ~covD);
        if (uncD > 6) continue;
        for (const C of S3) {
          if (!C.some(t => mA & (1 << t))) continue; // A∩C≠∅
          if (!C.some(t => mD & (1 << t))) continue; // C∩D≠∅
          tryQuad([A, B, C, D]);
        }
      }
    }
  }
} else if (FAM === 'dia2') {
  // DIA-2: C∩D=∅, B∩D≠∅, A∩C=∅, A∩B≠∅。A/D の被覆: Bb ∪ C_h。
  for (const A of S2) {
    const mA = maskOf(A), pA = pairsums(A);
    for (const D of S2) {
      const mD = maskOf(D), pD = pairsums(D);
      if (pA[0] === pD[0]) continue;
      for (const B of S3) {
        if (!B.some(t => mA & (1 << t))) continue; // A∩B≠∅
        if (!B.some(t => mD & (1 << t))) continue; // B∩D≠∅
        const pB = pairsums(B);
        if (pB.includes(pA[0]) || pB.includes(pD[0])) continue;
        // A の事前枝刈り: Bb(P(B)∪P(D)) ∪ C_h(3) で未カバー ≤ 6（C のペア和）
        const covA = bbMask(pB.concat(pD), A);
        const uncA = popcount(FULL & ~mA & ~covA);
        if (uncA > 9) continue;
        const covD = bbMask(pA.concat(pB), D);
        const uncD = popcount(FULL & ~mD & ~covD);
        if (uncD > 9) continue;
        for (const C of S3) {
          if (C.some(t => mA & (1 << t))) continue; // A∩C=∅
          if (C.some(t => mD & (1 << t))) continue; // C∩D=∅
          tryQuad([A, B, C, D]);
        }
      }
    }
  }
} else if (FAM === 'adjnox') {
  // ADJ-NOX (2,2,3,3): A(2)=c00, B(2)=c01, C(3)=c10, D(3)=c11
  // 条件: C∩D=∅, B∩D≠∅, A∩D≠∅, A∩C=∅。A/B の被覆: Bb ∪ C_h。
  for (const A of S2) {
    const mA = maskOf(A), pA = pairsums(A);
    for (const B of S2) {
      if (A[0] === B[0] && A[1] === B[1]) continue;
      const mB = maskOf(B), pB = pairsums(B);
      if (pA[0] === pB[0]) continue;
      for (const D of S3) {
        if (!D.some(t => mA & (1 << t))) continue; // A∩D≠∅
        if (!D.some(t => mB & (1 << t))) continue; // B∩D≠∅
        const pD = pairsums(D);
        if (pD.includes(pA[0]) || pD.includes(pB[0])) continue;
        // A の事前枝刈り: Bb(P(B)∪P(D)) ∪ C_h(3) で未カバー ≤ 6（C のペア和）
        const covA = bbMask(pB.concat(pD), A);
        const uncA = popcount(FULL & ~mA & ~covA);
        if (uncA > 9) continue;
        const covB = bbMask(pA.concat(pD), B);
        const uncB = popcount(FULL & ~mB & ~covB);
        if (uncB > 9) continue;
        for (const C of S3) {
          if (C.some(t => mA & (1 << t))) continue; // A∩C=∅
          if (C.some(t => maskOf(D) & (1 << t))) continue; // C∩D=∅
          tryQuad([A, B, C, D]);
        }
      }
    }
  }
} else {
  console.log('unknown family: ' + FAM);
  process.exit(1);
}
console.log('FAM m=' + M + ' fam=' + FAM + ' checked=' + checked + ' found=' + found +
  ' (' + ((Date.now()-t0)/1000).toFixed(1) + 's)');