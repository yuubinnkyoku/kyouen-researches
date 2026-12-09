'use strict';
// s22m_mid.js — s(2,2,m) 中間域 (m=11..26) の決定のための構成探索器（ビットマスク版）。
//
// 方針:
//   下界: K1931 列構成予算補題（証明済み・全称）により s(2,2,m) >= f(m)。
//   上界: サイズ sigma (=f(m) から昇順) の極大安全集合を列構成ごとに探索し、
//         発見した証人を幾何述語（collinear4 || concyclic4Exact, 整数厳密）
//         で独立検証する。f(m) サイズで証人が見つかれば s(2,2,m)=f(m) が確定し、
//         有限探索の「負の側」（不存在証明）に依存しない。
//
// モデル（K1930 の禁止組3型分類に基づく。幾何述語と交差検証する）:
//   禁止組 = (a) 4同列共線, (b) 2列2+2対和一致（任意の列ペア・同スライス矩形を含む）,
//            (c) 水平矩形 = 高さtの正方形（4列すべて高さt） or
//                傾き矩形 {(x,0,t),(x,1,t),(x',0,t'),(x',1,t')} と x/y 入れ替え版 (t≠t')
//   安全条件:
//     (S1) 全ての列ペアで pairsums(S_i) ∩ pairsums(S_j) = ∅   [型b・同スライス矩形]
//     (S3) 4列共通の高さなし                                   [正方形]
//     (S4) Cx0=S00∩S01, Cx1=S10∩S11 が両方非空なら一致（Cy0=S00∩S10, Cy1=S01∩S11 も同様）
//   極大条件: 列 i の各空点 (i,t) は以下でブロック:
//     (Ba) k_i=3 / (Bb) t=b+c-a / (Bc1) 正方形 / (Bc2)(Bc3) 傾き矩形
//
// 使用法:
//   node s22m_mid.js calib        # m=10, sigma=7,8,9 で census 較正
//   node s22m_mid.js scan M1 M2   # m=M1..M2 を走査
//   node s22m_mid.js count M S    # m=M, サイズS の全数カウント
//   node s22m_mid.js xval M N     # モデル vs 幾何の交差検証（N サンプル）

// ---------- 幾何述語（sbound_22m.js と同一の整数厳密実装） ----------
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

// ---------- 列構造 ----------
const COLS = ['00','01','10','11'];
const P1 = [1, 0, 3, 2];   // 同xスライス相手（列index 0=00,1=01,2=10,3=11）
const P2 = [2, 3, 0, 1];   // 同yスライス相手
const DIAG = [3, 2, 1, 0];
const XOTHER = [[2,3],[2,3],[0,1],[0,1]]; // x反転スライスの2列
const YOTHER = [[1,3],[0,2],[1,3],[0,2]]; // y反転スライスの2列
const C = (n, r) => { let x = 1; for (let i = 0; i < r; i++) x = x * (n - i) / (i + 1); return x; };

function configMaxM(k) { // k: 4要素配列
  let bound = Infinity;
  for (let i = 0; i < 4; i++) {
    if (k[i] === 3) continue;
    let pairSum = 0;
    for (let j = 0; j < 4; j++) if (j !== i) pairSum += C(k[j], 2);
    const Bi = k[i] === 0 ? (k[P1[i]] + k[P2[i]]) : k[i] * pairSum + k[P1[i]] + k[P2[i]];
    bound = Math.min(bound, k[i] + Bi);
  }
  return bound;
}

// ---------- 部分集合の事前計算 ----------
function subsetsOf(m, kk) { // [{mask, arr, ps}]
  const res = [];
  const cur = [];
  (function rec(start) {
    if (cur.length === kk) {
      let mask = 0;
      for (const t of cur) mask |= (1 << t);
      const ps = [];
      for (let a = 0; a < kk; a++) for (let b = a+1; b < kk; b++) ps.push(cur[a]+cur[b]);
      res.push({ mask, arr: cur.slice(), ps });
      return;
    }
    for (let v = start; v < m; v++) { cur.push(v); rec(v+1); cur.pop(); }
  })(0);
  return res;
}

// ---------- 探索（ビットマスク・枝刈り版） ----------
const popcount = (x) => { let c = 0; while (x) { x &= x - 1; c++; } return c; };

// m, k[4] で極大安全集合を列挙。onFound(colsArr[4]) 毎に呼ぶ。cap 件で打ち切り。
// 列の探索順: k の昇順（カバレージ要求のある k≤2 列を先に置いて早く枝刈り）。
function searchConfig(m, k, cap, onFound) {
  const full = (1 << m) - 1;
  const order = [0,1,2,3].sort((a,b) => k[a] - k[b]);
  const posOf = [0,0,0,0]; // 列index -> dfs順位置
  order.forEach((c, p) => posOf[c] = p);
  const subs = [];
  for (let p = 0; p < 4; p++) {
    const c = order[p], kk = k[c];
    subs.push(kk === 0 ? [{mask:0, arr:[], ps:[]}] : subsetsOf(m, kk));
  }
  let count = 0;
  const masks = [0,0,0,0];   // 列index 4つ分（order ではなく列indexで持つ）
  const idxs = [0,0,0,0];    // dfs順位置 -> subs index
  const usedPS = new Uint8Array(2 * m);
  const arrOf = (c) => subs[posOf[c]][idxs[posOf[c]]].arr;

  // 深さ depth（order[0..depth-1] 置き済み）でのカバレージ実行可能性チェック
  function coverageFeasible(depth) {
    for (let ii = 0; ii < 4; ii++) {
      const ki = k[ii];
      if (ki === 3) continue;
      const empty = full & ~masks[ii];
      const need = popcount(empty);
      if (need === 0) continue;
      let covMask = 0, cap = 0;
      const Si = arrOf(ii);
      for (let j = 0; j < 4; j++) {
        if (j === ii) continue;
        const placed = posOf[j] < depth;
        if (placed) {
          const ps = subs[posOf[j]][idxs[posOf[j]]].ps;
          for (let a = 0; a < Si.length; a++) {
            const aa = Si[a];
            for (let p = 0; p < ps.length; p++) {
              const v = ps[p] - aa;
              if (v >= 0 && v < m) covMask |= (1 << v);
            }
          }
        } else {
          cap += ki * C(k[j], 2);
        }
      }
      // Bc1 正方形
      const p1 = P1[ii], p2 = P2[ii], d = DIAG[ii];
      if (posOf[p1] < depth && posOf[p2] < depth && posOf[d] < depth) {
        covMask |= masks[p1] & masks[p2] & masks[d];
      } else {
        cap += Math.min(k[p1], k[p2], k[d]);
      }
      // Bc2 x方向傾き矩形: (p1,t)∈S_p1 ∧ (S_o1∩S_o2 ≠ ∅)
      const o1 = XOTHER[ii][0], o2 = XOTHER[ii][1];
      if (posOf[p1] < depth) {
        if (posOf[o1] < depth && posOf[o2] < depth) {
          if (masks[o1] & masks[o2]) covMask |= masks[p1];
        } else {
          covMask |= masks[p1]; // 条件未確定→過剰計上（安全）
        }
      } else {
        cap += k[p1];
      }
      // Bc3 y方向
      const q1 = YOTHER[ii][0], q2 = YOTHER[ii][1];
      if (posOf[p2] < depth) {
        if (posOf[q1] < depth && posOf[q2] < depth) {
          if (masks[q1] & masks[q2]) covMask |= masks[p2];
        } else {
          covMask |= masks[p2];
        }
      } else {
        cap += k[p2];
      }
      if (popcount(covMask & empty) + cap < need) return false;
    }
    return true;
  }

  function leaf() {
    // S3: 4列共通高さなし
    if (masks[0] & masks[1] & masks[2] & masks[3]) return false;
    // S4
    const cx0 = masks[0] & masks[1], cx1 = masks[2] & masks[3];
    if (cx0 && cx1 && cx0 !== cx1) return false;
    const cy0 = masks[0] & masks[2], cy1 = masks[1] & masks[3];
    if (cy0 && cy1 && cy0 !== cy1) return false;
    // 極大
    for (let i = 0; i < 4; i++) {
      if (k[i] === 3) continue;
      const empty = full & ~masks[i];
      if (empty === 0) continue;
      let bmask = 0;
      const Si = arrOf(i);
      for (let j = 0; j < 4; j++) {
        if (j === i) continue;
        const ps = subs[posOf[j]][idxs[posOf[j]]].ps;
        for (let a = 0; a < Si.length; a++) {
          const aa = Si[a];
          for (let p = 0; p < ps.length; p++) {
            const v = ps[p] - aa;
            if (v >= 0 && v < m) bmask |= (1 << v);
          }
        }
      }
      bmask |= masks[P1[i]] & masks[P2[i]] & masks[DIAG[i]];
      if (masks[XOTHER[i][0]] & masks[XOTHER[i][1]]) bmask |= masks[P1[i]];
      if (masks[YOTHER[i][0]] & masks[YOTHER[i][1]]) bmask |= masks[P2[i]];
      if (empty & ~bmask) return false;
    }
    return true;
  }

  function dfs(depth) {
    if (count >= cap) return;
    if (depth === 4) {
      if (leaf()) {
        count++;
        if (onFound) {
          const colsArr = [];
          for (let i = 0; i < 4; i++) colsArr.push(arrOf(i).slice());
          onFound(colsArr, count);
        }
      }
      return;
    }
    if (depth >= 1 && !coverageFeasible(depth)) return;
    const c = order[depth];
    const list = subs[depth];
    for (let s = 0; s < list.length; s++) {
      const sub = list[s];
      let ok = true;
      for (const v of sub.ps) { if (usedPS[v]) { ok = false; break; } }
      if (!ok) continue;
      for (const v of sub.ps) usedPS[v] = 1;
      masks[c] = sub.mask;
      idxs[depth] = s;
      dfs(depth + 1);
      for (const v of sub.ps) usedPS[v] = 0;
      if (count >= cap) return;
    }
  }
  dfs(0);
  return count;
}

function allConfigs(sigma) {
  const res = [];
  for (let a = 0; a <= 3; a++) for (let b = 0; b <= 3; b++) for (let c = 0; c <= 3; c++) for (let d = 0; d <= 3; d++) {
    if (a + b + c + d !== sigma) continue;
    res.push([a,b,c,d]);
  }
  return res;
}
function fOf(m) {
  let fv = 12;
  for (let a = 0; a <= 3; a++) for (let b = 0; b <= 3; b++) for (let c = 0; c <= 3; c++) for (let d = 0; d <= 3; d++) {
    const k = [a,b,c,d], s = a+b+c+d;
    if (s === 0 || s > 12) continue;
    if (configMaxM(k) >= m) fv = Math.min(fv, s);
  }
  return fv;
}

// ---------- 幾何検証 ----------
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

// ---------- コマンド ----------
const mode = process.argv[2] || 'scan';

if (mode === 'calib') {
  const expect = { 7: 0, 8: 168, 9: 22880 };
  for (const sigma of [7, 8, 9]) {
    let total = 0;
    const t0 = Date.now();
    for (const k of allConfigs(sigma)) {
      if (configMaxM(k) < 10) continue;
      total += searchConfig(10, k, Infinity, null);
    }
    console.log('CALIB m=10 sigma=' + sigma + ' count=' + total + ' expect=' + expect[sigma] +
      ' ' + (total === expect[sigma] ? 'MATCH' : 'MISMATCH') + ' (' + ((Date.now()-t0)/1000).toFixed(1) + 's)');
  }
} else if (mode === 'count') {
  const m = +process.argv[3], sigma = +process.argv[4];
  let total = 0;
  const byCfg = {};
  const t0 = Date.now();
  for (const k of allConfigs(sigma)) {
    if (configMaxM(k) < m) continue;
    const c = searchConfig(m, k, Infinity, null);
    byCfg[k.join(',')] = (byCfg[k.join(',')] || 0) + c;
    total += c;
  }
  console.log('COUNT m=' + m + ' sigma=' + sigma + ' total=' + total + ' (' + ((Date.now()-t0)/1000).toFixed(1) + 's)');
  console.log('  byCfg=' + JSON.stringify(byCfg));
} else if (mode === 'scan') {
  const m1 = +process.argv[3] || 11, m2 = +process.argv[4] || 26;
  const results = [];
  for (let m = m1; m <= m2; m++) {
    const f = fOf(m);
    let found = null;
    const t0 = Date.now();
    for (let sigma = f; sigma <= 12 && !found; sigma++) {
      const ts = Date.now();
      for (const k of allConfigs(sigma)) {
        if (configMaxM(k) < m) continue;
        let hit = null;
        searchConfig(m, k, 1, (colsArr) => { hit = colsArr; });
        if (hit) {
          const ver = verifyWitnessGeometric(hit, m);
          results.push({ m, sigma, config: k.join(','), witness: hit, geom: ver.ok });
          console.log('SCAN m=' + m + ' sigma=' + sigma + ' cfg=' + k.join(',') +
            ' geom=' + (ver.ok ? 'VERIFIED' : 'FAIL:' + ver.why) +
            ' witness=' + JSON.stringify(hit) + ' (' + ((Date.now()-t0)/1000).toFixed(1) + 's)');
          found = { sigma, k };
          break;
        }
      }
      if (!found) console.log('SCANPROG m=' + m + ' sigma=' + sigma + ' none (' + ((Date.now()-ts)/1000).toFixed(1) + 's)');
    }
    if (!found) console.log('SCAN m=' + m + ' NONE up to sigma=12 (' + ((Date.now()-t0)/1000).toFixed(1) + 's)');
  }
  console.log('RESULT ' + JSON.stringify(results.map(r => ({ m: r.m, sigma: r.sigma, config: r.config, geom: r.geom }))));
} else if (mode === 'xval') {
  const m = +process.argv[3] || 12, trials = +process.argv[4] || 100000;
  const pts = [];
  for (let x = 0; x < 2; x++) for (let y = 0; y < 2; y++) for (let t = 0; t < m; t++) pts.push([x,y,t]);
  const n = pts.length;
  const quads = [];
  for (let i = 0; i < n; i++) for (let j = i+1; j < n; j++)
    for (let a = j+1; a < n; a++) for (let b = a+1; b < n; b++)
      if (forbidden(pts[i], pts[j], pts[a], pts[b])) quads.push([i,j,a,b]);
  function geomSafeMax(subset) {
    const inS = new Uint8Array(n);
    for (const i of subset) inS[i] = 1;
    for (const Q of quads) {
      let c = 0;
      for (const q of Q) if (inS[q]) c++;
      if (c === 4) return { safe: false };
    }
    for (let p = 0; p < n; p++) {
      if (inS[p]) continue;
      let blocked = false;
      for (const Q of quads) {
        if (Q[0] !== p && Q[1] !== p && Q[2] !== p && Q[3] !== p) continue;
        let c = 0;
        for (const q of Q) if (q !== p && inS[q]) c++;
        if (c === 3) { blocked = true; break; }
      }
      if (!blocked) return { safe: true, maximal: false };
    }
    return { safe: true, maximal: true };
  }
  function modelSafeMax(colsArr) {
    const masks = [0,0,0,0];
    for (let i = 0; i < 4; i++) for (const t of colsArr[i]) masks[i] |= (1 << t);
    for (let a = 0; a < 4; a++) for (let b = a+1; b < 4; b++) {
      for (let x = 0; x < colsArr[a].length; x++) for (let y = x+1; y < colsArr[a].length; y++)
        for (let u = 0; u < colsArr[b].length; u++) for (let v = u+1; v < colsArr[b].length; v++)
          if (colsArr[a][x] + colsArr[a][y] === colsArr[b][u] + colsArr[b][v]) return { safe: false };
    }
    if (masks[0] & masks[1] & masks[2] & masks[3]) return { safe: false };
    const cx0 = masks[0] & masks[1], cx1 = masks[2] & masks[3];
    if (cx0 && cx1 && cx0 !== cx1) return { safe: false };
    const cy0 = masks[0] & masks[2], cy1 = masks[1] & masks[3];
    if (cy0 && cy1 && cy0 !== cy1) return { safe: false };
    // maximal
    const full = (1 << m) - 1;
    for (let i = 0; i < 4; i++) {
      if (colsArr[i].length === 3) continue;
      const empty = full & ~masks[i];
      if (!empty) continue;
      let bmask = 0;
      const Si = colsArr[i];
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
      if (empty & ~bmask) return { safe: true, maximal: false };
    }
    return { safe: true, maximal: true };
  }
  let mismatches = 0, checked = 0, maxCount = 0;
  for (let tr = 0; tr < trials; tr++) {
    const colsArr = [];
    let tot = 0;
    for (let i = 0; i < 4; i++) {
      const kk = Math.floor(Math.random() * 4);
      const pool = [];
      for (let t = 0; t < m; t++) pool.push(t);
      for (let a = pool.length - 1; a > 0; a--) { const b = Math.floor(Math.random()*(a+1)); const tmp = pool[a]; pool[a] = pool[b]; pool[b] = tmp; }
      colsArr.push(pool.slice(0, kk).sort((x,y)=>x-y));
      tot += kk;
    }
    if (!tot) continue;
    const mm = modelSafeMax(colsArr);
    const subset = [];
    for (let i = 0; i < 4; i++) for (const t of colsArr[i]) {
      subset.push((+COLS[i][0]) * 2 * m + (+COLS[i][1]) * m + t);
    }
    const g = geomSafeMax(subset);
    checked++;
    if (mm.safe !== g.safe || (mm.safe && mm.maximal !== g.maximal)) {
      mismatches++;
      if (mismatches <= 5) console.log('XVAL MISMATCH ' + JSON.stringify(colsArr) + ' model=' + JSON.stringify(mm) + ' geom=' + JSON.stringify(g));
    }
    if (mm.safe && mm.maximal) maxCount++;
  }
  console.log('XVAL m=' + m + ' checked=' + checked + ' mismatches=' + mismatches + ' maximalSafe=' + maxCount +
    ' quads=' + quads.length + ' ' + (mismatches === 0 ? 'ALL_MATCH' : 'FAIL'));
}