// des.js — s(2,2,m) 証人の設計列挙（s11高速レーン _s11g・2026-12-09）
//
// 対象: σ=10・構成 {3,3,2,2} のうち隣接型 (2,2,3,3)（A=c00(2), B=c01(2), C=c10(3), D=c11(3)）。
// 残り4順序は箱の対称性（x交換・y交換・xy交換）で同型。対角型 (2,3,3,2) は別構造（未カバー）。
//
// 構造定理（m=18・x-family・零ロス）:
//   2列 A の空点数は m−2 = 16。Bb_A（型bブロック）は高々 k_A·ΣC(k_j,2) = 2·7 = 14 個。
//   より多くのブロック源が要る: x-チャネル（C∩D≠∅ → B の高さ2個がブロック）。
//   x-チャネル使用時 S4 から A∩B=∅ が強制。追加チャネル（A-y: B∩D≠∅ → C の高さ）を
//   使わない限り、被覆は 14+2 = 16 = 空点数 で「零ロス」: Bb_A の14値はすべて
//   T = [0,m−1]∖(A∪B) 内・互いに相異・A の石高さにも B の高さにも重ならない。
//   ⟹ 全ペア和 p ∈ P(B)∪P(C)∪P(D) について p−a1, p−a2 ∈ T（両方）。
//   同様に B について: p ∈ P(A)∪P(C)∪P(D) について p−b1, p−b2 ∈ T。
//   m=19+ では x-オンリーは 14+2 < m−2 で不可能（y-チャネル必須）。
//
// 列挙: A,B（2点組・A∩B=∅）→ 許容ペア和集合 U → P(C),P(D) ⊆ U（3値ずつ・
//   実現可能性: c1=(x+y−z)/2 等が整数で範囲内）→ C∩D≠∅・S3・S4・モデル極大・幾何検証。
// 発見した証人は幾何述語で独立検証するため、列挙の網羅性に依らず確実に正しい。
// 負の結果は「x-オンリー零ロスサブファミリーに証人なし」のみを意味する。
//
// 使用法: node des.js M   （M=18 想定・SLACK=0 固定）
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
function safeModel(colsArr) {
  for (let a = 0; a < 4; a++) for (let b = a+1; b < 4; b++) {
    const A = colsArr[a], B = colsArr[b];
    for (let x = 0; x < A.length; x++) for (let y = x+1; y < A.length; y++)
      for (let u = 0; u < B.length; u++) for (let v = u+1; v < B.length; v++)
        if (A[x] + A[y] === B[u] + B[v]) return false;
  }
  const masks = [0,0,0,0];
  for (let i = 0; i < 4; i++) for (const t of colsArr[i]) masks[i] |= (1 << t);
  if (masks[0] & masks[1] & masks[2] & masks[3]) return false;
  const cx0 = masks[0] & masks[1], cx1 = masks[2] & masks[3];
  if (cx0 && cx1 && cx0 !== cx1) return false;
  const cy0 = masks[0] & masks[2], cy1 = masks[1] & masks[3];
  if (cy0 && cy1 && cy0 !== cy1) return false;
  return true;
}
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

// ---------- 列挙本体 ----------
const M = +process.argv[2] || 18;
const t0 = Date.now();

function subsets2(m) {
  const res = [];
  for (let a = 0; a < m; a++) for (let b = a+1; b < m; b++) res.push([a, b]);
  return res;
}
// ペア和3値組 {x<y<z} → 3点組（実現不可能なら null）
function tripleToSet(x, y, z, m) {
  if ((x + y - z) % 2 !== 0) return null;
  const c1 = (x + y - z) / 2, c2 = (x + z - y) / 2, c3 = (y + z - x) / 2;
  if (c1 < 0 || c3 >= m) return null;
  return [c1, c2, c3]; // c1<c2<c3 自動
}
function pairsums3(S) { return [S[0]+S[1], S[0]+S[2], S[1]+S[2]].sort((a,b)=>a-b); }

const ABs = subsets2(M);
let tried = 0, found = 0;
let witness = null;

for (const A of ABs) {
  for (const B of ABs) {
    if (A[0] === B[0] && A[1] === B[1]) continue;
    let inter = false;
    for (const x of A) if (B.includes(x)) inter = true;
    if (inter) continue; // A∩B=∅（S4・x-family）
    // T = [0,M−1] ∖ (A∪B)
    const inAB = new Array(M).fill(false);
    for (const x of A) inAB[x] = true;
    for (const x of B) inAB[x] = true;
    const Tset = [];
    for (let t = 0; t < M; t++) if (!inAB[t]) Tset.push(t);
    if (Tset.length !== M - 4) throw new Error('T size');
    const Tmask = Tset.reduce((acc, t) => acc | (1 << t), 0);
    // P(B) ∈ (T+a1)∩(T+a2)、P(A) ∈ (T+b1)∩(T+b2)
    const pB = A[0] + A[1], pA = B[0] + B[1]; // 注意: P(A)=a1+a2, P(B)=b1+b2
    const pAval = A[0] + A[1], pBval = B[0] + B[1];
    // A の Bb に使えるペア和 p: p−A[0], p−A[1] ∈ T
    // B の Bb に使えるペア和 p: p−B[0], p−B[1] ∈ T
    // A の Bb に使えるペア和 p: p−A[0], p−A[1] ∈ T（零ロス）
    function okForA(p) { const u = p - A[0], v = p - A[1]; return u >= 0 && u < M && v >= 0 && v < M && ((Tmask >> u) & 1) === 1 && ((Tmask >> v) & 1) === 1; }
    function okForB(p) { const u = p - B[0], v = p - B[1]; return u >= 0 && u < M && v >= 0 && v < M && ((Tmask >> u) & 1) === 1 && ((Tmask >> v) & 1) === 1; }
    // U: C, D のペア和の許容集合（A と B 両方の Bb で有効）
    const U = [];
    for (let p = 0; p <= 2*(M-1); p++) if (okForA(p) && okForB(p)) U.push(p);
    if (U.length < 6) continue;
    if (!okForA(pBval) || !okForB(pAval)) continue;
    // ペア和重複禁止: P(C)∪P(D)∪{P(B)} 相互、P(C)∪P(D)∪{P(A)} 相互
    if (U.includes(pAval) || U.includes(pBval)) {
      // P(A) または P(B) が U に入っている場合、C/D のペア和として使えない（重複するため除外は下で処理）
    }
    // 差禁止: P(B)∪P(C)∪P(D) 内で差が |A1−A2| の組禁止（Bb_A 重複）
    const dA = A[1] - A[0], dB = B[1] - B[0];
    // C, D のペア和組の列挙（U から3値・実現可能・C∩D≠∅ は後でチェック）
    const candSets = [];
    for (let i = 0; i < U.length; i++) for (let j = i+1; j < U.length; j++) for (let k = j+1; k < U.length; k++) {
      const S = tripleToSet(U[i], U[j], U[k], M);
      if (!S) continue;
      candSets.push({ S, ps: [U[i], U[j], U[k]] });
    }
    for (const cC of candSets) {
      // P(C) と P(A), P(B) の重複禁止（安全条件）
      if (cC.ps.includes(pAval) || cC.ps.includes(pBval)) continue;
      // Bb_A 重複禁止: P(B)∪P(C) の差 = dA 禁止
      let bad = false;
      for (const p of cC.ps) { if (Math.abs(p - pBval) === dA) bad = true; for (const q of cC.ps) if (p !== q && Math.abs(p - q) === dA) bad = true; }
      if (bad) continue;
      for (const cD of candSets) {
        if (cD.S[0] === cC.S[0] && cD.S[1] === cC.S[1] && cD.S[2] === cC.S[2]) continue;
        bad = false;
        // P(D) と P(A), P(B), P(C) の重複禁止
        if (cD.ps.includes(pAval) || cD.ps.includes(pBval)) continue;
        let dup = false;
        for (const p of cD.ps) if (cC.ps.includes(p)) dup = true;
        if (dup) continue;
        // Bb 重複禁止（A 側・B 側）
        for (const p of cD.ps) {
          if (Math.abs(p - pBval) === dA) bad = true;
          if (Math.abs(p - pAval) === dB) bad = true;
          for (const q of cD.ps) if (p !== q && (Math.abs(p - q) === dA || Math.abs(p - q) === dB)) bad = true;
          for (const q of cC.ps) if (Math.abs(p - q) === dA || Math.abs(p - q) === dB) bad = true;
        }
        for (const p of cC.ps) if (Math.abs(p - pAval) === dB) bad = true;
        if (bad) continue;
        tried++;
        // C∩D≠∅（x-チャネル）
        let cd = false;
        for (const x of cC.S) if (cD.S.includes(x)) cd = true;
        if (!cd) continue;
        // S4-y: A∩C と B∩D が両方非空は禁止
        let aic = false, bjd = false;
        for (const x of A) if (cC.S.includes(x)) aic = true;
        for (const x of B) if (cD.S.includes(x)) bjd = true;
        if (aic && bjd) continue;
        const cols = [A.slice(), B.slice(), cC.S.slice(), cD.S.slice()];
        if (!safeModel(cols)) continue;
        if (deficitOf(cols, M) !== 0) continue;
        const ver = verifyWitnessGeometric(cols, M);
        if (ver.ok) {
          found++;
          console.log('DES m=' + M + ' cfg=2,2,3,3 geom=VERIFIED witness=' + JSON.stringify(cols) +
            ' pairsums P(A)=' + pAval + ' P(B)=' + pBval + ' P(C)=' + cC.ps + ' P(D)=' + cD.ps);
          witness = cols;
        }
      }
    }
  }
}
console.log('DES m=' + M + ' adj-x zero-waste family: tried=' + tried + ' found=' + found +
  ' (' + ((Date.now()-t0)/1000).toFixed(1) + 's)');