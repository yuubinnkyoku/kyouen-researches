// q48_q6_exclusion.js — faithful Node.js port of
// research/experiments/fixed-width/scripts/q48_q6_exclusion.cpp (yuubinnkyoku/kyouen-researches).
// Exact necessary-condition search for deficient maximal q=6 positions on 4 x m.
// Every target-row subset of size <= 4 is checked, up to horizontal reflection.
// A state cap produces UNKNOWN, never an exclusion claim.
// Masks are BigInt (4*m <= 68*4 = 272 bits as in the original bitset<272>).
//
// Usage: node q48_q6_exclusion.js <lo> <hi> [cap]     (cap default 1000000)
// Exit status is reported in the final JSON line ("summary").

'use strict';

// ---------- globals ----------
let m = 0, target = 0, cap = 0n;
let nodes = 0n, totalNodes = 0n, demandPrunes = 0n;
let aborted = false;
let found = 0n; // BigInt mask
let rowMasks = [0n, 0n, 0n, 0n];
/** @type {{mask: bigint, points: number[]}[]} */
let circles = [];
/** @type {{option: {mask: bigint, points: number[]}, absentPartner: number}[][]} */
let baseOptions = [];
/** @type {{mask: bigint, points: number[]}[][][] } pairOptions[x][y] */
let pairOptions = [];
/** @type {number[][]} */
let incident = [];
/** @type {number[]} */
let circleCounts = [];
/** @type {number[]} */
let rowCounts = [0, 0, 0, 0];
/** @type {number[]} */
let checked = [];
let stamp = 0;
/** @type {Set<bigint>} */
let failedSet = new Set();
/** @type {{mask: bigint, points: number[]}[][]} choices (per empty cell) */
let choices = [];

// ---------- popcount for BigInt ----------
const POP = new Uint8Array(1 << 16);
for (let i = 1; i < (1 << 16); i++) POP[i] = POP[i >> 1] + (i & 1);
function popcount(x) {
  let c = 0;
  while (x !== 0n) {
    c += POP[Number(x & 0xffffn)];
    x >>= 16n;
  }
  return c;
}

// ---------- safe ----------
function safe(s) {
  for (const row of rowMasks) if (popcount(s & row) > 5) return false;
  for (const c of circles) if (popcount(s & c.mask) > 5) return false;
  return true;
}

function updateCounts(points, sign) {
  for (const p of points) {
    rowCounts[(p / m) | 0] += sign;
    for (const id of incident[p]) circleCounts[id] += sign;
  }
}

function extend(s, option) {
  const mask = s | option.mask;
  const added = [];
  const delta = [0, 0, 0, 0];
  for (const p of option.points) {
    if (((s >> BigInt(p)) & 1n) === 0n) {
      added.push(p);
      delta[(p / m) | 0]++;
    }
  }
  for (let y = 0; y < 4; y++) if (rowCounts[y] + delta[y] > 5) return null;
  stamp++;
  for (const p of added) {
    for (const id of incident[p]) {
      if (checked[id] !== stamp) {
        checked[id] = stamp;
        let extra = 0;
        for (const v of added) if (((circles[id].mask >> BigInt(v)) & 1n) === 1n) extra++;
        if (circleCounts[id] + extra > 5) return null;
      }
    }
  }
  return { mask, added };
}

function visit(s) {
  if (failedSet.has(s)) return false;
  if (++nodes > cap) { aborted = true; return false; }
  let best = null, pending = false;
  for (const opts of choices) {
    let covered = false;
    for (const o of opts) if ((s & o.mask) === o.mask) { covered = true; break; }
    if (covered) continue;
    const next = [];
    const seen = new Set();
    for (const o of opts) {
      const z = extend(s, o);
      if (z !== null) {
        if (!seen.has(z.mask)) { seen.add(z.mask); next.push(z); }
      }
    }
    if (next.length === 0) { failedSet.add(s); return false; }
    if (!pending || next.length < best.length) { best = next; pending = true; }
    if (best.length === 1) break;
  }
  if (!pending) { found = s; return true; }
  for (const z of best) {
    updateCounts(z.added, 1);
    const win = visit(z.mask);
    updateCounts(z.added, -1);
    if (win) return true;
    if (aborted) return false;
  }
  failedSet.add(s);
  return false;
}

// ---------- circle generation (same-sum pair enumeration, exact integer) ----------
function gcd2(a, b) { a = Math.abs(a); b = Math.abs(b); while (b) { const t = a % b; a = b; b = t; } return a; }
function generateCircles(width) {
  const products = Array.from({ length: 2 * width - 1 }, () => []);
  for (let a = 0; a < width; a++) for (let b = a + 1; b < width; b++) products[a + b].push(a * b);
  const keys = new Set();
  const keyStr = (k) => k.join(',');
  for (let i = 0; i < 4; i++) for (let j = i + 1; j < 4; j++) {
    const h = j - i;
    for (let s = 0; s < 2 * width - 1; s++) {
      for (const pa of products[s]) for (const pb of products[s]) {
        const c = pb - pa - h * (i + j);
        const d = h * pa - h * i * i - c * i;
        const key = [h, -s * h, c, d];
        let g = 0;
        for (const v of key) g = gcd2(g, v);
        for (let idx = 0; idx < 4; idx++) key[idx] = Math.trunc(key[idx] / g);
        keys.add(keyStr(key));
      }
    }
  }
  const out = [];
  for (const ks of keys) {
    const [a, b, c, d] = ks.split(',').map(Number);
    let mask = 0n;
    const points = [];
    for (let y = 0; y < 4; y++) {
      const disc = b * b - 4 * a * (a * y * y + c * y + d);
      if (disc < 0) continue;
      let root = Math.floor(Math.sqrt(disc));
      while ((root + 1) * (root + 1) <= disc) root++;
      while (root * root > disc) root--;
      if (root * root !== disc) continue;
      for (const sign of [-1, 1]) {
        const numerator = -b + sign * root;
        if (numerator % (2 * a) !== 0) continue;
        const x = numerator / (2 * a);
        if (x < 0 || x >= width) continue;
        const k = y * width + x;
        if (((mask >> BigInt(k)) & 1n) === 0n) {
          mask |= 1n << BigInt(k);
          points.push(k);
        }
      }
    }
    if (points.length >= 6) out.push({ mask, points });
  }
  return out;
}

// ---------- options ----------
function addSubsets(vs, need, out) {
  const n = vs.length;
  for (let bits = 0; bits < (1 << n); bits++) {
    let pc = 0, t = bits;
    while (t) { pc += t & 1; t >>= 1; }
    if (pc !== need) continue;
    let mask = 0n;
    const points = [];
    for (let i = 0; i < n; i++) if ((bits >> i) & 1) { mask |= 1n << BigInt(vs[i]); points.push(vs[i]); }
    out.push({ mask, points });
  }
}

function prepareOptions() {
  baseOptions = Array.from({ length: m }, () => []);
  pairOptions = Array.from({ length: m }, () => Array.from({ length: m }, () => []));
  for (const c of circles) {
    const inT = [], outT = [];
    for (const k of c.points) (((k / m) | 0) === target ? inT : outT).push(k);
    for (const k of inT) {
      const x = k % m;
      let partner = -1;
      for (const other of inT) if (other !== k) partner = other % m;
      const base = [];
      addSubsets(outT, 5, base);
      for (const option of base) baseOptions[x].push({ option, absentPartner: partner });
      if (partner >= 0) addSubsets(outT, 4, pairOptions[x][partner]);
    }
  }
}

// ---------- subset enumeration ----------
let allSubsets = 0n, representatives = 0n, searched = 0n, unknown = 0n;
let anyFound = false;
// CONTINUE=1: enumerate every target subset (all sizes, both targets) instead of
// stopping at the first witness; collect one witness per feasible A and report the
// minimum-size one. Elimination claims per A remain exact (unknown=0 required).
const CONTINUE = process.env.CONTINUE === '1';
const foundWitnesses = [];

function testSubset(subset) {
  allSubsets++;
  const reflected = [];
  for (let i = subset.length - 1; i >= 0; i--) reflected.push(m - 1 - subset[i]);
  // lexicographic compare subset vs reflected
  let cmp = 0;
  for (let i = 0; i < subset.length; i++) {
    if (subset[i] !== reflected[i]) { cmp = subset[i] < reflected[i] ? -1 : 1; break; }
  }
  if (cmp > 0) return;
  representatives++;
  let occupied = 0n;
  const selected = new Array(m).fill(false);
  for (const x of subset) { occupied |= 1n << BigInt(target * m + x); selected[x] = true; }
  rowCounts = [0, 0, 0, 0];
  circleCounts = new Array(circles.length).fill(0);
  const occupiedPoints = subset.map((x) => target * m + x);
  updateCounts(occupiedPoints, 1);
  choices = [];
  for (let x = 0; x < m; x++) {
    if (selected[x]) continue;
    const options = [];
    for (const o of baseOptions[x]) {
      if (o.absentPartner < 0 || !selected[o.absentPartner]) options.push(o.option);
    }
    for (const y of subset) for (const o of pairOptions[x][y]) options.push(o);
    if (options.length === 0) return;
    choices.push(options);
  }
  choices.sort((a, b) => a.length - b.length); // stable enough: ties keep order (V8 sort is stable)
  searched++;
  failedSet = new Set();
  nodes = 0n;
  aborted = false;
  if (visit(occupied)) {
    anyFound = true;
    // Extend the forced witness to a maximal safe configuration (greedy single pass:
    // safety is monotone under supersets, so cells unsafe when checked stay unsafe).
    for (let k = 0; k < 4 * m; k++) {
      if (((found >> BigInt(k)) & 1n) === 0n) {
        const z = found | (1n << BigInt(k));
        if (safe(z)) found = z;
      }
    }
    const lines = [];
    for (let y = 0; y < 4; y++) {
      const row = [];
      for (let x = 0; x < m; x++) if (((found >> BigInt(y * m + x)) & 1n) === 1n) row.push(x);
      lines.push(row);
    }
    const size = lines.reduce((a, r) => a + r.length, 0);
    foundWitnesses.push({ m, target, subset: subset.slice(), size, rows: lines });
    console.error('WITNESS m=' + m + ' target=' + target + ' size=' + size + ' A=' + subset.join(','));
    for (const row of lines) console.error(row.join(','));
  }
  totalNodes += nodes;
  if (aborted) unknown++;
}

function subsets(next, remaining, subset) {
  if (!CONTINUE && anyFound) return;
  if (remaining === 0) { testSubset(subset); return; }
  for (let x = next; x <= m - remaining; x++) {
    subset.push(x);
    subsets(x + 1, remaining - 1, subset);
    subset.pop();
    if (!CONTINUE && anyFound) return;
  }
}

// ---------- main ----------
function main() {
  const lo = parseInt(process.argv[2], 10) || 16;
  const hi = parseInt(process.argv[3], 10) || lo;
  cap = process.argv[4] ? BigInt(process.argv[4]) : 1000000n;
  if (lo < 6 || hi > 68 || lo > hi || cap === 0n) { console.error('bad args'); process.exit(2); }
  let anyUnknown = false;
  const results = [];
  for (let mm = lo; mm <= hi; mm++) {
    m = mm;
    circles = generateCircles(m);
    rowMasks = [0n, 0n, 0n, 0n];
    incident = Array.from({ length: 4 * m }, () => []);
    circleCounts = new Array(circles.length).fill(0);
    checked = new Array(circles.length).fill(0);
    for (let id = 0; id < circles.length; id++) for (const p of circles[id].points) incident[p].push(id);
    for (let y = 0; y < 4; y++) for (let x = 0; x < m; x++) rowMasks[y] |= 1n << BigInt(y * m + x);
    for (target = 0; target < 2; target++) {
      const t0 = Date.now();
      prepareOptions();
      allSubsets = 0n; representatives = 0n; searched = 0n; unknown = 0n;
      totalNodes = 0n; demandPrunes = 0n; anyFound = false;
      const subset = [];
      for (let size = 0; size <= 4 && !(anyFound && !CONTINUE); size++) subsets(0, size, subset);
      const seconds = (Date.now() - t0) / 1000;
      const line = {
        m, target_row: target, circles: circles.length,
        target_subsets: Number(allSubsets), reflection_representatives: Number(representatives),
        searched_subsets: Number(searched), visited_states: Number(totalNodes),
        disjoint_support_prunes: Number(demandPrunes), unknown_subsets: Number(unknown),
        found_witness: anyFound, seconds
      };
      console.log(JSON.stringify(line));
      results.push(line);
      if (anyFound && !CONTINUE) { console.log(JSON.stringify({ summary: 'found', m, target })); process.exit(3); }
      if (unknown > 0n) anyUnknown = true;
    }
  }
  if (CONTINUE) {
    const best = foundWitnesses.reduce((a, w) => (a === null || w.size < a.size ? w : a), null);
    console.log(JSON.stringify({
      summary: 'continue-mode',
      witnesses: foundWitnesses.length,
      min_size: best ? best.size : null,
      min_witness: best ? { m: best.m, target: best.target, subset: best.subset, rows: best.rows } : null,
      all_sizes: foundWitnesses.map((w) => w.size)
    }));
    process.exit(anyUnknown ? 4 : 0);
  }
  console.log(JSON.stringify({ summary: anyUnknown ? 'unknown' : 'all-eliminated', range: [lo, hi] }));
  process.exit(anyUnknown ? 4 : 0);
}
main();