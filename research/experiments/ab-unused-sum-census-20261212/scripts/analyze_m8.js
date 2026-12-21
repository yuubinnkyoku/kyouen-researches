#!/usr/bin/env node
// analyze_m8.js — structural invariants of all (2,2)@8 column-full witnesses
// (from the exact reduced enumeration): parity patterns per column, odd-height
// counts, monochrome column identity, d1/d2 shapes. Seeks the structural
// reason for the observed rigidity u ≡ 1 (mod 4) (equivalently Σz odd).
'use strict';
const m = 8;
const opts = [];
for (let z1 = 0; z1 < m; z1++)
  for (let z2 = z1 + 1; z2 < m; z2++)
    for (let z3 = z2 + 1; z3 < m; z3++)
      opts.push({ mask: (1 << z1) | (1 << z2) | (1 << z3), sums: [z1 + z2, z1 + z3, z2 + z3], zsum: z1 + z2 + z3, hs: [z1, z2, z3] });
const n = opts.length;
const bits = opts.map(o => o.sums.reduce((b, s) => b | (1 << s), 0));
const witnesses = [];
for (let ia = 0; ia < n; ia++) for (let ib = 0; ib < n; ib++) {
  if (bits[ib] & bits[ia]) continue;
  const abShared = (opts[ia].mask & opts[ib].mask) !== 0;
  for (let ic = 0; ic < n; ic++) {
    if (bits[ic] & (bits[ia] | bits[ib])) continue;
    const acShared = (opts[ia].mask & opts[ic].mask) !== 0;
    for (let id = 0; id < n; id++) {
      if (bits[id] & (bits[ia] | bits[ib] | bits[ic])) continue;
      if (abShared && ((opts[ic].mask & opts[id].mask) !== 0)) continue;
      if (acShared && ((opts[ib].mask & opts[id].mask) !== 0)) continue;
      const used = bits[ia] | bits[ib] | bits[ic] | bits[id];
      const unused = [];
      for (let s = 1; s <= 13; s++) if (!((used >>> s) & 1)) unused.push(s);
      witnesses.push({ cols: [ia, ib, ic, id], unused: unused[0] });
    }
  }
}
// invariants
const tab = new Map();
for (const w of witnesses) {
  const par = w.cols.map(i => opts[i].hs.map(h => h % 2).join(''));
  const oddCounts = w.cols.map(i => opts[i].hs.filter(h => h % 2).length);
  const mono = par.map((p, i) => (p === '000' || p === '111') ? i : -1).filter(i => i >= 0);
  const monoType = mono.length === 1 ? par[mono[0]] : 'NONE';
  const zsum = w.cols.reduce((s, i) => s + opts[i].zsum, 0);
  const key = JSON.stringify({ u: w.unused, monoType, monoPos: mono, oddCounts: oddCounts.slice().sort(), zsumParity: zsum % 2 });
  tab.set(key, (tab.get(key) || 0) + 1);
}
const rows = [...tab.entries()].map(([k, c]) => ({ ...JSON.parse(k), count: c })).sort((x, y) => y.count - x.count);
console.log(JSON.stringify({ total: witnesses.length, invariantRows: rows.length, rows }, null, 1));
