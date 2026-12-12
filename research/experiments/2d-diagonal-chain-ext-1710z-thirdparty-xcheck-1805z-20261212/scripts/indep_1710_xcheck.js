// Independent third-party xcheck of 2d-diagonal-chain-ext-1710z-20261212
// Long-term lane 1805z. Same independent predicate as the window xcheck (float64-exact det).
'use strict';
const fs = require('fs');
const path = require('path');
const crypto = require('crypto');
const ROOT = '/home/user/kit_1710z';
const SW = '/home/user/kit_sw1735z'; // baseline sources + chain witnesses already fetched

function readJSON(p) { return JSON.parse(fs.readFileSync(p, 'utf8')); }
function gitBlobSHA(d) { const h = crypto.createHash('sha1'); h.update('blob ' + Buffer.byteLength(d) + '\0'); h.update(d); return h.digest('hex'); }
function key(pts) { return pts.map(p => p[0] + ',' + p[1]).sort().join(';'); }

const out = { started: new Date().toISOString(), axes: {} };
const problems = [];
function note(axis, ok, msg) { if (!ok) problems.push(`[${axis}] ${msg}`); }

// predicate (identical math to window xcheck, independent of published code)
function forbiddenQuads(pts) {
  const n = pts.length;
  const X = new Float64Array(n), xs = new Float64Array(n), ys = new Float64Array(n);
  for (let i = 0; i < n; i++) { xs[i] = pts[i][0]; ys[i] = pts[i][1]; X[i] = pts[i][0] * pts[i][0] + pts[i][1] * pts[i][1]; }
  const m = new Map();
  for (let i = 0; i < n; i++) for (let j = i + 1; j < n; j++) for (let k = j + 1; k < n; k++)
    m.set(i * 1000000 + j * 1000 + k, xs[i] * (ys[j] - ys[k]) - ys[i] * (xs[j] - xs[k]) + (xs[j] * ys[k] - xs[k] * ys[j]));
  let forbidden = 0;
  for (let i = 0; i < n; i++) for (let j = i + 1; j < n; j++) for (let k = j + 1; k < n; k++) {
    const mijk = m.get(i * 1000000 + j * 1000 + k);
    for (let l = k + 1; l < n; l++) {
      const det = X[i] * m.get(j * 1000000 + k * 1000 + l) - X[j] * m.get(i * 1000000 + k * 1000 + l)
        + X[k] * m.get(i * 1000000 + j * 1000 + l) - X[l] * mijk;
      if (det === 0) forbidden++;
    }
  }
  return forbidden;
}

// ---------- load ----------
const chain = {};
for (let a = 52; a <= 58; a++) {
  const j = readJSON(`${ROOT}/pub/extdiag_${a}x${a}_${a + 7}.json`);
  chain[a] = { T: j.T, method: j.method, pts: j.witness.map((i) => [Math.floor(i / a), i % a]), raw: j };
}
const seed51 = readJSON(`${SW}/chain/extdiag_51.json`); // 1710z kit seed = 1645z published extdiag_51x51_58.json (byte-exact, X1-pinned there)
const seedPts = seed51.witness.map((i) => [Math.floor(i / 51), i % 51]);
const boxes = readJSON(`${ROOT}/pub/boxes_52to58.json`);
const faces3 = readJSON(`${ROOT}/pub/faces_improved3.json`);
const det52 = fs.readFileSync(`${ROOT}/pub/det52_rerun.json`, 'utf8');
const detTxt = fs.readFileSync(`${ROOT}/pub/determinism.txt`, 'utf8');
const vw = fs.readFileSync(`${ROOT}/pub/verify_witness_52to58.txt`, 'utf8');
const pins = readJSON(`${ROOT}/pins.json`);

// ---------- X1: transport pins ----------
{
  let checked = 0, mismatch = 0;
  for (const [name, sha] of Object.entries(pins)) {
    const local = `${ROOT}/pub/${name}`;
    if (!fs.existsSync(local)) { mismatch++; problems.push(`[X1] missing ${name}`); continue; }
    if (gitBlobSHA(fs.readFileSync(local, 'utf8')) !== sha) { mismatch++; problems.push(`[X1] blob mismatch ${name}`); }
    checked++;
  }
  out.axes.X1 = { checked, mismatch };
  note('X1', mismatch === 0, `${mismatch} blob mismatches`);
}

// ---------- X2: chain witnesses a=52..58 ----------
{
  let ok = 0;
  for (let a = 52; a <= 58; a++) {
    const f = forbiddenQuads(chain[a].pts);
    const nOk = chain[a].pts.length === a + 7 && chain[a].T === a + 7;
    if (f === 0 && nOk) ok++; else problems.push(`[X2] a=${a} forbidden=${f} n=${chain[a].pts.length}`);
  }
  // seed nesting 51->52 + added point matches method
  const A = new Set(seedPts.map(p => p[0] + ',' + p[1]));
  let added = null, subset = true;
  for (const p of chain[52].pts) { const s = p[0] + ',' + p[1]; if (!A.has(s)) { if (added) subset = false; else added = p; } }
  const mm = /add (\d+)/.exec(chain[52].method || '');
  const idx = mm ? parseInt(mm[1], 10) : -1;
  const methodOK = added && idx >= 0 && added[0] === Math.floor(idx / 52) && added[1] === idx % 52;
  // added points observation from README (a=52..58)
  const readmeAdded = { 52: [14, 51], 53: [31, 7], 54: [22, 53], 55: [31, 49], 56: [27, 55], 57: [16, 56], 58: [25, 57] };
  let addedObsOK = 0;
  for (let a = 52; a <= 58; a++) {
    const mm2 = /add (\d+)/.exec(chain[a].method || '');
    if (!mm2) { problems.push(`[X2] a=${a} no add in method`); continue; }
    const i2 = parseInt(mm2[1], 10);
    const p = [Math.floor(i2 / a), i2 % a];
    if (p[0] === readmeAdded[a][0] && p[1] === readmeAdded[a][1]) addedObsOK++; else problems.push(`[X2] a=${a} added ${p} != README ${readmeAdded[a]}`);
  }
  out.axes.X2 = { valid: ok, seedNesting: subset && !!added, added52: added, methodMatch52: methodOK, addedPointsObs: addedObsOK };
  note('X2', ok === 7 && subset && methodOK && addedObsOK === 7, 'chain witness failures');
}

// ---------- X3: determinism records consistency ----------
{
  // det52_rerun.json contains a JSON blob; its witness must equal extdiag_52's witness, method, quadsScanned
  const m = /JSON (\{.*\})/s.exec(det52);
  let blobOK = false, witOK = false, methOK = false, quadOK = false;
  if (m) {
    const j = JSON.parse(m[1]);
    blobOK = j.a === 52 && j.T === 59;
    witOK = JSON.stringify(j.witness) === JSON.stringify(chain[52].raw.witness);
    methOK = j.method === chain[52].raw.method;
    quadOK = j.quadsScanned === chain[52].raw.quadsScanned;
  }
  const detClaim = detTxt.includes('witness array identical') && detTxt.includes('quadsScanned identical: 455126');
  const enginePin = detTxt.includes('1d593d7c');
  out.axes.X3 = { rerunBlob: blobOK, witnessIdentical: witOK, methodIdentical: methOK, quadsIdentical: quadOK, detClaim, enginePin };
  note('X3', blobOK && witOK && methOK && quadOK, 'determinism record inconsistency');
  note('X3', detClaim && enginePin, 'determinism.txt claims');
}

// ---------- X4: tight boxes recomputation ----------
{
  // tight box of witness under dihedral 8: for each transform, bbox dims; collect distinct dim pairs
  const N = (a) => a;
  const TR = [
    (x, y, n) => [x, y],
    (x, y, n) => [n - 1 - y, x],
    (x, y, n) => [n - 1 - x, n - 1 - y],
    (x, y, n) => [y, n - 1 - x],
    (x, y, n) => [n - 1 - x, y],
    (x, y, n) => [x, n - 1 - y],
    (x, y, n) => [y, x],
    (x, y, n) => [n - 1 - y, n - 1 - x],
  ];
  let ok = 0;
  const myBoxes = {};
  for (let a = 52; a <= 58; a++) {
    const dims = new Set();
    for (const t of TR) {
      const q = chain[a].pts.map(p => t(p[0], p[1], a));
      const xs = q.map(p => p[0]), ys = q.map(p => p[1]);
      const w = Math.max(...xs) - Math.min(...xs) + 1, h = Math.max(...ys) - Math.min(...ys) + 1;
      dims.add(w + ',' + h); dims.add(h + ',' + w);
    }
    const mine = [...dims].map(s => s.split(',').map(Number));
    const pub = boxes[String(a)].boxes;
    const pubS = new Set(pub.map((b) => b[0] + ',' + b[1]));
    const same = mine.every((b) => pubS.has(b[0] + ',' + b[1])) && pub.every((b) => dims.has(b[0] + ',' + b[1]));
    myBoxes[a] = mine;
    if (same && boxes[String(a)].T === a + 7) ok++; else problems.push(`[X4] a=${a} boxes pub ${JSON.stringify(pub)} vs mine ${JSON.stringify(mine)}`);
  }
  out.axes.X4 = { boxesOK: ok, myBoxes };
  note('X4', ok === 7, 'tight box mismatches');
}

// ---------- X5: 28 faces arithmetic + fw3 witnesses ----------
{
  // baseline machinery (sources published BEFORE 1710z: exclude faces_improved3 + chain boxes 52..58)
  const fw2 = readJSON(`${SW}/base/verify_frontier2.json`);
  const f1555 = readJSON(`${SW}/base/faces_improved_1555z.json`);
  const f1520 = readJSON(`${SW}/base/published_improved_faces.json`);
  const extras = readJSON(`${SW}/base/extras_boxes.json`);
  const chainBoxes2951 = readJSON(`${SW}/base/boxes_29to51.json`);
  const srcs = [];
  for (const r of fw2.results) srcs.push({ w: r.face[0], b: r.face[1], T: r.T });
  for (const r of f1555.faces) srcs.push({ w: r.face[0], b: r.face[1], T: r.newLower });
  for (const r of f1520.faces) srcs.push({ w: r.face[0], b: r.face[1], T: r.newLower });
  for (const [a, e] of Object.entries(extras)) for (const bx of e.boxes) srcs.push({ w: bx[0], b: bx[1], T: e.T });
  for (const [a, e] of Object.entries(chainBoxes2951)) for (const bx of e.boxes) srcs.push({ w: bx[0], b: bx[1], T: e.T });
  const newBoxes = [];
  for (const [a, e] of Object.entries(boxes)) for (const bx of e.boxes) newBoxes.push({ w: bx[0], b: bx[1], T: e.T });
  const fit = (s, W, B) => (s.w <= W && s.b <= B) || (s.w <= B && s.b <= W);
  const baselinePrior = (W, B) => Math.max(0, ...srcs.filter(s => fit(s, W, B)).map(s => s.T));
  const newFit = (W, B) => Math.max(0, ...newBoxes.filter(s => fit(s, W, B)).map(s => s.T));

  let baseOK = 0, impOK = 0, witValid = 0, witEmbed = 0, tOK = 0, fwFiles = 0;
  for (const f of faces3.faces) {
    const [W, B] = f.face;
    const bl = baselinePrior(W, B);
    if (bl === f.baseline) baseOK++; else problems.push(`[X5] face (${W},${B}) baseline pub ${f.baseline} vs mine ${bl}`);
    if (f.newLower > f.baseline) impOK++; else problems.push(`[X5] face (${W},${B}) not improvement`);
    // find fw3 file
    const cand = fs.readdirSync(`${ROOT}/pub`).find(n => n.startsWith(`fw3_${W}x${B}_`));
    if (!cand) { problems.push(`[X5] no fw3 file for (${W},${B})`); continue; }
    fwFiles++;
    const j = readJSON(`${ROOT}/pub/${cand}`);
    if (j.a !== W || j.b !== B || j.T !== f.newLower) { problems.push(`[X5] fw3 ${cand} header mismatch`); continue; }
    tOK++;
    const pts = j.witness.map((i) => [Math.floor(i / B), i % B]); // idx = x*b + y (column-major, 2nd axis)
    let okb = true; const seen = new Set();
    for (const [x, y] of pts) { if (!(x >= 0 && x < W && y >= 0 && y < B)) okb = false; const s = x + ',' + y; if (seen.has(s)) okb = false; seen.add(s); }
    if (pts.length !== j.T) okb = false;
    const forb = forbiddenQuads(pts);
    if (okb && forb === 0) witValid++; else problems.push(`[X5] fw3 ${cand} bounds=${okb} forbidden=${forb}`);
    // embedding check: witness == chain witness (source a) restricted to box, dihedral f.dihedral, translated
    const srcA = parseInt((/chain a=(\d+)/.exec(f.source || j.method || '') || [0, 0])[1], 10);
    const mmB = /box \[(\d+), (\d+)\]/.exec(j.method || '');
    if (srcA >= 52 && mmB) {
      const bw = +mmB[1], bh = +mmB[2];
      const src = chain[srcA].pts;
      // restrict to tight box at dihedral 0 first: points with x < bw, y < bh? tight box origin unknown; try all offsets
      // simpler: the embedding is the chain witness points within some bw x bh window, translated. Find the window.
      let found = false;
      for (let x0 = 0; x0 + bw <= srcA && !found; x0++) for (let y0 = 0; y0 + bh <= srcA; y0++) {
        const r = src.filter(p => p[0] >= x0 && p[0] < x0 + bw && p[1] >= y0 && p[1] < y0 + bh).map(p => [p[0] - x0, p[1] - y0]);
        if (r.length === j.T && key(r) === key(pts)) { found = true; break; }
      }
      if (found) witEmbed++; else problems.push(`[X5] fw3 ${cand} not a window restriction of chain a=${srcA}`);
    } else problems.push(`[X5] fw3 ${cand} cannot parse source/box`);
  }
  // completeness: audited range w=29..32, b=49..58 (b>=w): improved == published
  const missed = []; let falseClaims = 0, audited = 0;
  const pubSet = new Set(faces3.faces.map(f => f.face[0] + ',' + f.face[1]));
  for (let w = 29; w <= 32; w++) for (let b = Math.max(w, 49); b <= 58; b++) {
    audited++;
    const nf = newFit(w, b), bl = baselinePrior(w, b);
    const isImp = nf > bl;
    const inPub = pubSet.has(w + ',' + b);
    if (isImp && !inPub) missed.push(`(${w},${b}): newfit ${nf} > baseline ${bl}`);
    if (!isImp && inPub) falseClaims++;
  }
  // overfill arithmetic from README
  const overfill = (newFit(32, 52) === 60) && (newFit(32, 54) === 62);
  out.axes.X5 = { faces: faces3.faces.length, baselineMatch: baseOK, improvementArithmetic: impOK, fwFiles, headerT: tOK, witnessValid: witValid, witnessEmbedding: witEmbed, audited, missedImprovements: missed, falseClaims, overfill };
  note('X5', baseOK === 28 && impOK === 28 && witValid === 28 && witEmbed === 28 && falseClaims === 0 && missed.length === 0 && overfill, 'face/witness failures');
}

// ---------- X6: verify_witness_52to58.txt ----------
{
  const lines = vw.trim().split('\n');
  let ok = 0;
  for (const l of lines) {
    const m = /a=(\d+) (\{.*\})/.exec(l);
    if (!m) continue;
    const j = JSON.parse(m[2]);
    const a = +m[1];
    if (j.T === a + 7 && j.forbiddenQuads === 0 && j.verdict === 'WITNESS-OK') ok++;
  }
  out.axes.X6 = { lines: lines.length, ok };
  note('X6', lines.length === 7 && ok === 7, 'verify_witness txt');
}

out.problems = problems;
out.finished = new Date().toISOString();
fs.writeFileSync(`${ROOT}/work/xcheck1710_out.json`, JSON.stringify(out, null, 1));
console.log(JSON.stringify({ axes: out.axes, problems: problems.slice(0, 30), nProblems: problems.length }, null, 1));
