#!/usr/bin/env node
// analyze.js — 発見した弦長型の構造解析と独立検証。
// 各解 (s0,s1,s2,s3) について:
//  (1) 第2差分系を BigInt で再検査
//  (2) foliation 正規形 (A,B,g,L,M,P,Q,D) を復元し Q M²−P L²=8 を検査
//  (3) 最小実現 k=s3 で 8 点を構成し、円方程式 x²+y²=kx+αy+β=0 を全点で BigInt 検査
//  (4) foliation 流の円形式 x²+y²−dx+Cy+E=0（C=(a²−b²)/4−1, E=(d²−a²)/4）と交叉検査
//  (5) 70 通りの4点 lifted determinant がすべて 0（共円）かつどの3点も共線でないことを検査
//  (6) 8 点が相異なる格子点で盤内 [0,k]×{0..3} であることを検査
'use strict';

function gcd(a, b) { while (b) { const t = a % b; a = b; b = t; } return a; }

// BigInt 4x4 determinant (rows: [x²+y², x, y, 1])
function det4BigInt(pts) {
  const M = pts.map(([x, y]) => [x * x + y * y, x, y, 1n]);
  let d = 0n;
  const idx = [0, 1, 2, 3];
  const perms = [];
  (function rec(arr, rest) {
    if (rest.length === 0) { perms.push(arr.slice()); return; }
    for (let i = 0; i < rest.length; i++) {
      arr.push(rest[i]);
      rec(arr, rest.filter((_, j) => j !== i));
      arr.pop();
    }
  })([], idx);
  for (const p of perms) {
    let inv = 0;
    for (let i = 0; i < 4; i++) for (let j = i + 1; j < 4; j++) if (p[i] > p[j]) inv++;
    let term = (inv % 2 ? -1n : 1n);
    for (let i = 0; i < 4; i++) term *= M[i][p[i]];
    d += term;
  }
  return d;
}

function analyze(sol, label) {
  const [s0, s1, s2, s3] = sol.map(BigInt);
  console.log('== ' + label + ' |s|=(' + sol.join(',') + ') ==');
  // (1) 第2差分系
  const eq1 = s0 * s0 + s2 * s2 - (2n * s1 * s1 - 8n);
  const eq2 = s1 * s1 + s3 * s3 - (2n * s2 * s2 - 8n);
  console.log('  (1) 2nd-diff system: eq1=' + eq1 + ' eq2=' + eq2 + (eq1 === 0n && eq2 === 0n ? ' OK' : ' FAIL'));
  // (2) foliation 正規形（厳密増加 a<b<c<d のとき）
  const a = s0, b = s1, c = s2, d = s3;
  const increasing = a < b && b < c && c < d;
  if (increasing) {
    const s = (d + a) / 2n, t = (d - a) / 2n, u = (c + b) / 2n, v = (c - b) / 2n;
    const st3 = s * t - 3n * u * v;
    console.log('  (2) s,t,u,v = ' + [s, t, u, v].map(String).join(',') + '  st-3uv=' + st3);
    // s/v を既約化して A/B とし、L = v/B0、t=(3B/g)M、u=(A/g)M を復元
    const gs = gcd(s, v);
    const A0 = s / gs, B0 = v / gs;
    const g3 = gcd(A0, 3n);
    const L = v / B0;
    const tM = (3n * B0) / g3;
    const uM = A0 / g3;
    const MOK = t % tM === 0n && u % uM === 0n && u / uM === t / tM;
    const Mv = t / tM;
    const P = A0 * A0 - B0 * B0;
    const Q = (A0 * A0 - 9n * B0 * B0) / (g3 * g3);
    const resid = Q * Mv * Mv - P * L * L;
    const D = P * Q;
    console.log('    (A,B)=(' + A0 + ',' + B0 + ') g=' + g3 + ' (L,M)=(' + L + ',' + Mv + ')' + (MOK ? '' : ' MISMATCH'));
    console.log('    P=' + P + ' Q=' + Q + ' D=PQ=' + D + '  QM²−PL²=' + resid + (resid === 8n ? ' OK' : ' FAIL'));
  } else {
    console.log('  (2) not strictly increasing (local/palindrome type)');
  }
  // (3) 円の構成と検証
  const k = [s0, s1, s2, s3].reduce((p, q) => (q > p ? q : p), 0n); // 最小実現 k = max|s_h|
  const alpha = (s1 * s1 - s0 * s0) / 4n + 1n;
  const beta = (s0 * s0 - k * k) / 4n;
  const pts = [];
  for (let h = 0n; h < 4n; h++) {
    const sh = [s0, s1, s2, s3][Number(h)];
    const ch = (k - sh) / 2n;
    pts.push([ch, h], [k - ch, h]);
  }
  let onCircle = true, inRange = true, distinct = true;
  const seen = new Set();
  for (const [x, y] of pts) {
    const v = x * x + y * y - k * x - alpha * y - beta;
    if (v !== 0n) onCircle = false;
    if (x < 0n || x > k) inRange = false;
    const key = x.toString() + ',' + y.toString();
    if (seen.has(key)) distinct = false;
    seen.add(key);
  }
  // 弦の検査
  let chordsOK = true;
  for (let h = 0; h < 4; h++) {
    const sh = [s0, s1, s2, s3][h];
    const ch = (k - sh) / 2n;
    if (k - 2n * ch !== sh) chordsOK = false;
  }
  console.log('  (3) k=' + k + ' alpha=' + alpha + ' beta=' + beta);
  console.log('    8 pts on circle: ' + onCircle + '  in [0,k]: ' + inRange + '  distinct: ' + distinct + '  chords: ' + chordsOK);
  // (4) foliation 流の円形式との交叉
  if (increasing) {
    const C = (a * a - b * b) / 4n - 1n;
    const E = (d * d - a * a) / 4n;
    let alt = true;
    for (const [x, y] of pts) {
      if (x * x + y * y - d * x + C * y + E !== 0n) alt = false;
    }
    console.log('  (4) foliation circle form C=' + C + ' E=' + E + ' all-zero: ' + alt);
  }
  // (5) 70 通りの4点 lifted determinant（共円は全て0、ただし3点共線を含む組は共線でも0になるので除外して数える）
  let det0 = 0, detNon0 = 0, collinearQuads = 0;
  for (let i = 0; i < 8; i++) for (let j = i + 1; j < 8; j++) for (let l = j + 1; l < 8; l++) for (let m = l + 1; m < 8; m++) {
    const quad = [pts[i], pts[j], pts[l], pts[m]];
    const dd = det4BigInt(quad);
    if (dd === 0n) {
      // 3点共線チェック（行が3つ同じ高さは起きない; 同一水平線上の3点は共線）
      let col3 = false;
      const ids = [i, j, l, m];
      for (let p = 0; p < 4; p++) for (let q = p + 1; q < 4; q++) for (let r = q + 1; r < 4; r++) {
        const [x1, y1] = pts[ids[p]], [x2, y2] = pts[ids[q]], [x3, y3] = pts[ids[r]];
        // 共線: 面積0（水平3点も捕捉）
        if ((x2 - x1) * (y3 - y1) - (x3 - x1) * (y2 - y1) === 0n) col3 = true;
      }
      if (col3) collinearQuads++; else det0++;
    } else detNon0++;
  }
  console.log('  (5) 70 quads: concyclic=' + det0 + ' collinear3=' + collinearQuads + ' non-concyclic=' + detNon0 +
    ' -> ' + (detNon0 === 0 ? 'OK (all 70 det=0)' : 'FAIL'));
  return eq1 === 0n && eq2 === 0n && onCircle && inRange && distinct && chordsOK && detNon0 === 0;
}

const SOLS = [
  [[1, 3, 3, 1], 'F1 local (m-family)'],
  [[35, 51, 63, 73], 'F2 Pell 9/1 n=1 (exotic)'],
  [[1331, 1935, 2391, 2773], 'F3 Pell 9/1 n=2'],
  [[50543, 73479, 90795, 105301], 'F4 Pell 9/1 n=3'],
  [[445465, 715719, 908883, 1067653], 'F5 slope 47/6 seed'],
  [[98119, 1096275, 1547259, 1893727], 'F6 slope 53/12 seed'],
  [[1919303, 2790267, 3447819, 3998665], 'F7 Pell 9/1 n=4'],
  [[5371183, 43796547, 61704339, 75476575], 'F8 NEW SEED?'],
  [[72882971, 105956667, 130926327, 151843969], 'F9 Pell 9/1 n=5'],
  [[104283971, 201117543, 264615543, 315585971], 'F10 slope 19837/3000 (5th Pell family seed)'],
  [[95674445, 1245870399, 1759327287, 2153664773], 'F11 slope 314417/71772 (6th Pell family seed)'],
  [[2767633595, 4023563079, 4971752607, 5766072157], 'F12 Pell 9/1 n=6'],
];

let allOK = true;
for (const [sol, label] of SOLS) {
  const ok = analyze(sol, label);
  if (!ok) allOK = false;
  console.log('');
}
console.log('== ALL ' + (allOK ? 'PASS' : 'SOME FAIL') + ' ==');
