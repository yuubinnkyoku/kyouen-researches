// analyze_s9_death.js — m=12 の size-9 極大証人 224 個のブロック構造解剖。
// 各証人・各非満杯列について、空点がどの機構 ((b)/(c1)/(c2)) でブロックされているかを
// 分解し、クラス別（プロファイル対称類）の共通構造を集計する。
// 使用法: node analyze_s9_death.js <dump.json> [m13sim]
'use strict';
const fs = require('fs');

function maskHeights(H) {
  const hs = []; let h = H;
  while (h) { hs.push(31 - Math.clz32(h & -h)); h &= h - 1; }
  return hs;
}
function pairSumsOf(H) {
  const hs = maskHeights(H); const out = [];
  for (let i = 0; i < hs.length; i++)
    for (let j = i + 1; j < hs.length; j++) out.push(hs[i] + hs[j]);
  return out;
}

const file = process.argv[2];
const m13 = process.argv[3] === 'm13sim';
const data = JSON.parse(fs.readFileSync(file, 'utf8'));
const m = data.m;

// 対称類の代表（XOR-affine群の軌道）
function classOf(p) {
  const s = [...p].sort((a, b) => a - b).join(',');
  if (s === '0,3,3,3') return 'A[0333]';
  if (s === '2,2,2,3') return 'C[2223]';
  if (s === '1,2,3,3') {
    // k=1列とk=2列の位置関係: 対角(i^3)ならD類、隣接ならB類
    const i1 = p.indexOf(1), i2 = p.indexOf(2);
    return (i1 ^ i2) === 3 ? 'D[1332diag]' : 'B[1233adj]';
  }
  return s;
}

const agg = {};   // class -> stats
let total = 0;
for (const prof of data.profiles) {
  if (!prof.dump) continue;
  for (const W of prof.dump) {
    total++;
    const H = W; // [H0,H1,H2,H3]
    const PS = H.map(pairSumsOf);
    const Ey0 = H[0] & H[1], Ey1 = H[2] & H[3];
    const Ex0 = H[0] & H[2], Ex1 = H[1] & H[3];
    const cls = classOf(prof.profile);
    const rec = { cls, profile: prof.profile, W, cols: [] };
    for (let i = 0; i < 4; i++) {
      const k = maskHeights(H[i]).length;
      if (k === 3) { rec.cols.push({ i, k, self: true }); continue; }
      const full = (1 << m) - 1;
      const empty = full & ~H[i];
      const hs = maskHeights(H[i]);
      // (b) ブロック点（機構別に分離: どの列の pair-sum から来たか）
      const Db = {}; let Dbits = 0;
      for (let j = 0; j < 4; j++) {
        if (j === i) continue;
        for (const s of PS[j]) for (const a of hs) {
          const t = s - a;
          if (t >= 0 && t < m) { Dbits |= 1 << t; (Db[j] = Db[j] || []).push(t); }
        }
      }
      const c1act = (i >> 1 === 0 ? Ey1 !== 0 : Ey0 !== 0);
      const c2act = ((i & 1) === 0 ? Ex1 !== 0 : Ex0 !== 0);
      const C1 = c1act ? (H[i ^ 1] & empty) : 0;
      const C2 = c2act ? (H[i ^ 2] & empty) : 0;
      const onlyB = empty & ~((C1) | (C2)) & Dbits;   // (b)専用の空点
      const onlyC = empty & ~(Dbits) & (C1 | C2);     // (c)専用
      const both = empty & Dbits & (C1 | C2);
      const uncovered = empty & ~(Dbits | C1 | C2);
      rec.cols.push({
        i, k, nEmpty: maskHeights(empty).length,
        nB: maskHeights(empty & Dbits).length,
        nC: maskHeights(empty & (C1 | C2)).length,
        nOnlyB: maskHeights(onlyB).length,
        nOnlyC: maskHeights(onlyC).length,
        nBoth: maskHeights(both).length,
        uncovered: maskHeights(uncovered).length,
        c1act, c2act,
        Bsrc: Object.fromEntries(Object.entries(Db).map(([j, ts]) => [j, ts.length])),
      });
    }
    // 集計
    const a = agg[cls] = agg[cls] || { n: 0, colStats: {}, edgePatterns: {} };
    a.n++;
    const ep = `${Ey0 ? 1 : 0}${Ey1 ? 1 : 0}${Ex0 ? 1 : 0}${Ex1 ? 1 : 0}`;
    a.edgePatterns[ep] = (a.edgePatterns[ep] || 0) + 1;
    for (const c of rec.cols) {
      if (c.self) continue;
      const key = `k${c.k}`;
      const s = a.colStats[key] = a.colStats[key] || { n: 0, nEmpty: 0, nOnlyB: 0, nOnlyC: 0, nBoth: 0, c1: 0, c2: 0, bothAct: 0, Bsrc: {} };
      s.n++; s.nEmpty += c.nEmpty; s.nOnlyB += c.nOnlyB; s.nOnlyC += c.nOnlyC; s.nBoth += c.nBoth;
      if (c.c1act) s.c1++; if (c.c2act) s.c2++; if (c.c1act && c.c2act) s.bothAct++;
      const bk = Object.entries(c.Bsrc).map(([j, n]) => `${j}:${n}`).sort().join('|');
      s.Bsrc[bk] = (s.Bsrc[bk] || 0) + 1;
    }
    if (m13) {
      // m=13 シミュレーション: 高さ12の点を追加でブロックする必要がある
      // 各非満杯列で t=12 がブロックされるか（同じ証人を m=13 盤に置いた場合）
      let blocked13 = true;
      for (let i = 0; i < 4; i++) {
        const k = maskHeights(H[i]).length;
        if (k === 3) continue;
        const hs = maskHeights(H[i]);
        let ok = false;
        for (let j = 0; j < 4; j++) {
          if (j === i) continue;
          for (const s of PS[j]) for (const a of hs) if (s - a === 12) ok = true;
        }
        const c1act = (i >> 1 === 0 ? Ey1 !== 0 : Ey0 !== 0);
        const c2act = ((i & 1) === 0 ? Ex1 !== 0 : Ex0 !== 0);
        if (c1act && (H[i ^ 1] >> 12) & 1) ok = true;
        if (c2act && (H[i ^ 2] >> 12) & 1) ok = true;
        if (!ok) blocked13 = false;
      }
      rec.blocked13 = blocked13;
    }
    if (total <= 400) {
      // クラスDの詳細だけ後で見られるよう個別記録は省略（集計で十分）
    }
  }
}
console.log(JSON.stringify({ file, m, total, m13, agg }, null, 1));
