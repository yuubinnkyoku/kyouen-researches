// reaudit2.js — follow-up analyses (1915z lane, 2026-12-12)
// 1. Overclaim check: published face tables (1735z 298 / 1805z 30 / 1830z 334) vs
//    everything published BEFORE each table. Overclaim := newLower <= B_before(face).
//    (1520z/1555z/1645z/1710z tables intentionally propagate dependent faces; not checked.)
// 2. 1805z cross-check: recompute extras a=19..40 windowMax for their 30 published faces.
// 3. Witness generation + independent predicate verification for the 82 new claims (w>=7).
// 4. Lemma-S upper bound sanity: newLower <= floor((3w+2b-3)/2) for all claims (else bug).
const fs = require('fs');
const L = require('./windowlib.js');
const { srcs, makeBaseline, baseline, makeWindowMax, fams, idxToPts, J, PUB, OUT } = L;

// ---------- include-based baselines (publication order) ----------
// chain boxes 59..64 and sw64 were published by the 1830z lane; sw58 with 1735z.
const CHAIN59_64 = new Set(Array.from({ length: 6 }, (_, i) => 'box:chain' + (59 + i)));
function makeInclude(pred) {
  const list = srcs.filter(pred);
  return function (W, B) {
    let m = 0, arg = null;
    for (const s of list) if ((s.w <= W && s.b <= B) || (s.w <= B && s.b <= W)) if (s.T > m) { m = s.T; arg = s; }
    return { max: m, arg };
  };
}
const B_before1735 = makeInclude(s => ['1520z', '1555z', '1645z', '1710z'].includes(s.src) ||
  (s.src.startsWith('box:') && !CHAIN59_64.has(s.src)) || s.src === 'K2160row6' || s.src.startsWith('K2177'));
const B_before1805 = makeInclude(s =>
  ['1520z', '1555z', '1645z', '1710z', '1735z', 'sw58'].includes(s.src) ||
  (s.src.startsWith('box:') && !CHAIN59_64.has(s.src)) || s.src === 'K2160row6' || s.src.startsWith('K2177'));
const B_before1830 = makeInclude(s =>
  ['1520z', '1555z', '1645z', '1710z', '1735z', 'sw58', '1805z'].includes(s.src) ||
  s.src.startsWith('box:') || s.src === 'K2160row6' || s.src.startsWith('K2177')); // sw64 excluded (1830z own table)

// ---------- 1. overclaim check ----------
function overclaimTable(tblPath, faces, faceKey, valKey, Bfn, label) {
  const t = J(PUB + tblPath);
  const list = faces(t);
  const res = { label, n: list.length, overclaims: [], minNewLower: 1e9 };
  for (const f of list) {
    const [w, b] = faceKey(f);
    const v = f[valKey];
    if (v < res.minNewLower) res.minNewLower = v;
    const B = Bfn(w, b);
    if (v <= B.max) res.overclaims.push({ face: [w, b], newLower: v, B: B.max, Bsrc: B.arg && B.arg.src });
  }
  return res;
}
const oc = [];
oc.push(overclaimTable('/faces/faces_1735z_298.json',
  t => t.faces.concat(t.diagonal), f => f.face, 'newLower', B_before1735, '1735z_298'));
oc.push(overclaimTable('/faces/faces_1805z_30.json',
  t => t.results, f => f.face, 'windowMax', B_before1805, '1805z_30'));
oc.push(overclaimTable('/faces/faces_1830z_334.json',
  t => t.faces, f => [f.w, f.b], 'newLower', B_before1830, '1830z_334'));
fs.writeFileSync(OUT + '/overclaim_check.json', JSON.stringify(oc, null, 1));
for (const r of oc) console.log('overclaim', r.label, 'n=' + r.n, 'minNewLower=' + r.minNewLower, 'overclaims=' + r.overclaims.length, r.overclaims.slice(0, 3).length ? JSON.stringify(r.overclaims.slice(0, 3)) : '');

// ---------- 2. 1805z cross-check ----------
{
  const f30 = J(PUB + '/faces/faces_1805z_30.json');
  const ex = fams.filter(f => /^extras(19|2\d|3\d|40)$/.test(f.name));
  let valMismatch = 0, worst = null;
  const details = [];
  for (const r of f30.results) {
    const [w, b] = r.face;
    let best = 0, arg = null;
    for (const f of ex) { const m = f.m.wm(w, b); if (m.max > best) { best = m.max; arg = [f.name, m.arg]; } }
    if (best !== r.windowMax) { valMismatch++; if (!worst) worst = { face: r.face, pub: r.windowMax, mine: best }; }
    const Bc = B_before1805(w, b);
    details.push({ face: r.face, pub: r.windowMax, mine: best, mineArg: arg, B_before1805: Bc.max, improvement: best > Bc.max });
  }
  fs.writeFileSync(OUT + '/crosscheck_1805z.json', JSON.stringify({ n: f30.results.length, valMismatch, worst, details }, null, 1));
  console.log('crosscheck 1805z: n=' + details.length, 'valMismatch=' + valMismatch, 'improvementsVsBefore1805=' + details.filter(d => d.improvement).length, 'valMatches:', valMismatch === 0);
}

// ---------- 3. witness generation + verification for the 82 claims ----------
const RE = JSON.parse(fs.readFileSync(OUT + '/reaudit_candidates.json', 'utf8'));
const claims = RE.byFace.filter(f => f.face[0] >= 7);
// transform table MUST match windowlib makeWindowMax order exactly
function trsOf(W0, B0) {
  return [
    (x, y) => [x, y], (x, y) => [B0 - 1 - y, x], (x, y) => [W0 - 1 - x, B0 - 1 - y], (x, y) => [y, W0 - 1 - x],
    (x, y) => [W0 - 1 - x, y], (x, y) => [x, B0 - 1 - y], (x, y) => [y, x], (x, y) => [B0 - 1 - y, W0 - 1 - x],
  ];
}
// float64 4x4 determinant of [[x^2+y^2, x, y, 1]] rows; Laplace expansion along row 0.
// Bound: |det| <= 8192*1.6e6 + 64*3.1e6*2 + 6*8192^3 ~ 3.4e12 < 2^53: exact in float64, no tolerance.
function det4(m) {
  const d3 = (a, b, c) => a[0] * (b[1] * c[2] - b[2] * c[1]) - a[1] * (b[0] * c[2] - b[2] * c[0]) + a[2] * (b[0] * c[1] - b[1] * c[0]);
  return m[0][0] * d3([m[1][1], m[1][2], m[1][3]], [m[2][1], m[2][2], m[2][3]], [m[3][1], m[3][2], m[3][3]])
    - m[0][1] * d3([m[1][0], m[1][2], m[1][3]], [m[2][0], m[2][2], m[2][3]], [m[3][0], m[3][2], m[3][3]])
    + m[0][2] * d3([m[1][0], m[1][1], m[1][3]], [m[2][0], m[2][1], m[2][3]], [m[3][0], m[3][1], m[3][3]])
    - m[0][3] * d3([m[1][0], m[1][1], m[1][2]], [m[2][0], m[2][1], m[2][2]], [m[3][0], m[3][1], m[3][2]]);
}
// predicate self-test
{
  const sq = [[0, 0], [1, 0], [0, 1], [1, 1]].map(([x, y]) => [x * x + y * y, x, y, 1]); // concyclic -> det 0
  const col = [[0, 0], [1, 0], [2, 0], [3, 0]].map(([x, y]) => [x * x + y * y, x, y, 1]); // collinear -> det 0
  const gen = [[0, 0], [1, 0], [0, 1], [2, 3]].map(([x, y]) => [x * x + y * y, x, y, 1]); // generic -> det != 0
  const t1 = det4(sq), t2 = det4(col), t3 = det4(gen);
  console.log('predicate self-test:', 'concyclic=' + t1, 'collinear=' + t2, 'generic=' + t3,
    (t1 === 0 && t2 === 0 && t3 !== 0) ? 'PASS' : 'FAIL');
  if (!(t1 === 0 && t2 === 0 && t3 !== 0)) process.exit(1);
}
function verifyNoConcyclicQuads(pts) {
  const n = pts.length;
  const rows = pts.map(([x, y]) => [x * x + y * y, x, y, 1]);
  for (let i = 0; i < n; i++) for (let j = i + 1; j < n; j++) for (let k = j + 1; k < n; k++) for (let l = k + 1; l < n; l++) {
    const m = [rows[i], rows[j], rows[k], rows[l]];
    if (det4(m) === 0) return { ok: false, quad: [pts[i], pts[j], pts[k], pts[l]] };
  }
  return { ok: true };
}

const famMap = {}; for (const f of fams) famMap[f.name] = f;
const wdir = OUT + '/witnesses'; fs.mkdirSync(wdir, { recursive: true });
const lemmaS = (w, b) => Math.floor((3 * w + 2 * b - 3) / 2);
const outClaims = [];
let allPass = true;
for (const c of claims) {
  const f = famMap[c.family];
  const [d, x0, y0] = c.arg;
  const { W0, B0 } = f;
  const t = trsOf(W0, B0)[d];
  const WW = Math.min(c.face[0], W0), BB = Math.min(c.face[1], B0);
  const raw = f.pts.map(p => t(p[0], p[1])).filter(([X, Y]) => X >= x0 && X < x0 + WW && Y >= y0 && Y < y0 + BB)
    .map(([X, Y]) => [X - x0, Y - y0]);
  const checks = {};
  // a. count == windowMax
  checks.countEqWindowMax = raw.length === c.windowMax;
  // b. in-bounds, no dup
  const seen = new Set(); let inb = true, nodup = true;
  for (const [x, y] of raw) { if (!(x >= 0 && x < c.face[0] && y >= 0 && y < c.face[1])) inb = false; const k = x + ',' + y; if (seen.has(k)) nodup = false; seen.add(k); }
  checks.inBounds = inb; checks.noDup = nodup;
  // c. independent recount via window machinery on raw points
  const rm = makeWindowMax(raw).wm(c.face[0], c.face[1]);
  checks.recountEq = rm.max === c.windowMax;
  // d. no 4 concyclic/collinear (float64 exact)
  const vp = verifyNoConcyclicQuads(raw);
  checks.noConcyclicQuads = vp.ok;
  // e. still an improvement over complete baseline
  const bl = baseline(c.face[0], c.face[1]);
  checks.improvementOverCompleteBaseline = c.windowMax > bl.max;
  // f. lemma-S upper bound
  const ls = lemmaS(c.face[0], c.face[1]);
  checks.lemaSok = c.windowMax <= ls;
  const pass = Object.values(checks).every(Boolean);
  if (!pass) { allPass = false; console.log('FAIL', JSON.stringify(c), JSON.stringify(checks), vp.quad ? JSON.stringify(vp.quad) : ''); }
  const b2 = c.face[1]; // face board width b for idx = x*b + y
  const rec = {
    face: c.face, T: c.windowMax, newLower: c.windowMax, baseline: bl.max, baselineSrc: bl.arg && bl.arg.src,
    lemmaSUpper: ls, family: c.family, window: { d, x0, y0, WW, BB }, witnessXY: raw,
    witnessIdx: raw.map(([x, y]) => x * b2 + y), checks, verified: pass,
  };
  outClaims.push(rec);
  fs.writeFileSync(wdir + '/claim_' + c.face[0] + 'x' + c.face[1] + '.json', JSON.stringify(rec, null, 1));
}
fs.writeFileSync(OUT + '/newfaces_1915z.json', JSON.stringify({
  generated: '2026-12-19T19:15Z-window-restriction-complete-reaudit-1915z',
  note: 'window-restriction lower bounds on complete published baseline; all witnesses independently verified (float64-exact det, no tolerance)',
  n: outClaims.length, allVerified: outClaims.every(r => r.verified), claims: outClaims,
}, null, 1));
console.log('claims:', outClaims.length, 'allVerified:', outClaims.every(r => r.verified), 'allPass:', allPass);
// delta histogram
const deltas = {}; for (const r of outClaims) deltas[r.newLower - r.baseline] = (deltas[r.newLower - r.baseline] || 0) + 1;
console.log('delta histogram:', JSON.stringify(deltas));
