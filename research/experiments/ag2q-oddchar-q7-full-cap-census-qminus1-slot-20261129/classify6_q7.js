#!/usr/bin/env node
// classify6_q7.js - size-6 (q-1) slot classification for AG(2,7) + calibration against
// published K1422 (dfs7_caps.txt) / K1423 (size-8 = external cuts) data.
//
// 1. Conic census: scan all GF(7) quadratic forms up to scalar, keep nondegenerate
//    (det of doubled symmetric matrix != 0), dedup by zero set -> expect 16,758 conics.
// 2. Classify conics by t = |C ∩ l_inf| in {0,1,2} -> perT = [6174, 2352, 8232].
//    E-cuts (t=0, 8 affine pts), P-cuts (t=1, 7), S-cuts (t=2, 6).
// 3. Enumerate ALL size-6 caps of AG(2,7) (same DFS scheme as census_q7.js, BigInt masks)
//    with u and completeness; family via subset keys: E6 (6-of-8 external cut),
//    P6 (6-of-7 parabola cut), S6 (secant cut itself), NC (non-conic).
// 4. Assert exact family <-> (u, complete) correspondence and counts.
// 5. Calibration: size-7 caps == published dfs7_caps.txt lines; complete size-7 == P-cuts;
//    size-8 caps == E-cuts.
// 6. q=5 corroboration of the dichotomy boundary: all 4-caps of AG(2,5) are conic-contained.
'use strict';
const fs = require('fs');
const path = require('path');
const KIT = __dirname;

function makeAg(q) {
  const N = q * q;
  const lines = []; // arrays of point ids
  for (let m = 0; m < q; m++)
    for (let b = 0; b < q; b++) {
      const pts = [];
      for (let x = 0; x < q; x++) pts.push(((m * x + b) % q) * q + x);
      lines.push(pts);
    }
  for (let x = 0; x < q; x++) {
    const pts = [];
    for (let y = 0; y < q; y++) pts.push(y * q + x);
    lines.push(pts);
  }
  // pointOnLine[a][b] for a<b: line index through a,b
  const pl = Array.from({ length: N }, () => new Array(N).fill(-1));
  for (let li = 0; li < lines.length; li++)
    for (const a of lines[li]) for (const b of lines[li]) if (a !== b) pl[a][b] = li;
  return { q, N, lines, pl };
}

// ---------- conic census (PG(2,q), q odd prime here 5 or 7) ----------
function conicCensus(q) {
  // PG points: projective (X:Y:Z). id: affine (x,y,1) -> y*q+x ; l_inf: (1:m:0) -> N+m ; (0:1:0) -> N+q
  const N = q * q;
  const pts = [];
  for (let y = 0; y < q; y++) for (let x = 0; x < q; x++) pts.push([x, y, 1]);
  for (let m = 0; m < q; m++) pts.push([1, m, 0]);
  pts.push([0, 1, 0]);
  const total = pts.length; // q^2+q+1
  const conics = new Map(); // zeroSetKey -> {affine: sorted ids, t}
  let forms = 0;
  const coeff = [0, 0, 0, 0, 0, 0]; // a,b,c,d,e,f
  const canon = [];
  // enumerate all tuples with first nonzero coeff normalized to 1
  for (let i = 0; i < 6; i++) {
    // positions before i are 0, position i is 1, rest free
    for (let rest = 0; rest < Math.pow(q, 5); rest++) {
      const v = [0, 0, 0, 0, 0, 0];
      v[i] = 1;
      let r = rest;
      for (let j = 5; j >= 0; j--) {
        if (j === i) continue;
        v[j] = r % q; r = Math.floor(r / q);
      }
      canon.push(v.slice());
    }
  }
  for (const v of canon) {
    const [a, b, c, d, e, f] = v;
    // doubled symmetric matrix det
    const M = [[(2 * a) % q, d, e], [d, (2 * b) % q, f], [e, f, (2 * c) % q]];
    const det = (M[0][0] * (M[1][1] * M[2][2] - M[1][2] * M[2][1])
      - M[0][1] * (M[1][0] * M[2][2] - M[1][2] * M[2][0])
      + M[0][2] * (M[1][0] * M[2][1] - M[1][1] * M[2][0])) % q;
    if (det === 0) continue;
    forms++;
    const zeros = [];
    for (let pi = 0; pi < total; pi++) {
      const [X, Y, Z] = pts[pi];
      const val = (a * X * X + b * Y * Y + c * Z * Z + d * X * Y + e * X * Z + f * Y * Z) % q;
      if (val === 0) zeros.push(pi);
    }
    if (zeros.length !== q + 1) continue;
    const key = zeros.join(',');
    if (conics.has(key)) continue;
    const affine = zeros.filter((p) => p < N).sort((x, y) => x - y);
    const t = zeros.length - affine.length;
    conics.set(key, { affine, t });
  }
  return { conics: [...conics.values()], formsTried: canon.length, nondegForms: forms, pts };
}

// ---------- DFS enumeration of all caps of a fixed size k ----------
function enumCaps(ag, k) {
  const { q, N, lines, pl } = ag;
  const QDIR = q + 1;
  const ONE = 1n;
  const bitOf = (i) => ONE << BigInt(i);
  const lineMask = lines.map((pts) => pts.reduce((m, p) => m | bitOf(p), 0n));
  // direction per line: slope m (0..q-1) for y=mx+b, q for vertical
  const lineDir = lines.map((_, li) => (li < q * q ? Math.floor(li / q) : q));
  const pairLine = Array.from({ length: N }, () => new Array(N).fill(-1));
  const pairDir = Array.from({ length: N }, () => new Array(N).fill(-1));
  for (let a = 0; a < N; a++)
    for (let b = a + 1; b < N; b++) {
      pairLine[a][b] = pairLine[b][a] = pl[a][b];
      pairDir[a][b] = pairDir[b][a] = lineDir[pl[a][b]];
    }
  let FULL = 0n;
  for (let i = 0; i < N; i++) FULL |= bitOf(i);
  const caps = []; // {ids, u, complete}
  const members = [];
  function dfs(forbidden, dirMask, size, nextIdx) {
    if (size === k) {
      let u = QDIR;
      for (let d = 0; d < QDIR; d++) if (dirMask & (1 << d)) u--;
      const comp = (forbidden | members.reduce((m, p) => m | bitOf(p), 0n)) === FULL;
      caps.push({ ids: members.slice(), u, complete: comp });
      return;
    }
    for (let p = nextIdx; p < N; p++) {
      if ((forbidden & bitOf(p)) !== 0n) continue;
      let nf = forbidden, nd = dirMask;
      for (const a of members) {
        nf |= lineMask[pairLine[a][p]];
        nd |= 1 << pairDir[a][p];
      }
      members.push(p);
      dfs(nf, nd, size + 1, p + 1);
      members.pop();
    }
  }
  dfs(0n, 0, 0, 0);
  return caps;
}

function subsetKeys(cutIds, k) {
  // all k-subsets of cutIds as sorted "a b c" keys
  const out = [];
  const n = cutIds.length;
  const idx = [];
  function rec(start) {
    if (idx.length === k) { out.push(idx.slice().sort((a, b) => a - b).join(' ')); return; }
    for (let i = start; i < n; i++) { idx.push(cutIds[i]); rec(i + 1); idx.pop(); }
  }
  rec(0);
  return out;
}

// ================= q = 7 main =================
const q = 7;
const ag = makeAg(q);
const t0 = Date.now();
const cc = conicCensus(q);
const conics = cc.conics;
const perT = [0, 0, 0];
const Ecuts = [], Pcuts = [], Scuts = [];
for (const c of conics) {
  perT[c.t]++;
  if (c.t === 0) Ecuts.push(c.affine);
  else if (c.t === 1) Pcuts.push(c.affine);
  else Scuts.push(c.affine);
}
const cal = {
  conics: conics.length, perT,
  expect_conics: 16758, expect_perT: [6174, 2352, 8232],
  forms_tried: cc.formsTried, nondeg_forms: cc.nondegForms,
  conic_count_ok: conics.length === 16758,
  perT_ok: perT[0] === 6174 && perT[1] === 2352 && perT[2] === 8232,
};

// size-6 caps
const caps6 = enumCaps(ag, 6);
const keyOf = (ids) => ids.slice().sort((a, b) => a - b).join(' ');
const cap6Map = new Map();
for (const c of caps6) cap6Map.set(keyOf(c.ids), c);
const famE6 = new Set(), famP6 = new Set(), famS6 = new Set();
for (const cut of Ecuts) for (const k of subsetKeys(cut, 6)) famE6.add(k);
for (const cut of Pcuts) for (const k of subsetKeys(cut, 6)) famP6.add(k);
for (const cut of Scuts) famS6.add(keyOf(cut));
// every family key must be a cap
for (const s of [famE6, famP6, famS6]) for (const k of s) if (!cap6Map.has(k)) throw new Error('family key not a cap: ' + k);

let cnt = { E6: 0, P6: 0, S6: 0, NC: 0 };
let checkE6 = true, checkP6 = true, checkS6 = true, checkNC = true;
const ncComplete = [], ncSample = [];
for (const [k, c] of cap6Map) {
  let fam;
  if (famE6.has(k)) fam = 'E6';
  else if (famP6.has(k)) fam = 'P6';
  else if (famS6.has(k)) fam = 'S6';
  else fam = 'NC';
  cnt[fam]++;
  if (fam === 'E6') { if (!(c.u === 0 && !c.complete)) checkE6 = false; }
  else if (fam === 'P6') { if (!(c.u === 1 && !c.complete)) checkP6 = false; }
  else if (fam === 'S6') { if (!(c.u === 2 && c.complete)) checkS6 = false; }
  else {
    if (!(c.u === 0 && c.complete)) checkNC = false;
    ncComplete.push(k);
  }
}
ncComplete.sort();
const size6 = {
  total_caps: caps6.length,
  family_counts: cnt,
  E6_def: '6-of-8 subsets of external conic cuts (t=0)', E6_count: famE6.size,
  P6_def: '6-of-7 subsets of parabola conic cuts (t=1)', P6_count: famP6.size,
  S6_def: 'secant conic cuts themselves (t=2)', S6_count: famS6.size,
  NC_def: 'caps contained in no conic', NC_count: cnt.NC,
  implications_ok: { E6: checkE6, P6: checkP6, S6: checkS6, NC: checkNC },
  expected_counts: { E6: 172872, P6: 16464, S6: 8232, NC: 263424, total: 460992 },
  counts_ok: cnt.E6 === 172872 && cnt.P6 === 16464 && cnt.S6 === 8232 && cnt.NC === 263424 && caps6.length === 460992,
  partition_ok: cnt.E6 + cnt.P6 + cnt.S6 + cnt.NC === caps6.length,
};

// size-7 and size-8 calibration
const caps7 = enumCaps(ag, 7);
const caps8 = enumCaps(ag, 8);
const cap7Keys = new Set(caps7.map((c) => keyOf(c.ids)));
const cap8Keys = new Set(caps8.map((c) => keyOf(c.ids)));
const PcutKeys = new Set(Pcuts.map((c) => keyOf(c)));
const EcutKeys = new Set(Ecuts.map((c) => keyOf(c)));
let comp7 = 0, comp7AllParabola = true;
for (const c of caps7) {
  if (c.complete) {
    comp7++;
    if (!PcutKeys.has(keyOf(c.ids))) comp7AllParabola = false;
  }
}
let cap8AllE = true, cap8AllComplete = true;
for (const c of caps8) { if (!EcutKeys.has(keyOf(c.ids))) cap8AllE = false; if (!c.complete) cap8AllComplete = false; }
// published dfs7_caps.txt comparison
const dfsPath = path.join(KIT, 'input', 'dfs7_caps_published.txt');
const dfsTxt = fs.readFileSync(dfsPath, 'utf8').split('\n').filter((s) => s.trim() !== '');
const dfsSet = new Set(dfsTxt.map((s) => s.split(' ').map(Number).sort((a, b) => a - b).join(' ')));
const cal7 = {
  size7_caps: caps7.length, size7_complete: comp7,
  size7_complete_all_parabola_cuts: comp7AllParabola,
  size7_count_ok: caps7.length === 51744 && comp7 === 2352,
  size8_caps: caps8.length, size8_all_external_cuts: cap8AllE, size8_all_complete: cap8AllComplete,
  size8_ok: caps8.length === 6174,
  dfs7_lines: dfsTxt.length,
  dfs7_set_equals_size7_caps: dfsSet.size === cap7Keys.size && [...dfsSet].every((k) => cap7Keys.has(k)),
};

// ---- q=5 corroboration: every 4-cap is conic-contained ----
function q5Check() {
  const q5 = 5;
  const ag5 = makeAg(q5);
  const cc5 = conicCensus(q5);
  const perT5 = [0, 0, 0];
  const cutsByT = [[], [], []];
  for (const c of cc5.conics) { perT5[c.t]++; cutsByT[c.t].push(c.affine); }
  // all conic-contained 4-subsets: E cuts (6 affine): C(6,4)=15 ; P cuts (5): C(5,4)=5 ; S cuts (4): 1
  const contained = new Set();
  for (const t of [0, 1, 2]) for (const cut of cutsByT[t]) for (const k of subsetKeys(cut, 4)) contained.add(k);
  const caps4 = enumCaps(ag5, 4);
  let allContained = true, complete4 = 0, notContained = 0;
  const uhist = new Map();
  for (const c of caps4) {
    const k = keyOf(c.ids);
    if (!contained.has(k)) { allContained = false; notContained++; }
    if (c.complete) complete4++;
    uhist.set(c.u, (uhist.get(c.u) || 0) + 1);
  }
  return {
    q: 5, conics: cc5.conics.length, expect_conics: 3100, conic_ok: cc5.conics.length === 3100,
    perT: perT5, expect_perT5: [1000, 600, 1500], perT5_ok: perT5[0]===1000&&perT5[1]===600&&perT5[2]===1500, caps4: caps4.length, expect_caps4: 6500,
    caps4_ok: caps4.length === 6500,
    all_4caps_conic_contained: allContained, not_contained: notContained,
    complete4, uhist: Object.fromEntries([...uhist.entries()].sort()),
    note: 'q=5: no 4-cap lies outside all conics -> dichotomy boundary case (secant cut q=5<2t+2=6 incomplete; every 4-cap conic-contained; zero complete)',
  };
}
let q5;
try { q5 = q5Check(); } catch (e) { q5 = { error: String(e) }; }

const out = {
  q,
  calibration: cal, size6, size7_8_calibration: cal7, q5,
};
fs.writeFileSync(path.join(KIT, 'out', 'classify_q7.json'), JSON.stringify(out, null, 1) + '\n');
fs.writeFileSync(path.join(KIT, 'out', 'secant_cuts_size6.txt'), [...famS6].sort().join('\n') + '\n');
fs.writeFileSync(path.join(KIT, 'out', 'nonconic_complete6_sample.txt'), ncComplete.slice(0, 100).join('\n') + '\n');
fs.writeFileSync(path.join(KIT, 'out', 'complete_caps_size7.txt'),
  caps7.filter((c) => c.complete).map((c) => keyOf(c.ids)).sort().join('\n') + '\n');
fs.writeFileSync(path.join(KIT, 'out', 'complete_caps_size8.txt'),
  caps8.filter((c) => c.complete).map((c) => keyOf(c.ids)).sort().join('\n') + '\n');
console.log(JSON.stringify(out, null, 1).slice(0, 4000));
