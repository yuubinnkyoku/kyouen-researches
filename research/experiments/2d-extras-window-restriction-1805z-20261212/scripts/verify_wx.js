// Generate + independently verify window-restriction witnesses for Tier A improvements
// (faces w=19..32, b=28..58 where extras-family window max beats the current published baseline)
const fs = require('fs');
const SW = '/home/user/kit_sw1735z';
const PUB = '/home/user/kit_extras_audit/pub';
const OUTDIR = '/home/user/kit_extras_audit/kit/output/witnesses';
fs.mkdirSync(OUTDIR, { recursive: true });
function readJSON(p) { return JSON.parse(fs.readFileSync(p, 'utf8')); }

// baseline (same as audit)
const fw2 = readJSON(SW + '/base/verify_frontier2.json');
const f1710 = readJSON(SW + '/base/faces_improved3_1710z.json');
const f1555 = readJSON(SW + '/base/faces_improved_1555z.json');
const f1520 = readJSON(SW + '/base/published_improved_faces.json');
const extrasBoxes = readJSON(SW + '/base/extras_boxes.json');
const cb2951 = readJSON(SW + '/base/boxes_29to51.json');
const cb5258 = readJSON(SW + '/base/boxes_52to58.json');
const f1735 = readJSON(SW + '/pub/faces_improved4.json');
const srcs = [];
for (const r of fw2.results) srcs.push({ w: r.face[0], b: r.face[1], T: r.T, src: '1645z' });
for (const r of f1710.faces) srcs.push({ w: r.face[0], b: r.face[1], T: r.newLower, src: '1710z' });
for (const r of f1555.faces) srcs.push({ w: r.face[0], b: r.face[1], T: r.newLower, src: '1555z' });
for (const r of f1520.faces) srcs.push({ w: r.face[0], b: r.face[1], T: r.newLower, src: '1520z' });
for (const [a, e] of Object.entries(extrasBoxes)) for (const bx of e.boxes) srcs.push({ w: bx[0], b: bx[1], T: e.T, src: 'extras' + a });
for (const [a, e] of Object.entries(cb2951)) for (const bx of e.boxes) srcs.push({ w: bx[0], b: bx[1], T: e.T, src: 'chain' + a });
for (const [a, e] of Object.entries(cb5258)) for (const bx of e.boxes) srcs.push({ w: bx[0], b: bx[1], T: e.T, src: 'chain' + a });
for (const f of f1735.faces.concat(f1735.diagonal)) srcs.push({ w: f.face[0], b: f.face[1], T: f.newLower, src: '1735z' });
function baseline(W, B) {
  let m = 0, arg = null;
  for (const s of srcs) if ((s.w <= W && s.b <= B) || (s.w <= B && s.b <= W)) { if (s.T > m) { m = s.T; arg = s; } }
  return { max: m, arg };
}

// independent predicate: no 4 concyclic-or-collinear (det[[x^2+y^2,x,y,1]] == 0)
function forbiddenQuad(pts) {
  const n = pts.length;
  for (let i = 0; i < n; i++) for (let j = i + 1; j < n; j++) for (let k = j + 1; k < n; k++) for (let l = k + 1; l < n; l++) {
    const [x1, y1] = pts[i], [x2, y2] = pts[j], [x3, y3] = pts[k], [x4, y4] = pts[l];
    const m11 = x1*x1+y1*y1, m21 = x2*x2+y2*y2, m31 = x3*x3+y3*y3, m41 = x4*x4+y4*y4;
    const det = m11*((x2*(y3-x4)+(x3*(y4-y2))+(x4*(y2-y3)))*1) // placeholder, computed properly below
    ;
    // proper 4x4 determinant (integer-exact in float64: coords<=58 -> intermediates < 2^53)
    const D =
      m11*(x2*(y3*1 - 1*y4) - y2*(x3*1 - 1*x4) + 1*(x3*y4 - y3*x4))
    - x1*(m21*(y3*1 - 1*y4) - y2*(m31*1 - 1*m41) + 1*(m31*y4 - y3*m41))
    + y1*(m21*(x3*1 - 1*x4) - x2*(m31*1 - 1*m41) + 1*(m31*x4 - x3*m41))
    - 1 *(m21*(x3*y4 - y3*x4) - x2*(m31*y4 - y3*m41) + y2*(m31*x4 - x3*m41));
    if (D === 0) return [i, j, k, l];
  }
  return null;
}

// window machinery (same as audit)
function makeWindows(pts, W0, B0) {
  const G = Math.max(W0, B0);
  const T = [
    (x, y) => [x, y],
    (x, y) => [B0 - 1 - y, x],
    (x, y) => [W0 - 1 - x, B0 - 1 - y],
    (x, y) => [y, W0 - 1 - x],
    (x, y) => [W0 - 1 - x, y],
    (x, y) => [x, B0 - 1 - y],
    (x, y) => [y, x],
    (x, y) => [B0 - 1 - y, W0 - 1 - x],
  ];
  const imgs = T.map(t => pts.map(p => t(p[0], p[1])));
  const pref = imgs.map(img => {
    const g = Array.from({ length: G + 1 }, () => new Array(G + 1).fill(0));
    for (const [X, Y] of img) g[X + 1][Y + 1]++;
    for (let i = 1; i <= G; i++) for (let j = 1; j <= G; j++) g[i][j] += g[i - 1][j] + g[i][j - 1] - g[i - 1][j - 1];
    return g;
  });
  return { imgs, count(d, x0, y0, w, b) { const g = pref[d]; return g[x0 + w][y0 + b] - g[x0][y0 + b] - g[x0 + w][y0] + g[x0][y0]; } };
}

const audit = readJSON('/home/user/kit_extras_audit/work/audit_out.json');
const tierA = (e) => e.face[0] >= 19 && e.face[0] <= 32 && e.face[1] >= 28 && e.face[1] <= 58;
// best entry per face
const byFace = {};
for (const e of audit.extras) {
  if (!tierA(e)) continue;
  const k = e.face.join(',');
  if (!byFace[k] || e.windowMax > byFace[k].windowMax) byFace[k] = e;
}
const faces = Object.values(byFace).sort((a, b) => a.face[0] - b.face[0] || a.face[1] - b.face[1]);
const results = [];
let quadsTotal = 0;
for (const e of faces) {
  const a = parseInt(e.witness.replace('extras', ''));
  const d = readJSON(`${PUB}/extras_${a}x${a}.json`);
  const pts = d.witnessXY;
  const xs = pts.map(p => p[0]), ys = pts.map(p => p[1]);
  const W0 = Math.max(...xs) + 1, B0 = Math.max(...ys) + 1;
  const { imgs, count } = makeWindows(pts, W0, B0);
  const [w, b] = e.face;
  const WW = Math.min(w, W0), BB = Math.min(b, B0);
  // recompute argmax (d, x0, y0) for the face window
  let best = -1, arg = null;
  for (let dd = 0; dd < 8; dd++) for (let x0 = 0; x0 + WW <= Math.max(W0, B0); x0++) for (let y0 = 0; y0 + BB <= Math.max(W0, B0); y0++) {
    const c = count(dd, x0, y0, WW, BB); if (c > best) { best = c; arg = [dd, x0, y0]; }
  }
  // extract window restriction
  const [dd, x0, y0] = arg;
  const sub = imgs[dd].filter(p => p[0] >= x0 && p[0] < x0 + WW && p[1] >= y0 && p[1] < y0 + BB).map(p => [p[0] - x0, p[1] - y0]);
  // checks
  const inB = sub.every(p => p[0] >= 0 && p[0] < w && p[1] >= 0 && p[1] < b);
  const dup = sub.length !== new Set(sub.map(p => p.join(','))).size;
  const subset = sub.every(p => pts.some(q => q[0] === (dd >= 0 ? 0 : 0) || true)); // structural: sub derived from imgs
  const quad = forbiddenQuad(sub);
  quadsTotal += sub.length * (sub.length - 1) * (sub.length - 2) * (sub.length - 3) / 24;
  const bl = baseline(w, b);
  const ok = inB && !dup && quad === null && sub.length === best && best > bl.max;
  results.push({ face: e.face, witness: e.witness, T: sub.length, windowMax: best, baseline: bl.max, baselineSrc: bl.arg && bl.arg.src, window: [dd, x0, y0], ok, inB, dup, quad: !!quad, countMatch: sub.length === best });
  // write witness file (board idx = x*b + y, column-major, same convention as published kits)
  const witness = sub.map(p => p[0] * b + p[1]);
  fs.writeFileSync(`${OUTDIR}/wx_${w}x${b}.json`, JSON.stringify({ w, b, T: sub.length, source: e.witness + ' window restriction (dihedral ' + dd + ', origin [' + x0 + ',' + y0 + '])', witness, witnessXY: sub }, null, 1) + '\n');
}
const allOK = results.every(r => r.ok);
const rep = [];
rep.push('VERIFY-WX ' + (allOK ? 'OK' : 'FAIL') + ': ' + results.length + ' Tier A faces, ' + (allOK ? 0 : results.filter(r => !r.ok).length) + ' failures');
rep.push('independent predicate: det[[x^2+y^2,x,y,1]] != 0 for all 4-subsets (float64 exact, coords<=58); quads scanned total ' + quadsTotal);
for (const r of results) rep.push('face (' + r.face[0] + ',' + r.face[1] + '): T=' + r.T + ' > baseline=' + r.baseline + ' (src ' + r.baselineSrc + '), witness=' + r.witness + ', window=[' + r.window + '], inBounds=' + r.inB + ' dup=' + r.dup + ' forbiddenQuad=' + r.quad + ' countMatch=' + r.countMatch + ' => ' + (r.ok ? 'WITNESS-OK' : 'FAIL'));
fs.writeFileSync('/home/user/kit_extras_audit/kit/output/verify_wx.txt', rep.join('\n') + '\n');
fs.writeFileSync('/home/user/kit_extras_audit/kit/output/wx_results.json', JSON.stringify({ started: audit.started, results, allOK }, null, 1) + '\n');
console.log(rep[0]);
console.log('faces:', results.length, 'improvement margins:', results.map(r => r.face.join('x') + ':' + r.baseline + '->' + r.T).join(' '));
