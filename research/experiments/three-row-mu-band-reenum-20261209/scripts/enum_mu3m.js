// enum_mu3m.js — 3×m board, q-point version (forbidden: q stones on a common
// circle or line). Deterministic complete enumeration of all safe
// configurations with size <= cap, with maximal-safe detection at leaves.
// Board: (x,y) = (column 0..m-1, row 0..2). Cell id = x*3 + y.
// Only horizontal rows can carry >= q points (any other line meets the three
// rows in <= 3 points), so line constraints reduce to row caps (q-1).
// Circles: complete catalog of circles meeting the board in >= q points
// (every such circle is found from any 3 non-collinear board points on it;
// a circle attacking an empty cell carries q-1 stones + that cell, hence
// >= q board points, so the catalog is complete for safety AND maximality).
// Maximality is tracked incrementally (per-cell attackCount from active
// sources: full rows and circles holding q-1 stones; unattackedEmpty counter;
// O(1) leaf test). Hope pruning: an empty unattacked cell in a fixed column
// whose row cannot reach q-1 stones in remaining columns and through which
// no catalog circle can reach q-1 stones kills the branch (admissible:
// counts never decrease down a DFS path).
// Usage: node enum_mu3m.js <q> <m> <cap> [--collect]
'use strict';

function popcount(x) { let n = 0; while (x) { n += x & 1; x >>= 1; } return n; }
function gcd(a, b) { a = Math.abs(a); b = Math.abs(b); while (b) { const t = a % b; a = b; b = t; } return a; }

function run(q, m, cap, collect) {
  const N = 3 * m;
  const X = (id) => Math.floor(id / 3);
  const Y = (id) => id % 3;
  const pts = [];
  for (let x = 0; x < m; x++) for (let y = 0; y < 3; y++) pts.push(x * 3 + y);

  function circleKey(a, b, c) {
    const x1 = X(a), y1 = Y(a), x2 = X(b), y2 = Y(b), x3 = X(c), y3 = Y(c);
    const det = (x2 - x1) * (y3 - y1) - (x3 - x1) * (y2 - y1);
    if (det === 0) return null;
    const A11 = x2 - x1, A12 = y2 - y1, B1 = -((x2 * x2 - x1 * x1) + (y2 * y2 - y1 * y1));
    const A21 = x3 - x1, A22 = y3 - y1, B2 = -((x3 * x3 - x1 * x1) + (y3 * y3 - y1 * y1));
    const d = A11 * A22 - A12 * A21;
    const Dn = B1 * A22 - A12 * B2, En = A11 * B2 - B1 * A21;
    const Fn = -((x1 * x1 + y1 * y1) * d + Dn * x1 + En * y1);
    let g = gcd(gcd(Math.abs(Dn), Math.abs(En)), gcd(Math.abs(Fn), Math.abs(d)));
    if (g === 0) g = 1;
    let Dn2 = Dn / g, En2 = En / g, Fn2 = Fn / g, d2 = d / g;
    if (d2 < 0) { Dn2 = -Dn2; En2 = -En2; Fn2 = -Fn2; d2 = -d2; }
    return Dn2 + ',' + En2 + ',' + Fn2 + ',' + d2;
  }

  const keys = new Set();
  for (let i = 0; i < pts.length; i++)
    for (let j = i + 1; j < pts.length; j++)
      for (let k = j + 1; k < pts.length; k++) {
        const key = circleKey(pts[i], pts[j], pts[k]);
        if (key !== null) keys.add(key);
      }
  const catalog = [];
  for (const key of keys) {
    const [Dn, En, Fn, d] = key.split(',').map(Number);
    const on = [];
    for (const p of pts) {
      const x = X(p), y = Y(p);
      if ((x * x + y * y) * d + Dn * x + En * y + Fn === 0) on.push(p);
    }
    if (on.length >= q) catalog.push(on);
  }

  // per-column, per-mask incidence: flat [ci, add, ci, add, ...] arrays
  const colMaskInc = []; // colMaskInc[c][mask] = Int32Array of pairs
  for (let c = 0; c < m; c++) {
    const perMask = [];
    for (let mask = 0; mask < 8; mask++) {
      const lst = [];
      for (let ci = 0; ci < catalog.length; ci++) {
        let cm = 0;
        for (const p of catalog[ci]) if (Math.floor(p / 3) === c) cm |= 1 << (p % 3);
        const inter = cm & mask;
        if (inter) lst.push(ci, popcount(inter));
      }
      perMask.push(Int32Array.from(lst));
    }
    colMaskInc.push(perMask);
  }
  // circles through each cell + suffix potential (hope pruning)
  const cellCircles = Array.from({ length: N }, () => []);
  for (let ci = 0; ci < catalog.length; ci++)
    for (const p of catalog[ci]) cellCircles[p].push(ci);
  const sufPts = [];
  for (let ci = 0; ci < catalog.length; ci++) {
    const s = new Int32Array(m + 1);
    let cnt = 0;
    for (let c = m - 1; c >= 0; c--) {
      let addc = 0;
      for (const p of catalog[ci]) if (Math.floor(p / 3) === c) addc++;
      cnt += addc;
      s[c] = cnt;
    }
    s[m] = 0;
    sufPts.push(s);
  }

  const rowCount = [0, 0, 0];
  const circCnt = new Int32Array(catalog.length);
  const attackCount = new Int32Array(N);
  let unattackedEmpty = N;
  const occupied = new Uint8Array(N);
  const rowCap = q - 1;

  function circleActivate(ci) {
    for (const z of catalog[ci]) {
      if (attackCount[z] === 0 && !occupied[z]) unattackedEmpty--;
      attackCount[z]++;
    }
  }
  function circleDeactivate(ci) {
    for (const z of catalog[ci]) {
      attackCount[z]--;
      if (attackCount[z] === 0 && !occupied[z]) unattackedEmpty++;
    }
  }
  function rowActivate(r) {
    for (let c = 0; c < m; c++) {
      const z = c * 3 + r;
      if (attackCount[z] === 0 && !occupied[z]) unattackedEmpty--;
      attackCount[z]++;
    }
  }
  function rowDeactivate(r) {
    for (let c = 0; c < m; c++) {
      const z = c * 3 + r;
      attackCount[z]--;
      if (attackCount[z] === 0 && !occupied[z]) unattackedEmpty++;
    }
  }

  const place = new Int32Array(m).fill(0);
  const hist = new Map();
  const maximal = [];
  let nodes = 0;
  const tB = [], aB = [], kB = [];
  let incMax = 0;
  for (let c = 0; c < m; c++) for (let mask = 0; mask < 8; mask++) incMax = Math.max(incMax, colMaskInc[c][mask].length >> 1);
  for (let c = 0; c < m; c++) { tB.push(new Int32Array(incMax + 3)); aB.push(new Int32Array(incMax + 3)); kB.push(new Int32Array(incMax + 3)); }

  function hopePrune(c) {
    for (let cc = 0; cc < c; cc++) {
      const empty = 7 ^ place[cc];
      if (empty === 0) continue;
      for (let r = 0; r < 3; r++) {
        if (!(empty & (1 << r))) continue;
        const z = cc * 3 + r;
        if (attackCount[z] > 0) continue;
        if (rowCount[r] + (m - c) >= rowCap) continue;
        let hope = false;
        const ccs = cellCircles[z];
        for (let t = 0; t < ccs.length; t++) {
          const ci = ccs[t];
          if (circCnt[ci] + sufPts[ci][c] >= rowCap) { hope = true; break; }
        }
        if (!hope) return true;
      }
    }
    return false;
  }

  function dfs(c, total) {
    nodes++;
    if (c > 0 && hopePrune(c)) return;
    if (c === m) {
      hist.set(total, (hist.get(total) || 0) + 1);
      if (unattackedEmpty === 0) maximal.push({ size: total, cols: Array.from(place) });
      return;
    }
    const tb = tB[c], ab = aB[c], kb = kB[c];
    for (let mask = 0; mask < 8; mask++) {
      const pc = popcount(mask);
      if (total + pc > cap) continue;
      let ok = true;
      for (let r = 0; r < 3; r++) if ((mask & (1 << r)) && rowCount[r] + 1 > rowCap) { ok = false; break; }
      if (!ok) continue;
      const inc = colMaskInc[c][mask];
      let ntouched = 0, bad = false;
      for (let t = 0; t < inc.length; t += 2) {
        const ci = inc[t];
        const add = inc[t + 1];
        const old = circCnt[ci];
        const nv = old + add;
        if (nv >= q) { bad = true; break; }
        circCnt[ci] = nv;
        tb[ntouched] = ci; ab[ntouched] = add; kb[ntouched] = 0;
        if (old < rowCap && nv === rowCap) { circleActivate(ci); kb[ntouched] = 2; }
        ntouched++;
      }
      if (!bad) {
        for (let r = 0; r < 3; r++) if (mask & (1 << r)) {
          const z = c * 3 + r;
          const old = rowCount[r];
          rowCount[r] = old + 1;
          if (old === rowCap - 1) { rowActivate(r); tb[ntouched] = r; ab[ntouched] = 0; kb[ntouched] = 3; ntouched++; }
          if (attackCount[z] === 0 && !occupied[z]) unattackedEmpty--;
          occupied[z] = 1;
        }
        place[c] = mask;
        dfs(c + 1, total + pc);
        for (let r = 0; r < 3; r++) if (mask & (1 << r)) {
          const z = c * 3 + r;
          occupied[z] = 0;
          if (attackCount[z] === 0) unattackedEmpty++;
          const old = rowCount[r];
          rowCount[r] = old - 1;
          if (old === rowCap) rowDeactivate(r);
        }
      }
      for (let t = ntouched - 1; t >= 0; t--) {
        if (kb[t] === 2) { circleDeactivate(tb[t]); circCnt[tb[t]] -= ab[t]; }
        else circCnt[tb[t]] -= ab[t];
      }
    }
  }

  dfs(0, 0);
  const maximalSizes = {};
  for (const w of maximal) maximalSizes[w.size] = (maximalSizes[w.size] || 0) + 1;
  const result = {
    q, m, cap, circles: catalog.length, nodes,
    hist: Object.fromEntries([...hist.entries()].sort((a, b) => a[0] - b[0])),
    maximalCount: maximal.length, maximalSizes,
  };
  if (collect && maximal.length > 0) {
    const minSize = Math.min(...maximal.map((w) => w.size));
    result.mu = minSize;
    result.minWitnesses = maximal.filter((w) => w.size === minSize)
      .map((w) => w.cols.map((mask) => {
        const rows = [];
        for (let r = 0; r < 3; r++) if (mask & (1 << r)) rows.push(r);
        return rows;
      }));
  }
  return result;
}

const q = parseInt(process.argv[2], 10);
const m = parseInt(process.argv[3], 10);
const cap = parseInt(process.argv[4], 10);
const collect = process.argv.includes('--collect');
const t0 = Date.now();
const result = run(q, m, cap, collect);
result.wallMs = Date.now() - t0;
console.log(JSON.stringify(result));
