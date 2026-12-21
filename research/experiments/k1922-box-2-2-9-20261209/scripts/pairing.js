// pairing.js — (2,2,m)の不動点なし等長対合ペアリングの全系検査（m任意・厳密述語）。
// K1922 Addendum 4用: (1) 7つの公表対合のm=7,8,9での危険組の全数計算、
// (2) 補題Cの明示的危険組族（矩形4点組）が実際に禁止組で対{p,σ(p)}を含む機械検証、
// (3) m=2の立方体の全等長対合（48群）の列挙と危険組検査。
// 危険組 := 禁止4点組Qで{p,σ(p)}⊆Qとなるもの（補題Aのペアリング条件の否定側）。
'use strict';
const { points, forbidden } = require('./boxlib.js');

// 公表7対合（dim_pairing_guard_check.py と同一定義）
const SIGMAS = {
  'x-flip': p => [1 - p[0], p[1], p[2]],
  'y-flip': p => [p[0], 1 - p[1], p[2]],
  'xy-flip': p => [1 - p[0], 1 - p[1], p[2]],
  'xz-flip': (p, m) => [1 - p[0], p[1], m - 1 - p[2]],
  'yz-flip': (p, m) => [p[0], 1 - p[1], m - 1 - p[2]],
  'antipodal': (p, m) => [1 - p[0], 1 - p[1], m - 1 - p[2]],
  'z-halfturn': (p, m) => [p[0], p[1], (p[2] + (m >> 1)) % m],
};

// 補題Cの明示的危険矩形（各対合に1族）。点は (x,y,z)。m>=2で有効。
function lemmaCQuads(name, m) {
  const z = 0, z2 = m - 1 - z; // z=0, z2=m-1
  const Q = [];
  const rect = (a, b, c, d) => [a, b, c, d];
  switch (name) {
    case 'x-flip': // 面 y=0 の矩形: 対{(0,0,0),(1,0,0)}
      return rect([0, 0, 0], [1, 0, 0], [0, 0, 1], [1, 0, 1]); // m>=2
    case 'y-flip':
      return rect([0, 0, 0], [0, 1, 0], [0, 0, 1], [0, 1, 1]);
    case 'xy-flip': // z=0面の単位正方形: 対{(0,0,0),(1,1,0)}
      return rect([0, 0, 0], [1, 0, 0], [1, 1, 0], [0, 1, 0]);
    case 'xz-flip': // 面 y=0 の矩形: 対{(0,0,0),(1,0,m-1)}
      return rect([0, 0, 0], [1, 0, 0], [0, 0, z2], [1, 0, z2]);
    case 'yz-flip':
      return rect([0, 0, 0], [0, 1, 0], [0, 0, z2], [0, 1, z2]);
    case 'antipodal': // 平行四辺形（実は長方形）: 対{(0,0,0),(1,1,m-1)}
      return rect([0, 0, 0], [1, 0, 0], [1, 1, z2], [0, 1, z2]);
    case 'z-halfturn': // 面 y=0 の矩形: 対{(0,0,0),(0,0,m/2)}
      return rect([0, 0, 0], [1, 0, 0], [0, 0, m >> 1], [1, 0, m >> 1]);
    case 'z-flip': // 面 y=0 の矩形: 対{(0,0,0),(0,0,m-1)}（偶数m）
      return rect([0, 0, 0], [1, 0, 0], [0, 0, z2], [1, 0, z2]);
    case 'transpose-z-flip': // z-flipと同じ矩形で十分: 対{(0,0,0),(0,0,m-1)}
      return rect([0, 0, 0], [1, 0, 0], [0, 0, z2], [1, 0, z2]);
    case 'anti-transpose-z-flip': // antipodalと同じ矩形: 対{(0,0,0),(1,1,m-1)}
      return rect([0, 0, 0], [1, 0, 0], [1, 1, z2], [0, 1, z2]);
  }
  return null;
}

const EXTRA = {
  'z-flip': (p, m) => [p[0], p[1], m - 1 - p[2]],
  'transpose-z-flip': (p, m) => [p[1], p[0], m - 1 - p[2]],
  'anti-transpose-z-flip': (p, m) => [1 - p[1], 1 - p[0], m - 1 - p[2]],
};

function checkInvolution(pts, sigma, m) {
  const img = new Map();
  for (const p of pts) img.set(p.join(','), sigma(p, m));
  for (const p of pts) {
    const q = img.get(p.join(','));
    if (q.join(',') === p.join(',')) return { ok: false, reason: 'fixed point' };
    if (img.get(q.join(',')).join(',') !== p.join(',')) return { ok: false, reason: 'not involution' };
  }
  return { ok: true };
}

function dangerousCount(m, sigma) {
  const pts = points(2, 2, m);
  const key = p => p.join(',');
  const img = new Map(pts.map(p => [key(p), key(sigma(p, m))]));
  let cnt = 0, example = null;
  const n = pts.length;
  for (let i = 0; i < n; i++) for (let j = i + 1; j < n; j++) for (let k = j + 1; k < n; k++) for (let l = k + 1; l < n; l++) {
    const Q = [pts[i], pts[j], pts[k], pts[l]];
    if (!forbidden(...Q)) continue;
    const Qs = new Set(Q.map(key));
    if (Q.some(p => Qs.has(img.get(key(p))))) { cnt++; if (!example) example = Q; }
  }
  return { count: cnt, example };
}

// ---- (1) m=2..9 の全数計算（m=2..6は公表値較正） ----
const out = { per_m: {}, lemmaC: {}, cube_m2: {}, extra_even: {} };
for (const m of [2, 3, 4, 5, 6, 7, 8, 9]) {
  out.per_m[m] = {};
  for (const [name, sig] of Object.entries(SIGMAS)) {
    if (name === 'z-halfturn' && m % 2) continue;
    const inv = checkInvolution(points(2, 2, m), sig, m);
    if (!inv.ok) { out.per_m[m][name] = { error: inv.reason }; continue; }
    const d = dangerousCount(m, sig);
    out.per_m[m][name] = { dangerous_quads: d.count, example: d.example };
  }
}

// ---- (2) 補題Cの明示的矩形の検証（m=2..12・公表7+追加3の全10対合） ----
const ALL_SIGMAS = { ...SIGMAS, ...EXTRA };
for (const name of Object.keys(ALL_SIGMAS)) {
  out.lemmaC[name] = {};
  for (const m of [2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12]) {
    if ((name === 'z-halfturn' || name === 'z-flip' || name === 'transpose-z-flip' || name === 'anti-transpose-z-flip') && m % 2) continue;
    const Q = lemmaCQuads(name, m);
    if (!Q) continue;
    const isForbidden = forbidden(...Q);
    const pts = points(2, 2, m);
    const key = p => p.join(',');
    const img = new Map(pts.map(p => [key(p), key(ALL_SIGMAS[name](p, m))]));
    const Qs = new Set(Q.map(key));
    const hasPair = Q.some(p => Qs.has(img.get(key(p))));
    const distinct = new Set(Q.map(key)).size === 4;
    out.lemmaC[name][m] = { forbidden: isForbidden, contains_pair: hasPair, distinct };
  }
}

// ---- (4) 偶数m≥4の追加対合（偶数mの等長対合の完全分類に必要） ----
// 偶数mの(2,2,m)の等長群は D4((x,y)面) × C2(z反転) の16元。不動点なし対合は
// {x,y,xy-flip}（公表）∪{(d,z-flip): d²=id}（xz/yz/antipodal=公表・
// z-flip/transpose-z/anti-transpose-z=追加）の9個。ここは未検査の3個。
for (const m of [4, 6, 8, 10, 12]) {
  out.extra_even[m] = {};
  for (const [name, sig] of Object.entries(EXTRA)) {
    const inv = checkInvolution(points(2, 2, m), sig, m);
    if (!inv.ok) { out.extra_even[m][name] = { error: inv.reason }; continue; }
    const d = dangerousCount(m, sig);
    out.extra_even[m][name] = { dangerous_quads: d.count, example: d.example };
  }
}

// ---- (3) m=2 立方体の全等長対合（48群のうち位数2で不動点なし） ----
// 立方体 {0,1}^3 の等長変換群は座標順序入れ替え(6)×符号反転(8)=48。
// ここでは点集合 {0,1}^3 を保つ等長写像を「座標置換π + 各座標の0/1反転f」で全列挙。
const cube = points(2, 2, 2);
const perms = [[0, 1, 2], [0, 2, 1], [1, 0, 2], [1, 2, 0], [2, 0, 1], [2, 1, 0]];
const flips = [0, 1, 2, 3, 4, 5, 6, 7]; // bit i = coordinate i を反転
const cubeRes = [];
for (const pi of perms) for (const fl of flips) {
  const sig = p => {
    const q = [p[pi[0]], p[pi[1]], p[pi[2]]];
    return [fl & 1 ? 1 - q[0] : q[0], fl & 2 ? 1 - q[1] : q[1], fl & 4 ? 1 - q[2] : q[2]];
  };
  const inv = checkInvolution(cube, sig, 2);
  if (!inv.ok) continue;
  const d = dangerousCount(2, sig);
  cubeRes.push({ perm: pi, flip: fl, dangerous_quads: d.count, example: d.example });
}
out.cube_m2 = { count: cubeRes.length, all_dangerous: cubeRes.every(r => r.dangerous_quads > 0), detail: cubeRes };

let allOk = Object.values(out.per_m).every(mm => Object.values(mm).every(v => v.dangerous_quads > 0));
let lemmaOk = Object.values(out.lemmaC).every(mm => Object.values(mm).every(v => v.forbidden && v.contains_pair && v.distinct));
let extraOk = Object.values(out.extra_even).every(mm => Object.values(mm).every(v => v.dangerous_quads > 0));
console.log('P1 (m=2..9 published 7 sigmas) all dangerous:', allOk);
console.log('P2 (Lemma C explicit rectangles, m=2..12) all forbidden+pair:', lemmaOk);
console.log('P3 (m=2 cube: all ' + cubeRes.length + ' fixed-point-free isometric involutions dangerous):', out.cube_m2.all_dangerous);
console.log('P4 (even m=4..12 extra 3 involutions incl. plain z-flip) all dangerous:', extraOk);
console.log(JSON.stringify(out));
console.log('DONE');
