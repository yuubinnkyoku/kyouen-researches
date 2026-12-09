// m26enum.js — s(2,2,26) σ=11 の決定論的全列挙（s11高速レーン _s11g・2026-12-09）
//
// 構造補題（零ロス強制・計数証明）: m=26, cfg {3,3,3,2} で 2石列を A=c00 と置く
// （箱対称性で4列は同一軌道なので WLOG・残り3列 B,C,D を全列挙すれば完全）。
// A の空点は 24 個。ブロック源は:
//   Bb: 他3列の対和 9 個 × A の2石 = 高々 18 点
//   Bc2: C∩D≠∅ → B の高さ 3 点 / Bc3: B∩D≠∅ → C の高さ 3 点 / Bc1: B∩C∩D ⊆ B∪C
// C∩D=∅ なら ≤21<24、C∩D≠∅ でも B∩D=∅ なら ≤21<24。
// よって C∩D≠∅ ∧ B∩D≠∅ が強制され、上限 18+|B∪C| ≤ 24 が丁度なので零ロスが強制:
//   (i) B∩C=∅（|B∪C|=6）・A∩B=A∩C=∅（チャネルブロックが空点に落ちる）
//   (ii) 9 対和の各 p について p−a1, p−a2 ∈ T := [0,26)∖(A∪B∪C)（|T|=18）
//   (iii) 18 個の Bb 点が相異なる ⟺ 9 対和のどの2つも差が dA=a2−a1 に等しくない
//   (iv) このとき A の空点 24 = (B∪C の6点) ∪ (Bb の18点=T) で被覆が丁度成立
// S3 は B∩C=∅ で自動、S4-x/y は A∩B=A∩C=∅ で自動、S1 は対和の非重複で保証
// （P(A)=a1+a2 は P(A)−a1=a2∈A∉T により他列対和から自動排除）。
// B,C,D は3石列なので Ba で自己完結に極大。よって上記条件を満たす (A,B,C,D)
// はすべて s(2,2,26)≤11 の証人であり、条件を満たすものが存在しなければ
// σ=11 は不存在 → s(2,2,26)=12（f(26)=11 が非タイトの最初の例）。
//
// 幾何述語・モデルは s22m_mid.js / rwit.js と同一実装（verbatim）。
'use strict';

// ---------- 幾何述語（verbatim） ----------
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

// ---------- モデル（verbatim） ----------
const COLS = ['00','01','10','11'];
const P1 = [1, 0, 3, 2];
const P2 = [2, 3, 0, 1];
const DIAG = [3, 2, 1, 0];
const XOTHER = [[2,3],[2,3],[0,1],[0,1]];
const YOTHER = [[1,3],[0,2],[1,3],[0,2]];
const popcount = (x) => { let c = 0; while (x) { x &= x - 1; c++; } return c; };
function masksOf(colsArr) {
  const masks = [0,0,0,0];
  for (let i = 0; i < 4; i++) for (const t of colsArr[i]) masks[i] |= (1 << t);
  return masks;
}
function safeModel(colsArr) {
  for (let a = 0; a < 4; a++) for (let b = a+1; b < 4; b++) {
    const A = colsArr[a], B = colsArr[b];
    for (let x = 0; x < A.length; x++) for (let y = x+1; y < A.length; y++)
      for (let u = 0; u < B.length; u++) for (let v = u+1; v < B.length; v++)
        if (A[x] + A[y] === B[u] + B[v]) return false;
  }
  const masks = masksOf(colsArr);
  if (masks[0] & masks[1] & masks[2] & masks[3]) return false;
  const cx0 = masks[0] & masks[1], cx1 = masks[2] & masks[3];
  if (cx0 && cx1 && cx0 !== cx1) return false;
  const cy0 = masks[0] & masks[2], cy1 = masks[1] & masks[3];
  if (cy0 && cy1 && cy0 !== cy1) return false;
  return true;
}
function deficitOf(colsArr, m) {
  const masks = masksOf(colsArr);
  const full = (1 << m) - 1;
  let def = 0;
  const perCol = [0,0,0,0];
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
    perCol[i] = popcount(full & ~masks[i] & ~bmask);
    def += perCol[i];
  }
  return { def, perCol };
}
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

// ---------- 列挙 ----------
const M = +(process.argv[2] || 26);
const t0 = Date.now();
const FULL = (1 << M) - 1;
const pairsums3 = (S) => [S[0]+S[1], S[0]+S[2], S[1]+S[2]];

// 3部分集合の全列挙（プール付き）
function triplesOf(pool) {
  const res = [];
  for (let i = 0; i < pool.length; i++) for (let j = i+1; j < pool.length; j++)
    for (let k = j+1; k < pool.length; k++) res.push([pool[i], pool[j], pool[k]]);
  return res;
}
const maskOf = (arr) => arr.reduce((a, t) => a | (1 << t), 0);

let tried4 = 0, found = 0;
const witnesses = [];

for (let a1 = 0; a1 < M; a1++) for (let a2 = a1+1; a2 < M; a2++) {
  const A = [a1, a2], dA = a2 - a1, pA = a1 + a2;
  const Amask = (1 << a1) | (1 << a2);
  // 対和窓: p ∈ [a2, a1 + M − 1]
  const wLo = a2, wHi = a1 + M - 1;
  if (wHi - wLo + 1 < 10) continue; // 9対和+P(A) に足りない
  const poolNoA = [];
  for (let t = 0; t < M; t++) if (!(Amask >> t & 1)) poolNoA.push(t);

  // --- B 候補: PS(B) ⊂ W, p−a1,p−a2 ∈ [0,M)∖(A∪B), PS(B) 内の dA 差なし ---
  const Bs = [];
  for (const B of triplesOf(poolNoA)) {
    const ps = pairsums3(B);
    let ok = true;
    for (const p of ps) { if (p < wLo || p > wHi) { ok = false; break; } }
    if (!ok) continue;
    if (Math.abs(ps[0]-ps[1]) === dA || Math.abs(ps[0]-ps[2]) === dA || Math.abs(ps[1]-ps[2]) === dA) continue;
    const Bmask = maskOf(B);
    for (const p of ps) {
      const u = p - a1, v = p - a2;
      if (u < 0 || u >= M || v < 0 || v >= M) { ok = false; break; }
      if ((Amask >> u) & 1 || (Bmask >> u) & 1 || (Amask >> v) & 1 || (Bmask >> v) & 1) { ok = false; break; }
    }
    if (!ok) continue;
    Bs.push({ S: B, ps, mask: Bmask });
  }

  for (const Bc of Bs) {
    const ABmask = Amask | Bc.mask;
    const poolNoAB = [];
    for (let t = 0; t < M; t++) if (!((ABmask >> t) & 1)) poolNoAB.push(t);
    const psB = Bc.ps;
    // --- C 候補: PS(C) ⊂ W, PS(C)∩PS(B)=∅, dA差なし, p−a ∈ [0,M)∖(A∪B∪C),
    //     B の対和の平行移動も C を避ける ---
    const Cs = [];
    for (const C of triplesOf(poolNoAB)) {
      const ps = pairsums3(C);
      let ok = true;
      for (const p of ps) { if (p < wLo || p > wHi) { ok = false; break; } }
      if (!ok) continue;
      if (ps.includes(pA)) continue;
      for (const p of ps) if (psB.includes(p)) { ok = false; break; }
      if (!ok) continue;
      let bad = false;
      for (const p of ps) for (const q of psB) if (Math.abs(p - q) === dA) bad = true;
      if (bad) continue;
      if (Math.abs(ps[0]-ps[1]) === dA || Math.abs(ps[0]-ps[2]) === dA || Math.abs(ps[1]-ps[2]) === dA) continue;
      const Cmask = maskOf(C);
      for (const p of ps) {
        const u = p - a1, v = p - a2;
        if (u < 0 || u >= M || v < 0 || v >= M) { ok = false; break; }
        if ((ABmask >> u) & 1 || (Cmask >> u) & 1 || (ABmask >> v) & 1 || (Cmask >> v) & 1) { ok = false; break; }
      }
      if (!ok) continue;
      // B の対和の平行移動が C を避ける
      for (const p of psB) {
        const u = p - a1, v = p - a2;
        if ((Cmask >> u) & 1 || (Cmask >> v) & 1) { ok = false; break; }
      }
      if (!ok) continue;
      Cs.push({ S: C, ps, mask: Cmask });
    }

    for (const Cc of Cs) {
      const ABCmask = ABmask | Cc.mask;
      // T = [0,M) ∖ (A∪B∪C)
      const psBC = psB.concat(Cc.ps);
      // D の対和候補 U: p ∈ W, p−a1,p−a2 ∈ T, PS(BC) と重複なし, dA 差なし
      const U = [];
      for (let p = wLo; p <= wHi; p++) {
        if (p === pA) continue;
        if (psBC.includes(p)) continue;
        const u = p - a1, v = p - a2;
        if (u < 0 || u >= M || v < 0 || v >= M) continue;
        if ((ABCmask >> u) & 1 || (ABCmask >> v) & 1) continue;
        let bad = false;
        for (const q of psBC) if (Math.abs(p - q) === dA) bad = true;
        if (bad) continue;
        U.push(p);
      }
      if (U.length < 3) continue;
      // D: 3対和 ∈ U（実現可能・順序復元）+ C∩D≠∅ + B∩D≠∅
      for (let i = 0; i < U.length; i++) for (let j = i+1; j < U.length; j++) for (let k = j+1; k < U.length; k++) {
        const x = U[i], y = U[j], z = U[k];
        if ((x + y - z) % 2 !== 0) continue;
        const c1 = (x + y - z) / 2, c2 = (x + z - y) / 2, c3 = (y + z - x) / 2;
        if (c1 < 0 || c3 >= M) continue;
        const D = [c1, c2, c3];
        const Dmask = maskOf(D);
        if (!(Dmask & Cc.mask)) continue; // C∩D≠∅
        if (!(Dmask & Bc.mask)) continue; // B∩D≠∅
        tried4++;
        const cols = [A.slice(), Bc.S.slice(), Cc.S.slice(), D.slice()];
        if (!safeModel(cols)) continue;
        const { def } = deficitOf(cols, M);
        if (def !== 0) continue;
        const ver = verifyWitnessGeometric(cols, M);
        if (ver.ok) {
          found++;
          witnesses.push(cols);
          console.log('M26WIT m=' + M + ' geom=VERIFIED witness=' + JSON.stringify(cols) +
            ' A=' + JSON.stringify(A) + ' psB=' + psB + ' psC=' + Cc.ps + ' psD=' + [x,y,z] +
            ' (' + ((Date.now()-t0)/1000).toFixed(1) + 's)');
        }
      }
    }
  }
  if ((a1 * M + a2) % 32 === 0)
    console.log('M26PROG A=[' + a1 + ',' + a2 + '] Bs=' + Bs.length + ' tried4=' + tried4 +
      ' found=' + found + ' (' + ((Date.now()-t0)/1000).toFixed(1) + 's)');
}
console.log('M26 m=' + M + ' sigma=11 zero-waste enumeration COMPLETE: tried=' + tried4 +
  ' found=' + found + ' (' + ((Date.now()-t0)/1000).toFixed(1) + 's)');
console.log(found === 0 ? 'M26_RESULT: NO WITNESS -> s(2,2,26)=12 (sigma=11 nonexistent by complete zero-waste enumeration)' :
  'M26_RESULT: WITNESS FOUND -> s(2,2,26)=11');