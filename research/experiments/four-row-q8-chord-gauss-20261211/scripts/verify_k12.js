#!/usr/bin/env node
// verify_k12.js — 4行8点円の弦長型12型の独立検証（2026-12-11 第2ラウンド・環境リセット後の再実装）
//
// 検証内容（すべて BigInt 厳密）:
//  (1) 第2差分系: s0² = 2s1² − s2² − 8,  s3² = 2s2² − s1² − 8
//  (2) foliation 正規形 (g=1): s0=|AL−3BM|, s1=|AM−BL|, s2=AM+BL, s3=AL+3BM,
//      P=A²−B², Q=A²−9B², QM²−PL²=8, D=PQ は isqrt で非平方確認
//      Pell 9/1 族 (g=3, (A,B)=(9,1)): s=(9L−M, 3M−L, 3M+L, 9L+M), M²−10L²=1
//  (3) 円構成: 8点 ((d±s_y)/2, y), y=0..3 が円 x²+y²−dx+Cy+E=0,
//      C=(a²−b²)/4−1, E=(d²−a²)/4 (a=s0, b=s1, d=s3) 上にあること
//      （代数的には第2差分系と同値だが数値的に独立確認）
//  (4) 70通りの4点 lifted determinant [x²+y², x, y, 1] がすべて 0（共円）
//  (5) 8点はすべて相異なり・整数座標・[0,d] 範囲・どの3点も共線でない
//  (6) C8 12項公式の照合: C8(2774)=8175, C8(1000001)=6783710, C8(2000001)=15860954,
//      境界ステップ 19/21/23
'use strict';

// ---- 12型の定義 ----
// kind: 'local' (F1), 'pell' (9/1族), 'g1' (g=1 foliation シード)
const TYPES = [
  { name: 'F1 local',        s: [1n, 3n, 3n, 1n], kind: 'local' },
  { name: 'F2 Pell 9/1 n=1', s: [35n, 51n, 63n, 73n], kind: 'pell', L: 6n, M: 19n },
  { name: 'F3 Pell 9/1 n=2', s: [1331n, 1935n, 2391n, 2773n], kind: 'pell', L: 228n, M: 721n },
  { name: 'F4 Pell 9/1 n=3', s: [50543n, 73479n, 90795n, 105301n], kind: 'pell', L: 8658n, M: 27379n },
  { name: 'F5 slope 47/6',   s: [445465n, 715719n, 908883n, 1067653n], kind: 'g1', A: 47n, B: 6n, L: 16097n, M: 17283n },
  { name: 'F6 slope 53/12',  s: [98119n, 1096275n, 1547259n, 1893727n], kind: 'g1', A: 53n, B: 12n, L: 18791n, M: 24939n },
  { name: 'F7 Pell 9/1 n=4', s: [1919303n, 2790267n, 3447819n, 3998665n], kind: 'pell', L: 328776n, M: 1039681n },
  { name: 'F8 slope 181273/40152', s: [5371183n, 43796547n, 61704339n, 75476575n], kind: 'g1', A: 181273n, B: 40152n, L: 223n, M: 291n },
  { name: 'F9 Pell 9/1 n=5', s: [72882971n, 105956667n, 130926327n, 151843969n], kind: 'pell', L: 12484830n, M: 39480499n },
  { name: 'F10 slope 19837/3000', s: [104283971n, 201117543n, 264615543n, 315585971n], kind: 'g1', A: 19837n, B: 3000n, L: 10583n, M: 11739n },
  { name: 'F11 slope 314417/71772', s: [95674445n, 1245870399n, 1759327287n, 2153664773n], kind: 'g1', A: 314417n, B: 71772n, L: 3577n, M: 4779n },
  { name: 'F12 Pell 9/1 n=6', s: [2767633595n, 4023563079n, 4971752607n, 5766072157n], kind: 'pell', L: 474094764n, M: 1499219281n },
];

function isqrt(n) {
  if (n < 0n) throw new Error('neg');
  let x = n, y = (x + 1n) / 2n;
  while (y < x) { x = y; y = (x + n / x) / 2n; }
  return x;
}

// 4x4 BigInt 行列式（Leibniz 展開・24項・厳密）
function det4(M) {
  let d = 0n;
  for (let a = 0; a < 4; a++) for (let b = 0; b < 4; b++) {
    if (b === a) continue;
    for (let c = 0; c < 4; c++) {
      if (c === a || c === b) continue;
      const dd = 6 - a - b - c; // 残り
      // 置換 (0,a)(1,b)(2,c)(3,dd) の符号: 転倒数
      const p = [a, b, c, dd];
      let inv = 0;
      for (let i = 0; i < 4; i++) for (let j = i + 1; j < 4; j++) if (p[i] > p[j]) inv++;
      const sgn = inv % 2 === 0 ? 1n : -1n;
      d += sgn * M[0][a] * M[1][b] * M[2][c] * M[3][dd];
    }
  }
  return d;
}

let allOK = true;
function chk(label, ok, detail) {
  if (!ok) allOK = false;
  console.log('    ' + label + ': ' + (ok ? 'OK' : 'FAIL' + (detail ? ' (' + detail + ')' : '')));
}

for (const T of TYPES) {
  const [s0, s1, s2, s3] = T.s;
  console.log('== ' + T.name + ' |s|=(' + T.s.join(',') + ') ==');
  // (1) 第2差分系
  const eq1 = s0 * s0 + s2 * s2 - (2n * s1 * s1 - 8n);
  const eq2 = s1 * s1 + s3 * s3 - (2n * s2 * s2 - 8n);
  chk('(1) 2nd-diff eq1/eq2', eq1 === 0n && eq2 === 0n, 'eq1=' + eq1 + ' eq2=' + eq2);
  // 奇数・厳密増加（F1 は回文・局所）
  if (T.kind !== 'local') {
    chk('    odd+increasing', T.s.every(x => x % 2n === 1n && x > 0n) && s0 < s1 && s1 < s2 && s2 < s3);
  } else {
    chk('    local palindrome', s0 === s3 && s1 === s2);
  }
  // (2) foliation 正規形
  if (T.kind === 'g1') {
    const { A, B, L, M } = T;
    const r0 = A * L - 3n * B * M, r1 = A * M - B * L, r2 = A * M + B * L, r3 = A * L + 3n * B * M;
    const okRecon = (r0 < 0n ? -r0 : r0) === s0 && (r1 < 0n ? -r1 : r1) === s1 && r2 === s2 && r3 === s3;
    chk('(2) foliation recon', okRecon, 'got (' + r0 + ',' + r1 + ',' + r2 + ',' + r3 + ')');
    const P = A * A - B * B, Q = A * A - 9n * B * B;
    const foli = Q * M * M - P * L * L;
    chk('    QM²−PL²=8', foli === 8n, 'val=' + foli);
    const D = P * Q;
    const r = isqrt(D);
    chk('    D=PQ=' + D + ' non-square', r * r !== D);
  } else if (T.kind === 'pell') {
    const { L, M } = T;
    const c = [9n * L - M, 3n * M - L, 3n * M + L, 9n * L + M];
    chk('(2) pell recon', c[0] === s0 && c[1] === s1 && c[2] === s2 && c[3] === s3, 'got (' + c.join(',') + ')');
    chk('    M²−10L²=1', M * M - 10n * L * L === 1n);
  }
  // (3) 円構成（F1 は d=s3=1 で 8点が [0,1] に収まるか特殊・スキップ）
  if (T.kind !== 'local') {
    const a = s0, b = s1, d = s3;
    const C = (a * a - b * b) / 4n - 1n, E = (d * d - a * a) / 4n;
    const pts = [];
    let onCircle = true, integrality = true, inRange = true;
    for (let y = 0n; y < 4n; y++) {
      const sy = T.s[Number(y)];
      if ((d - sy) % 2n !== 0n) integrality = false;
      for (const x of [(d - sy) / 2n, (d + sy) / 2n]) {
        pts.push([x, y]);
        const v = x * x + y * y - d * x + C * y + E;
        if (v !== 0n) onCircle = false;
        if (x < 0n || x > d) inRange = false;
      }
    }
    chk('(3) 8pts on circle x²+y²−dx+Cy+E=0', onCircle, 'C=' + C + ' E=' + E);
    chk('    integrality', integrality);
    chk('    in [0,d]', inRange);
    // (5) 相異なる8点・3点共線なし
    const distinct = new Set(pts.map(p => p[0] + ',' + p[1])).size === 8;
    let noCollin = true;
    for (let i = 0; i < 8; i++) for (let j = i + 1; j < 8; j++) for (let k = j + 1; k < 8; k++) {
      const [x1, y1] = pts[i], [x2, y2] = pts[j], [x3, y3] = pts[k];
      const cr = (x2 - x1) * (y3 - y1) - (y2 - y1) * (x3 - x1);
      if (cr === 0n) noCollin = false;
    }
    chk('(5) 8 distinct, no 3 collinear', distinct && noCollin);
    // (4) 70 quads lifted determinant
    let det0 = 0, detNon0 = 0;
    for (let i = 0; i < 8; i++) for (let j = i + 1; j < 8; j++) for (let k = j + 1; k < 8; k++) for (let l = k + 1; l < 8; l++) {
      const quad = [pts[i], pts[j], pts[k], pts[l]].map(p => [p[0] * p[0] + p[1] * p[1], p[0], p[1], 1n]);
      if (det4(quad) === 0n) det0++; else detNon0++;
    }
    chk('(4) 70 quads concyclic', det0 === 70 && detNon0 === 0, det0 + '/70');
  }
  console.log('');
}

// (6) C8 12項公式
const TERMS = [3, 73, 2773, 105301, 1067653, 1893727, 3998665, 75476575, 151843969, 315585971, 2153664773, 5766072157];
const COEFS = [1, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2];
function C8(m) { let s = 0; for (let i = 0; i < TERMS.length; i++) s += COEFS[i] * Math.max(0, m - TERMS[i]); return s; }
console.log('== C8 12項公式 ==');
chk('C8(2774)=8175 [K2141 N]', C8(2774) === 8175, String(C8(2774)));
chk('C8(1000001)=6783710 [K0317 出版値]', C8(1000001) === 6783710, String(C8(1000001)));
chk('C8(2000001)=15860954 [census 6項]', C8(2000001) === 15860954, String(C8(2000001)));
for (const d3 of [315585971, 2153664773, 5766072157]) {
  let lin = 0; for (let i = 0; i < TERMS.length; i++) if (TERMS[i] <= d3) lin += COEFS[i];
  chk('step at m=' + (d3 + 1), C8(d3 + 1) - C8(d3) === lin, 'got ' + (C8(d3 + 1) - C8(d3)) + ' lin=' + lin);
}
console.log('');
console.log(allOK ? '== ALL PASS ==' : '== SOME FAIL ==');
