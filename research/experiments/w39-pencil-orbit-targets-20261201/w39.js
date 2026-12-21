// w39: independent implementation for pencil-family orbit targets in W(3,q).
// Independent of K1490's family_pencil_bm.py / orbits_uf.js:
//  - lines built as span {x + t*y : t} U {y} (not double-loop span)
//  - pair orbits by explicit BFS closure (not repeated union-find passes)
//  - word-based (Uint32) bitsets with on-the-fly key streaming
//  - transvection images via canonIdx of p + B(p,u)*u
// usage:
//   node w39.js <q> board        -> write board file (kit serialization) to stdout-file arg
//   node w39.js <q> orbits        -> print G0 pair-orbit table (rep, size)
//   node w39.js <q> family <dir>  -> full pencil enumeration: verify all instances
//                                     blocking, stream keys to dir/keys_all.txt and
//                                     dir/keys0.txt, print per-k instance counts
'use strict';
const fs = require('fs');

const q = parseInt(process.argv[2]);
const mode = process.argv[3];

// ---- canonical projective points (first nonzero coord 1, lexicographic) ----
const reps = [];
for (let a = 0; a < q; a++) for (let b = 0; b < q; b++) for (let c = 0; c < q; c++) for (let d = 0; d < q; d++) {
  const v = [a, b, c, d];
  let k = 0; while (v[k] === 0) k++;
  if (v[k] === 1) reps.push(v);
}
const NP = reps.length;
if (NP !== q * q * q + q * q + q + 1) throw new Error('NP mismatch ' + NP);
const ridx = new Map();
for (let i = 0; i < NP; i++) ridx.set(reps[i].join(','), i);
const invTab = new Array(q).fill(0);
for (let x = 1; x < q; x++) { for (let y = 1; y < q; y++) if ((x * y) % q === 1) invTab[x] = y; }
const md = (x) => ((x % q) + q) % q;
const B = (u, w) => md(u[0] * w[2] + u[1] * w[3] - u[2] * w[0] - u[3] * w[1]);
function canonIdx(vin) {
  const v = [md(vin[0]), md(vin[1]), md(vin[2]), md(vin[3])];
  let k = 0; while (v[k] === 0) k++;
  if (v[k] !== 1) { const iv = invTab[v[k]]; for (let i = 0; i < 4; i++) v[i] = (v[i] * iv) % q; }
  return ridx.get(v.join(','));
}

// ---- totally isotropic lines ----
// line through i,j (B=0): points canonIdx(reps[i] + t*reps[j]) for t=0..q-1 plus j.
const lineOfPair = (i, j) => {
  const s = new Set();
  for (let t = 0; t < q; t++) s.add(canonIdx(reps[i].map((x, c) => x + t * reps[j][c])));
  s.add(j);
  return [...s].sort((a, b) => a - b);
};
const lineSet = new Map(); // key -> sorted tuple array
const lines = [];
{
  const seen = new Set();
  for (let i = 0; i < NP; i++) for (let j = i + 1; j < NP; j++) {
    if (B(reps[i], reps[j]) !== 0) continue;
    const L = lineOfPair(i, j);
    if (L.length !== q + 1) throw new Error('line size ' + L.length);
    const key = L.join(',');
    if (!seen.has(key)) { seen.add(key); lines.push(L); }
  }
  lines.sort((A, Bb) => { for (let t = 0; t < A.length; t++) { if (A[t] !== Bb[t]) return A[t] - Bb[t]; } return 0; });
}
if (lines.length !== NP) throw new Error('NL mismatch ' + lines.length);
// structural checks: degrees, srg params, GQ axiom
{
  const deg = new Array(NP).fill(0);
  const coll = Array.from({ length: NP }, () => new Set());
  for (const L of lines) for (const p of L) { deg[p]++; for (const x of L) if (x !== p) coll[p].add(x); }
  for (let p = 0; p < NP; p++) { if (deg[p] !== q + 1) throw new Error('deg'); if (coll[p].size !== q * (q + 1)) throw new Error('coll size ' + coll[p].size); }
  for (let i = 0; i < NP; i++) for (let j = i + 1; j < NP; j++) {
    let cn = 0; for (const x of coll[i]) if (coll[j].has(x)) cn++;
    const col = coll[i].has(j) ? 1 : 0;
    if (!(col === 1 && cn === q - 1) && !(col === 0 && cn === q + 1)) throw new Error('srg ' + i + ' ' + j);
  }
  for (const L of lines) for (let p = 0; p < NP; p++) {
    if (L.includes(p)) continue;
    let c = 0; for (const x of L) if (B(reps[p], reps[x]) === 0) c++;
    if (c !== 1) throw new Error('GQ axiom');
  }
}
const Wn = Math.ceil(NP / 32);
const lineMask = lines.map(L => { const m = new Uint32Array(Wn); for (const p of L) m[p >> 5] |= 1 << (p & 31); return m; });

if (mode === 'board') {
  const out = [NP + ' ' + lines.length];
  for (const L of lines) out.push(L.join(' '));
  fs.writeFileSync(process.argv[4], out.join('\n') + '\n');
  console.log('board written: NP=' + NP + ' NL=' + lines.length);
  process.exit(0);
}

// ---- perp planes ----
const PiMask = new Array(NP);
for (let r = 0; r < NP; r++) {
  const m = new Uint32Array(Wn);
  for (let i = 0; i < NP; i++) if (B(reps[r], reps[i]) === 0) m[i >> 5] |= 1 << (i & 31);
  PiMask[r] = m;
}
const popcnt32 = (v) => { v = v - ((v >> 1) & 0x55555555); v = (v & 0x33333333) + ((v >> 2) & 0x33333333); return (((v + (v >> 4)) & 0x0f0f0f0f) * 0x01010101) >> 24; };

// ---- transvections ----
function transvectionPerm(u) {
  const perm = new Int32Array(NP);
  for (let i = 0; i < NP; i++) {
    const p = reps[i], b = B(p, u);
    perm[i] = b === 0 ? i : canonIdx([p[0] + b * u[0], p[1] + b * u[1], p[2] + b * u[2], p[3] + b * u[3]]);
  }
  return perm;
}

if (mode === 'orbits') {
  const p0 = reps[0];
  const gens = [];
  for (const u of reps) if (B(p0, u) === 0) gens.push(transvectionPerm(u));
  const npair = NP * NP;
  const label = new Int32Array(npair).fill(-1);
  const pairId = (a, b) => a < b ? a * NP + b : b * NP + a;
  let nOrb = 0;
  const table = [];
  for (let a = 1; a < NP; a++) for (let b = a + 1; b < NP; b++) {
    const id = pairId(a, b);
    if (label[id] >= 0) continue;
    const lab = nOrb++;
    const stack = [id];
    label[id] = lab;
    let size = 0, minA = a, minB = b;
    while (stack.length) {
      const cur = stack.pop();
      const A = (cur / NP) | 0, Bb = cur % NP;
      const aa = Math.min(A, Bb), bb = Math.max(A, Bb);
      if (aa * NP + bb < minA * NP + minB) { minA = aa; minB = bb; }
      size++;
      for (const g of gens) {
        const na = g[A], nb = g[Bb];
        const nid = pairId(na, nb);
        if (label[nid] < 0) { label[nid] = lab; stack.push(nid); }
      }
    }
    table.push({ rep: [minA, minB], size });
  }
  table.sort((x, y) => (x.rep[0] * NP + x.rep[1]) - (y.rep[0] * NP + y.rep[1]));
  console.log('q=' + q + ' NP=' + NP + ' generators=' + gens.length + ' pair-orbits=' + table.length);
  console.log('sizes=' + JSON.stringify(table.map(t => t.size).sort((a, b) => a - b)) + ' sum=' + table.reduce((s, t) => s + t.size, 0));
  for (const t of table) console.log('REP ' + t.rep[0] + ',' + t.rep[1] + ' SIZE ' + t.size);
  // transitivity of full transvection group on points
  {
    const allGens = reps.map(transvectionPerm);
    const orb = new Set([0]); const st = [0];
    while (st.length) { const x = st.pop(); for (const g of allGens) { const y = g[x]; if (!orb.has(y)) { orb.add(y); st.push(y); } } }
    console.log('orbit_of_0_under_all_transvections=' + orb.size + ' (transitive iff ' + NP + ')');
  }
  process.exit(0);
}

// ---- family enumeration ----
if (mode === 'family') {
  const dir = process.argv[4];
  fs.mkdirSync(dir, { recursive: true });
  const sAll = fs.createWriteStream(dir + '/keys_all.txt');
  const s0 = fs.createWriteStream(dir + '/keys0.txt');
  let bufAll = [], buf0 = [];
  let instances = 0, blocking = 0, with0 = 0;
  const perK = {};
  const K = q * q + q - 1;
  const combos = (arr, k) => { const res = []; const rec = (start, cur) => { if (cur.length === k) { res.push(cur.slice()); return; } for (let i = start; i < arr.length; i++) { cur.push(arr[i]); rec(i + 1, cur); cur.pop(); } }; rec(0, []); return res; };
  for (let r = 0; r < NP; r++) {
    const Pm = PiMask[r];
    const PiList = [];
    for (let i = 0; i < NP; i++) if ((Pm[i >> 5] >>> (i & 31)) & 1) PiList.push(i);
    if (PiList.length !== q * q + q + 1) throw new Error('plane size ' + PiList.length);
    const rbit = 1 << (r & 31), rword = r >> 5;
    for (const x of PiList) {
      if (x === r) continue;
      // lines of plane P through x avoiding r
      const lineKeys = new Map(); // T point-list -> m mask
      for (const y of PiList) {
        if (y === x || y === r) continue;
        if (B(reps[x], reps[y]) === 0) continue;
        const T = lineOfPair(x, y);
        if (T.includes(r)) throw new Error('line contains r');
        if (!T.every(p => (Pm[p >> 5] >>> (p & 31)) & 1)) throw new Error('line leaves plane');
        const key = T.join(',');
        if (lineKeys.has(key)) continue;
        // m = T^perp (a projective line through r)
        let m = PiMask[T[0]].slice();
        for (let t = 1; t < T.length; t++) {
          const mt = PiMask[T[t]];
          for (let w = 0; w < Wn; w++) m[w] &= mt[w];
        }
        if (m.reduce((s, w) => s + popcnt32(w >>> 0), 0) !== q + 1) throw new Error('m size');
        if (!((m[rword] >>> (r & 31)) & 1)) throw new Error('m misses r');
        const Tm = new Uint32Array(Wn);
        for (const p of T) Tm[p >> 5] |= 1 << (p & 31);
        lineKeys.set(key, { Tm, m });
      }
      if (lineKeys.size !== q) throw new Error('lines through x avoiding r: ' + lineKeys.size + ' (r=' + r + ' x=' + x + ')');
      const entries = [...lineKeys.values()];
      for (let k = 1; k <= q - 1; k++) {
        for (const combo of combos(entries, k)) {
          // remT = union of T_i ; all share x so popcount = k*q+1
          const remT = new Uint32Array(Wn);
          let pc = 0;
          for (const e of combo) for (let w = 0; w < Wn; w++) remT[w] |= e.Tm[w];
          for (let w = 0; w < Wn; w++) pc += popcnt32(remT[w] >>> 0);
          if (pc !== k * q + 1) throw new Error('remT popcount ' + pc);
          const W = new Uint32Array(Wn);
          for (let w = 0; w < Wn; w++) W[w] = Pm[w] & ~remT[w];
          W[rword] &= ~rbit;
          for (const e of combo) for (let w = 0; w < Wn; w++) W[w] |= e.m[w];
          W[rword] &= ~rbit;
          let sz = 0; for (let w = 0; w < Wn; w++) sz += popcnt32(W[w] >>> 0);
          if (sz !== K) throw new Error('W size ' + sz);
          // blocking check: every t.i. line meets W
          let ok = true;
          for (let li = 0; li < lineMask.length && ok; li++) {
            const M = lineMask[li];
            let hit = 0;
            for (let w = 0; w < Wn; w++) { hit = W[w] & M[w]; if (hit) break; }
            if (!hit) ok = false;
          }
          if (!ok) throw new Error('NOT BLOCKING r=' + r + ' x=' + x + ' k=' + k);
          blocking++;
          instances++;
          perK[k] = (perK[k] || 0) + 1;
          const hex = Array.from(W, w => (w >>> 0).toString(16).padStart(8, '0')).join('');
          bufAll.push(hex);
          if (bufAll.length >= 20000) { sAll.write(bufAll.join('\n') + '\n'); bufAll = []; }
          if ((W[0] & 1) === 1) { with0++; buf0.push(hex); if (buf0.length >= 20000) { s0.write(buf0.join('\n') + '\n'); buf0 = []; } }
        }
      }
    }
  }
  sAll.write(bufAll.join('\n') + '\n'); sAll.end();
  s0.write(buf0.join('\n') + '\n'); s0.end();
  console.log('q=' + q + ' instances=' + instances + ' blocking=' + blocking + ' perK=' + JSON.stringify(perK) + ' instances_with0=' + with0);
  const done = Promise.all([new Promise(r => sAll.on('finish', r)), new Promise(r => s0.on('finish', r))]);
  done.then(() => process.exit(0));
  return;
}

throw new Error('unknown mode ' + mode);
