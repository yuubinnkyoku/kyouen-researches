// capW2.js -- slice-based complete search engine for the 3D box coplanar-4 capacity
// Problem (same as coplanar-3d-box-capacity-20261205): box B(a,b,c) grid points;
// a T-set is safe iff no 3 collinear and no 4 coplanar (T>=4). K(a,b,c) = max safe T.
//
// Frame: slices along x (a slices of b*c cells, cell p = y*c + z).
// Per-slice sizes follow a pattern: ordered composition of T into a parts, each <= 3
// (sound: any 4 stones in one x-slice are coplanar). Patterns dedup'd by exact reversal
// (sound for existence/counting: x-reversal is a box symmetry, so every witness or its
//  reversal image is enumerated). Slice 0 candidates restricted to D2 canonical reps
// (y-flip x z-flip; both extend to box symmetries -> coverage sound; verified by the
//  weighted-count identity: restricted weighted sum == NOREP total, all patterns).
//
// Constraint taxonomy at placement of slice k (candidate s, chosen stones in slices < k):
//  - in-slice: candidates precomputed with no 3 in-slice collinear.
//  - column triples: >= 2 chosen stones in the same (y,z) column + new stone -> collinear
//    (pkgColCnt cap 2).
//  - row/col caps: <= 3 stones per y-row / per z-col across all slices (4 in a plane
//    y=const / z=const are coplanar). Sound cap, also prunes; plus a node-level
//    remaining-capacity feasibility prune.
//  - (2 new + 2 chosen same-slice pair): lines in distinct parallel slices are coplanar
//    iff parallel -> in-slice pair direction ids must be globally distinct (pkgDirSet).
//    Direction id encoding is injective: dy*(2c-1) + (dz + c-1) after gcd reduction
//    and sign canonicalization (dy>0, or dy==0 and dz>0).
//  - (2 new + 2 chosen cross-slice pair): direct coplanar4 test per (cell pair, xpair)
//    (pkgXP); if the new stone lies on the chosen pair's line, the quad is always
//    coplanar (line + 2 points share a plane) -> reject.
//  - (1 new + 3 chosen): plane through any 3 chosen (not all in one slice) intersected
//    with slice k -> forbidden cells (pkgForb). Plane at x=k: ny*Y + nz*Z =
//    nx*(ux - k) + ny*uy + nz*uz (sign verified by calibration).
//  - (1 new + 2 chosen collinear): line through 2 chosen (distinct slices) pierced at
//    slice k -> forbidden cell (pkgForb).
//  - (2 new + 1 chosen collinear): impossible (line of 2 new lies in slice k).
//  - (3 new + anything): 3 new in slice k are coplanar only with a 4th in slice k
//    (impossible, sizes <= 3); in-slice collinearity pre-excluded.
// Complete: every collinear triple / coplanar quad containing a new stone falls in one
// of the above; violations among chosen were excluded at their own placement.
// Cross-validated by xval mode: ~293K random (partial config, candidate) tests,
// engine filter verdict == full geometric validity, 0 mismatches on (5,5,5)/(4,4,5)/(4,5,5).
//
// Modes (args: a b c T MODE SEED NODE_CAP WALL_MS):
//  search: randomized-restart DFS to find a witness (NODE_CAP per restart, WALL_MS total)
//  excl:   complete enumeration, stop at first witness
//  enum:   complete enumeration, count all witnesses per pattern
//  xval:   filter <=> geometry cross-validation (arg8 = trials)
//    env: PAT="3,3,3,3,2" restrict to one ordered pattern;
//         S0LO / S0HI restrict slice-0 candidate index range (chunked enumeration);
//         EXT=1 run exhaustive +1-stone extension test on each enumerated witness;
//         NOREP=1 slice 0 uses all candidates (true-total counting / superset check);
//         DUMPW=1 print each enumerated witness (slice cell indices) to stdout.
'use strict';
const [a, b, c, T] = [2, 3, 4, 5].map((_, i) => parseInt(process.argv[i + 2]));
const mode = process.argv[6] || 'search';
const SEED = parseInt(process.argv[7] || '1');
const NODE_CAP = (mode === 'search') ? parseInt(process.argv[8] || '200000') : Infinity;
const WALL_MS = parseInt(process.argv[9] || '0');
const PAT_FILTER = process.env.PAT || null;
const S0LO = process.env.S0LO ? parseInt(process.env.S0LO) : 0;
const S0HI = process.env.S0HI ? parseInt(process.env.S0HI) : Infinity;
const EXT = process.env.EXT === '1';
const NOREP = process.env.NOREP === '1';
const t0 = Date.now();
const SL = b * c;
const gy = (p) => (p / c) | 0;
const gz = (p) => p % c;

// ---------- in-slice candidates ----------
function gcd2(x, y) { x = Math.abs(x); y = Math.abs(y); while (y) { const t = x % y; x = y; y = t; } return x; }
function dirId(y1, z1, y2, z2) {
  let dy = y2 - y1, dz = z2 - z1;
  const g = gcd2(dy, dz) || 1;
  dy /= g; dz /= g;
  if (dy < 0 || (dy === 0 && dz < 0)) { dy = -dy; dz = -dz; }
  // injective: dy in 0..b-1 (>=0), dz in -(c-1)..(c-1)
  return dy * (2 * c - 1) + (dz + c - 1);
}
function collin3s(p1, p2, p3) {
  const y1 = gy(p1), z1 = gz(p1), y2 = gy(p2), z2 = gz(p2), y3 = gy(p3), z3 = gz(p3);
  return (y2 - y1) * (z3 - z1) === (z2 - z1) * (y3 - y1);
}
function mkCand(cells) {
  const rows = new Uint8Array(b), cols = new Uint8Array(c);
  for (const p of cells) { rows[gy(p)]++; cols[gz(p)]++; }
  const dirIds = [];
  for (let i = 0; i < cells.length; i++)
    for (let j = i + 1; j < cells.length; j++)
      dirIds.push(dirId(gy(cells[i]), gz(cells[i]), gy(cells[j]), gz(cells[j])));
  return { cells, rows, cols, dirIds };
}
const subsBySize = { 1: [], 2: [], 3: [] };
const repsBySize = { 1: [], 2: [], 3: [] };
(function buildCandidates() {
  const d2 = (p, f) => { // f: 0 id, 1 yflip, 2 zflip, 3 yzflip
    let y = gy(p), z = gz(p);
    if (f & 1) y = b - 1 - y;
    if (f & 2) z = c - 1 - z;
    return y * c + z;
  };
  const isRep = (cells) => {
    const key = cells.join(',');
    for (let f = 1; f < 4; f++) {
      const img = cells.map(p => d2(p, f)).sort((x, y) => x - y).join(',');
      if (img < key) return false;
    }
    return true;
  };
  for (const s of [1, 2, 3]) {
    const rec = (start, acc) => {
      if (acc.length === s) {
        if (s === 3 && collin3s(acc[0], acc[1], acc[2])) return;
        const sorted = acc.slice().sort((x, y) => x - y);
        const cand = mkCand(sorted);
        subsBySize[s].push(cand);
        if (isRep(sorted)) repsBySize[s].push(cand);
        return;
      }
      for (let p = start; p < SL; p++) { acc.push(p); rec(p + 1, acc); acc.pop(); }
    };
    rec(0, []);
  }
})();

// ---------- orbit sizes for slice-0 reps (count identity checks) ----------
const repOrbitSize = { 1: [], 2: [], 3: [] };
(function () {
  const d2 = (p, f) => {
    let y = gy(p), z = gz(p);
    if (f & 1) y = b - 1 - y;
    if (f & 2) z = c - 1 - z;
    return y * c + z;
  };
  for (const s of [1, 2, 3]) {
    for (const cand of repsBySize[s]) {
      const keys = new Set();
      for (let f = 0; f < 4; f++)
        keys.add(cand.cells.map(p => d2(p, f)).sort((x, y) => x - y).join(','));
      repOrbitSize[s].push(keys.size);
    }
  }
})();

// ---------- patterns: ordered compositions of T into a parts <= 3, dedup by reversal ----------
const patterns = [];
(function genPatterns() {
  const raw = [];
  const rec = (i, rem, acc) => {
    if (i === a) { if (rem === 0) raw.push(acc.slice()); return; }
    for (let v = Math.min(3, rem); v >= 0; v--) { acc.push(v); rec(i + 1, rem - v, acc); acc.pop(); }
  };
  rec(0, T, []);
  const seen = new Set();
  for (const p of raw) {
    const key = p.join(','), rkey = p.slice().reverse().join(',');
    if (seen.has(rkey)) continue;
    seen.add(key);
    patterns.push(p);
  }
  if (PAT_FILTER) {
    const want = PAT_FILTER.split(',').map(Number).join(',');
    for (let i = patterns.length - 1; i >= 0; i--)
      if (patterns[i].join(',') !== want) patterns.splice(i, 1);
  }
})();

// ---------- packages ----------
const pkgForb = []; const pkgColCnt = []; const pkgDirSet = []; const pkgXP = []; const pkgRowSum = []; const pkgColSum = [];
for (let k = 0; k <= a; k++) {
  pkgForb[k] = new Uint8Array(SL);
  pkgColCnt[k] = new Uint8Array(SL);
  pkgDirSet[k] = new Set();
  pkgXP[k] = [];
  pkgRowSum[k] = new Uint8Array(b);
  pkgColSum[k] = new Uint8Array(c);
}
function buildPackage(k, chosen) {
  const forb = pkgForb[k]; forb.fill(0);
  const colCnt = pkgColCnt[k]; colCnt.fill(0);
  const dirSet = pkgDirSet[k]; dirSet.clear();
  const xp = pkgXP[k]; xp.length = 0;
  const rowSum = pkgRowSum[k]; rowSum.fill(0);
  const colSum = pkgColSum[k]; colSum.fill(0);
  const st = [];
  for (let i = 0; i < k; i++) for (const p of chosen[i].cells) st.push([i, gy(p), gz(p)]);
  const n = st.length;
  for (const [x, y, z] of st) { colCnt[y * c + z]++; rowSum[y]++; colSum[z]++; }
  for (let i = 0; i < k; i++) {
    const cs = chosen[i].cells;
    for (let u = 0; u < cs.length; u++) for (let v = u + 1; v < cs.length; v++)
      dirSet.add(dirId(gy(cs[u]), gz(cs[u]), gy(cs[v]), gz(cs[v])));
  }
  for (let i = 0; i < n; i++) {
    for (let j = i + 1; j < n; j++) {
      if (st[i][0] === st[j][0]) continue;
      xp.push(st[i][0], st[i][1], st[i][2], st[j][0], st[j][1], st[j][2]);
      const x1 = st[i][0], y1 = st[i][1], z1 = st[i][2];
      const dx = st[j][0] - x1, dy = st[j][1] - y1, dz = st[j][2] - z1;
      const num = k - x1;
      const t1 = num * dy, t2 = num * dz;
      if (t1 % dx === 0 && t2 % dx === 0) {
        const y = y1 + t1 / dx, z = z1 + t2 / dx;
        if (y >= 0 && y < b && z >= 0 && z < c) forb[y * c + z] = 1;
      }
    }
  }
  for (let i = 0; i < n; i++) for (let j = i + 1; j < n; j++) for (let l = j + 1; l < n; l++) {
    if (st[i][0] === st[j][0] && st[j][0] === st[l][0]) continue;
    const ux = st[i][0], uy = st[i][1], uz = st[i][2];
    const v1x = st[j][0] - ux, v1y = st[j][1] - uy, v1z = st[j][2] - uz;
    const v2x = st[l][0] - ux, v2y = st[l][1] - uy, v2z = st[l][2] - uz;
    const nx = v1y * v2z - v1z * v2y, ny = v1z * v2x - v1x * v2z, nz = v1x * v2y - v1y * v2x;
    if (nx === 0 && ny === 0 && nz === 0) continue;
    if (ny === 0 && nz === 0) continue; // plane x=const: only same-slice triples (skipped)
    const D = nx * (ux - k) + ny * uy + nz * uz; // ny*Y + nz*Z = D at x=k
    if (nz === 0) {
      if (D % ny === 0) { const y = D / ny; if (y >= 0 && y < b) for (let z = 0; z < c; z++) forb[y * c + z] = 1; }
    } else {
      for (let y = 0; y < b; y++) {
        const rem = D - ny * y;
        if (rem % nz === 0) { const z = rem / nz; if (z >= 0 && z < c) forb[y * c + z] = 1; }
      }
    }
  }
}

// ---------- witness verification (independent full scan) ----------
function verifyFull(w) {
  const n = w.length;
  for (let i = 0; i < n; i++) for (let j = i + 1; j < n; j++) for (let l = j + 1; l < n; l++) {
    const ux = w[i][0], uy = w[i][1], uz = w[i][2];
    const v1x = w[j][0] - ux, v1y = w[j][1] - uy, v1z = w[j][2] - uz;
    const v2x = w[l][0] - ux, v2y = w[l][1] - uy, v2z = w[l][2] - uz;
    const cx = v1y * v2z - v1z * v2y, cy = v1z * v2x - v1x * v2z, cz = v1x * v2y - v1y * v2x;
    if (cx === 0 && cy === 0 && cz === 0) return 'COLLINEAR';
    for (let m = l + 1; m < n; m++) {
      const wx = w[m][0] - ux, wy = w[m][1] - uy, wz = w[m][2] - uz;
      if (cx * wx + cy * wy + cz * wz === 0) return 'COPLANAR';
    }
  }
  return 'OK';
}

// ---------- exhaustive +1 extension test (enum mode, EXT=1) ----------
function extAlive(w) {
  const perSlice = new Array(a).fill(0);
  const inW = new Set(w.map(p => p.join(',')));
  for (const p of w) perSlice[p[0]]++;
  const n = w.length;
  const v = w.map(p => [p[0] - w[0][0], p[1] - w[0][1], p[2] - w[0][2]]);
  for (let x = 0; x < a; x++) {
    if (perSlice[x] >= 3) continue; // 4th in-slice stone is coplanar with the 3 in-slice stones
    for (let y = 0; y < b; y++) for (let z = 0; z < c; z++) {
      if (inW.has(x + ',' + y + ',' + z)) continue;
      const px = x - w[0][0], py = y - w[0][1], pz = z - w[0][2];
      let ok = true;
      for (let i = 1; i < n && ok; i++) {
        const ax = v[i][0], ay = v[i][1], az = v[i][2];
        if ((py * az - pz * ay) === 0 && (pz * ax - px * az) === 0 && (px * ay - py * ax) === 0) { ok = false; break; }
        for (let j = i + 1; j < n && ok; j++) {
          const bx = v[j][0], by = v[j][1], bz = v[j][2];
          const dx = px - ax, dy = py - ay, dz = pz - az;
          const ex = bx - ax, ey = by - ay, ez = bz - az;
          if ((dy * ez - dz * ey) === 0 && (dz * ex - dx * ez) === 0 && (dx * ey - dy * ex) === 0) ok = false;
        }
      }
      if (!ok) continue;
      for (let i = 1; i < n && ok; i++) {
        const ax = v[i][0], ay = v[i][1], az = v[i][2];
        for (let j = i + 1; j < n && ok; j++) {
          const bx = v[j][0], by = v[j][1], bz = v[j][2];
          const n1x = ay * bz - az * by, n1y = az * bx - ax * bz, n1z = ax * by - ay * bx;
          if ((n1x !== 0 || n1y !== 0 || n1z !== 0) && n1x * px + n1y * py + n1z * pz === 0) { ok = false; break; }
          for (let k2 = j + 1; k2 < n && ok; k2++) {
            const cx2 = v[k2][0], cy2 = v[k2][1], cz2 = v[k2][2];
            const e1x = bx - ax, e1y = by - ay, e1z = bz - az;
            const e2x = cx2 - ax, e2y = cy2 - ay, e2z = cz2 - az;
            const n2x = e1y * e2z - e1z * e2y, n2y = e1z * e2x - e1x * e2z, n2z = e1x * e2y - e1y * e2x;
            if (n2x === 0 && n2y === 0 && n2z === 0) continue;
            if (n2x * (px - ax) + n2y * (py - ay) + n2z * (pz - az) === 0) ok = false;
          }
        }
      }
      if (ok) return [x, y, z];
    }
  }
  return null;
}

// ---------- DFS ----------
let nodes = 0, candTests = 0;
let witness = null;
let enumCount = 0;
let curS0 = S0LO;
let s0wits = (mode === 'enum') ? {} : null;
function mulberry32(s) {
  return function () {
    s |= 0; s = (s + 0x6D2B79F5) | 0;
    let t = Math.imul(s ^ (s >>> 15), 1 | s);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}
let rng = mulberry32(SEED);
let shuffledIdx = {};
function shuffled(list) {
  const idx = list.map((_, i) => i);
  for (let i = idx.length - 1; i > 0; i--) { const j = Math.floor(rng() * (i + 1)); const t2 = idx[i]; idx[i] = idx[j]; idx[j] = t2; }
  return idx;
}
function timedOut() { return WALL_MS > 0 && (nodes & 1023) === 0 && Date.now() - t0 > WALL_MS; }

function dfs(k, chosen, pattern) {
  if (witness) return;
  if (timedOut()) return;
  if (mode === 'search' && nodes > NODE_CAP) return;
  if (k === a) {
    if (mode === 'enum') {
      const w = [];
      for (let i = 0; i < a; i++) for (const p of chosen[i].cells) w.push([i, gy(p), gz(p)]);
      enumCount++;
      if (s0wits) s0wits[curS0] = (s0wits[curS0] || 0) + 1;
      if (process.env.DUMPW === '1') console.log('W ' + JSON.stringify(chosen.map(sl => sl.cells)));
      if (EXT) {
        const ext = extAlive(w);
        if (ext) {
          witness = w.concat([ext]);
          witness.sort((p, q) => (p[0] - q[0]) || (p[1] - q[1]) || (p[2] - q[2]));
          return;
        }
      }
      if ((enumCount & 255) === 0) console.error('enum: witnesses=' + enumCount + ' nodes=' + nodes + ' s0done=' + curS0 + ' wall=' + (Date.now() - t0) + 'ms');
      return;
    }
    witness = [];
    for (let i = 0; i < a; i++) for (const p of chosen[i].cells) witness.push([i, gy(p), gz(p)]);
    return;
  }
  nodes++;
  const sz = pattern[k];
  if (sz === 0) { dfs(k + 1, [...chosen, { cells: [], rows: new Uint8Array(b), cols: new Uint8Array(c), dirIds: [] }], pattern); return; }
  buildPackage(k, chosen);
  const cands = (k === 0 ? (NOREP ? subsBySize[sz] : repsBySize[sz]) : subsBySize[sz]);
  const order = (mode === 'search') ? (shuffledIdx[sz * 8 + (k === 0 ? 0 : 1)] || (shuffledIdx[sz * 8 + (k === 0 ? 0 : 1)] = shuffled(cands))) : null;
  const rowSum = pkgRowSum[k], colSum = pkgColSum[k], colCnt = pkgColCnt[k];
  const dirSet = pkgDirSet[k], forb = pkgForb[k], xp = pkgXP[k];
  const nxp = xp.length / 6;
  const remaining = pattern.slice(k).reduce((s2, v) => s2 + v, 0);
  let rowCap = 0, colCap = 0;
  for (let y = 0; y < b; y++) rowCap += 3 - rowSum[y];
  for (let z = 0; z < c; z++) colCap += 3 - colSum[z];
  if (rowCap < remaining || colCap < remaining) return;
  const oiLo = (k === 0) ? S0LO : 0;
  const oiHi = (k === 0) ? Math.min(S0HI, cands.length) : (order ? order.length : cands.length);
  for (let oi = oiLo; oi < oiHi; oi++) {
    if (k === 0) curS0 = oi;
    const s = cands[order ? order[oi] : oi];
    candTests++;
    let ok = true;
    for (const p of s.cells) { if (colCnt[p] >= 2 || forb[p]) { ok = false; break; } }
    if (!ok) continue;
    for (let y = 0; y < b; y++) if (rowSum[y] + s.rows[y] > 3) { ok = false; break; }
    if (!ok) continue;
    for (let z = 0; z < c; z++) if (colSum[z] + s.cols[z] > 3) { ok = false; break; }
    if (!ok) continue;
    for (const d of s.dirIds) if (dirSet.has(d)) { ok = false; break; }
    if (!ok) continue;
    if (s.cells.length >= 2 && nxp > 0) {
      const kx = k;
      for (let i2 = 0; i2 < s.cells.length && ok; i2++) {
        const py = gy(s.cells[i2]), pz = gz(s.cells[i2]);
        for (let j2 = i2 + 1; j2 < s.cells.length && ok; j2++) {
          const qy = gy(s.cells[j2]), qz = gz(s.cells[j2]);
          for (let pi = 0; pi < nxp && ok; pi++) {
            const o = pi * 6;
            const ux = xp[o], uy = xp[o + 1], uz = xp[o + 2];
            const vx = xp[o + 3], vy = xp[o + 4], vz = xp[o + 5];
            const v1x = vx - ux, v1y = vy - uy, v1z = vz - uz;
            const v2x = kx - ux, v2y = py - uy, v2z = pz - uz;
            const nx = v1y * v2z - v1z * v2y, ny = v1z * v2x - v1x * v2z, nz = v1x * v2y - v1y * v2x;
            if (nx === 0 && ny === 0 && nz === 0) { ok = false; break; }
            if (nx * (kx - ux) + ny * (qy - uy) + nz * (qz - uz) === 0) ok = false;
          }
        }
      }
      if (!ok) continue;
    }
    dfs(k + 1, [...chosen, s], pattern);
    if (witness) return;
  }
}

// ---------- xval: filter <=> geometry cross-validation ----------
function candOK(k, chosen, s) {
  const rowSum = pkgRowSum[k], colSum = pkgColSum[k], colCnt = pkgColCnt[k];
  const dirSet = pkgDirSet[k], forb = pkgForb[k], xp = pkgXP[k];
  const nxp = xp.length / 6;
  for (const p of s.cells) { if (colCnt[p] >= 2 || forb[p]) return false; }
  for (let y = 0; y < b; y++) if (rowSum[y] + s.rows[y] > 3) return false;
  for (let z = 0; z < c; z++) if (colSum[z] + s.cols[z] > 3) return false;
  for (const d of s.dirIds) if (dirSet.has(d)) return false;
  if (s.cells.length >= 2 && nxp > 0) {
    const kx = k;
    for (let i2 = 0; i2 < s.cells.length; i2++) {
      const py = gy(s.cells[i2]), pz = gz(s.cells[i2]);
      for (let j2 = i2 + 1; j2 < s.cells.length; j2++) {
        const qy = gy(s.cells[j2]), qz = gz(s.cells[j2]);
        for (let pi = 0; pi < nxp; pi++) {
          const o = pi * 6;
          const ux = xp[o], uy = xp[o + 1], uz = xp[o + 2];
          const vx = xp[o + 3], vy = xp[o + 4], vz = xp[o + 5];
          const v1x = vx - ux, v1y = vy - uy, v1z = vz - uz;
          const v2x = kx - ux, v2y = py - uy, v2z = pz - uz;
          const nx = v1y * v2z - v1z * v2y, ny = v1z * v2x - v1x * v2z, nz = v1x * v2y - v1y * v2x;
          if (nx === 0 && ny === 0 && nz === 0) return false;
          if (nx * (kx - ux) + ny * (qy - uy) + nz * (qz - uz) === 0) return false;
        }
      }
    }
  }
  return true;
}
function flatten3d(chosen) {
  const w = [];
  for (let i = 0; i < chosen.length; i++) for (const p of chosen[i].cells) w.push([i, gy(p), gz(p)]);
  return w;
}
function xvalRun(trials) {
  rng = mulberry32(SEED);
  let tested = 0, mismatch = 0, accepted = 0;
  for (let t = 0; t < trials; t++) {
    const chosen = [];
    let dead = false;
    for (let k = 0; k < a && !dead; k++) {
      buildPackage(k, chosen);
      const sz = 1 + Math.floor(rng() * 3);
      const cands = (k === 0 ? repsBySize[sz] : subsBySize[sz]);
      if (!cands.length) { dead = true; break; }
      for (let u = 0; u < 8; u++) {
        const s = cands[Math.floor(rng() * cands.length)];
        const verdict = candOK(k, chosen, s);
        const union = flatten3d(chosen).concat(s.cells.map(p => [k, gy(p), gz(p)]));
        const geo = verifyFull(union) === 'OK';
        tested++;
        if (verdict) accepted++;
        if (verdict !== geo) {
          mismatch++;
          console.error('MISMATCH k=' + k + ' verdict=' + verdict + ' geo=' + geo +
            ' chosen=' + JSON.stringify(chosen.map(sl => sl.cells)) + ' cand=' + JSON.stringify(s.cells));
          if (mismatch > 5) return { tested, mismatch, accepted };
        }
      }
      let advanced = false;
      for (let tries = 0; tries < 40 && !advanced; tries++) {
        const s = cands[Math.floor(rng() * cands.length)];
        if (candOK(k, chosen, s)) { chosen.push(s); advanced = true; }
      }
      if (!advanced) dead = true;
    }
  }
  return { tested, mismatch, accepted };
}

// ---------- run ----------
const out = { a, b, c, T, mode, patterns: patterns.length, subs3: subsBySize[3].length, reps3: repsBySize[3].length, s0lo: S0LO, s0hi: Math.min(S0HI, repsBySize[3].length) };
if (mode === 'xval') {
  const trials = parseInt(process.argv[8] || '1000');
  const res = xvalRun(trials);
  console.log(JSON.stringify({ a, b, c, mode: 'xval', seed: SEED, trials, ...res, wall_ms: Date.now() - t0 }));
} else {
  let restarts = 0;
  for (const pat of patterns) {
    if (mode === 'search') {
      let seed = SEED;
      while (!witness) {
        rng = mulberry32(seed);
        shuffledIdx = {};
        nodes = 0;
        restarts++;
        dfs(0, [], pat);
        if (witness) break;
        if (WALL_MS > 0 && Date.now() - t0 > WALL_MS) break;
        if (nodes > NODE_CAP) { seed = (seed * 1103515245 + 12345) & 0x7fffffff; } else break;
        if (restarts > 500) break;
      }
      if (witness) { out.pattern = pat; break; }
    } else {
      nodes = 0;
      curS0 = S0LO;
      const pt0 = Date.now();
      dfs(0, [], pat);
      const wallStop = WALL_MS > 0 && Date.now() - t0 > WALL_MS;
      let weighted = 0;
      const sz0 = pat[0];
      if (s0wits) for (const key of Object.keys(s0wits)) weighted += s0wits[key] * (repOrbitSize[sz0][key] || 1);
      console.error('pattern', JSON.stringify(pat), (wallStop ? 'WALL-STOP s0done=' + curS0 : 'done'),
        'witnesses=' + enumCount, 'nodes=' + nodes, 'candTests=' + candTests, 'wall=' + (Date.now() - pt0) + 'ms');
      out['result_' + pat.join('.')] = { witnesses: enumCount, weighted, nodes, s0done: wallStop ? curS0 : Math.min(S0HI, repsBySize[3].length), wallStopped: wallStop, s0wits };
      enumCount = 0;
      s0wits = {};
      if (witness) break;
      if (wallStop) break;
    }
  }
  out.found = !!witness;
  out.nodes = nodes; out.candTests = candTests; out.restarts = restarts;
  if (witness) {
    out.witness = witness;
    out.verify = verifyFull(witness);
    witness.sort((p, q) => (p[0] - q[0]) || (p[1] - q[1]) || (p[2] - q[2]));
  }
  out.wall_ms = Date.now() - t0;
  console.log(JSON.stringify(out));
}