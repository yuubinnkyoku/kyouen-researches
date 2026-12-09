// pairing_closed_form.js — 危険組数閉形式の分類定理の機械検証（K1925定理4・5）。
// 定理(x-flip): 危険組 = 「2つの異なるx辺の和集合」そのもの。個数 C(2m,2)=m(2m-1)。
//   証明の要: 共円性条件が (μ-1)(β²+γ²)=0 ⟹ μ=1 ⟹ q-P1 の(y,z)成分=p-P1 と一致
//   ⟹ {p,q}=x辺。全てのx辺対の和集合は矩形(u=(1,0,0)⊥v)なので禁止組。
// 定理(xy-flip): 危険組 = A_z∪A_z'（対角対2つ・z<z'）∪ B_z∪B_z' ∪ zスライス正方形。
//   個数 2C(m,2)+m = m²。
// 本スクリプトは m=2..12 で「危険組集合 == 分類の集合」を全数比較する。
'use strict';
const { points, forbidden } = require('./boxlib.js');

function dangerousQuads(m, sigma) {
  const pts = points(2, 2, m);
  const key = p => p.join(',');
  const img = new Map(pts.map(p => [key(p), key(sigma(p, m))]));
  const out = [];
  const n = pts.length;
  for (let i = 0; i < n; i++) for (let j = i + 1; j < n; j++) for (let k = j + 1; k < n; k++) for (let l = k + 1; l < n; l++) {
    const Q = [pts[i], pts[j], pts[k], pts[l]];
    if (!forbidden(...Q)) continue;
    const Qs = new Set(Q.map(key));
    if (Q.some(p => Qs.has(img.get(key(p))))) out.push(Q.map(key).sort().join(';'));
  }
  return out.sort();
}

function edgeUnionQuads(m) {
  // 2つの異なるx辺 E_{y,z} ∪ E_{y',s} の全ての和集合
  const edges = [];
  for (let y = 0; y < 2; y++) for (let z = 0; z < m; z++) edges.push([`0,${y},${z}`, `1,${y},${z}`]);
  const out = [];
  for (let i = 0; i < edges.length; i++) for (let j = i + 1; j < edges.length; j++) {
    out.push([...edges[i], ...edges[j]].sort().join(';'));
  }
  return out.sort();
}

function xyFlipQuads(m) {
  // Type I: A_z∪A_z' (z<z'), Type II: B_z∪B_z', Type III: スライス正方形
  const out = [];
  for (let z = 0; z < m; z++) for (let z2 = z + 1; z2 < m; z2++) {
    out.push([`0,0,${z}`, `1,1,${z}`, `0,0,${z2}`, `1,1,${z2}`].sort().join(';'));
    out.push([`0,1,${z}`, `1,0,${z}`, `0,1,${z2}`, `1,0,${z2}`].sort().join(';'));
  }
  for (let z = 0; z < m; z++) {
    out.push([`0,0,${z}`, `1,1,${z}`, `0,1,${z}`, `1,0,${z}`].sort().join(';'));
  }
  return out.sort();
}

const same = (a, b) => a.length === b.length && a.every((v, i) => v === b[i]);
const xflip = (p, m) => [1 - p[0], p[1], p[2]];
const xyflip = (p, m) => [1 - p[0], 1 - p[1], p[2]];

let allOk = true;
const summary = {};
for (const m of [2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12]) {
  const dx = dangerousQuads(m, xflip);
  const ex = edgeUnionQuads(m);
  const dxy = dangerousQuads(m, xyflip);
  const cxy = xyFlipQuads(m);
  const okX = same(dx, ex) && dx.length === m * (2 * m - 1);
  const okXY = same(dxy, cxy) && dxy.length === m * m;
  summary[m] = { xflip: { n: dx.length, formula: m * (2 * m - 1), classified: okX }, xyflip: { n: dxy.length, formula: m * m, classified: okXY } };
  if (!okX || !okXY) allOk = false;
  console.log(`m=${m}: x-flip ${dx.length} (edge-union ${ex.length}, match=${okX}) / xy-flip ${dxy.length} (classified ${cxy.length}, match=${okXY})`);
}
console.log('ALL_CLASSIFIED:', allOk);
console.log(JSON.stringify(summary));
console.log('DONE');
