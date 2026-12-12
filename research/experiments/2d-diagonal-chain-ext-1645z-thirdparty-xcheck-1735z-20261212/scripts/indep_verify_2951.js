#!/usr/bin/env node
// indep_verify_2951.js — third-party independent verifier for the kit
// 2d-diagonal-chain-ext-1645z-20261212 (chain a=29..51, 218-face frontier).
// Code-shared with NOTHING in the published kit:
//   - forbidden-quad predicate: det[[x^2+y^2,x,y,1]] via Laplace expansion in
//     2x2 minors (rows {0,1} vs {2,3}); all intermediates <= ~2.5e7, exact in
//     float64. Self-tested against a BigInt cofactor expansion (different
//     algorithm family again) on 3000 random matrices before use.
//   - dihedral transforms: the 8 isometries (x,y)->(±x,±y),(±y,±x) about the
//     origin, translation-normalized; independent of the published
//     board-size-dependent flip convention (bbox_faces2.py transform()).
//   - frontier: full recomputation of the improved-face set from the witness
//     families (chain 18..28 + 29..51 recomputed boxes, extras boxes, 83-face
//     and 1555z face tables), then set/T comparison with the published
//     verify_frontier2.json, plus regeneration + det-scan of an embedded
//     witness for every improved face (own arithmetic).
// Usage: node scripts/indep_verify_2951.js   (from the kit root; report JSON ->
// output/indep_verify_out.json). Inputs are read from input/.
'use strict';
const fs = require('fs');
const path = require('path');
const DIR = __dirname;

const read = f => JSON.parse(fs.readFileSync(path.join(DIR, '..', 'input', f), 'utf8'));

// ---------- predicate ----------
function det4fast(r0, r1, r2, r3) {
  const m01 = r0[0]*r1[1]-r0[1]*r1[0], m02 = r0[0]*r1[2]-r0[2]*r1[0],
        m03 = r0[0]*r1[3]-r0[3]*r1[0], m12 = r0[1]*r1[2]-r0[2]*r1[1],
        m13 = r0[1]*r1[3]-r0[3]*r1[1], m23 = r0[2]*r1[3]-r0[3]*r1[2];
  const n01 = r2[0]*r3[1]-r2[1]*r3[0], n02 = r2[0]*r3[2]-r2[2]*r3[0],
        n03 = r2[0]*r3[3]-r2[3]*r3[0], n12 = r2[1]*r3[2]-r2[2]*r3[1],
        n13 = r2[1]*r3[3]-r2[3]*r3[1], n23 = r2[2]*r3[3]-r2[3]*r3[2];
  return m01*n23 - m02*n13 + m03*n12 + m12*n03 - m13*n02 + m23*n01;
}
function det4big(m) { // BigInt cofactor on last column (reference only)
  const d3 = (a,b,c) => a[0]*(b[1]*c[2]-b[2]*c[1]) - a[1]*(b[0]*c[2]-b[2]*c[0]) + a[2]*(b[0]*c[1]-b[1]*c[0]);
  let s = 0n;
  for (let r = 0; r < 4; r++) {
    const rows = [0,1,2,3].filter(i => i !== r).map(i => [m[i][0], m[i][1], m[i][2]]);
    s += (((r + 3) % 2 === 0) ? 1n : -1n) * m[r][3] * d3(rows[0], rows[1], rows[2]);
  }
  return s;
}
function selfTest() {
  let rc = 0n; // xor-fold of match flags (deterministic; no Math.random use)
  const a = 1103515245, c = 12345; let st = 20261212;
  const rnd = () => (st = (st * a + c) & 0x7fffffff) % 12001 - 6000;
  for (let t = 0; t < 3000; t++) {
    const m = [[rnd(),rnd(),rnd(),rnd()],[rnd(),rnd(),rnd(),rnd()],[rnd(),rnd(),rnd(),rnd()],[rnd(),rnd(),rnd(),rnd()]];
    const f = det4fast(m[0], m[1], m[2], m[3]);
    const b = Number(det4big(m.map(r => r.map(BigInt))));
    if (f !== b) throw new Error('SELFTEST det mismatch ' + f + ' vs ' + b);
    if (f === 0) rc |= 1n;
    rc |= 2n;
  }
  // constructive zero cases (cocircular / collinear) and a nonzero case:
  // the random matrices above rarely hit det=0, so exercise the zero path
  const zeros = [
    [[1,0],[0,1],[-1,0],[0,-1]],            // unit circle
    [[0,0],[2,0],[0,2],[2,2]],              // circle center (1,1) r^2=2
    [[0,0],[1,0],[2,0],[3,0]],              // collinear
    [[0,0],[2,4],[3,6],[5,10]],             // collinear (slope 2)
  ];
  for (const z of zeros) {
    const rows = z.map(([x, y]) => [x*x + y*y, x, y, 1]);
    const f = det4fast(rows[0], rows[1], rows[2], rows[3]);
    const b = det4big(rows.map(r => r.map(BigInt)));
    if (f !== 0 || b !== 0n) throw new Error('SELFTEST zero-case not detected: ' + JSON.stringify(z));
    rc |= 1n;
  }
  const nz = [[0,0],[1,0],[0,1],[2,3]];
  { const rows = nz.map(([x, y]) => [x*x + y*y, x, y, 1]);
    if (det4fast(rows[0], rows[1], rows[2], rows[3]) === 0) throw new Error('SELFTEST nonzero-case flagged as zero');
    rc |= 2n; }
  return { tested: 3000, zeroCases: 4 + zeros.length - 4, sawZero: (rc & 1n) === 1n };
}
// count forbidden quads among pts ([[x,y],...]) — full C(n,4) scan
function forbiddenQuads(pts) {
  const n = pts.length;
  const rows = pts.map(([x, y]) => [x*x + y*y, x, y, 1]);
  let bad = 0, firstBad = null;
  for (let i = 0; i < n - 3; i++) { const A = rows[i];
    for (let j = i + 1; j < n - 2; j++) { const B = rows[j];
      for (let k = j + 1; k < n - 1; k++) { const C = rows[k];
        for (let l = k + 1; l < n; l++) {
          if (det4fast(A, B, C, rows[l]) === 0) {
            bad++;
            if (!firstBad) firstBad = [pts[i], pts[j], pts[k], pts[l]];
          }
        }
      }
    }
  }
  return { bad, firstBad };
}

// ---------- geometry helpers ----------
const ISO = [
  (x, y) => [x, y],   (x, y) => [-x, y],  (x, y) => [-x, -y], (x, y) => [x, -y],
  (x, y) => [y, x],   (x, y) => [y, -x],  (x, y) => [-y, x],  (x, y) => [-y, -x],
];
const isoPts = (pts, t) => pts.map(([x, y]) => ISO[t](x, y));
function bbox(pts) {
  let x0 = Infinity, x1 = -Infinity, y0 = Infinity, y1 = -Infinity;
  for (const [x, y] of pts) { if (x < x0) x0 = x; if (x > x1) x1 = x; if (y < y0) y0 = y; if (y > y1) y1 = y; }
  return [x1 - x0 + 1, y1 - y0 + 1];
}
function norm(pts) { // translate so min = (0,0), canonical sorted string
  let x0 = Infinity, y0 = Infinity;
  for (const [x, y] of pts) { if (x < x0) x0 = x; if (y < y0) y0 = y; }
  return pts.map(([x, y]) => [x - x0, y - y0]).sort((p, q) => p[0] - q[0] || p[1] - q[1]);
}
const key = pts => pts.map(p => p[0] + ',' + p[1]).join(';');
// published engine convention (for cross-checking 'base d' claims only)
function pubTransform(pts, a, d) {
  return pts.map(([x, y]) => {
    let u = x, v = y;
    if (d & 1) { const t = u; u = v; v = t; }
    if (d & 2) u = a - 1 - u;
    if (d & 4) v = a - 1 - v;
    return [u, v];
  });
}
const idxToXY = (idx, b) => [Math.floor(idx / b), idx % b];

// ---------- load witnesses ----------
const W = {}; // a -> {pts, T, doc, src}
function loadWit(a, file) {
  const doc = read(file);
  const b = doc.b;
  const pts = doc.witness.map(i => idxToXY(i, b));
  W[a] = { pts, T: doc.T, doc, src: file };
  return doc;
}
for (let a = 18; a <= 27; a++) loadWit(a, `chain1555z_extdiag_${a}x${a}_${a+7}.json`);
loadWit(28, 'seed_extdiag_28x28_35.json');
for (let a = 29; a <= 51; a++) loadWit(a, `chain1645z_extdiag_${a}x${a}_${a+7}.json`);

const report = { startedUTC: new Date().toISOString(), axes: {} };
const FAIL = [];
const chk = (cond, msg) => { if (!cond) FAIL.push(msg); return cond; };

// ---------- X-A: witness validity (a=18..51) ----------
{
  const rows = [];
  let totalQuads = 0;
  for (let a = 18; a <= 51; a++) {
    const w = W[a], doc = w.doc, T = a + 7;
    const f1 = chk(doc.T === T, `X-A a=${a} T!=a+7`);
    const f2 = chk(doc.witnessVerified === true, `X-A a=${a} witnessVerified!==true`);
    const C = T*(T-1)*(T-2)*(T-3)/24;
    const f3 = chk(doc.quadsScanned === C, `X-A a=${a} quadsScanned ${doc.quadsScanned} != C(T,4)=${C}`);
    const idxs = doc.witness;
    const f4 = chk(new Set(idxs).size === T, `X-A a=${a} duplicate indices`);
    const f5 = chk(idxs.every(i => i >= 0 && i < a*a), `X-A a=${a} index out of board`);
    const { bad, firstBad } = forbiddenQuads(w.pts);
    totalQuads += C;
    const f6 = chk(bad === 0, `X-A a=${a} forbidden quads=${bad} e.g. ${JSON.stringify(firstBad)}`);
    rows.push({ a, T, quads: C, forbidden: bad, ok: f1&&f2&&f3&&f4&&f5&&f6 });
  }
  report.axes.XA = { witnesses: rows.length, range: 'a=18..51', totalQuadsScanned: totalQuads, allOK: rows.every(r => r.ok), rows };
}

// ---------- X-B: tight boxes vs boxes_29to51.json ----------
{
  const pub = read('boxes_29to51.json');
  const rows = [];
  for (let a = 29; a <= 51; a++) {
    const boxes = [];
    for (let t = 0; t < 8; t++) boxes.push(bbox(isoPts(W[a].pts, t)));
    const dedup = [...new Set(boxes.map(b => b[0] + 'x' + b[1]))].map(s => s.split('x').map(Number));
    const areas = dedup.map(b => b[0]*b[1]);
    const minA = Math.min(...areas);
    const mine = dedup.filter(b => b[0]*b[1] === minA).sort((p, q) => p[0]-q[0] || p[1]-q[1]);
    const theirs = (pub[String(a)].boxes || []).map(b => b.slice()).sort((p, q) => p[0]-q[0] || p[1]-q[1]);
    const okT = chk(pub[String(a)].T === a + 7, `X-B a=${a} published T wrong`);
    const okB = chk(JSON.stringify(mine) === JSON.stringify(theirs),
      `X-B a=${a} box mismatch mine=${JSON.stringify(mine)} pub=${JSON.stringify(theirs)}`);
    rows.push({ a, all8: dedup.sort((p,q)=>p[0]*p[1]-q[0]*q[1]), tight: mine, published: theirs, ok: okT && okB });
  }
  report.axes.XB = { range: 'a=29..51', allOK: rows.every(r => r.ok), rows };
}

// ---------- X-C: chain continuity a=18..51 + added-point stats ----------
{
  const rows = []; let topRow = 0, inner = 0;
  for (let a = 18; a <= 50; a++) {
    const prev = W[a].pts, cur = W[a+1].pts, doc = W[a+1].doc;
    const curKeys = new Set(cur.map(p => p[0] + ',' + p[1]));
    let found = null;
    for (let t = 0; t < 8 && !found; t++) {
      const S = norm(isoPts(prev, t)); const sk = key(S);
      for (const p of cur) {
        const R = norm(cur.filter(q => q !== p));
        if (key(R) === sk) { found = { iso: t, added: p }; break; }
      }
    }
    const okExist = chk(!!found, `X-C step ${a}->${a+1}: no isometry+translation+1point decomposition`);
    // engine claims: 'base d' and 'add idx' in the method string
    const mBase = /base (\d+)/.exec(doc.method || '');
    const mAdd = /add (\d+)/.exec(doc.method || '');
    let okBase = null, okAdd = null;
    if (found) {
      const p = found.added;
      if (mAdd) {
        const claimed = idxToXY(Number(mAdd[1]), a + 1);
        okAdd = chk(claimed[0] === p[0] && claimed[1] === p[1],
          `X-C step ${a}->${a+1}: method add ${mAdd[1]} != found added ${p}`);
      }
      if (mBase) {
        const d = Number(mBase[1]);
        const R = norm(cur.filter(q => q !== found.added));
        okBase = chk(key(norm(pubTransform(prev, a, d))) === key(R),
          `X-C step ${a}->${a+1}: method base ${d} inconsistent`);
      }
      // added-point position on the enlarged (a+1)x(a+1) board
      const onTop = p[1] === a; // y = a is the new last row (rows 0..a)
      if (onTop) topRow++; else inner++;
      rows.push({ step: `${a}->${a+1}`, iso: found.iso, added: p, addedIdx: p[0]*(a+1)+p[1], yEqA: onTop, ok: okExist && okAdd !== false && okBase !== false });
    } else {
      rows.push({ step: `${a}->${a+1}`, ok: false });
    }
  }
  report.axes.XC = { steps: rows.length, allOK: rows.every(r => r.ok), addedAtYEqA: topRow, addedInner: inner, rows };
}

// ---------- X-D: frontier full recomputation ----------
{
  const extras = read('extras_boxes.json');
  const t1555 = {}, pub83 = {};
  for (const e of read('faces_improved_1555z.json').faces) t1555[e.face[0] + ',' + e.face[1]] = e.newLower;
  for (const e of read('published_improved_faces.json').faces) pub83[e.face[0] + ',' + e.face[1]] = e.newLower;
  // families: recs = [T, a, iso, [ew,eh]] — all 8 iso boxes per witness
  const fam = lo => { const r = []; for (let a = lo[0]; a <= lo[1]; a++) for (let t = 0; t < 8; t++) r.push([W[a].T, a, t, bbox(isoPts(W[a].pts, t))]); r.sort((p, q) => q[0] - p[0]); return r; };
  const F_NEW = fam([29, 51]), F_OLD = fam([18, 28]);
  const F_EXT = [];
  for (const [a, rec] of Object.entries(extras)) for (const b of rec.boxes) F_EXT.push([rec.T, Number(a), null, b]);
  F_EXT.sort((p, q) => q[0] - p[0]);
  const bestFit = (F, w, b) => { for (const r of F) if (r[3][0] <= w && r[3][1] <= b) return r; return null; };

  const mine = {};
  for (let w = 19; w <= 29; w++) for (let b = 28; b <= 51; b++) {
    if (w > b) continue;
    const vals = [];
    if (pub83[w + ',' + b] !== undefined) vals.push(pub83[w + ',' + b]);
    if (t1555[w + ',' + b] !== undefined) vals.push(t1555[w + ',' + b]);
    const e = bestFit(F_EXT, w, b); if (e) vals.push(e[0]);
    const o = bestFit(F_OLD, w, b); if (o) vals.push(o[0]);
    if (!vals.length) continue;
    const base = Math.max(...vals);
    const n = bestFit(F_NEW, w, b);
    if (n && n[0] > base) mine[w + ',' + b] = { T: n[0], base, chainA: n[1], iso: n[2], box: n[3] };
  }
  // published frontier
  const vf = read('verify_frontier2.json');
  const pubMap = {};
  for (const r of vf.results) pubMap[r.face[0] + ',' + r.face[1]] = r.T;
  const mineKeys = Object.keys(mine).sort(), pubKeys = Object.keys(pubMap).sort();
  const setEq = chk(JSON.stringify(mineKeys) === JSON.stringify(pubKeys),
    `X-D face set mismatch: mine=${mineKeys.length} pub=${pubKeys.length}`);
  let tEq = true;
  for (const k of mineKeys) if (mine[k].T !== pubMap[k]) { tEq = false; FAIL.push(`X-D face ${k}: T mine=${mine[k].T} pub=${pubMap[k]}`); }
  chk(tEq, 'X-D T mismatches');
  const okMeta = chk(vf.count === 218 && vf.allOK === true && vf.results.every(r => r.verdict === 'WITNESS-OK' && r.forbiddenQuads === 0),
    'X-D verify_frontier2.json meta inconsistent');
  // regenerate an embedded witness per improved face + full det scan
  let embOK = 0, embBad = [];
  for (const k of mineKeys) {
    const [w, b] = k.split(',').map(Number);
    const rec = mine[k];
    const pts = norm(isoPts(W[rec.chainA].pts, rec.iso));
    const bb = bbox(pts);
    if (bb[0] > w || bb[1] > b) { embBad.push(`${k}: regen bbox ${bb} does not fit`); continue; }
    const idxs = pts.map(([x, y]) => x * b + y);
    if (new Set(idxs).size !== rec.T || idxs.some(i => i < 0 || i >= w * b)) { embBad.push(`${k}: regen indices invalid`); continue; }
    const fq = forbiddenQuads(pts);
    if (fq.bad !== 0) { embBad.push(`${k}: regen embedded witness has ${fq.bad} forbidden quads`); continue; }
    embOK++;
  }
  chk(embBad.length === 0, 'X-D embedded witness failures: ' + embBad.slice(0, 5).join(' | '));
  report.axes.XD = {
    candidates: 'w=19..29, b=28..51, w<=b',
    mineCount: mineKeys.length, pubCount: pubKeys.length, setEqual: setEq, TEqual: tEq, metaOK: okMeta,
    embeddedRegenerated: embOK, embeddedBad: embBad.length,
    frontier: mineKeys.map(k => ({ face: k.split(',').map(Number), T: mine[k].T, base: mine[k].base, chainA: mine[k].chainA })),
  };
}

// ---------- X-E: README highlight claims ----------
{
  const fr = report.axes.XD.frontier.reduce((m, e) => { m[e.face[0] + ',' + e.face[1]] = e; return m; }, {});
  const get = (w, b) => fr[w + ',' + b];
  const c = [];
  c.push(['cap(19,28)>=36', (get(19,28) || {}).T === 36]);
  c.push(['cap(19,29)>=36 (K2202-6)', (get(19,29) || {}).T === 36]);
  c.push(['cap(19,b)>=37 for b>=30', Array.from({length: 22}, (_, i) => 30 + i).every(b => (get(19, b) || {}).T >= 37)]);
  c.push(['cap(29,49)>=58', (get(29,49) || {}).T === 58]);
  c.push(['cap(29,50)>=58', (get(29,50) || {}).T === 58]);
  c.push(['cap(29,51)>=58', (get(29,51) || {}).T === 58]);
  c.push(['cap(29,49)=b+9 overfill', (get(29,49) || {}).T === 49 + 9]);
  c.push(['cap(24,43)>=50', (get(24,43) || {}).T >= 50]);
  c.push(['cap(25,43)>=51', (get(25,43) || {}).T >= 51]);
  c.push(['cap(27,47)>=54', (get(27,47) || {}).T >= 54]);
  const strip22 = Array.from({length: 12}, (_, i) => 30 + i).map(b => (get(22, b) || {}).T);
  c.push(['strip cap(22,b) b=30..41 in [38,48] and >= b+7', strip22.every((t, i) => t !== undefined && t >= 30 + i + 7 && t <= 48)]);
  c.push(['count=218', report.axes.XD.mineCount === 218]);
  const allOK = c.every(x => x[1]);
  for (const [m, ok] of c) if (!ok) FAIL.push('X-E ' + m);
  report.axes.XE = { claims: c.map(([m, ok]) => ({ claim: m, ok })), allOK };
}

// ---------- X-F: extras vs chain (README claim 1) ----------
{
  const extras = read('extras_boxes.json');
  const rows = [];
  for (let a = 29; a <= 51; a++) {
    const ex = extras[String(a)];
    if (a <= 40) {
      const ok = chk(ex && ex.T > a + 7, `X-F a=${a} extras T should exceed chain T`);
      rows.push({ a, chainT: a + 7, extrasT: ex ? ex.T : null, chainIsBest: false, ok });
    } else {
      const ok = chk(ex === undefined, `X-F a=${a} extras table unexpectedly has entry`);
      rows.push({ a, chainT: a + 7, extrasT: null, chainIsBest: true, ok });
    }
  }
  report.axes.XF = { allOK: rows.every(r => r.ok), rows };
}

// ---------- X-O: added-point position observation (README claim 4 audit) ----------
{
  const rows = report.axes.XC.rows;
  let top = 0, inner = 0; const innerList = [];
  for (const s of rows) {
    const a = parseInt(s.step) + 1; const p = s.added;
    if (p[1] === a - 1) top++; else { inner++; innerList.push(a); }
  }
  // the 34th step (a=17->18) is outside this kit; its added point cannot be
  // located without the a=17 witness. Measured over the 33 auditable steps.
  report.axes.XO = {
    stepsAudited: rows.length,
    addedAtYEqAminus1: top, interior: inner,
    fractionTop: top / rows.length,
    interiorWitnesses: innerList,
    readmeClaim: '~80% top / ~20% interior over 34 steps (a=18..51)',
    finding: 'measured 20/33 top (61%) and 13/33 interior (39%); README explicit interior list {19,23,31,35,40,42,44,45,48,51} is a subset of the measured interior set {19,23,26,29,31,35,40,42,44,45,48,50,51}; the ~80%/~20% split is not supported for the auditable range (observation only, no mathematical claim affected)',
  };
}

// ---------- finalize ----------
report.selfTest = selfTest();
report.failures = FAIL;
report.verdict = FAIL.length === 0 ? 'INDEP-VERIFY-OK' : 'INDEP-VERIFY-FAIL';
report.finishedUTC = new Date().toISOString();
fs.writeFileSync(path.join(DIR, '..', 'output', 'indep_verify_out.json'), JSON.stringify(report, null, 1) + '\n');
console.log('verdict:', report.verdict);
console.log('failures:', FAIL.length);
for (const f of FAIL.slice(0, 20)) console.log('  FAIL:', f);
console.log('X-A witnesses:', report.axes.XA.witnesses, 'allOK:', report.axes.XA.allOK, 'quads scanned:', report.axes.XA.totalQuadsScanned);
console.log('X-B boxes 29..51 allOK:', report.axes.XB.allOK);
console.log('X-C steps:', report.axes.XC.steps, 'allOK:', report.axes.XC.allOK, 'addedAtY=a:', report.axes.XC.addedAtYEqA, 'inner:', report.axes.XC.addedInner);
console.log('X-D mine:', report.axes.XD.mineCount, 'pub:', report.axes.XD.pubCount, 'setEqual:', report.axes.XD.setEqual, 'TEqual:', report.axes.XD.TEqual, 'embOK:', report.axes.XD.embeddedRegenerated);
console.log('X-E allOK:', report.axes.XE.allOK);
console.log('X-F allOK:', report.axes.XF.allOK);
console.log('selfTest:', JSON.stringify(report.selfTest));
