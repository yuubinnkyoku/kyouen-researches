#!/usr/bin/env node
'use strict';
/*
 * sn_square_curvecap.js
 *
 * M(n) := n×n 整数格子盤（座標 0..n-1）内の単一の直線または円が載せる格子点数の最大値
 * の完全センサス（n = 3..25）と、K1920 定理C の精密化
 *
 *   極大安全 k-石集合が n×n 盤に存在するなら n² − k ≤ C(k,3)·(M(n) − 3)
 *
 * （K1920 は自明上界 2n−3 を使用。ここでは有限完全列挙で確定した真の曲線上限 M(n)
 *   に置き換える。証明の構造は K1920 と同一: 各非石点は「ちょうど3石を載せる曲線」
 *   で block され、曲線ごとの被覆数は |C∩grid| − 3 ≤ M(n) − 3、3点組は相異なる曲線
 *   を定める。）および s_n 下界表の改善、n=3,4,5 の極大安全集合完全列挙による
 * K1916 公刊カウントの再現と被覆機構の end-to-end 検証。
 *
 * 決定性: 乱数・時刻・環境依存の出力は一切使用しない。
 *
 * Usage:
 *   node sn_square_curvecap.js census <nmin> <nmax>    -> census-<nmin>-<nmax>.json
 *   node sn_square_curvecap.js final <censusFile> ...   -> log.json
 */

const fs = require('fs');

// ---------- 基本ヘルパ ----------

function gcd(a, b) {
  a = Math.abs(a); b = Math.abs(b);
  while (b) { const t = a % b; a = b; b = t; }
  return a;
}

// 完全平方判定用の前置フィルタ（平方数 mod 64 / mod 63 の表）
const SQ64 = new Uint8Array(64);
for (let i = 0; i < 64; i++) SQ64[(i * i) & 63] = 1;
const SQ63 = new Uint8Array(63);
for (let i = 0; i < 63; i++) SQ63[(i * i) % 63] = 1;

// 0 <= v < 2^52 の整数平方根（正確）
function isqrt(v) {
  if (v < 0) return -1;
  let s = Math.round(Math.sqrt(v));
  while (s > 0 && s * s > v) s--;
  while ((s + 1) * (s + 1) <= v) s++;
  return s;
}

function coords(n) {
  const N = n * n;
  const xs = new Int32Array(N), ys = new Int32Array(N);
  for (let i = 0; i < N; i++) { xs[i] = i % n; ys[i] = (i / n) | 0; }
  return { xs, ys };
}

// ---------- 円の整数表現 ----------
// 点 p を原点に平行移動し a = q-p, b = r-p, D = ax*by - ay*bx != 0 とするとき、
// 3点を通る円は  F(x,y) = (M2(x-px)-Nx)^2 + (M2(y-py)-Ny)^2 - R2 = 0
// ただし M2 = 2|D|, (Nx,Ny) は D>0 に正規化したもの, R2 = Nx^2+Ny^2。
// 全整数は n<=25 で < 2^53 なので float64 演算で正確。

function circleParams(px, py, ax, ay, bx, by) {
  const a2 = ax * ax + ay * ay, b2 = bx * bx + by * by;
  let Nx = a2 * by - b2 * ay, Ny = b2 * ax - a2 * bx;
  let D = ax * by - ay * bx;
  let M2 = 2 * D;
  if (D < 0) { M2 = -M2; Nx = -Nx; Ny = -Ny; }
  return { M2, Nx, Ny, R2: Nx * Nx + Ny * Ny };
}

// 円の格子点を列挙（collect が null なら個数のみ）
function circleGridPoints(n, px, py, M2, Nx, Ny, R2, collect) {
  const sR = isqrt(R2);
  let lo = Math.ceil((M2 * py + Ny - sR) / M2); if (lo < 0) lo = 0;
  let hi = Math.floor((M2 * py + Ny + sR) / M2); if (hi > n - 1) hi = n - 1;
  const M2py = M2 * py;
  let cnt = 0;
  for (let y = lo; y <= hi; y++) {
    const Wy = M2 * y - M2py - Ny;
    const V = R2 - Wy * Wy;
    if (V < 0) continue;
    if (!SQ64[V & 63]) continue;
    if (!SQ63[V % 63]) continue;
    const s = isqrt(V);
    if (s * s !== V) continue;
    let t = s + Nx;
    if (t % M2 === 0) { const x = px + t / M2; if (x >= 0 && x < n) { cnt++; if (collect) collect.push([x, y]); } }
    if (s > 0) {
      t = -s + Nx;
      if (t % M2 === 0) { const x = px + t / M2; if (x >= 0 && x < n) { cnt++; if (collect) collect.push([x, y]); } }
    }
  }
  return cnt;
}

// ---------- C2: 円センサス（三つ組掃引・完全列挙） ----------

function censusCircles(n) {
  const { xs, ys } = coords(n);
  const N = n * n;
  let bestCount = 0, bestWit = null;
  let triples = 0, circlesCounted = 0;
  for (let ip = 0; ip < N; ip++) {
    const px = xs[ip], py = ys[ip];
    for (let iq = ip + 1; iq < N; iq++) {
      const ax = xs[iq] - px, ay = ys[iq] - py;
      const a2 = ax * ax + ay * ay;
      for (let ir = iq + 1; ir < N; ir++) {
        const bx = xs[ir] - px, by = ys[ir] - py;
        const D = ax * by - ay * bx;
        if (D === 0) continue; // 共線三つ組は円を定めない（直線は別途）
        triples++;
        const b2 = bx * bx + by * by;
        let Nx = a2 * by - b2 * ay, Ny = b2 * ax - a2 * bx;
        let M2 = 2 * D;
        if (D < 0) { M2 = -M2; Nx = -Nx; Ny = -Ny; }
        const R2 = Nx * Nx + Ny * Ny;
        const sR = isqrt(R2);
        // 行範囲・列範囲の前置枝刈り: 各行・各列高々2点
        let lo = Math.ceil((M2 * py + Ny - sR) / M2); if (lo < 0) lo = 0;
        let hi = Math.floor((M2 * py + Ny + sR) / M2); if (hi > n - 1) hi = n - 1;
        if (2 * (hi - lo + 1) <= bestCount) continue;
        let clo = Math.ceil((M2 * px + Nx - sR) / M2); if (clo < 0) clo = 0;
        let chi = Math.floor((M2 * px + Nx + sR) / M2); if (chi > n - 1) chi = n - 1;
        if (2 * (chi - clo + 1) <= bestCount) continue;
        circlesCounted++;
        // 個数計算（circleGridPoints と同一ロジックのインライン版）
        const M2py = M2 * py;
        let cnt = 0;
        for (let y = lo; y <= hi; y++) {
          const Wy = M2 * y - M2py - Ny;
          const V = R2 - Wy * Wy;
          if (V < 0) continue;
          if (!SQ64[V & 63]) continue;
          if (!SQ63[V % 63]) continue;
          const s = isqrt(V);
          if (s * s !== V) continue;
          let t = s + Nx;
          if (t % M2 === 0) { const x = px + t / M2; if (x >= 0 && x < n) cnt++; }
          if (s > 0) {
            t = -s + Nx;
            if (t % M2 === 0) { const x = px + t / M2; if (x >= 0 && x < n) cnt++; }
          }
        }
        if (cnt > bestCount) {
          bestCount = cnt;
          bestWit = { p: [px, py], q: [xs[iq], ys[iq]], r: [xs[ir], ys[ir]], M2, Nx, Ny, R2 };
        }
      }
    }
  }
  return { n, maxCircle: bestCount, witness: bestWit, triplesNonCollinear: triples, circlesCounted };
}

// ---------- C1: 直線センサス（ペア歩行・完全） ----------

function censusLines(n) {
  const { xs, ys } = coords(n);
  const N = n * n;
  let best = 0, bestPair = null;
  for (let ip = 0; ip < N; ip++) {
    for (let iq = ip + 1; iq < N; iq++) {
      let dx = xs[iq] - xs[ip], dy = ys[iq] - ys[ip];
      const g = gcd(dx, dy); dx /= g; dy /= g;
      let c = 1; // ip（前方歩行が iq を数える）
      let x = xs[ip] + dx, y = ys[ip] + dy;
      while (x >= 0 && x < n && y >= 0 && y < n) { c++; x += dx; y += dy; }
      x = xs[ip] - dx; y = ys[ip] - dy;
      while (x >= 0 && x < n && y >= 0 && y < n) { c++; x -= dx; y -= dy; }
      if (c > best) { best = c; bestPair = [ip, iq]; }
    }
  }
  return { maxLine: best, witnessPair: bestPair };
}

// ---------- 独立第二実装（Cramer 公式・評価ベース） ----------

function det3(a, b, c, d, e, f, g, h, i) {
  return a * (e * i - f * h) - b * (d * i - f * g) + c * (d * h - e * g);
}

function indieCensus(n) {
  const { xs, ys } = coords(n);
  const N = n * n;
  // 円: 三つ組ごとに Cramer 公式で D(x^2+y^2)+Ux+Vy+W=0 を整数で解き、全点評価で数える
  let bestCircle = 0;
  for (let ip = 0; ip < N; ip++) {
    const x1 = xs[ip], y1 = ys[ip], s1 = x1 * x1 + y1 * y1;
    for (let iq = ip + 1; iq < N; iq++) {
      const x2 = xs[iq], y2 = ys[iq], s2 = x2 * x2 + y2 * y2;
      for (let ir = iq + 1; ir < N; ir++) {
        const x3 = xs[ir], y3 = ys[ir], s3 = x3 * x3 + y3 * y3;
        const D = det3(x1, y1, 1, x2, y2, 1, x3, y3, 1);
        if (D === 0) continue;
        const U = det3(-s1, y1, 1, -s2, y2, 1, -s3, y3, 1);
        const V = det3(x1, -s1, 1, x2, -s2, 1, x3, -s3, 1);
        const W = det3(x1, y1, -s1, x2, y2, -s2, x3, y3, -s3);
        let cnt = 0;
        for (let j = 0; j < N; j++) {
          const x = xs[j], y = ys[j];
          if (D * (x * x + y * y) + U * x + V * y + W === 0) cnt++;
        }
        if (cnt > bestCircle) bestCircle = cnt;
      }
    }
  }
  // 直線: ペアごとに Ax+By+C=0 を整数で作り、全点評価で数える
  let bestLine = 0;
  for (let ip = 0; ip < N; ip++) {
    for (let iq = ip + 1; iq < N; iq++) {
      const A = ys[ip] - ys[iq], B = xs[iq] - xs[ip], C = xs[ip] * ys[iq] - xs[iq] * ys[ip];
      let cnt = 0;
      for (let j = 0; j < N; j++) if (A * xs[j] + B * ys[j] + C === 0) cnt++;
      if (cnt > bestLine) bestLine = cnt;
    }
  }
  return { maxCircle: bestCircle, maxLine: bestLine };
}

// ---------- C5: 極大安全集合の完全列挙（禁止カウンタ + trail undo DFS） ----------

function enumerateMaximal(n) {
  const { xs, ys } = coords(n);
  const N = n * n;
  const blocked = new Int32Array(N);
  const inS = new Uint8Array(N);
  const stones = [];
  const counts = Object.create(null);
  const maximalSets = [];
  let nodes = 0;

  // 石 s を既存石 u,v と通る曲線上の点を marked に記録しつつ block する
  function markCurve(s, u, v, marked) {
    const px = xs[s], py = ys[s];
    const ax = xs[u] - px, ay = ys[u] - py, bx = xs[v] - px, by = ys[v] - py;
    const D = ax * by - ay * bx;
    if (D === 0) {
      let dx = xs[u] - px, dy = ys[u] - py;
      const g = gcd(dx, dy); dx /= g; dy /= g;
      let x = px + dx, y = py + dy;
      while (x >= 0 && x < n && y >= 0 && y < n) {
        const idx = y * n + x;
        if (idx !== s) { blocked[idx]++; marked.push(idx); }
        x += dx; y += dy;
      }
      x = px - dx; y = py - dy;
      while (x >= 0 && x < n && y >= 0 && y < n) {
        const idx = y * n + x;
        if (idx !== s) { blocked[idx]++; marked.push(idx); }
        x -= dx; y -= dy;
      }
      return;
    }
    const a2 = ax * ax + ay * ay, b2 = bx * bx + by * by;
    let Nx = a2 * by - b2 * ay, Ny = b2 * ax - a2 * bx;
    let M2 = 2 * D;
    if (D < 0) { M2 = -M2; Nx = -Nx; Ny = -Ny; }
    const R2 = Nx * Nx + Ny * Ny;
    const sR = isqrt(R2);
    let lo = Math.ceil((M2 * py + Ny - sR) / M2); if (lo < 0) lo = 0;
    let hi = Math.floor((M2 * py + Ny + sR) / M2); if (hi > n - 1) hi = n - 1;
    const M2py = M2 * py;
    for (let y = lo; y <= hi; y++) {
      const Wy = M2 * y - M2py - Ny;
      const V = R2 - Wy * Wy;
      if (V < 0) continue;
      if (!SQ64[V & 63]) continue;
      if (!SQ63[V % 63]) continue;
      const sV = isqrt(V);
      if (sV * sV !== V) continue;
      let t = sV + Nx;
      if (t % M2 === 0) {
        const x = px + t / M2;
        if (x >= 0 && x < n) { const idx = y * n + x; if (idx !== s) { blocked[idx]++; marked.push(idx); } }
      }
      if (sV > 0) {
        t = -sV + Nx;
        if (t % M2 === 0) {
          const x = px + t / M2;
          if (x >= 0 && x < n) { const idx = y * n + x; if (idx !== s) { blocked[idx]++; marked.push(idx); } }
        }
      }
    }
  }

  function dfs(i) {
    nodes++;
    if (i === N) {
      for (let j = 0; j < N; j++) {
        if (!inS[j] && blocked[j] === 0) return; // 非極大
      }
      const k = stones.length;
      counts[k] = (counts[k] || 0) + 1;
      maximalSets.push(stones.slice());
      return;
    }
    if (blocked[i] === 0) {
      // 追加枝（安全）
      const undoList = [];
      for (let a = 0; a < stones.length; a++)
        for (let b = a + 1; b < stones.length; b++) {
          const marked = [];
          markCurve(i, stones[a], stones[b], marked);
          undoList.push(marked);
        }
      stones.push(i); inS[i] = 1;
      dfs(i + 1);
      stones.pop(); inS[i] = 0;
      for (let k = undoList.length - 1; k >= 0; k--) {
        const marked = undoList[k];
        for (let t = marked.length - 1; t >= 0; t--) blocked[marked[t]]--;
      }
      // スキップ枝
      dfs(i + 1);
    } else {
      dfs(i + 1);
    }
  }
  dfs(0);
  const dist = {};
  for (const k of Object.keys(counts)) dist[k] = counts[k];
  return { n, distribution: dist, maximalSets, nodes };
}

// ---------- 独立検証: 直接幾何による安全性・被覆・不等式 ----------

function makeOnCurve(n) {
  const { xs, ys } = coords(n);
  // p,q,r を通る曲線（共線なら直線、それ以外は円）上に点 x があるか（正確整数判定）
  return function onCurve(p, q, r, x) {
    const px = xs[p], py = ys[p];
    const ax = xs[q] - px, ay = ys[q] - py, bx = xs[r] - px, by = ys[r] - py;
    const dx = xs[x] - px, dy = ys[x] - py;
    const D = ax * by - ay * bx;
    if (D === 0) return dx * ay - dy * ax === 0;
    const a2 = ax * ax + ay * ay, b2 = bx * bx + by * by;
    let Nx = a2 * by - b2 * ay, Ny = b2 * ax - a2 * bx;
    let M2 = 2 * D;
    if (D < 0) { M2 = -M2; Nx = -Nx; Ny = -Ny; }
    const R2 = Nx * Nx + Ny * Ny;
    const X = M2 * dx - Nx, Y = M2 * dy - Ny;
    return X * X + Y * Y === R2;
  };
}

function verifyMaximalSet(n, S, M_n) {
  const N = n * n;
  const onCurve = makeOnCurve(n);
  const inS = new Uint8Array(N);
  for (const s of S) inS[s] = 1;
  const k = S.length;
  // (a) 安全性: どの4点組も共円・共線でない
  for (let a = 0; a < k; a++)
    for (let b = a + 1; b < k; b++)
      for (let c = b + 1; c < k; c++) {
        // 曲線 (a,b,c) 上の石を数える
        let on = 0;
        for (let d = 0; d < k; d++) if (onCurve(S[a], S[b], S[c], S[d])) on++;
        if (on >= 4) return { ok: false, reason: 'unsafe-4curve' };
      }
  // (b) 被覆: 各非石点は「ちょうど3石を載せる曲線」上にある
  for (let j = 0; j < N; j++) {
    if (inS[j]) continue;
    let found = false;
    for (let a = 0; a < k && !found; a++)
      for (let b = a + 1; b < k && !found; b++)
        for (let c = b + 1; c < k; c++) {
          if (!onCurve(S[a], S[b], S[c], j)) continue;
          let on = 0;
          for (let d = 0; d < k; d++) if (onCurve(S[a], S[b], S[c], S[d])) on++;
          if (on === 3) { found = true; break; }
        }
    if (!found) return { ok: false, reason: 'uncovered-point', point: j };
  }
  // (c) 精密化計数不等式 n^2 - k <= C(k,3)(M(n)-3)
  const c3 = k >= 3 ? (k * (k - 1) * (k - 2)) / 6 : 0;
  if (n * n - k > c3 * (M_n - 3)) return { ok: false, reason: 'inequality-violated' };
  return { ok: true };
}

// ---------- K1920 / K1916 の公刊値（ハードコード・照合用） ----------

// K1920 の LB 表（crude: 曲線上限 2n-3）n=3..25 の範囲
const K1920_LB_TABLE = {};
for (let n = 3; n <= 6; n++) K1920_LB_TABLE[n] = 4;
for (let n = 7; n <= 18; n++) K1920_LB_TABLE[n] = 5;
for (let n = 19; n <= 25; n++) K1920_LB_TABLE[n] = 6;

// K1916/K0030 の公刊生データ（brute_maximal.js と一致済みの生カウント）
const PUBLISHED_MAXIMAL_COUNTS = {
  3: { 5: 56 },
  4: { 5: 176, 6: 688, 7: 64 },
  5: { 5: 4, 6: 1136, 7: 11280, 8: 4340, 9: 100 },
};

// K1916 本文の計数境界の算術から読み取れる maxCurveSize（n=3..7 は確定値、n=8 は参考値）
const CATALOG_MAXCURVE = { 3: 4, 4: 8, 5: 8, 6: 8, 7: 8, 8: 12 };

// 既知の s_n（K1916: s_3..s_7, K0032: s_8, K0033: s_9, K0034: s_10）
const KNOWN_SN = { 3: 5, 4: 5, 5: 5, 6: 6, 7: 7, 8: 8, 9: 9, 10: 10 };

// 現行の s_n 下界（既知値・既知下界のうち最強のもの。n=11 は K0312 の s_11∈{8,9,10}、
// n=12..25 は K1920 の crude LB（これ以上の下界機構は repo 内に存在しない・survey 済み））
const KNOWN_LB = { 3: 5, 4: 5, 5: 5, 6: 6, 7: 7, 8: 8, 9: 9, 10: 10, 11: 8, 12: 5, 13: 5, 14: 5, 15: 5, 16: 5, 17: 5, 18: 5, 19: 6, 20: 6, 21: 6, 22: 6, 23: 6, 24: 6, 25: 6 };

// ---------- main ----------

function cmdCensus(nmin, nmax) {
  const out = {};
  for (let n = nmin; n <= nmax; n++) {
    const r = censusCircles(n);
    out[n] = { maxCircle: r.maxCircle, witness: r.witness, triplesNonCollinear: r.triplesNonCollinear, circlesCounted: r.circlesCounted };
    console.log(`[census] n=${n} maxCircle=${r.maxCircle} triples=${r.triplesNonCollinear} counted=${r.circlesCounted}`);
  }
  const file = `census-${nmin}-${nmax}.json`;
  fs.writeFileSync(file, JSON.stringify(out, null, 1) + '\n');
  console.log(`[census] wrote ${file}`);
}

function crudeExcluded(n, k) {
  return n * n - k > (k * (k - 1) * (k - 2) / 6) * (2 * n - 3);
}

function exactExcluded(n, k, Mn) {
  return n * n - k > (k * (k - 1) * (k - 2) / 6) * (Mn - 3);
}

function cmdFinal(censusFiles) {
  const checks = [];
  function check(id, name, pass, detail) {
    checks.push({ id, name, pass: !!pass, detail: detail === undefined ? null : detail });
    if (!pass) console.log(`[FAIL] ${id}: ${name} :: ${JSON.stringify(detail)}`);
    else console.log(`[pass] ${id}: ${name}`);
  }

  // センサスファイル読み込み + 範囲確認
  const circleData = {};
  for (const f of censusFiles) {
    const d = JSON.parse(fs.readFileSync(f, 'utf8'));
    for (const key of Object.keys(d)) circleData[parseInt(key, 10)] = d[key];
  }
  const ns = [];
  for (let n = 3; n <= 25; n++) if (circleData[n]) ns.push(n); else break;
  const nmaxCovered = ns.length ? ns[ns.length - 1] : 2;
  check('CHK-COVERAGE', 'census files cover n=3..' + nmaxCovered + ' contiguously',
    ns.length === nmaxCovered - 2 && nmaxCovered >= 25,
    { covered: ns });

  const nTop = Math.min(25, nmaxCovered);

  // --- C1/C2: 各 n の M(n) ---
  const census = {};
  for (let n = 3; n <= nTop; n++) {
    const lines = censusLines(n);
    const circ = circleData[n];
    const M = Math.max(lines.maxLine, circ.maxCircle);
    // witness 円の点リスト（直接再計算）
    const w = circ.witness;
    const pts = [];
    const cnt2 = circleGridPoints(n, w.p[0], w.p[1], w.M2, w.Nx, w.Ny, w.R2, pts);
    // witness の独立検証（Cramer 形式での評価）
    const { xs, ys } = coords(n);
    const x1 = w.p[0], y1 = w.p[1], x2 = w.q[0], y2 = w.q[1], x3 = w.r[0], y3 = w.r[1];
    const s1 = x1 * x1 + y1 * y1, s2 = x2 * x2 + y2 * y2, s3 = x3 * x3 + y3 * y3;
    const D = det3(x1, y1, 1, x2, y2, 1, x3, y3, 1);
    const U = det3(-s1, y1, 1, -s2, y2, 1, -s3, y3, 1);
    const V = det3(x1, -s1, 1, x2, -s2, 1, x3, -s3, 1);
    const W = det3(x1, y1, -s1, x2, y2, -s2, x3, y3, -s3);
    let cntIndie = 0;
    for (let j = 0; j < n * n; j++) {
      const x = xs[j], y = ys[j];
      if (D * (x * x + y * y) + U * x + V * y + W === 0) cntIndie++;
    }
    census[n] = {
      M, maxLine: lines.maxLine, maxCircle: circ.maxCircle,
      witnessCircle: {
        through: [w.p, w.q, w.r],
        integerForm: { M2: w.M2, Nx: w.Nx, Ny: w.Ny, R2: w.R2 },
        equation: `(2D(x-${w.p[0]})-${w.Nx})^2+(2D(y-${w.p[1]})-${w.Ny})^2=${w.R2} with 2D=${w.M2}`,
        center: [`${w.p[0] * w.M2 + w.Nx}/${w.M2}`, `${w.p[1] * w.M2 + w.Ny}/${w.M2}`],
        radiusSq: `${w.R2}/${w.M2 * w.M2}`,
        points: pts,
      },
      witnessRecount: cnt2,
      witnessIndieCount: cntIndie,
    };
  }

  // C1: 直線の最大は n
  check('CHK-LINE-MAX', 'max collinear lattice points equals n for every n',
    ns.every(n => census[n].maxLine === n),
    Object.fromEntries(ns.map(n => [n, census[n].maxLine])));
  // witness 再計算・独立検証
  check('CHK-WITNESS-RECOUNT', 'witness circle point count matches census max (direct + Cramer)',
    ns.every(n => census[n].witnessRecount === census[n].maxCircle && census[n].witnessIndieCount === census[n].maxCircle),
    Object.fromEntries(ns.map(n => [n, [census[n].maxCircle, census[n].witnessRecount, census[n].witnessIndieCount]])));
  // M(n) <= 2n（K1920 F1）
  check('CHK-M-LE-2N', 'M(n) <= 2n for every n',
    ns.every(n => census[n].M <= 2 * n),
    Object.fromEntries(ns.map(n => [n, [census[n].M, 2 * n]])));
  // M(n) 単調
  check('CHK-M-NONDECR', 'M(n) is non-decreasing',
    ns.every((n, i) => i === 0 || census[n].M >= census[ns[i - 1]].M),
    Object.fromEntries(ns.map(n => [n, census[n].M])));
  // カタログ値照合（n=3..7 は FAIL 条件、n=8 は報告のみ）
  const catMatch = {};
  for (const n of [3, 4, 5, 6, 7]) catMatch[n] = [census[n].M, CATALOG_MAXCURVE[n]];
  check('CHK-CATALOG-MATCH', 'M(n) matches K1916 catalog values for n=3..7',
    [3, 4, 5, 6, 7].every(n => census[n].M === CATALOG_MAXCURVE[n]), catMatch);
  const cat8 = { census: census[8].M, catalogImplied: CATALOG_MAXCURVE[8] };
  console.log(`[info] M(8) census=${cat8.census} vs K1916-text-implied ${cat8.catalogImplied} (report only)`);

  // --- 独立第二実装（n=3..16: 新下界の根拠となる maxCircle=16 の範囲を二重実装で確認）---
  const indie = {};
  let indieOK = true;
  for (let n = 3; n <= Math.min(16, nTop); n++) {
    const r = indieCensus(n);
    indie[n] = { maxCircle: r.maxCircle, maxLine: r.maxLine, mainCircle: census[n].maxCircle, mainLine: census[n].maxLine };
    if (r.maxCircle !== census[n].maxCircle || r.maxLine !== census[n].maxLine) indieOK = false;
  }
  check('CHK-INDIE-MATCH', 'independent Cramer-based census matches main census for n=3..16', indieOK, indie);

  // --- C4: 排除表（k=4..12）と crude との単調整合 ---
  const excl = {};
  let monoOK = true, downOK = true;
  for (const n of ns) {
    const Mn = census[n].M;
    const row = {};
    let seenNotExcluded = false;
    for (let k = 4; k <= 12; k++) {
      const e = exactExcluded(n, k, Mn);
      const c = crudeExcluded(n, k);
      row[k] = { excluded: e, crudeExcluded: c };
      if (c && !e) monoOK = false;
      if (!e) seenNotExcluded = true; else if (seenNotExcluded) downOK = false;
    }
    excl[n] = row;
  }
  check('CHK-MONOTONE-EXCLUSION', 'crude exclusion implies exact exclusion (n=3..25, k=4..12)', monoOK);
  check('CHK-EXCLUSION-DOWNWARD', 'exact excluded k form a downward-closed range', downOK);

  // crude LB が K1920 公刊表と一致
  const crudeLB = {};
  for (const n of ns) {
    let lb = null;
    for (let k = 4; k <= 200; k++) { if (!crudeExcluded(n, k)) { lb = k; break; } }
    crudeLB[n] = lb;
  }
  check('CHK-CRUDE-LB-TABLE', 'recomputed crude LB(n) matches K1920 published table (n=3..25)',
    ns.every(n => crudeLB[n] === K1920_LB_TABLE[n]),
    Object.fromEntries(ns.map(n => [n, [crudeLB[n], K1920_LB_TABLE[n]]])));

  // --- C6: 精密化 LB'(n) と改善表 ---
  const sharpLB = {};
  for (const n of ns) {
    const Mn = census[n].M;
    let lb = null;
    for (let k = 4; k <= 200; k++) { if (!exactExcluded(n, k, Mn)) { lb = k; break; } }
    sharpLB[n] = lb;
  }
  const improvements = [];
  for (const n of ns) {
    if (sharpLB[n] > crudeLB[n]) improvements.push({ n, from: crudeLB[n], to: sharpLB[n] });
  }
  // 既知の s_n 下界（exact 値・K0312・K1920 crude の最強）を実際に超える行
  const newImprovements = [];
  for (const n of ns) {
    if (sharpLB[n] > KNOWN_LB[n]) newImprovements.push({ n, from: KNOWN_LB[n], to: sharpLB[n] });
  }
  // 既知 s_n との整合（LB' が既知値を超えない）
  check('CHK-KNOWN-SN', "sharpened LB'(n) does not exceed known s_n (n=3..10)",
    Object.keys(KNOWN_SN).every(n => String(n) in sharpLB && sharpLB[n] <= KNOWN_SN[n]),
    Object.fromEntries(Object.keys(KNOWN_SN).map(n => [n, [sharpLB[n], KNOWN_SN[n]]])));

  // --- C5: 極大安全集合の完全列挙 + 検証 ---
  const maximalInfo = {};
  let countsOK = true, verifyOK = true;
  const verifyFail = [];
  for (const n of [3, 4, 5]) {
    const r = enumerateMaximal(n);
    // 公刊カウント照合
    const expected = PUBLISHED_MAXIMAL_COUNTS[n];
    const got = r.distribution;
    const expKeys = Object.keys(expected).map(Number).sort((a, b) => a - b);
    const gotKeys = Object.keys(got).map(Number).sort((a, b) => a - b);
    const same = expKeys.length === gotKeys.length && expKeys.every((k, i) => k === gotKeys[i]) &&
      expKeys.every(k => got[k] === expected[k]);
    if (!same) countsOK = false;
    // 各極大集合の直接幾何検証（安全性・被覆・不等式）
    let vOK = true;
    for (const S of r.maximalSets) {
      const v = verifyMaximalSet(n, S, census[n].M);
      if (!v.ok) { vOK = false; verifyOK = false; if (verifyFail.length < 5) verifyFail.push({ n, S, v }); }
    }
    maximalInfo[n] = {
      distribution: got,
      published: expected,
      countsMatch: same,
      nodes: r.nodes,
      total: r.maximalSets.length,
      verified: vOK,
    };
    console.log(`[maximal] n=${n} dist=${JSON.stringify(got)} nodes=${r.nodes} verified=${vOK}`);
  }
  check('CHK-MAXIMAL-COUNTS', 'maximal safe set distributions reproduce K1916 published raw counts (n=3,4,5)', countsOK,
    Object.fromEntries([3, 4, 5].map(n => [n, maximalInfo[n]])));
  check('CHK-MAXIMAL-COVERING', 'every maximal set: safe (no 4-curve), covered (3-stone curve per non-stone point), inequality holds', verifyOK, verifyFail);

  // --- まとめ ---
  const Mtable = Object.fromEntries(ns.map(n => [n, census[n].M]));
  const log = {
    kit: 'sn-square-curvecap',
    description: 'M(n) exact census (max lattice points on one line/circle in n×n grid, n=3..25), sharpened counting bound n^2-k <= C(k,3)(M(n)-3), s_n lower bounds, maximal safe set census cross-check (n=3,4,5)',
    census: Object.fromEntries(ns.map(n => [n, census[n]])),
    M: Mtable,
    independentCensus: indie,
    catalogComparison: { match_n3_n7: catMatch, n8: cat8 },
    exclusionTable: excl,
    crudeLB, sharpLB,
    improvements,
    newImprovements,
    knownLB: KNOWN_LB,
    knownSN: KNOWN_SN,
    maximalInfo,
    checks,
    allPass: checks.every(c => c.pass),
  };
  fs.writeFileSync('log.json', JSON.stringify(log, null, 1) + '\n');
  console.log(`[final] wrote log.json: ${checks.length} checks, allPass=${log.allPass}`);
  console.log(`[final] M(3..25) = ${ns.map(n => census[n].M).join(',')}`);
  console.log(`[final] sharpLB improvements over K1920 crude: ${JSON.stringify(improvements)}`);
  console.log(`[final] NEW lower bounds (over strongest known): ${JSON.stringify(newImprovements)}`);
  if (!log.allPass) process.exitCode = 1;
}

const args = process.argv.slice(2);
if (args[0] === 'census') {
  cmdCensus(parseInt(args[1], 10), parseInt(args[2], 10));
} else if (args[0] === 'final') {
  cmdFinal(args.slice(1));
} else {
  console.error('usage: node sn_square_curvecap.js census <nmin> <nmax> | final <censusFile>...');
  process.exitCode = 2;
}
