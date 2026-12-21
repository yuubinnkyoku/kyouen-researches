#!/usr/bin/env node
// verify_tau_335_ts.js — guard_3_3_5.json のτ証人独立検証（TS/Node実装・第3経路）
// 数学的内容は scripts/verify_tau_general.py（Fraction厳密・第2経路）と同一:
//   V1 S安全・V2 S極大・V3 p中心三つ組数b再導出・V3b JSON triplesの
//      全体点インデックス規約 (idx = x*(B*C)+y*C+z, (3,3,5)では idx=x*15+y*5+z)
//      による集合一致・V4 τの全組合せ厳密再計算・V5 二分法整合。
// 幾何述語: collinear4 は外積、concyclic4 は共面+3共線排除+外接円中心の
// 有理比較を D² 倍して整数化（(3,3,5)の座標範囲では全中間値 ≤ ~2e8 < 2^53
// なのでdoubleは整数厳密・BigInt不要の開示付き第3経路）。
// 使用法: node verify_tau_335_ts.js path/to/guard_3_3_5.json
'use strict';
const fs = require('fs');
const A = 3, B = 3, C = 5;
const sub = (a, b) => [a[0]-b[0], a[1]-b[1], a[2]-b[2]];
const dot = (a, b) => a[0]*b[0]+a[1]*b[1]+a[2]*b[2];
const cross3 = (a, b) => [a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0]];
const zero3 = (a) => a[0]===0 && a[1]===0 && a[2]===0;
const collinear4 = (p1,p2,p3,p4) => { const u = sub(p2,p1);
  return zero3(cross3(u, sub(p3,p1))) && zero3(cross3(u, sub(p4,p1))); };
const concyclic4 = (p1,p2,p3,p4) => {
  if (dot(cross3(sub(p2,p1), sub(p3,p1)), sub(p4,p1)) !== 0) return false;
  const pts = [p1,p2,p3,p4];
  for (let i = 0; i < 4; i++)
    if (zero3(cross3(sub(pts[(i+1)%4], pts[i]), sub(pts[(i+2)%4], pts[i])))) return false;
  const u = sub(p2,p1), v = sub(p3,p1), w = sub(p4,p1);
  const uu = dot(u,u), vv = dot(v,v), uv = dot(u,v);
  const D = 4*(uu*vv - uv*uv);
  const A1 = 2*vv*(uu-uv), B1 = 2*uu*(vv-uv);
  const d2p1 = A1*A1*uu + B1*B1*vv + 2*A1*B1*uv;
  const d2p4 = D*D*dot(w,w) - 2*A1*D*dot(w,u) - 2*B1*D*dot(w,v) + d2p1;
  return d2p4 === d2p1;
};
const forbidden = (q) => collinear4(q[0],q[1],q[2],q[3]) || concyclic4(q[0],q[1],q[2],q[3]);

const pts = [];
for (let x = 0; x < A; x++) for (let y = 0; y < B; y++) for (let z = 0; z < C; z++) pts.push([x,y,z]);
const n = pts.length;
const allq = [];
for (let i = 0; i < n; i++) for (let j = i+1; j < n; j++) for (let k = j+1; k < n; k++) for (let l = k+1; l < n; l++)
  if (forbidden([pts[i],pts[j],pts[k],pts[l]])) allq.push([i,j,k,l]);
const guard = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
console.log(`box=(${A},${B},${C}) n=${n} forbidden_quads=${allq.length} (guard said ${guard.quads})`);
if (allq.length !== guard.quads) { console.log('quads MISMATCH'); process.exit(1); }
const key = (p) => p.join(',');
const idxOf = new Map(); pts.forEach((p, i) => idxOf.set(key(p), i));
let allOk = true;
for (const tkey of ['3','4','5']) {
  const wit = guard.tau_witnesses[tkey];
  const S = wit.S, Sset = new Set(S.map(key)), p = wit.p, pIdx = idxOf.get(key(p));
  let bad = 0;
  for (const f of allq) if (f.every(i => Sset.has(key(pts[i])))) bad++;
  const ext = [];
  for (let qi = 0; qi < n; qi++) { const qk = key(pts[qi]); if (Sset.has(qk)) continue;
    let okAdd = true;
    for (const f of allq) { if (!f.includes(qi)) continue; let all = true;
      for (const i of f) { if (i !== qi && !Sset.has(key(pts[i]))) { all = false; break; } }
      if (all) { okAdd = false; break; } }
    if (okAdd) ext.push(qk); }
  const triples = [];
  for (const f of allq) { if (!f.includes(pIdx)) continue; let all = true; const rest = [];
    for (const i of f) { if (i === pIdx) continue;
      if (!Sset.has(key(pts[i]))) { all = false; break; } rest.push(i); }
    if (all) triples.push(rest.sort((a,b)=>a-b).join(',')); }
  const jset = new Set();
  for (let i = 0; i < wit.triples.length; i += 3)
    jset.add([wit.triples[i], wit.triples[i+1], wit.triples[i+2]].sort((a,b)=>a-b).join(','));
  const tset = new Set(triples);
  const jsonOk = tset.size === jset.size && [...jset].every(x => tset.has(x));
  let convOk = true;
  for (let i = 0; i < wit.triples.length; i += 3)
    for (const idx of [wit.triples[i], wit.triples[i+1], wit.triples[i+2]]) {
      const x = Math.floor(idx/15), y = Math.floor((idx%15)/5), z = idx%5;
      if (!Sset.has(x+','+y+','+z)) convOk = false; }
  const stones = [...new Set(triples.flatMap(t => t.split(',')))];
  let tau = null;
  outer: for (let r = 1; r <= stones.length; r++) {
    const rec = (start, cur) => { if (cur.length === r) {
        const cs = new Set(cur);
        for (const t of triples) if (!t.split(',').some(x => cs.has(x))) return false;
        tau = r; return true; }
      for (let i = start; i <= stones.length - (r - cur.length); i++) {
        cur.push(stones[i]); if (rec(i+1, cur)) return true; cur.pop(); }
      return false; };
    if (rec(0, [])) break outer;
  }
  let G = null;
  for (const t of triples) { const ts = new Set(t.split(','));
    if (!G) G = ts; else G = new Set([...G].filter(x => ts.has(x))); }
  const g = G ? G.size : -1;
  const v5 = (g === 0 || g === 1 || g === 3) && ((tau === 1) === (g > 0));
  const ok = bad === 0 && ext.length === 0 && triples.length === wit.b && jsonOk && convOk && tau === +tkey && v5;
  console.log(`[tau=${tkey}] V1 safe=${bad===0} V2 maximal=${ext.length===0} V3 b=${triples.length}/${wit.b} V3b jsonTriples=${jsonOk&&convOk} idx=x*15+y*5+z V4 tau=${tau}/${tkey} V5 |G|=${g} dich=${v5} => ${ok ? 'VERIFIED' : 'REJECTED'}`);
  allOk = allOk && ok;
}
console.log(`ALL TAU WITNESSES ${allOk ? 'VERIFIED' : 'REJECTED'}`);
process.exit(allOk ? 0 : 1);
