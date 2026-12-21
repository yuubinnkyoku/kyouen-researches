// analyze_223_calculus.js: per-class comp calculus for the (2,2,3) family
// from the m=33 class dump (counter223.js DUMPCLASSES, K2104). Verifies the
// K2105 claims by independent geometric recomputation:
//
//   A. Theorem A  comp2 = C(k,2)*v   (k = #220s, v = #211s in U)
//   K. Theorem K  k = [s(r2a)=s(r2b)] + hit, hit = #3-row pairs with sum in
//                 {s(r2a),s(r2b)}; eq2 & hit>=1 => hit=2; k=3 <=> eq2 & hit=2;
//                 k=2 <=> !eq2 & hit=2 (k<=3 universal).
//   R. Lemma R    for ACTIVE k=3 unions every valid 211 contains c'' (the
//                 3-row point outside the common-sum pair). (paper proof open)
//   + geometric recomputation of comps from the class shape (211s via
//     det4zero, 220s via equal column sums) == dump perU for all classes;
//   + (k,v) census with perU signatures; k=1 two-geometry split;
//   + (0,3,6,0) signature: 3-term AP row + even span (conditional paper
//     lemma); contrast with (0,2,6,0);
//   + 16 perU signature vectors and their mass shares; comp0 concentration;
//   + non-active k=3 shape sanity check (activity restriction of the dump:
//     counter223.js processU drops covering-triple-free unions).
//
// The dump records only ACTIVE classes (unions with >=1 covering atom
// triple); all universes here are over the recorded (active) classes.
//
// Usage: CLASSES=../output/classes223_33.json node analyze_223_calculus.js
'use strict';
const fs = require('fs');

const CLASSES = process.env.CLASSES || __dirname + '/../output/classes223_33.json';
const B33 = process.env.B33 || __dirname + '/../output/counter223_B33.json';
const M = 33;
const KEYS = ['2,2,3', '2,3,2', '3,2,2'];

// ---- geometry (verbatim predicates from counter223.js) ----
function det4zero(pts) {
  const [[x1, y1], [x2, y2], [x3, y3], [x4, y4]] = pts;
  const a = [x1 * x1 + y1 * y1, x1, y1, 1], b = [x2 * x2 + y2 * y2, x2, y2, 1],
    c = [x3 * x3 + y3 * y3, x3, y3, 1], d = [x4 * x4 + y4 * y4, x4, y4, 1];
  const det = (r, s, t, u) =>
    r[0] * (s[1] * (t[2] * u[3] - t[3] * u[2]) - s[2] * (t[1] * u[3] - t[3] * u[1]) + s[3] * (t[1] * u[2] - t[2] * u[1]))
    - r[1] * (s[0] * (t[2] * u[3] - t[3] * u[2]) - s[2] * (t[0] * u[3] - t[3] * u[0]) + s[3] * (t[0] * u[2] - t[2] * u[0]))
    + r[2] * (s[0] * (t[1] * u[3] - t[3] * u[1]) - s[1] * (t[0] * u[3] - t[3] * u[0]) + s[3] * (t[0] * u[1] - t[1] * u[0]))
    - r[3] * (s[0] * (t[1] * u[2] - t[2] * u[1]) - s[1] * (t[0] * u[2] - t[2] * u[0]) + s[2] * (t[0] * u[1] - t[1] * u[0]));
  return det(a, b, c, d) === 0;
}
const OTHERS = [[1, 2], [0, 2], [0, 1]];

// analyze one union shape (normalized rows); returns null if not active
function analyzeShape(rows) {
  // rows: 3 arrays of columns (y = 0,1,2); sizes {2,2,3}
  let rC = -1, r2a = -1, r2b = -1;
  for (let r = 0; r < 3; r++) { const L = rows[r].length; if (L === 3) rC = r; else if (r2a < 0) r2a = r; else r2b = r; }
  const pts = [];  // 7 points: index = r*? -- order: row0 pts then row1 then row2
  const ptIdx = (r, c) => { for (let i = 0; i < pts.length; i++) if (pts[i][0] === r && pts[i][1] === c) return i; return -1; };
  for (let r = 0; r < 3; r++) for (const c of rows[r]) pts.push([r, c]);
  const maskOf = (r, c) => 1 << ptIdx(r, c);
  // ---- 211 atoms (24 candidates: 6 + 6 + 12) ----
  const atoms = [];   // {mask, w}
  for (let R = 0; R < 3; R++) {
    const S = OTHERS[R][0], T = OTHERS[R][1];
    const rR = rows[R], rS = rows[S], rT = rows[T];
    for (let i = 0; i < rR.length; i++) for (let j = i + 1; j < rR.length; j++) {
      const p = Math.min(rR[i], rR[j]), q = Math.max(rR[i], rR[j]);
      for (const x of rS) for (const y of rT) {
        if (det4zero([[p, R], [q, R], [x, S], [y, T]])) {
          atoms.push({ mask: maskOf(R, p) | maskOf(R, q) | maskOf(S, x) | maskOf(T, y), w: 0 });
        }
      }
    }
  }
  // ---- 220 atoms (equal column sums across two rows) ----
  const pairsOf = (r) => { const out = []; const a = rows[r]; for (let i = 0; i < a.length; i++) for (let j = i + 1; j < a.length; j++) out.push([Math.min(a[i], a[j]), Math.max(a[i], a[j])]); return out; };
  const add220 = (rA, pairA, rB, pairB) => {
    atoms.push({ mask: maskOf(rA, pairA[0]) | maskOf(rA, pairA[1]) | maskOf(rB, pairB[0]) | maskOf(rB, pairB[1]), w: 1 });
  };
  const pA = pairsOf(r2a), pB = pairsOf(r2b), pC = pairsOf(rC);
  const sA = pA[0][0] + pA[0][1], sB = pB[0][0] + pB[0][1];
  const eq2 = sA === sB;
  let hit = 0;
  for (const pc of pC) { const s = pc[0] + pc[1]; if (s === sA) { add220(r2a, pA[0], rC, pc); hit++; } }
  for (const pc of pC) { const s = pc[0] + pc[1]; if (s === sB) { add220(r2b, pB[0], rC, pc); hit++; } }
  if (eq2) add220(r2a, pA[0], r2b, pB[0]);
  const k = (eq2 ? 1 : 0) + hit;
  // ---- covering triples ----
  const full = (1 << 7) - 1;
  const comps = [0, 0, 0, 0];
  let any = false;
  for (let i = 0; i < atoms.length; i++) for (let j = i + 1; j < atoms.length; j++) {
    const mij = atoms[i].mask | atoms[j].mask;
    for (let l = j + 1; l < atoms.length; l++) {
      if ((mij | atoms[l].mask) === full) { comps[atoms[i].w + atoms[j].w + atoms[l].w]++; any = true; }
    }
  }
  const v = atoms.reduce((a, x) => a + (x.w === 0 ? 1 : 0), 0);
  // Lemma R data: for k=3, the common-sum 3-row pair and c''
  let c2p = null;
  if (k === 3) {
    // common pair = the 3-row pair with sum sA (== sB)
    c2p = pC.find((pc) => pc[0] + pc[1] === sA) || null;
  }
  return { comps, any, k, v, eq2, hit, atoms, c2pair: c2p, rC, full, sA, sB };
}

// ---- non-active shape sanity check (activity restriction of the dump) ----
const log = [];
const P = (s) => { log.push(s); console.log(s); };
P('=== analyze_223_calculus: (2,2,3) per-class comp calculus from the m=33 class dump (K2105) ===');
P('dump: ' + CLASSES);
P('');
P('--- 0. non-active k=3 shape sanity (activity restriction of counter223.js processU) ---');
{
  const rows = [[1, 2], [0, 1, 3], [0, 3]];   // {1,2}(y0) | {0,1,3}(y1) | {0,3}(y2)
  const r = analyzeShape(rows);
  P('shape {1,2}|{0,1,3}|{0,3}: k=' + r.k + ' (eq2=' + r.eq2 + ', hit=' + r.hit + '), v=' + r.v +
    ', comps=[' + r.comps.join(',') + '], active=' + r.any);
  // six points on the circle centered (1.5,1.5) r^2=2.5; (1,1) in no atom
  const onCirc = [];
  for (let y = 0; y < 3; y++) for (let x = 0; x < 4; x++) {
    const dx = x - 1.5, dy = y - 1.5; if (dx * dx + dy * dy === 2.5) onCirc.push('(' + x + ',' + y + ')');
  }
  P('circle center (1.5,1.5) r^2=2.5 points on the shape board: ' + onCirc.join(' ') + ' (6 points)');
  // direct check: is (1,1) covered by any atom?
  let covered = false;
  const idx11 = rows[1].indexOf(1); // point (1,1) is row1 col1
  // rebuild point order: row0 pts, row1 pts, row2 pts
  const pts = []; for (let rr = 0; rr < 3; rr++) for (const c of rows[rr]) pts.push([rr, c]);
  const i11 = pts.findIndex(([rr, c]) => rr === 1 && c === 1);
  for (const a of r.atoms) if (a.mask & (1 << i11)) covered = true;
  P("isolated point (1,1) = c'' is contained in some atom: " + covered + ' (expected false => comps=0, class not recorded)');
  P('');
}

// ---- main pass over the dump ----
const dump = JSON.parse(fs.readFileSync(CLASSES, 'utf8'));
const tblB33 = JSON.parse(fs.readFileSync(B33, 'utf8'));
const ccB33 = tblB33.class_counts, BB33 = tblB33.B;

P('--- 1. structural checks ---');
P('classes: ' + dump.length);
P('semantics: dump e.c = sum over the n = m - span translation instances of');
P('the translation-invariant per-instance comps (c = n * comps(shape)).');
let badKey = 0, badN = 0, inactiveDump = 0, badRecompute = 0, badDiv = 0;
let sumCByKey = {}, perSpanC = {}, ccDump = {};
for (const e of dump) {
  const rows = e.cls.split('|').map((s) => s === '' ? [] : s.split(',').map(Number));
  if (rows[0].length + rows[1].length + rows[2].length !== 7) { badKey++; continue; }
  if (e.n !== M - e.span) badN++;
  const ck = e.span + '|' + e.key;
  ccDump[ck] = (ccDump[ck] || 0) + 1;
  if (!sumCByKey[e.key]) sumCByKey[e.key] = [0, 0, 0, 0];
  if (!perSpanC[ck]) perSpanC[ck] = [0, 0, 0, 0];
  for (let c = 0; c < 4; c++) { sumCByKey[e.key][c] += e.c[c]; perSpanC[ck][c] += e.c[c]; }
}
let ccMismatch = 0;
for (const s of Object.keys(ccB33)) for (const k of KEYS) {
  if ((ccDump[s + '|' + k] || 0) !== ccB33[s][k]) { ccMismatch++; P('class-count mismatch s=' + s + ' key=' + k + ' dump=' + (ccDump[s + '|' + k] || 0) + ' B33=' + ccB33[s][k]); }
}
P('n = m - span violations: ' + badN + ' | malformed cls: ' + badKey);
P('per-(span,key) class counts vs published B33 table: ' + (ccMismatch === 0 ? 'IDENTICAL (all spans/keys)' : ccMismatch + ' mismatches'));
// per-(span,key,comp): sum of e.c over span-s classes == (m - s) * B(s)[key][comp]
let spanBmiss = 0;
for (const s of Object.keys(BB33)) for (const k of KEYS) for (let c = 0; c < 4; c++) {
  const got = (perSpanC[s + '|' + k] || [0, 0, 0, 0])[c];
  const exp = (M - Number(s)) * BB33[s][k][c];
  if (got !== exp) { spanBmiss++; if (spanBmiss <= 8) P('per-span comp mismatch s=' + s + ' key=' + k + ' c' + c + ': dump sum e.c=' + got + ' expected (m-s)*B=' + exp); }
}
P('per-(span,key,comp) sums e.c == (m-s)*B(s)[key][c]: ' + (spanBmiss === 0 ? 'ALL EXACT' : spanBmiss + ' mismatches'));
const PUB33 = { '2,2,3': [127362, 491944, 449492], '2,3,2': [132866, 514947, 468888], '3,2,2': [127362, 491944, 449492] };
const PUB33T = { '2,2,3': 1068798, '2,3,2': 1116701, '3,2,2': 1068798 };
let pubOK = true;
for (const k of KEYS) {
  const got = sumCByKey[k], exp = PUB33[k];
  const ok = got[0] === exp[0] && got[1] === exp[1] && got[2] === exp[2] && got[3] === 0 && got[0] + got[1] + got[2] === PUB33T[k];
  if (!ok) pubOK = false;
  P('sum e.c [' + k + '] = [' + got.join(',') + '] vs fast64 m=33 published comp: ' + (ok ? 'EXACT' : 'MISMATCH'));
}
P('');

// ---- theorems: full independent geometric recomputation, all classes ----
P('--- 2. Theorem A / Theorem K / Lemma R (independent geometric recomputation, ALL classes) ---');
let failA = 0, failK = 0, failK2a = 0, failK2b = 0, failK3 = 0, failKbound = 0, failR = 0, failPair1 = 0, failPair2 = 0, failC3 = 0;
let r3 = 0, activeAll = 0, divChecked = 0;
const census = {};         // (k,v) -> { sig: count }   (per-class, per-instance comps)
const k1geo = {};
const sigClasses = {}, sigPerInst = {}, sigM33 = {};   // signature -> class count / per-instance mass / m=33 mass
const comp0Classes = 0 + 0; let comp0Cls = 0;
const comp0SpanPerInst = {};  // span -> per-instance comp0 mass (recomputed)
let perInstMass = 0, m33Mass = 0, c0m33 = 0;
const apStat = { '0,3,6,0': { n: 0, ap: 0, even: 0, span2d: 0, outer: 0, spans: {}, ds: [] }, '0,2,6,0': { n: 0, ap: 0, even: 0, span2d: 0, outer: 0, spans: {}, ds: [] } };
for (const e of dump) {
  const rows = e.cls.split('|').map((s) => s === '' ? [] : s.split(',').map(Number));
  const r = analyzeShape(rows);
  // dump activity consistency
  if (!r.any) { inactiveDump++; if (inactiveDump <= 5) P('INACTIVE class in dump: ' + e.cls); continue; }
  // per-instance comps = recomputed; dump c must be n * recomputed
  let ok = true;
  for (let c = 0; c < 4; c++) { if (e.c[c] % e.n !== 0) { badDiv++; ok = false; } if (e.n * r.comps[c] !== e.c[c]) ok = false; }
  if (!ok) { badRecompute++; if (badRecompute <= 5) P('RECOMPUTE MISMATCH ' + e.cls + ' recomputed* n = [' + r.comps.map((x) => x * e.n).join(',') + '] dump [' + e.c.join(',') + ']'); continue; }
  divChecked++;
  activeAll++;
  // Theorem A (per-instance): comp2 = C(k,2)*v ; comp3 = 0 structural
  const expA = r.k * (r.k - 1) / 2 * r.v;
  if (r.comps[2] !== expA) failA++;
  if (r.comps[3] !== 0) failC3++;
  // Theorem K
  const kk = (r.eq2 ? 1 : 0) + r.hit;
  if (kk !== r.k) failK++;
  if (r.eq2 && r.hit >= 1 && r.hit !== 2) failK2a++;
  if ((r.k === 3) !== (r.eq2 && r.hit === 2)) failK3++;
  if ((r.k === 2) !== (!r.eq2 && r.hit === 2)) failK2b++;
  if (r.k > 3) failKbound++;
  if (r.k === 3) {
    r3++;
    // unique common-sum 3-row pair (hit counts it in both loops)
    const rC3 = rows[r.rC].slice().sort((a, b) => a - b);
    const prs = [[rC3[0], rC3[1]], [rC3[0], rC3[2]], [rC3[1], rC3[2]]];
    const nCp = prs.filter((p) => p[0] + p[1] === r.sA).length;
    if (nCp !== 1) failPair1++;
    // Lemma R: every 211 contains c'' (3-row point outside the common pair)
    const pair = r.c2pair;
    const rCrow = rows[r.rC];
    const c2col = rCrow.find((c) => c !== pair[0] && c !== pair[1]);
    let pts = []; for (let rr = 0; rr < 3; rr++) for (const c of rows[rr]) pts.push([rr, c]);
    const iC = pts.findIndex(([rr, c]) => rr === r.rC && c === c2col);
    let allContain = true;
    for (const a of r.atoms) if (a.w === 0 && !(a.mask & (1 << iC))) allContain = false;
    if (!allContain) failR++;
  }
  if (r.k === 2) {
    // two DISTINCT 3-row pairs, one with sum sA, one with sB (sA != sB)
    const rC2 = rows[r.rC].slice().sort((a, b) => a - b);
    const pC = [[rC2[0], rC2[1]], [rC2[0], rC2[2]], [rC2[1], rC2[2]]];
    const na = pC.filter((p) => p[0] + p[1] === r.sA).length, nb = pC.filter((p) => p[0] + p[1] === r.sB).length;
    if (!(na === 1 && nb === 1)) failPair2++;
  }
  // census (per class, per-instance signature)
  const ck = r.k + ',' + r.v;
  if (!census[ck]) census[ck] = {};
  const sig = r.comps.join(',');
  census[ck][sig] = (census[ck][sig] || 0) + 1;
  if (r.k === 1) { const g = (r.eq2 ? 'eq2' : 'hit') + ',v=' + r.v; k1geo[g] = (k1geo[g] || 0) + 1; }
  // signature mass: per-instance (translation-invariant) and m=33 (n-fold)
  const pim = r.comps[0] + r.comps[1] + r.comps[2] + r.comps[3];
  sigClasses[sig] = (sigClasses[sig] || 0) + 1;
  sigPerInst[sig] = (sigPerInst[sig] || 0) + pim;
  sigM33[sig] = (sigM33[sig] || 0) + e.n * pim;
  perInstMass += pim; m33Mass += e.n * pim;
  // comp0 (per-instance)
  if (r.comps[0] > 0) { comp0Cls++; }
  comp0SpanPerInst[e.span] = (comp0SpanPerInst[e.span] || 0) + r.comps[0];
  c0m33 += e.n * r.comps[0];
  // AP structure of the two k=3,v=2 signatures
  for (const sig2 of ['0,3,6,0', '0,2,6,0']) {
    if (sig === sig2) {
      const st = apStat[sig2]; st.n++;
      const rCrow = rows[r.rC].slice().sort((a, b) => a - b);
      const isAP = rCrow[1] - rCrow[0] === rCrow[2] - rCrow[1];
      if (isAP) { st.ap++; st.ds.push(e.span + 'd' + (rCrow[1] - rCrow[0])); }
      if (e.span % 2 === 0) st.even++;
      const pC2 = [[rCrow[0], rCrow[1]], [rCrow[0], rCrow[2]], [rCrow[1], rCrow[2]]];
      const twoRows = [0, 1, 2].filter((rr) => rr !== r.rC);
      const sTwo = rows[twoRows[0]][0] + rows[twoRows[0]][1];
      const pair = pC2.find((pc) => pc[0] + pc[1] === sTwo) || pC2[0];
      if (isAP && pair[0] === rCrow[0] && pair[1] === rCrow[2]) st.outer++;
      if (isAP && e.span === 2 * (rCrow[1] - rCrow[0])) st.span2d++;
      st.spans[e.span] = (st.spans[e.span] || 0) + 1;
    }
  }
}
P('dump activity consistency: inactive classes in dump = ' + inactiveDump + ' (expected 0)');
P('per-class identity dump c == n * recomputed per-instance comps: ' + divChecked + '/' + dump.length + ' EXACT' + (badRecompute ? ' (mismatches ' + badRecompute + ', non-divisible ' + badDiv + ')' : ''));
P('Theorem A (comp2 = C(k,2)*v, per-instance): failures = ' + failA + ' / ' + activeAll + ' classes');
P('comp3 = 0 (structural): failures = ' + failC3 + ' / ' + activeAll);
P('Theorem K: k = eq2+hit failures = ' + failK + ' | eq2&hit>=1=>hit=2 failures = ' + failK2a +
  ' | k=3<=>eq2&hit=2 failures = ' + failK3 + ' | k=2<=>!eq2&hit=2 failures = ' + failK2b + ' | k>3 cases = ' + failKbound);
P('k=3 unique common-sum 3-row pair: failures = ' + failPair1 + '/' + r3 + ' | k=2 distinct sA/sB pairs: failures = ' + failPair2);
P("Lemma R (active k=3: every 211 contains c''): " + (r3 - failR) + "/" + r3 + " (failures = " + failR + ")");
P('');

// ---- census ----
P('--- 3. (k,v) census (per-class per-instance comp signature; ALL spans) ---');
const buckets = Object.keys(census).sort((a, b) => {
  const [ka, va] = a.split(',').map(Number), [kb, vb] = b.split(',').map(Number);
  return ka - kb || va - vb;
});
let multi = [], k3tot = 0, kHist = {};
for (const b of buckets) {
  const sigs = Object.keys(census[b]).sort();
  if (sigs.length > 1) multi.push(b);
  P('(k,v)=(' + b + '): ' + sigs.map((s) => '(' + s + ')x' + census[b][s]).join('  '));
  const kk = Number(b.split(',')[0]); kHist[kk] = (kHist[kk] || 0) + sigs.reduce((a, s) => a + census[b][s], 0);
  if (kk === 3) k3tot += sigs.reduce((a, s) => a + census[b][s], 0);
}
P('k histogram (classes): ' + Object.keys(kHist).sort((a, b) => a - b).map((k) => 'k=' + k + ':' + kHist[k]).join('  '));
P('multi-signature buckets: ' + (multi.join(', ') || 'none'));
P('k=1 geometry split: ' + Object.keys(k1geo).sort().map((g) => g + ':' + k1geo[g]).join('  '));
P('');

// ---- (0,3,6,0) / (0,2,6,0) AP structure ----
P('--- 4. k=3, v=2 signature pair: 3-row AP structure (ALL spans) ---');
for (const sig2 of ['0,3,6,0', '0,2,6,0']) {
  const st = apStat[sig2];
  const spanHist = Object.keys(st.spans).map(Number).sort((a, b) => a - b);
  P('signature (' + sig2 + '): ' + st.n + ' classes | 3-row AP: ' + st.ap + '/' + st.n +
    ' | common pair = outer AP pair: ' + st.outer + '/' + st.ap + ' (of AP ones)' +
    ' | even span: ' + st.even + '/' + st.n + ' | span = 2d: ' + st.span2d + '/' + st.ap + ' (of AP ones)');
  P('  span histogram: ' + (spanHist.map((s) => s + ':' + st.spans[s]).join(' ') || 'none'));
  if (st.ds.length) P('  (span,d) of AP ones: ' + st.ds.join(' '));
}
P('');

// ---- signature vectors and mass ----
P('--- 5. per-instance signature vectors (class counts, per-instance mass, m=33 mass) ---');
const sigsSorted = Object.keys(sigClasses).sort((a, b) => sigM33[b] - sigM33[a]);
let cum = 0, i6 = 0, nSigs = sigsSorted.length;
for (const s of sigsSorted) {
  const share = 100 * sigM33[s] / m33Mass;
  cum += share;
  P('(' + s + ') classes=' + sigClasses[s] + ' perInstMass=' + sigPerInst[s] + ' m33Mass=' + sigM33[s] + ' share=' + share.toFixed(2) + '%' + (i6 === 5 ? '  <-- top-6 cumulative ' + cum.toFixed(1) + '%' : ''));
  if (i6 === 5) P('top-6 cumulative m=33 share = ' + cum.toFixed(1) + '%');
  i6++;
}
P('distinct signatures = ' + nSigs + ' | total per-instance mass = ' + perInstMass + ' | total m=33 mass = ' + m33Mass);
P('');

// ---- comp0 concentration ----
P('--- 6. comp0 concentration ---');
P('comp0-carrying classes (per-instance comps[0] > 0): ' + comp0Cls + ' / ' + dump.length + ' (' + (100 * comp0Cls / dump.length).toFixed(2) + '%)');
let c0pi = 0; const c0spans = Object.keys(comp0SpanPerInst).map(Number).sort((a, b) => a - b);
for (const s of c0spans) c0pi += comp0SpanPerInst[s];
P('per-instance comp0 mass by span: ' + c0spans.map((s) => 's=' + s + ':' + comp0SpanPerInst[s]).join('  '));
P('total per-instance comp0 = ' + c0pi + ' (B table sum_s B(s)[0] family = 28702: ' + (c0pi === 28702 ? 'EXACT' : 'MISMATCH') + ')');
P('m=33 comp0 mass (n-fold) = ' + c0m33 + ' (staircase comp0 T(33) family = 387590: ' + (c0m33 === 387590 ? 'EXACT' : 'MISMATCH') + ')');
const sorted0 = c0spans.slice().sort((a, b) => comp0SpanPerInst[b] - comp0SpanPerInst[a]);
P('top-8 spans by per-instance comp0: ' + sorted0.slice(0, 8).map((s) => 's=' + s + ':' + comp0SpanPerInst[s]).join('  ') +
  '  (hold ' + (100 * sorted0.slice(0, 8).reduce((a, s) => a + comp0SpanPerInst[s], 0) / c0pi).toFixed(1) + '%)');
P('');
P('NOTE: universes are the ACTIVE (recorded) classes of the m=33 dump;');
P('Theorem A/K/Lemma R are stated over active unions. Paper proofs: Theorem A');
P('for k<=2 and Theorem K are proved on paper (K2105); Lemma R and the');
P('(0,3,6,0) structure facts are machine-verified over all active classes here.');
P('No universal claim over non-active shapes.');

fs.writeFileSync(__dirname + '/../output/analyze_223_calculus.log', log.join('\n') + '\n');
console.log('WROTE ../output/analyze_223_calculus.log');
