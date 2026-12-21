// surface_unify.js (v2): ALL (1,2,2)-profile classes <-> surface solutions
//   K^2 + W^2 = 2u^2 - 8,  K ≡ W ≡ u (mod 2), u >= 1, W ≠ 0, K >= 0 canonical
// class: x0=(S+K)/2, P1={(S-u)/2,(S+u)/2}, P2={(S+W)/2,(S-W)/2}, S = M-,
//   M± = max(±K, u, |W|), span = (M+ + M-)/2
// W-sign is a gauge (same unordered P2); K-sign gives distinct classes
// (K=0: single class). Per-U triple counts (4,6) are forced.
// Checks: (a) class table vs m=54 dump, spans <= 53
//         (b) T122(m) = 10*sum n(s)(m-s) vs counter m=31..54 and live 55..71
//         (c) T212 = 20C on live log
'use strict';
const fs = require('fs');
const UMAX = 130;
const cls = new Map(); // span -> #classes
const clsDetail = new Map(); // span -> [{K,W,u}]
for (let u = 1; u <= UMAX; u++) {
  for (let K = 0; K <= 2 * UMAX; K++) {
    if ((K - u) % 2 !== 0) continue;
    const W2 = 2 * u * u - 8 - K * K;
    if (W2 <= 0) continue;
    const W = Math.round(Math.sqrt(W2));
    if (W * W !== W2 || (W - u) % 2 !== 0 || W === 0) continue;
    const Mp = Math.max(K, u, W), Mm = Math.max(-K, u, W);
    const sp = (Mp + Mm) / 2;
    if (!Number.isInteger(sp)) continue;
    const n = K === 0 ? 1 : 2;
    cls.set(sp, (cls.get(sp) || 0) + n);
    if (!clsDetail.has(sp)) clsDetail.set(sp, []);
    clsDetail.get(sp).push({ K, W, u, n });
  }
}
const d = JSON.parse(fs.readFileSync('output/classes_54.json', 'utf8'));
const dump122 = new Map();
let dumpUnequal = 0;
for (const e of d) {
  const rows = e.cls.split('|');
  const prof = rows.map(r => r.length ? r.split(',').length : 0).join(',');
  if (prof !== '1,2,2') continue;
  dump122.set(e.span, (dump122.get(e.span) || 0) + 1);
  const P1 = rows[1].split(',').map(Number), P2 = rows[2].split(',').map(Number);
  if (P1[0] + P1[1] !== P2[0] + P2[1]) dumpUnequal++;
}
let ok = true;
const spans = new Set([...cls.keys(), ...dump122.keys()]);
for (const s of Array.from(spans).sort((a, b) => a - b)) {
  if (s > 53) continue;
  const p = cls.get(s) || 0, q = dump122.get(s) || 0;
  if (p !== q) { ok = false; console.log(`span ${s}: surface=${p} dump=${q} MISMATCH`); }
}
console.log('(1,2,2) class table: surface == dump (spans<=53): ' + (ok ? 'PASS' : 'FAIL'));
console.log('(1,2,2) dump classes with unequal chord sums: ' + dumpUnequal);
function T122(m) { let t = 0; for (const [s, n] of cls) if (s <= m - 1) t += n * (m - s); return 10 * t; }
for (const f of ['../output/counter_31_60.log', '../output/counter_55_100.log']) {
  const lines = fs.readFileSync(f, 'utf8').split('\n');
  let okT = true, cnt = 0;
  for (const line of lines) {
    if (!line.startsWith('{')) continue;
    const r = JSON.parse(line);
    cnt++;
    if (T122(r.m) !== r.identities['1,2,2'].t) { okT = false; console.log(`T122 m=${r.m}: surface=${T122(r.m)} actual=${r.identities['1,2,2'].t}`); }
    if (r.identities['2,1,2'].t !== 20 * r.identities.C) { okT = false; console.log(`T212 m=${r.m}: ${r.identities['2,1,2'].t} vs 20C=${20 * r.identities.C}`); }
  }
  console.log(`${f}: T122 surface + T212=20C on ${cnt} pts: ` + (okT ? 'ALL PASS' : 'FAIL'));
}
const pred = [];
for (let m = 72; m <= 100; m++) pred.push(m + ':' + T122(m));
console.log('T122 predictions m=72..100:');
for (let i = 0; i < pred.length; i += 10) console.log('  ' + pred.slice(i, i + 10).join(' '));
// print span table for the record (spans <= 99)
const tab = [];
for (const s of Array.from(cls.keys()).sort((a, b) => a - b)) if (s <= 99) tab.push(s + ':' + cls.get(s));
console.log('(1,2,2) span->classes table (<=99):');
for (let i = 0; i < tab.length; i += 12) console.log('  ' + tab.slice(i, i + 12).join(' '));
