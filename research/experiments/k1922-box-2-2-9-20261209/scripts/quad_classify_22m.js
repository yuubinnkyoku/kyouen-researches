// quad_classify_22m.js — B(2,2,m) の禁止4点組の完全分類定理の機械検証。
//
// 定理（全称・紙証明は K1930 item 参照）: B(2,2,m) の相異4点組が禁止
// （4共線 or 4共円）⟺ 次のいずれか:
//   (a) 4点が同一列（同じ(x,y)の縦線）にある（共線）
//   (b) 2列に2+2で、高さ対和が一致（a+b=c+d）（共円）
//   (c) 水平矩形: 対向スライス内の平行な水平単位辺の対
//       {(x,y,t1),(x,1-y,t1),(1-x,y,t2),(1-x,1-y,t2)}（t1=t2 を含む）（共円）
//
// 個数の閉形式: Q(m) = 4*C(m,4) + 6*Σ_s N_s^2 + (2m^2 - m)
//   ただし N_s = #{(a,b): 0<=a<b<=m-1, a+b=s}。
//
// 検証: 全4点組を幾何述語（boxlib.js・census.jsと同一）で判定し、
// 分類 (a)(b)(c) と双方向で照合する（禁止⟺分類型）。閉形式とも照合。
// 使用法: node quad_classify_22m.js [m_min] [m_max]   （既定 2 13）
'use strict';
const { points, forbidden } = require('./boxlib.js');

const mMin = parseInt(process.argv[2] || '2');
const mMax = parseInt(process.argv[3] || '13');

function classifyQuad(P) {
  // 列 (x,y) ごとに高さを集める
  const byCol = new Map();
  for (const q of P) {
    const key = q[0] + ',' + q[1];
    if (!byCol.has(key)) byCol.set(key, []);
    byCol.get(key).push(q[2]);
  }
  if (byCol.size === 1) return 'a'; // 4同列
  if (byCol.size === 2) {
    const vals = [...byCol.values()];
    if (vals[0].length !== 2) return 'none'; // 3+1 は禁止になり得ない
    return vals[0][0] + vals[0][1] === vals[1][0] + vals[1][1] ? 'b' : 'none';
  }
  if (byCol.size === 4) {
    const h = new Map();
    for (const q of P) h.set(q[0] + ',' + q[1], q[2]);
    // y辺対: x=0 の2列が同高 かつ x=1 の2列が同高
    if (h.get('0,0') === h.get('0,1') && h.get('1,0') === h.get('1,1')) return 'c';
    // x辺対: y=0 の2列が同高 かつ y=1 の2列が同高
    if (h.get('0,0') === h.get('1,0') && h.get('0,1') === h.get('1,1')) return 'c';
    return 'none';
  }
  return 'none'; // 3列 (2+1+1) は共面不可能
}

function binom(x, y) {
  let r = 1;
  for (let t = 0; t < y; t++) r = (r * (x - t)) / (t + 1);
  return r;
}

function formulaCounts(m) {
  const aF = 4 * binom(m, 4);
  const N = new Map();
  for (let x = 0; x < m; x++) for (let y = x + 1; y < m; y++) {
    const s = x + y;
    N.set(s, (N.get(s) || 0) + 1);
  }
  let sumSq = 0;
  for (const v of N.values()) sumSq += v * v;
  const bF = 6 * sumSq;
  const cF = 2 * m * m - m;
  return { aF, bF, cF, total: aF + bF + cF };
}

let allExact = true;
const results = [];
for (let m = mMin; m <= mMax; m++) {
  const pts = points(2, 2, m);
  const n = pts.length;
  let geom = 0, a = 0, b = 0, c = 0, mismatch = 0;
  for (let i = 0; i < n; i++)
    for (let j = i + 1; j < n; j++)
      for (let k = j + 1; k < n; k++)
        for (let l = k + 1; l < n; l++) {
          const P = [pts[i], pts[j], pts[k], pts[l]];
          const g = forbidden(P[0], P[1], P[2], P[3]);
          const cls = classifyQuad(P);
          if (g) geom++;
          if (cls === 'a') a++; else if (cls === 'b') b++; else if (cls === 'c') c++;
          if (g !== (cls !== 'none')) mismatch++;
        }
  const F = formulaCounts(m);
  const exact = mismatch === 0 && geom === a + b + c && a === F.aF && b === F.bF && c === F.cF;
  if (!exact) allExact = false;
  results.push({ m, quads_geometric: geom, a, b, c, formula: F, exact });
  console.log('m=' + m + ': geom=' + geom + ' abc={' + a + ',' + b + ',' + c +
    '} formula={' + F.aF + ',' + F.bF + ',' + F.cF + '} ' + (exact ? 'EXACT' : 'MISMATCH'));
}
console.log(allExact ? 'ALL_EXACT m=' + mMin + '..' + mMax : 'FAILED');
