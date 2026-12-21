#!/usr/bin/env node
// 1200z independent second implementation (Node.js) for cross-checking the
// Python walk scan_even7.py. Deliberately different construction:
//   - half-plane pair enumeration (a >= 0, b both signs, annulus-restricted)
//     + negation/swap closure, vs Python's a<=b triangle + sign expansion
//   - two-pass counting sort per window (vs dict bucketing)
//   - window width 250000 (vs 400000)
//   - ncut5 by brute force over C(m,5) subsets (vs slab/window algorithm)
// Walk is exact: first admissible M per target <= cap (cap admissible).
'use strict';
const fs = require('fs');

// q0 -> [cap, publishedFirst, publishedWitness, kind, src]
const TARGETS = {
  21:[929305,82,1022125,'anchor',0], 25:[1623449,89,1769377,'anchor',0],
  41:[3788705,86,4119025,'anchor',0], 46:[772850,36,791282,'anchor',0],
  47:[5784025,95,7193425,'anchor',0], 53:[10414625,107,11153545,'anchor',0],
  63:[45351085,190,51642565,'anchor',0], 78:[16492010,94,18632450,'anchor',0],
  82:[7577410,66,8238050,'anchor',0], 92:[25456925,110,25456925,'anchor',0],
  106:[20829250,83,22952210,'anchor',0], 126:[90702170,124,114203450,'anchor',0],
  65:[38551193,160,38551193,'source',0], 69:[30363125,156,30363125,'source',0],
  71:[28404025,143,28404025,'source',0], 73:[29995225,147,29995225,'source',0],
  77:[51323185,155,51323185,'source',0], 79:[28496845,126,28496845,'source',0],
  83:[62538325,166,62538325,'source',0],
  130:[87991402,124,87991402,'even',65], 138:[60726250,113,60726250,'even',69],
  142:[53768450,85,53768450,'even',71], 146:[59990450,88,59990450,'even',73],
  154:[102646370,130,102646370,'even',77], 158:[56993690,91,56993690,'even',79],
  166:[104291090,106,104291090,'even',83],
};
const WINDOW = 250000;
const WALK_END = 104291090;

const isqrt = (n) => { let x = Math.floor(Math.sqrt(n)) + 1; while (x * x > n) x--; while ((x+1)*(x+1) <= n) x++; return x; };
const gcd2 = (a, b) => { a = Math.abs(a); b = Math.abs(b); while (b) { const t = a % b; a = b; b = t; } return a; };

// half-plane pairs (a>=0, b any sign) of M, annulus-free single-M version
function halfPairsOf(M) {
  const out = [];
  const r = isqrt(M);
  for (let a = 0; a <= r; a++) {
    const b2 = M - a * a;
    if (b2 < 0) break;
    const b = isqrt(b2);
    if (b * b === b2) { out.push([a, b]); if (b !== 0) out.push([a, -b]); }
  }
  return out;
}

function fullReps(M) {
  const half = halfPairsOf(M);
  const OFF = 500000, BASE = 1048576;
  const s = new Set();
  for (const [x, y] of half) {
    s.add((x + OFF) * BASE + (y + OFF));
    s.add((-x + OFF) * BASE + (-y + OFF));
    if (x !== y) { s.add((y + OFF) * BASE + (x + OFF)); s.add((-y + OFF) * BASE + (-x + OFF)); }
  }
  return [...s].map(p => [Math.floor(p / BASE) - OFF, (p % BASE) - OFF]);
}

function analyzeClasses(repsArr, q0) {
  // returns {hit: bool (any admissible class), classes: [{rho,size,ncut5}]}
  const d = new Map();
  for (const w of repsArr) {
    const rx = ((w[0] % q0) + q0) % q0, ry = ((w[1] % q0) + q0) % q0;
    const k = rx * q0 + ry;
    let l = d.get(k);
    if (!l) { l = []; d.set(k, l); }
    l.push(w);
  }
  let hit = false;
  const classes = [];
  for (const [k, rl] of d) {
    if (rl.length < 5) continue;
    const rx = Math.floor(k / q0), ry = k % q0;
    if (gcd2(gcd2(rx, ry), q0) !== 1) continue;
    hit = true;
    classes.push({ rho: [rx, ry], size: rl.length, reps: rl });
  }
  return { hit, classes };
}

function bruteNcut5(pts) {
  const m = pts.length;
  if (m < 5) return null;
  let best = Infinity;
  const c = [0, 0, 0, 0, 0];
  for (let i = 0; i < m - 4; i++) { c[0] = i;
    for (let j = i + 1; j < m - 3; j++) { c[1] = j;
      for (let k2 = j + 1; k2 < m - 2; k2++) { c[2] = k2;
        for (let l = k2 + 1; l < m - 1; l++) { c[3] = l;
          for (let n = l + 1; n < m; n++) { c[4] = n;
            let minx = Infinity, maxx = -Infinity, miny = Infinity, maxy = -Infinity;
            for (const idx of c) {
              const p = pts[idx];
              if (p[0] < minx) minx = p[0];
              if (p[0] > maxx) maxx = p[0];
              if (p[1] < miny) miny = p[1];
              if (p[1] > maxy) maxy = p[1];
            }
            const v = Math.max(maxx - minx, maxy - miny);
            if (v < best) best = v;
          } } } } }
  return best === Infinity ? null : best + 1;
}

function main() {
  const args = process.argv.slice(2);
  const frm = parseInt(args[0] || '1', 10);
  const to = parseInt(args[1] || String(WALK_END), 10);
  const stateFile = args[2] || 'out-xcheck-node.json';
  let solved = {};
  try { solved = JSON.parse(fs.readFileSync(stateFile, 'utf8')).firstAdmissible || {}; } catch (e) {}
  const pending = new Map();
  for (const q of Object.keys(TARGETS).map(Number)) {
    const t = TARGETS[q];
    if (!(q in solved) && t[0] >= frm) pending.set(q, t);
  }
  const t0 = Date.now();
  let nM = 0;
  for (let W = frm; W <= to && pending.size > 0; W += WINDOW) {
    const Wlo = W, Whi = Math.min(W + WINDOW - 1, to);
    const width = Whi - Wlo + 1;
    // pass 1: count half-plane pairs per M (annulus-restricted)
    const counts = new Int32Array(width + 1);
    const amax = isqrt(Whi);
    for (let a = 0; a <= amax; a++) {
      const a2 = a * a;
      if (a2 > Whi) break;
      const bhi2 = Whi - a2;
      const bmax = isqrt(bhi2);
      let bmin = 0;
      if (Wlo > a2) { bmin = isqrt(Wlo - a2 - 1) + 1; if (bmin * bmin < Wlo - a2) bmin++; }
      if (bmin > bmax) continue;
      for (let b = bmin; b <= bmax; b++) {
        const M = a2 + b * b; // guaranteed in [Wlo, Whi]
        counts[M - Wlo]++;
        if (a > 0 && b !== 0) counts[M - Wlo]++; // mirror (a,-b)
      }
    }
    // pass 2: fill
    const offs = new Int32Array(width + 2);
    for (let i = 0; i < width; i++) offs[i + 1] = offs[i] + counts[i];
    const total = offs[width];
    const px = new Int32Array(total), py = new Int32Array(total);
    const fill = new Int32Array(width);
    for (let a = 0; a <= amax; a++) {
      const a2 = a * a;
      if (a2 > Whi) break;
      const bhi2 = Whi - a2;
      const bmax = isqrt(bhi2);
      let bmin = 0;
      if (Wlo > a2) { bmin = isqrt(Wlo - a2 - 1) + 1; if (bmin * bmin < Wlo - a2) bmin++; }
      if (bmin > bmax) continue;
      for (let b = bmin; b <= bmax; b++) {
        const M = a2 + b * b;
        const mi = M - Wlo;
        let p = offs[mi] + fill[mi]; px[p] = a; py[p] = b; fill[mi]++;
        if (a > 0 && b !== 0) { p = offs[mi] + fill[mi]; px[p] = a; py[p] = -b; fill[mi]++; }
      }
    }
    // walk Ms ascending
    for (let mi = 0; mi < width; mi++) {
      if (counts[mi] === 0) continue;
      const M = Wlo + mi;
      nM++;
      // exact rep count filter before building full set
      const st = offs[mi], en = offs[mi + 1];
      let repCount = 0;
      for (let p = st; p < en; p++) {
        const a = px[p], b = py[p];
        if (a === 0 || b === 0 || a === b || a === -b) repCount += 4;
        else repCount += 8;
      }
      if (repCount < 5) continue;
      // build full rep set with offset-packed keys (coords > -500000)
      const OFF = 500000, BASE = 1048576;
      const s = new Set();
      for (let p = st; p < en; p++) {
        const x = px[p], y = py[p];
        const pk = (x + OFF) * BASE + (y + OFF), nk = (-x + OFF) * BASE + (-y + OFF);
        s.add(pk); s.add(nk);
        if (x !== y) { s.add((y + OFF) * BASE + (x + OFF)); s.add((-y + OFF) * BASE + (-x + OFF)); }
      }
      const repsArr = [];
      for (const pk of s) {
        repsArr.push([Math.floor(pk / BASE) - OFF, (pk % BASE) - OFF]);
      }
      for (const q0 of [...pending.keys()]) {
        const { hit } = analyzeClasses(repsArr, q0);
        if (hit) {
          solved[q0] = M;
          pending.delete(q0);
          console.log(`  q0=${q0}: first admissible M = ${M} (${(Date.now() - t0) / 1000}s)`);
        }
      }
    }
  }
  console.log(`range [${frm},${to}] done: ${nM} M walked (${(Date.now() - t0) / 1000}s); unsolved: ${[...pending.keys()].sort((a, b) => a - b)}`);
  // per-target analysis (brute-force ncut5)
  const res = {};
  for (const q0s of Object.keys(TARGETS).map(Number).sort((a, b) => a - b)) {
    const [cap, first, wit, kind] = TARGETS[q0s];
    const M = solved[q0s];
    const rec = { kind, cap, publishedFirst: first, publishedWitness: wit, firstAdmissible: M ?? null };
    if (M !== undefined && M !== null) {
      const repsArr = fullReps(M);
      const { classes } = analyzeClasses(repsArr, q0s);
      const adm = [];
      let best = null;
      for (const cl of classes) {
        const w0 = cl.reps[0];
        const pts = cl.reps.map(w => [(w[0] - w0[0]) / q0s, (w[1] - w0[1]) / q0s]);
        const n = bruteNcut5(pts);
        adm.push({ rho: cl.rho, size: cl.size, ncut5: n });
        if (n !== null && (best === null || n < best)) best = n;
      }
      adm.sort((a, b) => a.rho[0] - b.rho[0] || a.rho[1] - b.rho[1]);
      rec.admissibleClasses = adm;
      rec.ncut5min = best;
      rec.ncut5minEqualsFirst = best === first;
      rec.loophole = best !== null && best > first;
      if (kind === 'anchor') rec.anchorOK = (M === cap);
    }
    res[String(q0s)] = rec;
  }
  fs.writeFileSync(stateFile, JSON.stringify({ firstAdmissible: solved, targets: res, range: [frm, to], walkedM: nM }, null, 1));
}
main();
