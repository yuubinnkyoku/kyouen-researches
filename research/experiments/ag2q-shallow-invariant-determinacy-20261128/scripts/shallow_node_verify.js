#!/usr/bin/env node
// Independent BigInt re-implementation of the shallow-invariant determinacy
// check for AG(2,q) s=2 cone DP. Different engine from shallow_determinacy.py:
// BigInt masks throughout, explicit worklist BFS DP instead of recursion,
// secant histograms via per-line popcounts.
// Usage: node shallow_node_verify.js <q> <F0,F1,F2> <out.json>
'use strict';
const fs = require('fs');

function build(q) {
  const n = q * q;
  // GF arithmetic: prime q -> Z/qZ; q=9 -> GF(3)[i]/(i^2+1), element e = 3*a+b = a+bi
  let gfAdd, gfSub, gfMul;
  if (q === 9) {
    gfAdd = (a, b) => ((Math.floor(a / 3) + Math.floor(b / 3)) % 3) * 3 + (a % 3 + b % 3) % 3;
    gfSub = (a, b) => {
      const negb = ((3 - Math.floor(b / 3)) % 3) * 3 + (3 - b % 3) % 3;
      return gfAdd(a, negb);
    };
    gfMul = (a, b) => {
      const a1 = Math.floor(a / 3), b1 = a % 3, a2 = Math.floor(b / 3), b2 = b % 3;
      return ((a1 * a2 + 2 * b1 * b2) % 3) * 3 + (a1 * b2 + a2 * b1) % 3;
    };
  } else {
    gfAdd = (a, b) => (a + b) % q;
    gfSub = (a, b) => (a - b + q) % q;
    gfMul = (a, b) => (a * b) % q;
  }
  const pts = [];
  for (let x = 0; x < q; x++) for (let y = 0; y < q; y++) pts.push([x, y]);
  // pair-line masks
  const pl = Array.from({ length: n }, () => new Array(n).fill(0n));
  for (let i = 0; i < n; i++) {
    const [x1, y1] = pts[i];
    for (let j = i + 1; j < n; j++) {
      const [x2, y2] = pts[j];
      const dx = gfSub(x2, x1), dy = gfSub(y2, y1);
      let m = 0n;
      for (let t = 0; t < q; t++) {
        const px = gfAdd(gfMul(t, dx), x1), py = gfAdd(gfMul(t, dy), y1);
        m |= 1n << BigInt(px * q + py);
      }
      m &= ~((1n << BigInt(i)) | (1n << BigInt(j)));
      pl[i][j] = m; pl[j][i] = m;
    }
  }
  return { q, n, pts, pl };
}

function popcountBig(x) {
  let c = 0;
  while (x) { x &= x - 1n; c++; }
  return c;
}

function candidatesOf(mask, n, pl) {
  const l = [];
  for (let p = 0; p < n; p++) if ((mask >> BigInt(p)) & 1n) l.push(p);
  let cand = mask ^ ((1n << BigInt(n)) - 1n);
  for (let a = 0; a < l.length; a++)
    for (let b = a + 1; b < l.length; b++)
      cand &= ~pl[l[a]][l[b]];
  return cand;
}

function main() {
  const q = parseInt(process.argv[2]);
  const F = process.argv[3].split(',').map(Number);
  const outpath = process.argv[4];
  const { n, pts, pl } = build(q);
  const FULL = (1n << BigInt(n)) - 1n;

  // line masks
  const lineSet = new Set();
  for (let i = 0; i < n; i++)
    for (let j = i + 1; j < n; j++) {
      if (pl[i][j] & (1n << BigInt(i))) continue;
      if (pl[i][j] & (1n << BigInt(j))) continue;
      lineSet.add((pl[i][j] | (1n << BigInt(i)) | (1n << BigInt(j))).toString());
    }
  const lineMasks = [...lineSet].map(s => BigInt(s));
  if (lineMasks.length !== q * (q + 1)) throw new Error('line count');

  let Fmask = 0n;
  for (const p of F) Fmask |= 1n << BigInt(p);

  // BFS layer DP from Fmask (increasing popcount), no recursion
  const memo = new Map(); // mask -> {g, M, maximal, childG(sorted string)}
  // collect all positions by BFS on addable points
  const order = [Fmask];
  memo.set(Fmask, null);
  for (let oi = 0; oi < order.length; oi++) {
    const m = order[oi];
    const cand = candidatesOf(m, n, pl);
    let c = cand;
    while (c) {
      const lb = c & -c;
      c ^= lb;
      const child = m | lb;
      if (!memo.has(child)) { memo.set(child, null); order.push(child); }
    }
  }
  // resolve in reverse (decreasing popcount): children have larger popcount
  order.sort((a, b) => popcountBig(b) - popcountBig(a));
  const Mstr = (Mm) => {
    const s = [];
    for (let t = 0; t <= n; t++) if ((Mm >> BigInt(t)) & 1n) s.push(t);
    return s.join('.');
  };
  for (const m of order) {
    const cand = candidatesOf(m, n, pl);
    if (cand === 0n) {
      memo.set(m, { g: 0, M: 1n << BigInt(popcountBig(m)), maximal: true, childG: '' });
      continue;
    }
    const gs = new Set();
    const childGs = [];
    let Mm = 0n;
    let c = cand;
    while (c) {
      const lb = c & -c;
      c ^= lb;
      const r = memo.get(m | lb);
      gs.add(r.g);
      childGs.push(r.g);
      Mm |= r.M;
    }
    let g = 0;
    while (gs.has(g)) g++;
    childGs.sort((a, b) => a - b);
    memo.set(m, { g, M: Mm, maximal: false, childG: childGs.join(',') });
  }

  // profile accumulation (maximal-position submasks)
  const idx = new Map();
  let pi = 0;
  for (const m of memo.keys()) idx.set(m.toString(), pi++);
  const maximal = [];
  for (const [m, r] of memo.entries()) if (r.maximal) maximal.push(m);
  const prof = new Map(); // mask string -> Array(16)
  const FmaskStr = Fmask.toString();
  let submaskWork = 0;
  for (const m of maximal) {
    const t = popcountBig(m);
    submaskWork += 2 ** t;
    let sub = m;
    while (true) {
      if ((sub & Fmask) === Fmask) {
        const si = idx.get(sub.toString());
        if (si !== undefined) {
          let p = prof.get(sub.toString());
          if (!p) { p = new Array(16).fill(0); prof.set(sub.toString(), p); }
          p[t]++;
        }
      }
      if (sub === 0n) break;
      sub = (sub - 1n) & m;
    }
  }
  const profstr = (m) => {
    const p = prof.get(m.toString()) || new Array(16).fill(0);
    const s = [];
    for (let t = 0; t < 16; t++) if (p[t]) s.push(`${t}:${p[t]}`);
    return s.join('.');
  };
  const maximalCounts = {};
  for (const m of maximal) {
    const t = popcountBig(m);
    maximalCounts[t] = (maximalCounts[t] || 0) + 1;
  }

  // keys
  const res = {};
  const mk = (name) => { res[name] = { cls: new Map(), }; };
  mk('kM'); mk('E_kM_sechist'); mk('F_k_sechist'); mk('G_kM_sechist_childM');
  mk('H_kM_sechist_profile'); mk('I_kM_childProfile'); mk('J_kM_childM_childProfile');
  mk('K1_k_childProfile'); mk('K2_M_childProfile'); mk('K3_childProfile');
  mk('K4_kM_childProfileSet'); mk('K5_kM_childMP');
  const mech = new Map(); // Ekey -> g -> Map(childG -> count)
  const histCache = new Map();
  for (const [m, r] of memo.entries()) {
    const k = popcountBig(m);
    const Ms = Mstr(r.M);
    let hs = histCache.get(m.toString());
    if (hs === undefined) {
      const h = new Array(n + 1).fill(0);
      for (const lm of lineMasks) {
        const j = popcountBig(m & lm);
        if (j) h[j]++;
      }
      hs = h.map((c, j) => c ? `${j}:${c}` : '').filter(Boolean).join('.');
      histCache.set(m.toString(), hs);
    }
    // child multisets (canonical: sorted string lists)
    const cand = candidatesOf(m, n, pl);
    const cms = [], cps = [], cmps = [];
    let c = cand;
    while (c) { const lb = c & -c; c ^= lb;
      const cm = m | lb;
      cms.push(Mstr(memo.get(cm).M));
      cps.push(profstr(cm));
      cmps.push(`${Mstr(memo.get(cm).M)};${profstr(cm)}`);
    }
    cms.sort(); cps.sort(); cmps.sort();
    const ekey = `${k}|${Ms}|${hs}`;
    for (const [name, key] of [['kM', `${k}|${Ms}`], ['E_kM_sechist', ekey], ['F_k_sechist', `${k}|${hs}`],
        ['G_kM_sechist_childM', `${ekey}|${cms.join(',')}`],
        ['H_kM_sechist_profile', `${ekey}|${profstr(m)}`],
        ['I_kM_childProfile', `${k}|${Ms}|${cps.join(',')}`],
        ['J_kM_childM_childProfile', `${k}|${Ms}|${cmps.join(',')}`],
        ['K1_k_childProfile', `${k}|${cps.join(',')}`],
        ['K2_M_childProfile', `${Ms}|${cps.join(',')}`],
        ['K3_childProfile', cps.join(',')],
        ['K4_kM_childProfileSet', `${k}|${Ms}|${[...new Set(cps)].join(',')}`],
        ['K5_kM_childMP', `${k}|${Ms}|${cmps.join(',')}`]]) {
      let d = res[name].cls.get(key);
      if (!d) { d = new Map(); res[name].cls.set(key, d); }
      d.set(r.g, (d.get(r.g) || 0) + 1);
    }
    let mm = mech.get(ekey);
    if (!mm) { mm = new Map(); mech.set(ekey, mm); }
    let gg = mm.get(r.g);
    if (!gg) { gg = new Map(); mm.set(r.g, gg); }
    gg.set(r.childG, (gg.get(r.childG) || 0) + 1);
  }

  let maxG = 0;
  for (const r of memo.values()) if (r.g > maxG) maxG = r.g;
  const out = { impl: 'node-shallow2', q, F, cone_size: memo.size,
    lines: lineMasks.length, submask_work: submaskWork,
    maximal_counts: maximalCounts,
    max_g: maxG };
  const keyOut = {};
  for (const [name, o] of Object.entries(res)) {
    const mixed = {};
    let npos = 0;
    for (const [key, d] of o.cls) if (d.size > 1) {
      mixed[key] = Object.fromEntries([...d.entries()].map(([g, c]) => [String(g), c]));
      npos += [...d.values()].reduce((a, b) => a + b, 0);
    }
    keyOut[name] = { classes: o.cls.size, mixed_classes: Object.keys(mixed).length,
      mixed_positions: npos, mixed_detail: mixed };
  }
  out.results = keyOut;
  out.sechist_fn_of_kM = keyOut.kM.classes === keyOut.E_kM_sechist.classes;
  out.mechanism_E_mixed = Object.fromEntries([...mech.entries()]
    .filter(([k2]) => keyOut.E_kM_sechist.mixed_detail[k2])
    .map(([k2, gmap]) => [k2, Object.fromEntries([...gmap.entries()].map(
      ([g, d]) => [String(g), Object.fromEntries([...d.entries()])] ))]));
  fs.writeFileSync(outpath, JSON.stringify(out, null, 1));
  console.log(JSON.stringify({ q, cone_size: memo.size,
    sechist_fn_of_kM: out.sechist_fn_of_kM,
    summary: Object.fromEntries(Object.entries(keyOut).map(([k, v]) =>
      [k, [v.classes, v.mixed_classes, v.mixed_positions]])) }));
}

main();
