#!/usr/bin/env node
'use strict';
// ============================================================================
// master_validity_criterion.js
// Kit: e2-master-validity-criterion-20261209
//   - machine core of the K1956 erratum (Pell(10) k=5 pos-image)
//   - verification of the unified master-validity criterion (K1974)
//
// Inputs (sha256-pinned, in this directory):
//   e2_w_census_span16m.log : K1947 big census ORIGINAL bytes
//     (20146 bytes, sha256 ef6249ba..., 668 rows, W=33073696, R=44000000)
//     NOTE: the K1956 kit's copy of this file (88071f03...) differs from the
//     K1947 original by exactly one trailing-newline byte; this kit pins the
//     K1947 original.
//   branches_110.txt        : 110-branch table (K1947), sha256 e9935149...
//
// Sections:
//   S0  input pins, parse (668 census rows, 110 branches)
//   S1  every branch min row satisfies its branch equation; a+c=9b identity
//   S2  every census row matches exactly one branch equation; per-branch
//       counts equal #pts; total 668; every row is a genuine circle (D=0),
//       not excluded, in grid, span recompute
//   S3  unified criterion: 668/668 rows satisfy C | (r+3w)
//       (C = P-Q for pos(P,Q), C = p+q for neg(p,q)); closed-form d2
//       reproduces every row; K1946's two conditions (t integer, parity)
//       hold on every row
//   S4  pos(2,1) complete in-grid classification: Pell(10) k=0..5 exactly
//       (independent |r|<=R sweep), 44 census rows set-equality; k=6..15
//       out of grid but all 80 circles exist (D=0): no master obstruction
//   S5  K1956 erratum core: eps^5 = (12484830, 39480499); printed 12498330
//       fails r^2-10w^2=1; correct k=5 pos-image rows and r-flips ARE census
//       rows; |w|=12484830 -> 8 rows; |w|=12498330 -> 0 rows
//   S6  neg(5,4) trichotomy: complete |w|<=W sweep of w^2-10u^2=9, mod-3
//       classes (S1/S2/family), 76 census rows set-equality, flip
//       dichotomy 36/76, K1944 chain span anchors
//   S7  110-branch criterion table + flip dichotomy + K1946 anchors
//
// Deterministic: no timestamps, fixed iteration order, BigInt arithmetic.
// Run twice; outputs must be byte-identical.
// ============================================================================

const fs = require('fs');
const path = require('path');
const crypto = require('crypto');

const DIR = __dirname;
const CENSUS_FILE = path.join(DIR, 'e2_w_census_span16m.log');
const BRANCH_FILE = path.join(DIR, 'branches_110.txt');
const PIN_CENSUS = 'ef6249ba1dbf8349ff06eaa9295cb0baab75e5ad1a9d6173df26c00702f84b57';
const PIN_BRANCH = 'e9935149076205fe3ac390981f2d36e322cb132bd823133522a23b19808dcbc6';

const W = 33073696;
const R = 44000000;
const SPANBOX = 16536848;

let OUT = [];
function P(s) { OUT.push(s); }
let CHECKS = 0;
function ok(cond, sec, msg) {
  CHECKS++;
  if (!cond) throw new Error('[' + sec + '] FAIL: ' + msg);
}
function sha256(p) {
  return crypto.createHash('sha256').update(fs.readFileSync(p)).digest('hex');
}
function bgcd(a, b) {
  if (a < 0n) a = -a;
  if (b < 0n) b = -b;
  while (b) { const t = a % b; a = b; b = t; }
  return a;
}
function babs(x) { return x < 0n ? -x : x; }
function bisqrt(n) {
  if (n < 2n) return n;
  const bits = BigInt(n.toString(2).length);
  let x = 1n << (bits / 2n + 1n);
  let y = (x + n / x) >> 1n;
  while (y < x) { x = y; y = (x + n / x) >> 1n; }
  return x;
}

// ---------- circle machinery ----------
// points (0,0),(1,d1),(2,d2),(3,r); 3x3 minor determinant of the standard
// concyclicity matrix (collinear also gives 0; excluded rows are collinear
// or degenerate and are asserted away separately)
function circD(d1, d2, r) {
  const a = 1n + d1 * d1;
  const b = 4n + d2 * d2;
  const c = 9n + r * r;
  return a * (2n * r - 3n * d2) - (b * r - d2 * c) + d1 * (3n * b - 2n * c);
}
function excludedRow(d1, d2, r) {
  return (d1 === d2 && r === 0n) || (d2 === 2n * d1 && r === 3n * d1);
}
function spanOf(d1, d2, r) {
  let mx = 0n, mn = 0n;
  for (const v of [d1, d2, r]) { if (v > mx) mx = v; if (v < mn) mn = v; }
  return mx - mn;
}
function rowKey(d1, d2, r) { return d1.toString() + ',' + d2.toString() + ',' + r.toString(); }

// ---------- branch machinery ----------
// branch equation in label form: A w^2 - B r^2 = C
function branchEq(br) {
  if (br.type === 'pos') {
    const p = br.p, q = br.q;
    const A = 9n * p * q + 2n * (p - q) * (p - q);
    const B = p * q;
    const C = -2n * (p - q) * (p - q);
    return { A, B, C };
  }
  const p = br.p, q = br.q;
  const g = bgcd(p - q, p + q);
  const n = (p - q) / g, d = (p + q) / g;
  const A = d * d - 9n * n * n;
  const B = d * d - n * n;
  const C = 8n * d * d;
  return { A, B, C };
}
// unified criterion constant: P-Q [pos] / p+q [neg], positive
function critConst(br) {
  return br.type === 'pos' ? babs(br.p - br.q) : br.p + br.q;
}
// closed-form d2 candidates (both t signs); each {val, ok}
function d2Forms(br, w, r) {
  if (br.type === 'pos') {
    const p = br.p, q = br.q, D = p - q;
    const n1 = p * r + w * (p + 2n * q);
    const n2 = -(q * r + w * (2n * p + q));
    return [{ val: n1 / D, ok: n1 % D === 0n }, { val: n2 / D, ok: n2 % D === 0n }];
  }
  const p = br.p, q = br.q, S = p + q;
  const n1 = q * r + w * (q - 2n * p);
  const n2 = p * r + w * (p - 2n * q);
  return [{ val: n1 / S, ok: n1 % S === 0n }, { val: n2 / S, ok: n2 % S === 0n }];
}
// K1946 L1 t as exact rational num/den (t = s/(r-3w))
function tForm(br, w, r) {
  if (br.type === 'pos') {
    return { num: (r + 3n * w) * (br.p + br.q), den: br.p - br.q };
  }
  return { num: -(r + 3n * w) * (br.p - br.q), den: br.p + br.q };
}
// reduced fraction of tau (K1946): (p+q)/(p-q) [pos], -(p-q)/(p+q) [neg]
function tauReduced(br) {
  let num, den;
  if (br.type === 'pos') { num = br.p + br.q; den = br.p - br.q; }
  else { num = -(br.p - br.q); den = br.p + br.q; }
  const s = num < 0n ? -1n : 1n;
  const g = bgcd(num, den);
  return { num: s * (babs(num) / g), den: babs(den) / g };
}

// ---------- parse ----------
function parseCensus() {
  const lines = fs.readFileSync(CENSUS_FILE, 'utf8').split('\n');
  const m = lines[0].match(/^# e2_w_census_big: W=(\d+) R=(\d+) BLOCK=(\d+); points found: (\d+); divisor-square tests: (\d+); stage3: (\d+)$/);
  ok(!!m, 'S0', 'census header format');
  ok(m[1] === String(W) && m[2] === String(R) && m[3] === '2000000', 'S0', 'census header grid constants');
  ok(m[4] === '668' && m[5] === '29333870' && m[6] === '2609632774', 'S0', 'census header counters');
  const rows = [];
  for (let i = 1; i < lines.length; i++) {
    const l = lines[i].trim();
    if (l === '') continue;
    const mm = l.match(/^\((-?\d+),(-?\d+),(-?\d+),(\d+)\)$/);
    ok(!!mm, 'S0', 'census row format at line ' + (i + 1));
    rows.push({ d1: BigInt(mm[1]), d2: BigInt(mm[2]), r: BigInt(mm[3]), span: BigInt(mm[4]) });
  }
  ok(rows.length === 668, 'S0', 'census row count = 668, got ' + rows.length);
  return rows;
}
function parseBranches() {
  const lines = fs.readFileSync(BRANCH_FILE, 'utf8').split('\n');
  const rows = [];
  for (const l0 of lines) {
    const l = l0.trim();
    if (l === '' || l.startsWith('#')) continue;
    const m = l.match(/^(\d+) \| \((-?\d+),(-?\d+)\) \| (\d+):(\d+) \| (pos|neg)\((\d+),(\d+)\) \| (\d+)$/);
    ok(!!m, 'S0', 'branch row format: ' + l);
    rows.push({
      span: BigInt(m[1]), w: BigInt(m[2]), r: BigInt(m[3]),
      M: BigInt(m[4]), N: BigInt(m[5]),
      type: m[6], p: BigInt(m[7]), q: BigInt(m[8]), pts: parseInt(m[9], 10)
    });
  }
  ok(rows.length === 110, 'S0', 'branch count = 110, got ' + rows.length);
  return rows;
}

// ---------- main verification ----------
function main() {
  P('=== master_validity_criterion.js (kit e2-master-validity-criterion-20261209) ===');
  const hC = sha256(CENSUS_FILE), hB = sha256(BRANCH_FILE);
  ok(hC === PIN_CENSUS, 'S0', 'census sha256 pin: got ' + hC);
  ok(hB === PIN_BRANCH, 'S0', 'branches sha256 pin: got ' + hB);
  P('S0: input pins OK (census ' + hC.slice(0, 16) + '..., branches ' + hB.slice(0, 16) + '...)');
  const census = parseCensus();
  const branches = parseBranches();
  const nPos = branches.filter(b => b.type === 'pos').length;
  const nNeg = branches.filter(b => b.type === 'neg').length;
  ok(nPos === 61 && nNeg === 49, 'S0', 'branch type split 61 pos / 49 neg, got ' + nPos + '/' + nNeg);
  P('S0: census 668 rows, branches 110 (61 pos / 49 neg)');

  // ---- S1: branch equations hold on min rows; a+c=9b identity; M:N recompute
  let mnTypos = 0;
  for (const br of branches) {
    const { A, B, C } = branchEq(br);
    ok(A * br.w * br.w - B * br.r * br.r === C, 'S1',
      'min row off-branch: ' + br.type + '(' + br.p + ',' + br.q + ') w=' + br.w + ' r=' + br.r);
    ok(A + C === 9n * B, 'S1', 'a+c=9b identity failed for ' + br.type + '(' + br.p + ',' + br.q + ')');
    // recompute the min row's divisor pair from (w,r) (build_branch_table_16m.js formula)
    const disc = (br.r * br.r - 9n * br.w * br.w) * (br.r * br.r - br.w * br.w + 8n);
    const s = bisqrt(disc);
    ok(s * s === disc, 'S1', 'disc not a perfect square for ' + br.type + '(' + br.p + ',' + br.q + ')');
    const Mraw = br.r * br.r - 5n * br.w * br.w + 4n - s;
    const Nraw = br.r * br.r - 5n * br.w * br.w + 4n + s;
    ok((br.type === 'neg') === (Mraw < 0n), 'S1', 'M sign inconsistent with branch type for ' + br.type + '(' + br.p + ',' + br.q + ')');
    const aM = babs(Mraw), aN = babs(Nraw);
    const g = bgcd(aM, aN);
    const rm = aM / g, rn = aN / g;
    const g2 = bgcd(br.p * br.p, br.q * br.q);
    const sp = br.p * br.p / g2, sq = br.q * br.q / g2;
    ok((rm === sp && rn === sq) || (rm === sq && rn === sp), 'S1',
      'recomputed M:N does not reduce to p^2:q^2 for ' + br.type + '(' + br.p + ',' + br.q + ')');
    // printed M:N column must equal the recomputed pair (one documented exception)
    const name = br.type + '(' + br.p + ',' + br.q + ')';
    if (name === 'pos(823021,1537)') {
      // documented data error in e2_branch_table_16m.log: printed M has a wrong digit
      ok(br.M === 5679135036n && aM === 5679135076n && br.N === aN, 'S1',
        'pos(823021,1537) M:N typo expectations failed');
      mnTypos++;
    } else {
      ok(br.M === aM && br.N === aN, 'S1',
        'printed M:N != recomputed for ' + name + ': printed ' + br.M + ':' + br.N + ' recomputed ' + aM + ':' + aN);
    }
  }
  ok(mnTypos === 1, 'S1', 'expected exactly 1 documented M:N typo, got ' + mnTypos);
  P('S1: branch equations 110/110 on min rows; a+c=9b 110/110; M:N recomputed from (w,r), reduces to p^2:q^2 110/110');
  P('S1: printed M:N matches recompute 109/110; exception pos(823021,1537): printed 5679135036 vs true 5679135076 (one-digit data error in e2_branch_table_16m.log; branch key/equation/#pts unaffected)');

  // ---- S2: unique branch match per census row; #pts agreement
  const branchRows = new Map(); // branch index -> array of census rows
  branches.forEach((br, i) => branchRows.set(i, []));
  for (const row of census) {
    const w = row.d1 - row.d2;
    let hits = [];
    branches.forEach((br, i) => {
      const { A, B, C } = branchEq(br);
      if (A * w * w - B * row.r * row.r === C) hits.push(i);
    });
    ok(hits.length === 1, 'S2',
      'row (' + row.d1 + ',' + row.d2 + ',' + row.r + ') matched ' + hits.length + ' branches');
    branchRows.get(hits[0]).push(row);
  }
  let total = 0;
  branches.forEach((br, i) => {
    const got = branchRows.get(i).length;
    ok(got === br.pts, 'S2',
      br.type + '(' + br.p + ',' + br.q + ') #pts ' + br.pts + ' vs matched ' + got);
    total += got;
  });
  ok(total === 668, 'S2', 'total matched rows = 668, got ' + total);
  // every row is a genuine, non-excluded, in-grid circle with correct span
  let maxSpan = 0n;
  for (const row of census) {
    ok(circD(row.d1, row.d2, row.r) === 0n, 'S2',
      'row (' + row.d1 + ',' + row.d2 + ',' + row.r + ') not concyclic');
    ok(!excludedRow(row.d1, row.d2, row.r), 'S2',
      'row (' + row.d1 + ',' + row.d2 + ',' + row.r + ') excluded');
    const w = row.d1 - row.d2;
    ok(babs(w) <= BigInt(W) && babs(row.r) <= BigInt(R), 'S2',
      'row (' + row.d1 + ',' + row.d2 + ',' + row.r + ') out of grid');
    ok(spanOf(row.d1, row.d2, row.r) === row.span, 'S2',
      'row (' + row.d1 + ',' + row.d2 + ',' + row.r + ') span mismatch');
    if (row.span > maxSpan) maxSpan = row.span;
  }
  ok(maxSpan === 515376118n, 'S2', 'max span = 515376118, got ' + maxSpan);
  P('S2: unique branch match 668/668; #pts agreement 110/110; total 668; D=0 668/668; not-excluded 668/668; in-grid 668/668; span recompute 668/668; max span = 515376118 (grid-bounded census: |w| <= ' + W + ', |r| <= ' + R + ')');

  // ---- S3: unified criterion on all 668 rows
  for (let i = 0; i < branches.length; i++) {
    const br = branches[i];
    const C0 = critConst(br);
    for (const row of branchRows.get(i)) {
      const w = row.d1 - row.d2, r = row.r;
      ok((r + 3n * w) % C0 === 0n, 'S3',
        'criterion fails: ' + br.type + '(' + br.p + ',' + br.q + ') row (' + row.d1 + ',' + row.d2 + ',' + r + ')');
      // closed-form d2 reproduction
      const f = d2Forms(br, w, r);
      ok((f[0].ok && f[0].val === row.d2) || (f[1].ok && f[1].val === row.d2), 'S3',
        'd2 closed form fails: ' + br.type + '(' + br.p + ',' + br.q + ') row (' + row.d1 + ',' + row.d2 + ',' + r + ')');
      // K1946 two conditions: t integer, (r-w-t) even
      const t = tForm(br, w, r);
      ok(t.num % t.den === 0n, 'S3', 't not integer: row (' + row.d1 + ',' + row.d2 + ',' + r + ')');
      const tv = t.num / t.den;
      ok((r - w - tv) % 2n === 0n, 'S3', 'parity fails: row (' + row.d1 + ',' + row.d2 + ',' + r + ')');
      // d1 = w + d2
      ok(w + row.d2 === row.d1, 'S3', 'd1 != w + d2 (impossible)');
    }
  }
  P('S3: unified criterion C|(r+3w) 668/668; closed-form d2 reproduction 668/668; K1946 t-integer 668/668; parity 668/668');

  // ---- S4: pos(2,1) complete classification
  // Pell(10) k=0..15 via eps = 19+6sqrt(10)
  const pell = [[0n, 1n]];
  { let w = 0n, r = 1n; for (let k = 1; k <= 15; k++) { const nw = 6n * r + 19n * w, nr = 19n * r + 60n * w; pell.push([nw, nr]); w = nw; r = nr; } }
  for (const [w, r] of pell) ok(r * r - 10n * w * w === 1n, 'S4', 'Pell(10) generation failed at (' + w + ',' + r + ')');
  const brPos21 = branches.findIndex(b => b.type === 'pos' && b.p === 2n && b.q === 1n);
  ok(brPos21 >= 0, 'S4', 'pos(2,1) not in branch table');
  const censusPos21 = new Set(branchRows.get(brPos21).map(row => rowKey(row.d1, row.d2, row.r)));
  ok(censusPos21.size === 44, 'S4', 'census pos(2,1) rows = 44, got ' + censusPos21.size);
  const constrRows = new Set();
  let inGridK = [];
  for (let k = 0; k <= 15; k++) {
    const [w0, r0] = pell[k];
    const inGrid = babs(w0) <= BigInt(W) && babs(r0) <= BigInt(R);
    if (k <= 5) {
      ok(inGrid, 'S4', 'Pell(10) k=' + k + ' expected in grid');
      inGridK.push(k);
    } else {
      ok(!inGrid, 'S4', 'Pell(10) k=' + k + ' expected out of grid (|w|=' + babs(w0) + ')');
    }
    // sign combos
    const pts = [];
    if (w0 === 0n) { pts.push([0n, r0]); pts.push([0n, -r0]); }
    else { pts.push([w0, r0], [-w0, -r0], [w0, -r0], [-w0, r0]); }
    for (const [w, r] of pts) {
      // pos(2,1): C = 1: always master-valid; d2 forms
      const f = d2Forms(branches[brPos21], w, r);
      ok(f[0].ok && f[1].ok, 'S4', 'pos(2,1) d2 divisibility failed at (' + w + ',' + r + ')');
      for (const { val } of f) {
        const d1 = w + val;
        ok(circD(d1, val, r) === 0n, 'S4', 'constructed circle not concyclic: (' + d1 + ',' + val + ',' + r + ')');
        ok(!excludedRow(d1, val, r), 'S4', 'constructed circle excluded: (' + d1 + ',' + val + ',' + r + ')');
        if (inGrid) constrRows.add(rowKey(d1, val, r));
      }
    }
  }
  ok(inGridK.join(',') === '0,1,2,3,4,5', 'S4', 'in-grid k set = 0..5, got ' + inGridK.join(','));
  ok(constrRows.size === 44, 'S4', 'constructed in-grid pos(2,1) rows = 44, got ' + constrRows.size);
  const same = constrRows.size === censusPos21.size &&
    [...constrRows].every(x => censusPos21.has(x));
  ok(same, 'S4', 'constructed pos(2,1) rows != census pos(2,1) rows');
  P('S4: pos(2,1) in-grid Pell(10) exactly k=0..5; constructed rows 44 = census rows 44 (set equality); k=6..15 out of grid, 80 further circles verified D=0 (no master obstruction at any k)');
  // independent |r|<=R sweep for Pell(10) solutions
  {
    const found = new Set();
    for (let rv = 1; rv <= R; rv++) {
      const r2 = rv * rv;
      if ((r2 - 1) % 10 !== 0) continue;
      const w2 = (r2 - 1) / 10;
      const s = Math.round(Math.sqrt(w2));
      if (s * s !== w2) continue;
      const rb = BigInt(rv), sb = BigInt(s);
      if (10n * sb * sb + 1n !== rb * rb) continue;
      const keys = s === 0 ? ['0,' + rv, '0,' + (-rv)] : [s + ',' + rv, (-s) + ',' + rv, s + ',' + (-rv), (-s) + ',' + (-rv)];
      for (const k2 of keys) found.add(k2);
    }
    ok(found.size === 22, 'S4', 'in-grid Pell(10) point sweep = 22, got ' + found.size);
    const expect = new Set();
    for (let k = 0; k <= 5; k++) {
      const [w0, r0] = pell[k];
      if (w0 === 0n) { expect.add('0,' + r0); expect.add('0,' + (-r0)); }
      else expect.add(w0 + ',' + r0), expect.add((-w0) + ',' + (-r0)), expect.add(w0 + ',' + (-r0)), expect.add((-w0) + ',' + r0);
    }
    ok(found.size === expect.size && [...found].every(x => expect.has(x)), 'S4', 'Pell(10) sweep set != k=0..5 sign closure');
    P('S4b: independent |r|<=' + R + ' sweep: Pell(10) in-grid solutions = exactly 22 points (k=0..5 sign closure)');
  }

  // ---- S5: K1956 erratum core
  {
    const wOK = 12484830n, rOK = 39480499n;
    const wBAD = 12498330n;
    ok(rOK * rOK - 10n * wOK * wOK === 1n, 'S5', 'eps^5 (12484830,39480499) fails Pell(10)');
    ok(pell[5][0] === wOK && pell[5][1] === rOK, 'S5', 'eps^5 != generated k=5');
    const lhs = rOK * rOK;                       // 39480499^2
    const rhsBAD = 10n * wBAD * wBAD + 1n;       // 10*12498330^2+1
    ok(lhs !== rhsBAD, 'S5', 'printed 12498330 unexpectedly satisfies the branch equation');
    P('S5: correct eps^5 = (w,r) = (12484830, 39480499): r^2 - 10w^2 = 1 holds');
    P('S5: K1956 printed w=12498330: 39480499^2 = ' + lhs + ' but 10*12498330^2+1 = ' + rhsBAD);
    P('S5: difference = ' + (rhsBAD - lhs) + ' (printed value fails the pos(2,1) branch equation)');
    // the correct k=5 pos-image rows and their r-flips are census rows
    const expectRows = [
      ['-16536848', '-29021678', '-39480499'],
      ['-10458821', '-22943651', '-39480499'],
      ['16536848', '29021678', '39480499'],
      ['10458821', '22943651', '39480499'],
      ['141385148', '128900318', '39480499'],
      ['-89419819', '-101904649', '39480499'],
      ['-141385148', '-128900318', '-39480499'],
      ['89419819', '101904649', '-39480499'],
    ];
    const censusKeys = new Set(census.map(row => rowKey(row.d1, row.d2, row.r)));
    for (const [a, b, c] of expectRows) {
      ok(censusKeys.has(a + ',' + b + ',' + c), 'S5', 'expected k=5 census row (' + a + ',' + b + ',' + c + ') missing');
    }
    ok(constrRows.has('-16536848,-29021678,-39480499') && constrRows.has('141385148,128900318,39480499'), 'S5',
      'k=5 rows not in constructed pos(2,1) set (impossible)');
    let cnt8 = 0, cntBAD = 0;
    for (const row of census) {
      const w = row.d1 - row.d2;
      if (babs(w) === wOK) cnt8++;
      if (babs(w) === wBAD) cntBAD++;
    }
    ok(cnt8 === 8, 'S5', 'census rows with |w| = 12484830: expected 8, got ' + cnt8);
    ok(cntBAD === 0, 'S5', 'census rows with |w| = 12498330: expected 0, got ' + cntBAD);
    P('S5: |w| = 12484830 census rows = 8 (R1, mirror, r-flip, flip-mirror: all present)');
    P('S5: |w| = 12498330 census rows = 0 (the printed value is on no branch)');
    ok(babs(pell[6][0]) > BigInt(W), 'S5', 'k=6 expected out of grid');
    P('S5: k=6 (w,r) = (' + pell[6][0] + ',' + pell[6][1] + '): |w| > W = ' + W + ' -> out of grid (correct in K1956)');
    P('S5: conclusion: no master obstruction at k=5; pos-side census realization is k=0..5 (K1956 claim 4 corrected)');
  }

  // ---- S6: neg(5,4) trichotomy
  {
    const brC = branches.findIndex(b => b.type === 'neg' && b.p === 5n && b.q === 4n);
    ok(brC >= 0, 'S6', 'neg(5,4) not in branch table');
    const censusC = new Set(branchRows.get(brC).map(row => rowKey(row.d1, row.d2, row.r)));
    ok(censusC.size === 76, 'S6', 'census neg(5,4) rows = 76, got ' + censusC.size);
    // complete |w| <= W sweep of w^2 - 10u^2 = 9 (r = 3u; |r| <= R automatic)
    const pts = [];
    for (let wv = 1; wv <= W; wv++) {
      const w2 = wv * wv;
      if ((w2 - 9) % 10 !== 0) continue;
      const u2 = (w2 - 9) / 10;
      const s = Math.round(Math.sqrt(u2));
      if (s * s !== u2) continue;
      const wb = BigInt(wv), sb = BigInt(s);
      if (wb * wb - 10n * sb * sb !== 9n) continue;
      if (s === 0) { pts.push([wb, 0n]); pts.push([-wb, 0n]); }
      else pts.push([wb, sb], [-wb, sb], [wb, -sb], [-wb, -sb]);
    }
    ok(pts.length === 58, 'S6', 'in-grid w^2-10u^2=9 point sweep = 58, got ' + pts.length);
    // trichotomy + row construction
    const rows = new Map(); // key -> {d1,d2,r, cls}
    const canon = { S1: [], S2: [], F: [] };
    for (const [w, u] of pts) {
      const mainV = (u + w) % 3n === 0n;
      const flipV = (u - w) % 3n === 0n;
      ok(mainV || flipV, 'S6', 'neither-side point (' + w + ',' + u + ') (impossible by mod-3)');
      const cls = (u % 3n === 0n && w % 3n === 0n) ? 'F' : (mainV && !flipV ? 'S1' : (flipV && !mainV ? 'S2' : 'F'));
      if (w > 0n && u >= 0n) canon[cls].push([w, u]);
      const addSide = (r) => {
        const f = d2Forms(branches[brC], w, r);
        ok(f[0].ok && f[1].ok, 'S6', 'neg(5,4) d2 divisibility failed at (' + w + ',' + r + ')');
        for (const { val } of f) {
          const d1 = w + val;
          ok(circD(d1, val, r) === 0n, 'S6', 'constructed neg(5,4) circle not concyclic');
          ok(!excludedRow(d1, val, r), 'S6', 'constructed neg(5,4) circle excluded');
          ok(babs(d1 - val) <= BigInt(W) && babs(r) <= BigInt(R), 'S6', 'constructed neg(5,4) row out of grid');
          rows.set(rowKey(d1, val, r), { d1, d2: val, r, cls });
        }
      };
      if (mainV) addSide(3n * u);
      if (flipV) addSide(-3n * u);
    }
    ok(rows.size === 76, 'S6', 'constructed neg(5,4) rows = 76, got ' + rows.size);
    const sameC = rows.size === censusC.size && [...rows.keys()].every(x => censusC.has(x));
    ok(sameC, 'S6', 'constructed neg(5,4) rows != census neg(5,4) rows');
    ok(canon.S1.length === 5 && canon.S2.length === 5 && canon.F.length === 5, 'S6',
      'canonical class counts 5/5/5, got ' + canon.S1.length + '/' + canon.S2.length + '/' + canon.F.length);
    // chain span anchors (K1944)
    const spansOf = (list) => {
      const out = [];
      for (const [w, u] of list) {
        const f = d2Forms(branches[brC], w, 3n * u);
        const d2 = f[0].val, d1 = w + d2;
        out.push(spanOf(d1, d2, 3n * u));
      }
      return out;
    };
    const spansS1 = spansOf(canon.S1).map(String);
    const spansS2 = canon.S2.map(([w, u]) => {
      const f = d2Forms(branches[brC], w, -3n * u);
      const d2 = f[0].val, d1 = w + d2;
      return spanOf(d1, d2, -3n * u);
    }).map(String);
    ok(spansS1.join(',') === '8,302,11468,435482,16536848', 'S6', 'S1 spans: ' + spansS1.join(','));
    ok(spansS2.join(',') === '14,530,20126,764258,29021678', 'S6', 'S2 spans: ' + spansS2.join(','));
    // flip dichotomy on census rows
    let flipValid = 0;
    for (const row of branchRows.get(brC)) {
      const w = row.d1 - row.d2;
      if ((row.r - 3n * w) % 9n === 0n) flipValid++;
    }
    ok(flipValid === 36, 'S6', 'neg(5,4) flip-valid rows = 36, got ' + flipValid);
    P('S6: neg(5,4) in-grid sweep: 58 points, 15 canonical (S1 5 / S2 5 / family 5); constructed rows 76 = census rows 76 (set equality)');
    P('S6: trichotomy: S1 (u = -w mod 3, main only) spans ' + spansS1.join(','));
    P('S6:            S2 (u = w mod 3, flip only) spans ' + spansS2.join(','));
    P('S6:            family (3|u,w, both sides) rows = 36; neither-side points: 0 (mod-3 argument machine-confirmed)');
    P('S6: flip dichotomy on census rows: 36/76 (matches K1946)');
  }

  // ---- S7: 110-branch criterion table + flip dichotomy + anchors
  {
    P('S7: branch | C=crit const | #pts | flip-valid rows | tau (reduced)');
    const anchor = {};
    for (let i = 0; i < branches.length; i++) {
      const br = branches[i];
      const C0 = critConst(br);
      const rows = branchRows.get(i);
      let fv = 0;
      for (const row of rows) {
        const w = row.d1 - row.d2;
        if ((row.r - 3n * w) % C0 === 0n) fv++;
      }
      const tau = tauReduced(br);
      const name = br.type + '(' + br.p + ',' + br.q + ')';
      P('S7: ' + name + ' | ' + C0 + ' | ' + rows.length + ' | ' + fv + '/' + rows.length + ' | ' + tau.num + '/' + tau.den);
      anchor[name] = { fv, n: rows.length, tau: tau.num + '/' + tau.den };
    }
    ok(anchor['pos(2,1)'].fv === 44 && anchor['pos(2,1)'].n === 44, 'S7', 'anchor pos(2,1) 44/44');
    ok(anchor['neg(53,41)'].fv === 8 && anchor['neg(53,41)'].n === 8, 'S7', 'anchor neg(53,41) 8/8');
    ok(anchor['neg(52,29)'].fv === 0 && anchor['neg(52,29)'].n === 12, 'S7', 'anchor neg(52,29) 0/12');
    ok(anchor['neg(5,4)'].fv === 36 && anchor['neg(5,4)'].n === 76, 'S7', 'anchor neg(5,4) 36/76');
    ok(anchor['pos(37,1)'].fv === 8 && anchor['pos(37,1)'].n === 12, 'S7', 'anchor pos(37,1) 8/12');
    ok(anchor['pos(2,1)'].tau === '3/1', 'S7', 'anchor tau pos(2,1) = 3');
    ok(anchor['pos(37,1)'].tau === '19/18', 'S7', 'anchor tau pos(37,1) = 19/18');
    ok(anchor['neg(53,41)'].tau === '-6/47', 'S7', 'anchor tau neg(53,41) = -6/47');
    ok(anchor['neg(25,13)'].tau === '-6/19', 'S7', 'anchor tau neg(25,13) = -6/19');
    P('S7: K1946 flip-dichotomy anchors OK: pos(2,1) 44/44, neg(53,41) 8/8, neg(52,29) 0/12, neg(5,4) 36/76, pos(37,1) 8/12');
    P('S7: K1946 tau anchors OK: pos(2,1) 3/1, pos(37,1) 19/18, neg(53,41) -6/47, neg(25,13) -6/19');
  }

  P('total assertions: ' + CHECKS);
  P('RESULT: ALL PASS');
}

try {
  main();
} catch (e) {
  P('FATAL: ' + e.message);
  P('total assertions before failure: ' + CHECKS);
  P('RESULT: FAIL');
  console.log(OUT.join('\n'));
  process.exit(1);
}
console.log(OUT.join('\n'));
