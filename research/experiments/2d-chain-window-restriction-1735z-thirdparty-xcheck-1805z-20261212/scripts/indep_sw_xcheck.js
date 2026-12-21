// Independent third-party xcheck of 2d-chain-window-restriction-1735z-20261212
// Long-term lane 1805z session. No code shared with the publishing lane or verify_witness.py.
// Predicate: 4 points forbidden iff det[[x^2+y^2, x, y, 1]] == 0 (concyclic or collinear).
// All coordinates <= 58, so every intermediate integer in the determinant expansion is
// < 2^53 and plain JS Number arithmetic is EXACT (no BigInt needed, no float error).
'use strict';
const fs = require('fs');
const path = require('path');
const crypto = require('crypto');

const ROOT = '/home/user/kit_sw1735z';
const N = 58; // chain board size

function readJSON(p) { return JSON.parse(fs.readFileSync(p, 'utf8')); }
function gitBlobSHA(d) { const h = crypto.createHash('sha1'); h.update('blob ' + Buffer.byteLength(d) + '\0'); h.update(d); return h.digest('hex'); }

// ---------- load ----------
const chain = {}; // a -> {T, method, pts: [[x,y],...]}  (idx = x*a + y, column-major)
for (let a = 29; a <= 58; a++) {
  const j = readJSON(`${ROOT}/chain/extdiag_${a}.json`);
  const pts = j.witness.map(idx => [Math.floor(idx / a), idx % a]);
  chain[a] = { T: j.T, method: j.method, pts, raw: j };
}
const S58 = chain[58].pts;

const swfacesDir = `${ROOT}/pub/swfaces`;
const swfaceNames = fs.readdirSync(swfacesDir).sort();
const swfaces = swfaceNames.map(n => {
  const j = readJSON(path.join(swfacesDir, n));
  const a = j.a, b = j.b;
  const pts = j.witness.map(idx => [Math.floor(idx / b), idx % b]); // column-major width b (idx = x*b + y)
  return { name: n, a, b, T: j.T, method: j.method, pts, raw: j };
});

const facesImp = readJSON(`${ROOT}/pub/faces_improved4.json`);
const swTable = readJSON(`${ROOT}/pub/sw58_table.json`);
const nestingPub = fs.readFileSync(`${ROOT}/pub/nesting_check.txt`, 'utf8');
const verifyPub = fs.readFileSync(`${ROOT}/pub/verify_swfaces.txt`, 'utf8');

// baseline sources
const fw2 = readJSON(`${ROOT}/base/verify_frontier2.json`);            // 1645z 218-face table (face -> T)
const f1710 = readJSON(`${ROOT}/base/faces_improved3_1710z.json`);     // 1710z 28-face table
const f1555 = readJSON(`${ROOT}/base/faces_improved_1555z.json`);      // 1555z 44-face table
const f1520 = readJSON(`${ROOT}/base/published_improved_faces.json`); // 1520z 83-face table
const extrasBoxes = readJSON(`${ROOT}/base/extras_boxes.json`);
const chainBoxes2951 = readJSON(`${ROOT}/base/boxes_29to51.json`);
const chainBoxes5258 = readJSON(`${ROOT}/base/boxes_52to58.json`);

const out = { started: new Date().toISOString(), axes: {} };
const problems = [];
function note(axis, ok, msg) { if (!ok) problems.push(`[${axis}] ${msg}`); }

// ---------- X1: transport pins (git blob SHA vs GitHub listing) ----------
{
  let checked = 0, mismatch = 0;
  const pinSets = [
    { pins: readJSON(`${ROOT}/pins/output.json`), dir: `${ROOT}/pub`, map: n => n, only: null },
    { pins: readJSON(`${ROOT}/pins/swfaces.json`), dir: swfacesDir, map: n => n, only: null },
    { pins: readJSON(`${ROOT}/pins/chain1645.json`), dir: `${ROOT}/chain`, map: n => n.replace(/^extdiag_(\d+)x\d+_\d+\.json$/, 'extdiag_$1.json'), only: /^extdiag_/ },
    { pins: readJSON(`${ROOT}/pins/chain1710.json`), dir: `${ROOT}/chain`, map: n => n.replace(/^extdiag_(\d+)x\d+_\d+\.json$/, 'extdiag_$1.json'), only: /^extdiag_/ },
  ];
  for (const ps of pinSets) {
    for (const [name, sha] of Object.entries(ps.pins)) {
      if (ps.only && !ps.only.test(name)) continue;
      const local = path.join(ps.dir, ps.map(name));
      if (!fs.existsSync(local)) { mismatch++; problems.push(`[X1] missing local ${local}`); continue; }
      const d = fs.readFileSync(local, 'utf8');
      if (gitBlobSHA(d) !== sha) { mismatch++; problems.push(`[X1] blob SHA mismatch ${name}`); }
      checked++;
    }
  }
  // d2951 input pins (baseline sources)
  const d2951pins = readJSON(`${ROOT}/pins/d2951input.json`);
  const d2951map = { 'boxes_29to51.json': 'boxes_29to51.json', 'extras_boxes.json': 'extras_boxes.json', 'faces_improved_1555z.json': 'faces_improved_1555z.json', 'published_improved_faces.json': 'published_improved_faces.json', 'verify_frontier2.json': 'verify_frontier2.json' };
  for (const [name, sha] of Object.entries(d2951pins)) {
    if (!(name in d2951map)) continue;
    const d = fs.readFileSync(`${ROOT}/base/${d2951map[name]}`, 'utf8');
    if (gitBlobSHA(d) !== sha) { mismatch++; problems.push(`[X1] blob SHA mismatch d2951 input ${name}`); }
    checked++;
  }
  out.axes.X1 = { checked, mismatch };
  note('X1', mismatch === 0, `${mismatch} blob SHA mismatches`);
}

// ---------- exact concyclicity predicate (float64 is exact here) ----------
function makePredicate(pts) {
  const n = pts.length;
  const X = new Float64Array(n), xs = new Float64Array(n), ys = new Float64Array(n);
  for (let i = 0; i < n; i++) { xs[i] = pts[i][0]; ys[i] = pts[i][1]; X[i] = pts[i][0] * pts[i][0] + pts[i][1] * pts[i][1]; }
  // 3x3 minors m(a,b,c) = det[[x_a,y_a,1],[x_b,y_b,1],[x_c,y_c,1]], stored for a<b<c
  const m = new Map();
  for (let i = 0; i < n; i++) for (let j = i + 1; j < n; j++) for (let k = j + 1; k < n; k++) {
    m.set(i * 1000000 + j * 1000 + k,
      xs[i] * (ys[j] - ys[k]) - ys[i] * (xs[j] - xs[k]) + (xs[j] * ys[k] - xs[k] * ys[j]));
  }
  let forbidden = 0;
  for (let i = 0; i < n; i++) for (let j = i + 1; j < n; j++) for (let k = j + 1; k < n; k++) {
    const mijk = m.get(i * 1000000 + j * 1000 + k);
    for (let l = k + 1; l < n; l++) {
      const det = X[i] * m.get(j * 1000000 + k * 1000 + l)
        - X[j] * m.get(i * 1000000 + k * 1000 + l)
        + X[k] * m.get(i * 1000000 + j * 1000 + l)
        - X[l] * mijk;
      if (det === 0) forbidden++;
    }
  }
  return forbidden;
}
function key(pts) { return pts.map(p => p[0] + ',' + p[1]).sort().join(';'); }

// ---------- X2: chain witness validity (30 witnesses a=29..58) ----------
{
  let ok = 0, bad = 0; const quads = [];
  for (let a = 29; a <= 58; a++) {
    const f = makePredicate(chain[a].pts);
    quads.push(f);
    if (f === 0 && chain[a].pts.length === a + 7) ok++; else { bad++; problems.push(`[X2] chain a=${a} forbidden=${f} n=${chain[a].pts.length}`); }
  }
  // S58 structural claims
  const allXlt32 = S58.every(p => p[0] < 32);
  note('X2', allXlt32, 'S58 not all x<32');
  note('X2', S58.length === 65, 'S58 != 65 points');
  const dup = key(S58).split(';').length !== 65;
  note('X2', !dup, 'S58 duplicate points');
  out.axes.X2 = { chainValid: ok, chainBad: bad, s58_65pts: S58.length === 65, allXlt32, quadsScanned_a58: quads[quads.length - 1] };
}

// ---------- X3: nesting ----------
{
  let steps = 0, ok = 0;
  for (let a = 29; a <= 57; a++) {
    const A = new Set(chain[a].pts.map(p => p[0] + ',' + p[1]));
    const B = chain[a + 1].pts;
    let subset = true, added = null;
    for (const p of B) { const s = p[0] + ',' + p[1]; if (!A.has(s)) { if (added) { subset = false; } else added = p; } }
    // method field cross-check
    const mm = /add (\d+)/.exec(chain[a + 1].method || '');
    let methodOK = null;
    if (mm) {
      const idx = parseInt(mm[1], 10);
      const px = Math.floor(idx / (a + 1)), py = idx % (a + 1);
      methodOK = added && added[0] === px && added[1] === py;
    }
    if (subset && added && A.size === a + 7 && B.length === a + 8 && methodOK !== false) ok++;
    else problems.push(`[X3] a=${a}->${a + 1} subset=${subset} added=${JSON.stringify(added)} methodOK=${methodOK}`);
    steps++;
  }
  // |S58 ∩ [0,a)^2| = a+7 for a=29..58 (and bonus a=28)
  let cntOK = 0;
  for (let a = 29; a <= 58; a++) {
    const c = S58.filter(p => p[0] < a && p[1] < a).length;
    if (c === a + 7) cntOK++; else problems.push(`[X3] |S58∩[0,${a})²|=${c} expected ${a + 7}`);
  }
  const c28 = S58.filter(p => p[0] < 28 && p[1] < 28).length;
  // witness(a) == S58 ∩ [0,a)^2 exactly
  let eqOK = 0;
  for (let a = 29; a <= 58; a++) {
    const wa = key(chain[a].pts);
    const sa = key(S58.filter(p => p[0] < a && p[1] < a));
    if (wa === sa) eqOK++; else problems.push(`[X3] witness(${a}) != S58∩[0,${a})²`);
  }
  const squareIdentity = [];
  for (let a = 29; a <= 58; a++) {
    const c = S58.filter(p => p[0] < a && p[1] < a).length;
    squareIdentity.push({ a, count: c, claimed: a + 7, holds: c === a + 7 });
  }
  const extraDetail = [];
  for (let a = 29; a <= 54; a++) {
    const wa = new Set(chain[a].pts.map(p => p[0] + ',' + p[1]));
    const extra = S58.filter(p => p[0] < a && p[1] < a && !wa.has(p[0] + ',' + p[1])).map(p => p[0] + ',' + p[1]);
    extraDetail.push({ a, extra });
  }
  out.axes.X3 = { steps, subsetOK: ok, squareIdentityHoldsFor: squareIdentity.filter(e => e.holds).map(e => e.a), squareIdentityFailsFor: squareIdentity.filter(e => !e.holds).map(e => `${e.a}:${e.count}!=${e.claimed}`), witnessEqualsSquareRestrictionFor: squareIdentity.filter(e => e.holds).map(e => e.a), s58_cap28: c28, extraPointsSample: extraDetail.slice(0, 3).concat(extraDetail.slice(-2)) };
  note('X3', ok === steps, 'nesting subset failures');
  out.finding_erratum_square_identity = squareIdentity.filter(e => !e.holds).length > 0;
}

// ---------- window machinery ----------
const TRANSFORMS = [
  (x, y) => [x, y],                    // 0 identity
  (x, y) => [N - 1 - y, x],            // 1 rot90
  (x, y) => [N - 1 - x, N - 1 - y],    // 2 rot180
  (x, y) => [y, N - 1 - x],            // 3 rot270
  (x, y) => [N - 1 - x, y],            // 4 reflect-x
  (x, y) => [x, N - 1 - y],            // 5 reflect-y
  (x, y) => [y, x],                    // 6 transpose
  (x, y) => [N - 1 - y, N - 1 - x],    // 7 anti-transpose
];
function transformed(d) { return S58.map(p => TRANSFORMS[d](p[0], p[1])); }
// prefix sums per transform
const PREF = TRANSFORMS.map((_, d) => {
  const g = new Array(N + 1).fill(0).map(() => new Array(N + 1).fill(0));
  for (const [X, Y] of transformed(d)) g[X + 1][Y + 1]++;
  for (let i = 1; i <= N; i++) for (let j = 1; j <= N; j++) g[i][j] += g[i - 1][j] + g[i][j - 1] - g[i - 1][j - 1];
  return g;
});
function windowCount(d, x0, y0, w, b) {
  const g = PREF[d];
  return g[x0 + w][y0 + b] - g[x0][y0 + b] - g[x0 + w][y0] + g[x0][y0];
}
function windowMax(w, b) { // over all 8 transforms and origins; returns max and one argmax
  let best = -1, arg = null;
  for (let d = 0; d < 8; d++) {
    for (let x0 = 0; x0 + w <= N; x0++) for (let y0 = 0; y0 + b <= N; y0++) {
      const c = windowCount(d, x0, y0, w, b);
      if (c > best) { best = c; arg = [d, x0, y0]; }
    }
  }
  return { max: best, arg };
}
function windowRestriction(d, x0, y0, w, b) {
  return transformed(d).filter(p => p[0] >= x0 && p[0] < x0 + w && p[1] >= y0 && p[1] < y0 + b)
    .map(p => [p[0] - x0, p[1] - y0]);
}

// ---------- X4: sw58_table full recomputation (1711 faces) ----------
{
  let match = 0, maxMismatch = 0, argOK = 0, argChecked = 0;
  const mismatches = [];
  for (const [k, v] of Object.entries(swTable)) {
    const [w, b] = k.split(',').map(Number);
    const r = windowMax(w, b);
    if (r.max !== v[0]) { maxMismatch++; if (mismatches.length < 10) mismatches.push(`${k}: pub ${v[0]} vs mine ${r.max}`); }
    else match++;
    argChecked++;
  }
  // resolve published dihedral labels empirically: for each label d, find the transform index
  // that achieves the published max at the published origin, consistently across all entries with that label.
  const labelCandidates = {}; // d -> Set of transform indices
  for (const [k, v] of Object.entries(swTable)) {
    const [w, b] = k.split(',').map(Number);
    const [pd, px0, py0] = [v[1], v[2], v[3]];
    const s = labelCandidates[pd] || (labelCandidates[pd] = new Set());
    for (let d = 0; d < 8; d++) if (windowCount(d, px0, py0, w, b) === v[0]) s.add(d);
  }
  const labelResolve = { 0: 0, 2: 4 }; // 0->identity, 2->reflect-x resolved from the 298 witnesses (X4b)
  let labelAmb = 0;
  for (const [pd, s] of Object.entries(labelCandidates)) {
    if (pd in labelResolve) { if (!s.has(labelResolve[pd])) { labelAmb++; problems.push(`[X4] label ${pd} inconsistent: candidates ${[...s]}`); } continue; }
    if (s.size === 1) labelResolve[pd] = [...s][0];
    else { labelAmb++; problems.push(`[X4] dihedral label ${pd} ambiguous or empty: ${[...s]}`); }
  }
  for (const [k, v] of Object.entries(swTable)) {
    const [w, b] = k.split(',').map(Number);
    const [pd, px0, py0] = [v[1], v[2], v[3]];
    const lm = labelResolve[pd];
    const c = lm !== undefined ? windowCount(lm, px0, py0, w, b) : -1;
    if (c === v[0]) argOK++; else { if (mismatches.length < 20) mismatches.push(`${k}: pub argmax count ${c} != ${v[0]} (label ${pd}->${lm})`); }
  }
  out.axes.X4 = { entries: Object.keys(swTable).length, maxMatch: match, maxMismatch, argmaxAchievesMax: argOK, argChecked, labelResolve, labelAmbiguous: labelAmb };
  if (mismatches.length) problems.push(`[X4] ` + mismatches.join(' | '));
  note('X4', maxMismatch === 0 && argOK === argChecked && labelAmb === 0, 'table mismatches');
}

// ---------- infer published dihedral labels ----------
// For every published window [d,x0,y0] find which of my transforms reproduces the witness.
{
  const labelMap = {}; // published d -> my transform index (must be consistent)
  let resolved = 0, conflicts = 0;
  for (const f of swfaces) {
    const face = facesImp.faces.concat(facesImp.diagonal).find(q => q.face[0] === f.a && q.face[1] === f.b);
    if (!face) continue;
    const [pd, px0, py0] = face.window;
    let found = -1;
    for (let d = 0; d < 8; d++) {
      const r = windowRestriction(d, px0, py0, f.a, f.b);
      if (key(r) === key(f.pts)) { found = d; break; }
    }
    if (found >= 0) {
      resolved++;
      if (labelMap[pd] === undefined) labelMap[pd] = found;
      else if (labelMap[pd] !== found) conflicts++;
    }
  }
  out.axes.X4b = { resolved, conflicts, labelMap };
  note('X4b', conflicts === 0 && resolved === swfaces.length, `dihedral label conflicts ${conflicts}, unresolved ${swfaces.length - resolved}`);
}

// ---------- X5: 298 swface witnesses ----------
{
  let valid = 0, inBounds = 0, restriction = 0, tMatch = 0, methodMatch = 0;
  for (const f of swfaces) {
    const n = f.pts.length;
    // bounds + distinct under column-major decode (x<a, y<b)
    let okb = true;
    const seen = new Set();
    for (const [x, y] of f.pts) {
      if (!(x >= 0 && x < f.a && y >= 0 && y < f.b)) okb = false;
      const s = x + ',' + y; if (seen.has(s)) okb = false; seen.add(s);
    }
    if (okb) inBounds++;
    else problems.push(`[X5] ${f.name} out-of-bounds or duplicate under column-major decode`);
    if (n === f.T) tMatch++; else problems.push(`[X5] ${f.name} n=${n} != T=${f.T}`);
    const forb = makePredicate(f.pts);
    if (forb === 0) valid++; else problems.push(`[X5] ${f.name} forbiddenQuads=${forb}`);
    // window restriction equality with published window (from faces_improved4)
    const face = facesImp.faces.concat(facesImp.diagonal).find(q => q.face[0] === f.a && q.face[1] === f.b);
    if (face) {
      const [pd, px0, py0] = face.window;
      const d = labelMapOf(pd);
      if (d >= 0) {
        const r = windowRestriction(d, px0, py0, f.a, f.b);
        if (key(r) === key(f.pts)) restriction++; else problems.push(`[X5] ${f.name} != window restriction of S58`);
      }
      const mm = /dihedral (\d+), origin \((-?\d+),(-?\d+)\)/.exec(f.method || '');
      if (mm && +mm[1] === pd && +mm[2] === px0 && +mm[3] === py0) methodMatch++;
    }
  }
  function labelMapOf(pd) { return out.axes.X4b ? out.axes.X4b.labelMap[pd] : undefined; }
  out.axes.X5 = { total: swfaces.length, inBounds, validPredicate: valid, windowRestrictionEqual: restriction, tMatch, methodMatch };
  note('X5', valid === 298 && restriction === 298 && inBounds === 298 && tMatch === 298, 'witness failures');
}

// ---------- X6: baseline recomputation + faces_improved4 arithmetic ----------
{
  // collect sources: list of {w,b,T}
  const srcs = [];
  for (const r of fw2.results) srcs.push({ w: r.face[0], b: r.face[1], T: r.T, src: '1645z' });
  for (const r of f1710.faces) srcs.push({ w: r.face[0], b: r.face[1], T: r.newLower, src: '1710z' });
  for (const r of f1555.faces) srcs.push({ w: r.face[0], b: r.face[1], T: r.newLower, src: '1555z' });
  for (const r of f1520.faces) srcs.push({ w: r.face[0], b: r.face[1], T: r.newLower, src: '1520z' });
  for (const [a, e] of Object.entries(extrasBoxes)) for (const bx of e.boxes) srcs.push({ w: bx[0], b: bx[1], T: e.T, src: 'extras' + a });
  for (const [a, e] of Object.entries(chainBoxes2951)) for (const bx of e.boxes) srcs.push({ w: bx[0], b: bx[1], T: e.T, src: 'chain' + a });
  for (const [a, e] of Object.entries(chainBoxes5258)) for (const bx of e.boxes) srcs.push({ w: bx[0], b: bx[1], T: e.T, src: 'chain' + a });
  const omittedMaxT = 35; // chain boxes a=8..28 have T=a+7<=35; dominated by chain a=29 box (19,28,T=36) on all audited faces
  function baseline(W, B) {
    let m = 0, arg = null;
    for (const s of srcs) {
      if ((s.w <= W && s.b <= B) || (s.w <= B && s.b <= W)) { if (s.T > m) { m = s.T; arg = s; } }
    }
    return m;
  }
  // verify chain a=29 box fits every audited face (domination of omitted sources)
  const a29 = { w: 19, b: 28, T: 36 };
  // faces_improved4 checks
  let baseOK = 0, impOK = 0, winOK = 0, newLowerOK = 0;
  const pubFaces = facesImp.faces.map(f => f.face[0] + ',' + f.face[1]);
  const pubDiag = facesImp.diagonal.map(f => f.face[0] + ',' + f.face[1]);
  for (const f of facesImp.faces.concat(facesImp.diagonal)) {
    const [W, B] = f.face;
    const bl = baseline(W, B);
    if (bl === f.baseline) baseOK++; else problems.push(`[X6] face (${W},${B}) baseline pub ${f.baseline} vs mine ${bl}`);
    if (f.newLower > f.baseline) impOK++; else problems.push(`[X6] face (${W},${B}) not an improvement: ${f.newLower} <= ${f.baseline}`);
    const r = windowMax(W, B);
    if (r.max === f.newLower) newLowerOK++; else problems.push(`[X6] face (${W},${B}) newLower pub ${f.newLower} vs windowMax ${r.max}`);
    const [pd, px0, py0] = f.window;
    const lm = out.axes.X4b.labelMap[pd];
    const c = lm !== undefined ? windowCount(lm, px0, py0, W, B) : -1;
    if (c === f.newLower) winOK++; else problems.push(`[X6] face (${W},${B}) window count ${c} != newLower ${f.newLower}`);
    if (!(W >= 19 && W <= 32 && B >= 28 && B <= 58) && !(W === B && (W === 52 || W === 53))) problems.push(`[X6] face (${W},${B}) outside audited range`);
  }
  // completeness: audited range w=19..32, b=max(w,28)..58 — improved set must be exactly published
  let missed = [], falseClaims = 0, audited = 0, domOK = 0;
  for (let w = 19; w <= 32; w++) {
    for (let b = Math.max(w, 28); b <= 58; b++) {
      audited++;
      if (a29.w <= w && a29.b <= b) domOK++;
      const r = windowMax(w, b);
      const bl = baseline(w, b);
      const isImp = r.max > bl;
      const inPub = pubFaces.includes(w + ',' + b);
      if (isImp && !inPub) missed.push(`(${w},${b}): window ${r.max} > baseline ${bl}`);
      if (!isImp && inPub) falseClaims++;
    }
  }
  // diagonal completeness a=54..58 (52,53 published; check 54..58 not improvable beyond baseline)
  for (let a = 54; a <= 58; a++) {
    const r = windowMax(a, a);
    const bl = baseline(a, a);
    if (r.max > bl) missed.push(`(${a},${a}): window ${r.max} > baseline ${bl} (diagonal, not published)`);
  }
  out.axes.X6 = {
    baselineSources: srcs.length, baselineMatch: baseOK, improvementArithmetic: impOK,
    newLowerMatch: newLowerOK, windowAchieves: winOK,
    auditedFaces: audited, dominationOK: domOK, missedImprovements: missed, falseClaims,
    publishedFaces: pubFaces.length, publishedDiag: pubDiag.length,
  };
  note('X6', baseOK === 298 && impOK === 298 && newLowerOK === 298 && winOK === 298 && falseClaims === 0 && missed.length === 0,
    `baseline mismatches ${298 - baseOK}, missed improvements ${missed.length}, false claims ${falseClaims}`);
}

// ---------- verify_swfaces.txt / nesting_check.txt consistency ----------
{
  const lines = verifyPub.trim().split('\n');
  const okLines = lines.filter(l => l.includes('WITNESS-OK')).length;
  out.axes.X7 = { publishedVerifyLines: lines.length, witnessOK: okLines };
  note('X7', lines.length === 298 && okLines === 298, `published verify_swfaces lines ${lines.length}`);
  const nestOK = (nestingPub.match(/= True/g) || []).length;
  note('X7', nestingPub.includes('ALL 29 STEPS OK: True') && nestOK >= 58, 'nesting_check.txt format');
}

out.problems = problems;
out.finished = new Date().toISOString();
fs.writeFileSync(`${ROOT}/work/xcheck_out.json`, JSON.stringify(out, null, 1));
console.log(JSON.stringify({ axes: out.axes, problems: out.problems.slice(0, 40), nProblems: out.problems.length }, null, 1));
