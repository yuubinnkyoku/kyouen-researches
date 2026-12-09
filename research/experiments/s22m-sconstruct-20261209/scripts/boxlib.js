// boxlib.js — 3D box {0..a-1}x{0..b-1}x{0..c-1} の禁止4点組（4共線 or 4共円）の厳密列挙。
// 幾何述語はすべて整数/BigInt厳密（K1922 Addendum 2 の浮動小数点erratum対策）。
// concyclic4: 共面 + どの3点も共線でない + p4がp1p2p3の外接円上（すべて整数判定）。
'use strict';

function points(a, b, c) {
  const pts = [];
  for (let x = 0; x < a; x++)
    for (let y = 0; y < b; y++)
      for (let z = 0; z < c; z++) pts.push([x, y, z]);
  return pts;
}

const sub = (p, q) => [p[0] - q[0], p[1] - q[1], p[2] - q[2]];
const dot = (u, v) => u[0] * v[0] + u[1] * v[1] + u[2] * v[2];
const cross3 = (u, v) => [u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0]];
const norm2 = (u) => dot(u, u);
const zero3 = (u) => u[0] === 0 && u[1] === 0 && u[2] === 0;

function collinear4(p1, p2, p3, p4) {
  const u = sub(p2, p1);
  return zero3(cross3(u, sub(p3, p1))) && zero3(cross3(u, sub(p4, p1)));
}

function coplanar4(p1, p2, p3, p4) {
  const u = sub(p2, p1), v = sub(p3, p1), w = sub(p4, p1);
  return dot(cross3(u, v), w) === 0;
}

function concyclic4Exact(p1, p2, p3, p4) {
  if (!coplanar4(p1, p2, p3, p4)) return false;
  const pts = [p1, p2, p3, p4];
  for (let i = 0; i < 4; i++) {
    // どの3点も共線であってはならない（共線3点は円を定めない）
    if (zero3(cross3(sub(pts[(i + 1) % 4], pts[i]), sub(pts[(i + 2) % 4], pts[i])))) return false;
  }
  // A,B,C の外接円に D が乗るかの整数判定:
  // u=B-A, v=C-A, t=D-A, w=O-A=αu+βv （Oは外接円中心）
  //   2α|u|²+2β(u·v)=|u|², 2α(u·v)+2β|v|²=|v|²
  //   det=4(|u|²|v|²-(u·v)²), αN=2|v|²(|u|²-u·v), βN=2|u|²(|v|²-u·v)
  // D on circle ⟺ |t|²·det − 2(αN(t·u)+βN(t·v)) = 0 （すべて整数）
  const u = sub(p2, p1), v = sub(p3, p1), t = sub(p4, p1);
  const uu = BigInt(norm2(u)), vv = BigInt(norm2(v)), uv = BigInt(dot(u, v));
  const tt = BigInt(norm2(t)), tu = BigInt(dot(t, u)), tv = BigInt(dot(t, v));
  const det = 4n * (uu * vv - uv * uv); // >0（u,v平行でない）
  const alphaN = 2n * vv * (uu - uv), betaN = 2n * uu * (vv - uv);
  return tt * det - 2n * (alphaN * tu + betaN * tv) === 0n;
}

function forbidden(p1, p2, p3, p4) {
  return collinear4(p1, p2, p3, p4) || concyclic4Exact(p1, p2, p3, p4);
}

function enumerateQuads(pts) {
  const n = pts.length, quads = [];
  for (let i = 0; i < n; i++)
    for (let j = i + 1; j < n; j++)
      for (let k = j + 1; k < n; k++)
        for (let l = k + 1; l < n; l++)
          if (forbidden(pts[i], pts[j], pts[k], pts[l])) quads.push([i, j, k, l]);
  return quads;
}

// 各点p: quads中でpを含む組の「他3点」情報。
// 戻り値: perPoint[p] = { q: Int32Array(3*m), restLo/restHi: Uint32Array(3*m) }
//   3*m = pを含む組数×3。組ごとに3連続エントリ (q, rest=Q\\{p,q})。
//   restは2分割マスク（lo=bit0..31, hi=bit32..63）。n<=64対応。
function buildPerPoint(pts, quads) {
  const n = pts.length;
  const cnt = new Int32Array(n);
  for (const Q of quads) for (const p of Q) cnt[p]++;
  const qArr = [], restLo = [], restHi = [];
  const pos = new Int32Array(n);
  for (let p = 0; p < n; p++) {
    qArr.push(new Int32Array(cnt[p] * 3));
    // restLo は Int32Array: bit31 は負のint32で格納し、SLo（int32）との
    // &・=== 比較が常にint32同士で行われるようにする（符号なし比較バグ対策）。
    restLo.push(new Int32Array(cnt[p] * 3));
    restHi.push(new Uint32Array(cnt[p] * 3));
    pos[p] = 0;
  }
  for (const Q of quads) {
    for (const p of Q) {
      for (const q of Q) {
        if (q === p) continue;
        let lo = 0, hi = 0;
        for (const r of Q) {
          if (r === p || r === q) continue;
          if (r < 32) lo |= 1 << r; else hi |= 1 << (r - 32);
        }
        const e = pos[p]++;
        qArr[p][e] = q; restLo[p][e] = lo; restHi[p][e] = hi;
      }
    }
  }
  return { qArr, restLo, restHi };
}

module.exports = { points, enumerateQuads, forbidden, collinear4, concyclic4Exact, coplanar4, buildPerPoint };
