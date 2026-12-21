'use strict';
// eps1_axis_lemma_check.js — 主検証（定理A・定理B・鋭敏性反例の機械検証 + センサス交叉照合）
//
// 対象 (z 座標、すべて整数厳密):
//   C_m = {(x,y) ∈ Z² : x²+y² = m²}   (M = m² の円)
//   X の failure ⟺ W(X) = D(X)
//     W(X) = min_{|Q|=5} max(range_x(Q), range_y(Q))
//     D(X) = W(T(X)),  T(x,y) = (x−y, x+y)
//   witness 弦 (K2615): 等y(または等x)の2点 A,C、座標差 = W(X)、
//     弦中点まわり半径 W/2 の閉L1球に X の点が5点以上。
//
// 検証パート:
//   P1  q0=1 (full class), m ∈ [1,MMAX]: failure 全列挙（exact sliding-window W/D +
//      failure 全件 C(n,5) brute 再計算）+ 定理A結論（水平 witness 弦 t2>0 で窓が
//      上軸点 (0,m) を含む）+ センサス (0900z summary) との全数一致。
//   P2  q0=2, m 奇数: 2 coset A(x odd)/B(x even) の W・D・failure が転置で完全一致
//      （定理B）+ failure の witness 構造（B: 水平弦で窓 ∋ (0,m)、A: 垂直弦で窓 ∋ (m,0)）
//      + 「B の垂直専有 witness」の有無 + センサス一致 (W_z = 2·W_p)。
//   P3  鋭敏性反例: X6 = {(±4,−3),(±3,−4),(0,−5),(0,5)} ⊂ C_5 とその y-鏡映。
//   P3b q0=2 failure の A ∪ {(0,±m)} への軸点追加実験（仮説(i)必要性の追加データ）。
//   P4  出版 witness レコード (0900z chunk JSON) の構造照合:
//      q0=1 は水平弦 t2>0 で窓 ∋ [0,m]、type c は [0,(m+1)/2]、type d は [(m+1)/2,0],
//      type c レコードと type d レコードの弦集合が転置で完全一致。
//   P5  決定性: 2 回実行で byte-identical（呼び出し側で cmp）。

const fs = require('fs');
const MMAX = parseInt(process.env.MMAX || '500', 10);

// ---------- 点集合 ----------
function circlePoints(m) {
  const pts = [];
  for (let x = 0; x <= m; x++) {
    const s = m * m - x * x;
    const y = Math.round(Math.sqrt(s));
    if (y * y !== s) continue;
    if (x === 0) { if (y !== 0) pts.push([0, y], [0, -y]); }
    else if (y === 0) pts.push([x, 0], [-x, 0]);
    else pts.push([x, y], [x, -y], [-x, y], [-x, -y]);
  }
  return pts;
}
function rot(pts) { return pts.map(([x, y]) => [x - y, x + y]); } // T

// ---------- W の厳密計算（sliding-window + 二分探索） ----------
function minSpan5(pts) {
  const n = pts.length; if (n < 5) return null;
  const px = pts.slice().sort((a, b) => a[0] - b[0]);
  let xmin = Infinity, xmax = -Infinity, ymin = Infinity, ymax = -Infinity;
  for (const [x, y] of pts) { if (x < xmin) xmin = x; if (x > xmax) xmax = x; if (y < ymin) ymin = y; if (y > ymax) ymax = y; }
  let lo = 0, hi = Math.max(xmax - xmin, ymax - ymin);
  const ys = new Array(n);
  const feasible = (w) => {
    let j = 0;
    for (let i = 0; i < n; i++) {
      if (j < i) j = i;
      while (j + 1 < n && px[j + 1][0] - px[i][0] <= w) j++;
      if (j - i + 1 >= 5) {
        let m = 0; for (let t = i; t <= j; t++) ys[m++] = px[t][1];
        const s = ys.slice(0, m).sort((a, b) => a - b);
        for (let t = 0; t + 4 < m; t++) if (s[t + 4] - s[t] <= w) return true;
      }
    }
    return false;
  };
  while (lo < hi) { const mid = (lo + hi) >> 1; if (feasible(mid)) hi = mid; else lo = mid + 1; }
  return lo;
}
// ---------- W の総当たり再計算（独立・C(n,5)） ----------
function bruteSpan5(pts) {
  const n = pts.length; if (n < 5) return null;
  let best = Infinity;
  for (let a = 0; a < n - 4; a++) for (let b = a + 1; b < n - 3; b++)
    for (let c = b + 1; c < n - 2; c++) for (let d = c + 1; d < n - 1; d++)
      for (let e = d + 1; e < n; e++) {
        let x0 = pts[a][0], x1 = x0, y0 = pts[a][1], y1 = y0;
        for (const [x, y] of [pts[b], pts[c], pts[d], pts[e]]) {
          if (x < x0) x0 = x; if (x > x1) x1 = x; if (y < y0) y0 = y; if (y > y1) y1 = y;
        }
        const s = Math.max(x1 - x0, y1 - y0); if (s < best) best = s;
      }
  return best;
}

// ---------- witness 弦（z 座標・整数2倍窓テスト） ----------
function witnessChords(pts, W) {
  const n = pts.length, chords = [];
  const byY = new Map();
  for (let i = 0; i < n; i++) { const y = pts[i][1]; if (!byY.has(y)) byY.set(y, []); byY.get(y).push(i); }
  for (const [y, idxs] of byY) for (let a = 0; a < idxs.length; a++) for (let b = a + 1; b < idxs.length; b++) {
    const i = idxs[a], j = idxs[b];
    const w2 = Math.abs(pts[i][0] - pts[j][0]);
    if (w2 === 0 || w2 !== W) continue;
    const sx = pts[i][0] + pts[j][0], win = [];
    for (let k = 0; k < n; k++)
      if (Math.abs(2 * pts[k][0] - sx) + 2 * Math.abs(pts[k][1] - y) <= w2) win.push(pts[k]);
    if (win.length >= 5) chords.push({ orient: 'h', t2: y, b: w2 / 2, cnt: win.length, win });
  }
  const byX = new Map();
  for (let i = 0; i < n; i++) { const x = pts[i][0]; if (!byX.has(x)) byX.set(x, []); byX.get(x).push(i); }
  for (const [x, idxs] of byX) for (let a = 0; a < idxs.length; a++) for (let b = a + 1; b < idxs.length; b++) {
    const i = idxs[a], j = idxs[b];
    const w2 = Math.abs(pts[i][1] - pts[j][1]);
    if (w2 === 0 || w2 !== W) continue;
    const sy = pts[i][1] + pts[j][1], win = [];
    for (let k = 0; k < n; k++)
      if (2 * Math.abs(pts[k][0] - x) + Math.abs(2 * pts[k][1] - sy) <= w2) win.push(pts[k]);
    if (win.length >= 5) chords.push({ orient: 'v', t1: x, b: w2 / 2, cnt: win.length, win });
  }
  return chords;
}
const winHas = (win, p) => win.some(q => q[0] === p[0] && q[1] === p[1]);

// ---------- センサス (0900z summary) ----------
const summary = JSON.parse(fs.readFileSync('/home/user/work/q012-summary.json', 'utf8'));
const census = summary.allFailures;

// ================= P1: q0=1 =================
const p1 = { mmax: MMAX, classes: 0, failures: [], bruteChecks: 0, bruteMismatch: 0, censusOnly: [], mineOnly: [], Wmismatch: [] };
const censusQ1 = new Map(census.filter(f => f.q0 === 1).map(f => [f.m, f]));
for (let m = 1; m <= MMAX; m++) {
  const pts = circlePoints(m); if (pts.length < 5) continue;
  p1.classes++;
  const W = minSpan5(pts), D = minSpan5(rot(pts));
  if (W !== D) {
    // 非failure のサンプル brute 交叉（毎回ではない: m % 7 === 3）
    if (m % 7 === 3 && pts.length <= 36) {
      p1.bruteChecks++;
      if (bruteSpan5(pts) !== W || bruteSpan5(rot(pts)) !== D) p1.bruteMismatch++;
    }
    continue;
  }
  // failure: 全件 brute 再計算
  p1.bruteChecks++;
  if (bruteSpan5(pts) !== W || bruteSpan5(rot(pts)) !== D) p1.bruteMismatch++;
  const chords = witnessChords(pts, W);
  const hPos = chords.filter(c => c.orient === 'h' && c.t2 > 0);
  const topOK = hPos.filter(c => winHas(c.win, [0, m]));
  // 定理Aの恒等式も数値確認: すべての水平弦 t2>0 の窓は (0,m) を含む
  const identOK = hPos.every(c => winHas(c.win, [0, m]));
  const vCount = chords.filter(c => c.orient === 'v').length;
  // ρ対応（回転不変性の機械確認）: h 弦集合の ρ 像と v 弦集合の窓が完全一致
  const rhoWin = (win) => win.map(([x, y]) => [-y, x]).sort((a, b) => a[0] - b[0] || a[1] - b[1]);
  const hWinsRho = chords.filter(c => c.orient === 'h')
    .map(c => JSON.stringify(rhoWin(c.win))).sort();
  const vWins = chords.filter(c => c.orient === 'v')
    .map(c => JSON.stringify(c.win.slice().sort((a, b) => a[0] - b[0] || a[1] - b[1]))).sort();
  const rhoCorr = JSON.stringify(hWinsRho) === JSON.stringify(vWins);
  p1.failures.push({
    m, n: pts.length, W, D, nH: chords.length - vCount, nV: vCount,
    hPosCount: hPos.length, topWindow: topOK.length > 0, identityAllHpos: identOK,
    rhoCorrespondence: rhoCorr,
    minT2h: chords.filter(c => c.orient === 'h').reduce((s, c) => Math.min(s, c.t2), Infinity)
  });
  const cf = censusQ1.get(m);
  if (!cf) p1.mineOnly.push(m); else if (cf.W !== W) p1.Wmismatch.push([m, cf.W, W]);
}
for (const [m, f] of censusQ1) if (f.M <= MMAX * MMAX && !p1.failures.some(g => g.m === m)) p1.censusOnly.push(m);

// ================= P2: q0=2 =================
const p2 = { mmax: MMAX, classes: 0, pairs: 0, transposeMismatch: 0, failures: [], censusOnly: [], mineOnly: [], Wmismatch: [] };
const censusQ2 = new Map(census.filter(f => f.q0 === 2).map(f => [f.M + ':' + f.w0[0] + ',' + f.w0[1], f]));
for (let m = 1; m <= MMAX; m += 2) {
  const pts = circlePoints(m);
  const A = pts.filter(([x]) => x % 2 !== 0); // type d 側 (x odd, (±m,0) を含む)
  const B = pts.filter(([x]) => x % 2 === 0); // type c 側 (x even, (0,±m) を含む)
  if (A.length < 5 || B.length < 5) continue;
  p2.classes += 2;
  const WA = minSpan5(A), DA = minSpan5(rot(A)), WB = minSpan5(B), DB = minSpan5(rot(B));
  if (WA !== WB || DA !== DB) p2.transposeMismatch++;
  p2.pairs++;
  const failA = WA === DA, failB = WB === DB;
  if (failA !== failB) p2.transposeMismatch++;
  if (failA || failB) {
    // brute 再計算（両 coset）
    if (bruteSpan5(A) !== WA || bruteSpan5(rot(A)) !== DA || bruteSpan5(B) !== WB || bruteSpan5(rot(B)) !== DB) p2.transposeMismatch += 1000;
    const chB = witnessChords(B, WB), chA = witnessChords(A, WA);
    const hPosB = chB.filter(c => c.orient === 'h' && c.t2 > 0);
    const vPosA = chA.filter(c => c.orient === 'v' && c.t1 > 0);
    // τ対応（転置定理の機械確認）: B の h 弦集合の τ 像と A の v 弦集合が完全一致
    const tauWin = (win) => win.map(([x, y]) => [y, x]).sort((a, b) => a[0] - b[0] || a[1] - b[1]);
    const tauCorr = JSON.stringify(
      chB.filter(c => c.orient === 'h').map(c => JSON.stringify(tauWin(c.win))).sort()
    ) === JSON.stringify(
      chA.filter(c => c.orient === 'v').map(c => JSON.stringify(c.win.slice().sort((a, b) => a[0] - b[0] || a[1] - b[1]))).sort()
    ) && JSON.stringify(
      chB.filter(c => c.orient === 'v').map(c => JSON.stringify(tauWin(c.win))).sort()
    ) === JSON.stringify(
      chA.filter(c => c.orient === 'h').map(c => JSON.stringify(c.win.slice().sort((a, b) => a[0] - b[0] || a[1] - b[1]))).sort()
    );
    p2.failures.push({
      m, n: B.length, W: WB, D: DB, tauCorrespondence: tauCorr,
      B: { nH: chB.filter(c => c.orient === 'h').length, nV: chB.filter(c => c.orient === 'v').length,
           topWindow: hPosB.some(c => winHas(c.win, [0, m])),
           identityAllHpos: hPosB.every(c => winHas(c.win, [0, m])),
           hasVerticalWitness: chB.some(c => c.orient === 'v') },
      A: { nH: chA.filter(c => c.orient === 'h').length, nV: chA.filter(c => c.orient === 'v').length,
           rightWindow: vPosA.some(c => winHas(c.win, [m, 0])),
           identityAllVpos: vPosA.every(c => winHas(c.win, [m, 0])),
           hasHorizontalWitness: chA.some(c => c.orient === 'h') }
    });
    // census 照合 (w0=(0,1)↔B, (1,0)↔A, W_z = 2·W_p)
    const cB = censusQ2.get(m * m + ':0,1'), cA = censusQ2.get(m * m + ':1,0');
    if (!cB || !cA) p2.mineOnly.push(m);
    else {
      if (2 * cB.W !== WB || 2 * cA.W !== WA) p2.Wmismatch.push([m, cB.W, WB]);
    }
  }
}
{
  const mine = new Set(p2.failures.map(f => f.m));
  for (const [k, f] of censusQ2) if (f.M <= MMAX * MMAX && !mine.has(f.m)) p2.censusOnly.push(f.m);
}

// ================= P3: 鋭敏性反例 =================
const p3 = {};
{
  const X = [[4, -3], [-4, -3], [3, -4], [-3, -4], [0, -5], [0, 5]];
  const Xf = X.map(([x, y]) => [x, -y]);
  for (const [name, S] of [['X6', X], ['X6flip', Xf]]) {
    const W = bruteSpan5(S), D = bruteSpan5(rot(S));
    const chords = witnessChords(S, W);
    const rho = S.map(([x, y]) => [-y, x]);
    const rhoInv = rho.every(p => S.some(q => q[0] === p[0] && q[1] === p[1]));
    p3[name] = {
      W, D, failure: W === D, points: S,
      rhoInvariant: rhoInv,
      chords: chords.map(c => ({ orient: c.orient, t2: c.t2, t1: c.t1, b: c.b, cnt: c.cnt,
        winHasTop: winHas(c.win, [0, 5]), winHasBottom: winHas(c.win, [0, -5]), win: c.win })),
      anyWindowHasTop: chords.some(c => winHas(c.win, [0, 5]))
    };
  }
}

// ================= P3b: 軸点追加実験（q0=2 failure の A へ (0,±m) を足す） =================
const p3b = [];
for (const f of p2.failures) {
  const m = f.m, pts = circlePoints(m);
  const A = pts.filter(([x]) => x % 2 !== 0);
  for (const [name, S] of [
    ['A+top', A.concat([[0, m]])],
    ['A+both', A.concat([[0, m], [0, -m]])]
  ]) {
    const W = minSpan5(S), D = minSpan5(rot(S));
    const fail = W === D;
    // brute 全再計算（n ≤ 34）
    const bW = bruteSpan5(S), bD = bruteSpan5(rot(S));
    if (bW !== W || bD !== D) throw new Error('P3b brute mismatch m=' + m);
    let topWin = null, chordInfo = null, rhoInv = null;
    if (fail) {
      const chords = witnessChords(S, W);
      topWin = chords.some(c => winHas(c.win, [0, m]));
      const rho = S.map(([x, y]) => [-y, x]);
      rhoInv = rho.every(p => S.some(q => q[0] === p[0] && q[1] === p[1]));
      chordInfo = chords.map(c => ({ orient: c.orient, t2: c.t2, t1: c.t1, b: c.b, cnt: c.cnt }));
    }
    p3b.push({ m, variant: name, n: S.length, W, D, failure: fail,
      witnessWindowHasTop: topWin, rhoInvariant: rhoInv, chords: chordInfo });
  }
}

// ================= P4: 出版レコード照合 =================
const p4 = { files: [], records: 0, q1TopOK: 0, q1TopFail: [], typeCTopOK: 0, typeCTopFail: [],
             typeDRightOK: 0, typeDRightFail: [], transposePairOK: 0, transposePairFail: [] };
for (const file of (process.env.CHUNKS || '/home/user/work/q012-chunk0.json').split(',')) {
  const data = JSON.parse(fs.readFileSync(file, 'utf8'));
  const recs = data.failureList || data.failures || data.records || data;
  p4.files.push(file.split('/').pop());
  const byM = new Map();
  for (const r of (Array.isArray(recs) ? recs : [])) {
    p4.records++;
    const m = r.m, W = r.W;
    const hPos = (r.chords || []).filter(c => c.orient === 'h' && c.y > 0);
    const vPos = (r.chords || []).filter(c => c.orient === 'v');
    if (r.q0 === 1) {
      const ok = hPos.some(c => (c.win || []).some(p => p[0] === 0 && p[1] === m));
      if (ok) p4.q1TopOK++; else p4.q1TopFail.push(r.M);
    } else if (r.w0[0] === 0 && r.w0[1] === 1) { // type c: p-image of (0,m) = [0,(m+1)/2]
      const ok = hPos.some(c => (c.win || []).some(p => p[0] === 0 && p[1] === (m + 1) / 2));
      if (ok) p4.typeCTopOK++; else p4.typeCTopFail.push(r.M);
      byM.set('c:' + r.M, r);
    } else { // type d: p-image of (m,0) = [(m+1)/2,0]
      const ok = vPos.some(c => (c.win || []).some(p => p[0] === (m + 1) / 2 && p[1] === 0));
      if (ok) p4.typeDRightOK++; else p4.typeDRightFail.push(r.M);
      byM.set('d:' + r.M, r);
    }
  }
  // 転置対照合: type c と type d の弦集合が転置一致
  for (const [k, rc] of byM) {
    if (!k.startsWith('c:')) continue;
    const rd = byM.get('d:' + k.slice(2));
    if (!rd) continue;
    // τ(type c) と type d をそのまま比較（転置は片側のみに適用）
    const key = (c, tr) => {
      const win = (c.win || []).map(p => tr ? [p[1], p[0]] : [p[0], p[1]])
        .sort((u, v) => u[0] - v[0] || u[1] - v[1]);
      const pair = (c.orient === 'h' ? [c.x1, c.x2] : [c.y1, c.y2]).sort((u, v) => u - v);
      const a = c.orient === 'h' ? c.y : c.x;
      return JSON.stringify({ o: tr ? (c.orient === 'h' ? 'v' : 'h') : c.orient, a, pair, b: c.b, cnt: c.cnt, win });
    };
    const eq = JSON.stringify((rc.chords || []).map(c => key(c, true)).sort()) ===
               JSON.stringify((rd.chords || []).map(c => key(c, false)).sort());
    if (eq) p4.transposePairOK++; else p4.transposePairFail.push(rc.M);
  }
}

// ================= P6: 大規模 fam20 / split failure の直接スポット検証 =================
// 定理Aは m の因数分解に依らない。出版済みの大規模 failure（split: m=845=5·13²,
// fam20: m=1681=41², m=2969², 対照非failure: m=169=13², m=5·2969²）で直接確認。
const p6 = [];
for (const m of [845, 169, 1681, 2969 * 2969, 5 * 2969 * 2969]) {
  const pts = circlePoints(m);
  const W = minSpan5(pts), D = minSpan5(rot(pts));
  const fail = W === D;
  // n ≤ 60 は brute 全再計算、超大は sliding-window のみ（出版値と照合）
  let bruteOK = null;
  if (pts.length <= 60) bruteOK = bruteSpan5(pts) === W && bruteSpan5(rot(pts)) === D;
  let topWin = null, chordsSummary = null;
  if (fail) {
    const chords = witnessChords(pts, W);
    const hPos = chords.filter(c => c.orient === 'h' && c.t2 > 0);
    topWin = hPos.some(c => winHas(c.win, [0, m]));
    chordsSummary = { nH: chords.filter(c => c.orient === 'h').length,
                      nV: chords.filter(c => c.orient === 'v').length,
                      hPosCount: hPos.length };
  }
  p6.push({ m, n: pts.length, W, D, failure: fail, bruteOK, topWindow: topWin, chords: chordsSummary });
}

// ================= 出力 =================
const out = {
  meta: { kit: 'eps1-axis-lemma', date: '2026-12-18', mmax: MMAX, script: 'eps1_axis_lemma_check.js' },
  p1: {
    classes: p1.classes, failures: p1.failures.length,
    bruteChecks: p1.bruteChecks, bruteMismatch: p1.bruteMismatch,
    censusOnly: p1.censusOnly, mineOnly: p1.mineOnly, Wmismatch: p1.Wmismatch,
    allTopWindow: p1.failures.every(f => f.topWindow),
    allIdentityHpos: p1.failures.every(f => f.identityAllHpos),
    allRhoCorrespondence: p1.failures.every(f => f.rhoCorrespondence),
    anyVerticalWitness: p1.failures.filter(f => f.nV > 0).map(f => f.m),
    anyHnegOnly: p1.failures.filter(f => f.minT2h < 0 && f.hPosCount === 0).map(f => f.m),
    failureList: p1.failures
  },
  p2: {
    classes: p2.classes, pairs: p2.pairs, transposeMismatch: p2.transposeMismatch,
    failures: p2.failures.length,
    censusOnly: p2.censusOnly, mineOnly: p2.mineOnly, Wmismatch: p2.Wmismatch,
    allBTopWindow: p2.failures.every(f => f.B.topWindow),
    allBIdentityHpos: p2.failures.every(f => f.B.identityAllHpos),
    allTauCorrespondence: p2.failures.every(f => f.tauCorrespondence),
    allARightWindow: p2.failures.every(f => f.A.rightWindow),
    allAIdentityVpos: p2.failures.every(f => f.A.identityAllVpos),
    BwithVerticalWitness: p2.failures.filter(f => f.B.hasVerticalWitness).map(f => f.m),
    AwithHorizontalWitness: p2.failures.filter(f => f.A.hasHorizontalWitness).map(f => f.m),
    failureList: p2.failures
  },
  p3, p3b, p6,
  p4: { files: p4.files, records: p4.records, q1TopOK: p4.q1TopOK, q1TopFail: p4.q1TopFail,
        typeCTopOK: p4.typeCTopOK, typeCTopFail: p4.typeCTopFail,
        typeDRightOK: p4.typeDRightOK, typeDRightFail: p4.typeDRightFail,
        transposePairOK: p4.transposePairOK, transposePairFail: p4.transposePairFail }
};
fs.writeFileSync(process.env.OUT || '/home/user/work/eps1/outputs/main-check.json', JSON.stringify(out, null, 1));
console.log('P1 classes=' + p1.classes + ' failures=' + p1.failures.length +
  ' brute=' + p1.bruteChecks + '/' + p1.bruteMismatch +
  ' censusOnly=' + JSON.stringify(p1.censusOnly) + ' mineOnly=' + JSON.stringify(p1.mineOnly) +
  ' Wmis=' + p1.Wmismatch.length +
  ' allTop=' + out.p1.allTopWindow + ' allIdent=' + out.p1.allIdentityHpos +
  ' allRho=' + out.p1.allRhoCorrespondence +
  ' vWit=' + JSON.stringify(out.p1.anyVerticalWitness) + ' hnegOnly=' + JSON.stringify(out.p1.anyHnegOnly));
console.log('P2 classes=' + p2.classes + ' failures=' + p2.failures.length +
  ' transposeMismatch=' + p2.transposeMismatch +
  ' censusOnly=' + JSON.stringify(p2.censusOnly) + ' mineOnly=' + JSON.stringify(p2.mineOnly) +
  ' Wmis=' + p2.Wmismatch.length +
  ' Btop=' + out.p2.allBTopWindow + ' Aright=' + out.p2.allARightWindow +
  ' allTau=' + out.p2.allTauCorrespondence +
  ' BvWit=' + JSON.stringify(out.p2.BwithVerticalWitness) + ' AhWit=' + JSON.stringify(out.p2.AwithHorizontalWitness));
console.log('P3 X6 fail=' + p3.X6.failure + ' rhoInv=' + p3.X6.rhoInvariant +
  ' anyWinTop=' + p3.X6.anyWindowHasTop + ' chords=' + JSON.stringify(p3.X6.chords.map(c => ({ o: c.orient, t2: c.t2, top: c.winHasTop }))));
console.log('P3 X6flip fail=' + p3.X6flip.failure + ' anyWinTop=' + p3.X6flip.anyWindowHasTop);
console.log('P3b ' + JSON.stringify(p3b.filter(r => r.failure).length) + ' of ' + p3b.length + ' added-axis variants still fail');
console.log('P6 ' + JSON.stringify(p6));
console.log('P4 records=' + p4.records + ' q1Top=' + p4.q1TopOK + '/' + p4.q1TopFail.length +
  ' cTop=' + p4.typeCTopOK + '/' + p4.typeCTopFail.length +
  ' dRight=' + p4.typeDRightOK + '/' + p4.typeDRightFail.length +
  ' tpPair=' + p4.transposePairOK + '/' + p4.transposePairFail.length);
