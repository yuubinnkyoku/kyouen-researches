// extras / 1520z witness-family window-restriction audit (long-term lane 1805z)
// Independent of publishing lane code. Predicate-independent: this audit only
// counts points in windows (set cardinalities); witness validity is inherited
// from the published kits (already third-party verified).
const fs = require('fs');
const SW = '/home/user/kit_sw1735z';
const PUB = '/home/user/kit_extras_audit/pub';

function readJSON(p) { return JSON.parse(fs.readFileSync(p, 'utf8')); }

// ---------- baseline: all published lower-bound sources ----------
const fw2 = readJSON(SW + '/base/verify_frontier2.json');            // 1645z 218 faces
const f1710 = readJSON(SW + '/base/faces_improved3_1710z.json');     // 1710z 28 faces
const f1555 = readJSON(SW + '/base/faces_improved_1555z.json');      // 1555z 44 faces
const f1520 = readJSON(SW + '/base/published_improved_faces.json'); // 1520z 83 faces
const extrasBoxes = readJSON(SW + '/base/extras_boxes.json');
const cb2951 = readJSON(SW + '/base/boxes_29to51.json');
const cb5258 = readJSON(SW + '/base/boxes_52to58.json');
const f1735 = readJSON(SW + '/pub/faces_improved4.json');            // 1735z 298 faces (published)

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
  for (const s of srcs) {
    if ((s.w <= W && s.b <= B) || (s.w <= B && s.b <= W)) { if (s.T > m) { m = s.T; arg = s; } }
  }
  return { max: m, arg };
}

// ---------- window machinery for an arbitrary witness in a W0 x B0 box ----------
function makeWindowMax(pts, W0, B0) {
  const T = [
    (x, y) => [x, y],
    (x, y) => [B0 - 1 - y, x],          // rot90 (maps B0-wide to W0-wide grid? keep within W0xB0 via clamp below)
    (x, y) => [W0 - 1 - x, B0 - 1 - y],
    (x, y) => [y, W0 - 1 - x],
    (x, y) => [W0 - 1 - x, y],
    (x, y) => [x, B0 - 1 - y],
    (x, y) => [y, x],
    (x, y) => [B0 - 1 - y, W0 - 1 - x],
  ];
  // note: transforms that swap dims are applied on the (W0,B0) grid; to keep all
  // images inside a common grid we use G = max(W0,B0) square grid coordinates.
  const G = Math.max(W0, B0);
  const pref = T.map((t) => {
    const g = Array.from({ length: G + 1 }, () => new Array(G + 1).fill(0));
    for (const [x, y] of pts) { const [X, Y] = t(x, y); g[X + 1][Y + 1]++; }
    for (let i = 1; i <= G; i++) for (let j = 1; j <= G; j++) g[i][j] += g[i - 1][j] + g[i][j - 1] - g[i - 1][j - 1];
    return g;
  });
  return function windowMax(w, b) {
    const wc = Math.min(w, W0), bc = Math.min(b, B0); // clamp: beyond box adds nothing
    // but careful: window w x b with w > W0: the box occupies W0 of the w columns;
    // count = max over (W0 x bc) placement inside the w x b window = windowMax(W0, bc) restricted...
    // since the witness lives in W0 x B0, any w x b window with w >= W0, b >= B0 contains
    // a full box placement -> count = |pts|. For w >= W0, b < B0: best is W0 x bc window.
    const WW = Math.min(w, W0), BB = Math.min(b, B0);
    let best = -1, arg = null;
    for (let d = 0; d < 8; d++) {
      const g = pref[d];
      for (let x0 = 0; x0 + WW <= G; x0++) for (let y0 = 0; y0 + BB <= G; y0++) {
        const c = g[x0 + WW][y0 + BB] - g[x0][y0 + BB] - g[x0 + WW][y0] + g[x0][y0];
        if (c > best) { best = c; arg = [d, x0, y0]; }
      }
    }
    return { max: best, arg };
  };
}

// ---------- audit one witness family ----------
const out = { started: new Date().toISOString(), s58FullRange: [], extras: [], frontier1520: [], notes: [] };
const published1735 = new Set(f1735.faces.concat(f1735.diagonal).map(f => f.face[0] + ',' + f.face[1]));

// (0) full-range S58 check: sw58_table maxima vs current baseline, outside published 298
{
  const swTable = readJSON(SW + '/pub/sw58_table.json');
  for (const [k, v] of Object.entries(swTable)) {
    const [w, b] = k.split(',').map(Number);
    if (published1735.has(k)) continue;
    const bl = baseline(w, b);
    if (v[0] > bl.max) out.s58FullRange.push({ face: [w, b], windowMax: v[0], baseline: bl.max, baselineSrc: bl.arg && bl.arg.src });
  }
  out.notes.push('s58FullRange: faces (outside published 298) where sw58 window max exceeds current baseline');
}

// (1) extras family a=19..40
for (let a = 19; a <= 40; a++) {
  const d = readJSON(`${PUB}/extras_${a}x${a}.json`);
  const pts = d.witnessXY;
  // tight box from pts
  const xs = pts.map(p => p[0]), ys = pts.map(p => p[1]);
  const W0 = Math.max(...xs) + 1, B0 = Math.max(...ys) + 1;
  const wm = makeWindowMax(pts, W0, B0);
  for (let w = 2; w <= 58; w++) for (let b = w; b <= 58; b++) {
    const r = wm(w, b);
    const bl = baseline(w, b);
    if (r.max > bl.max) {
      out.extras.push({ witness: 'extras' + a, box: [W0, B0], T: d.T, face: [w, b], windowMax: r.max, arg: r.arg, baseline: bl.max, baselineSrc: bl.arg && bl.arg.src });
    }
  }
}

// (2) 1520z frontier witnesses
{
  const fw = readJSON(PUB + '/frontier_witnesses_1520z.json');
  for (const f of fw.frontier) {
    const [bw, bb] = f.box;
    const pts = f.witness.map(idx => [Math.floor(idx / bb), idx % bb]);
    const xs = pts.map(p => p[0]), ys = pts.map(p => p[1]);
    const W0 = Math.max(...xs) + 1, B0 = Math.max(...ys) + 1;
    const wm = makeWindowMax(pts, W0, B0);
    for (let w = 2; w <= 58; w++) for (let b = w; b <= 58; b++) {
      const r = wm(w, b);
      const bl = baseline(w, b);
      if (r.max > bl.max) {
        out.frontier1520.push({ witness: 'fw1520_' + f.face[0] + 'x' + f.face[1], box: [W0, B0], T: f.T, face: [w, b], windowMax: r.max, arg: r.arg, baseline: bl.max, baselineSrc: bl.arg && bl.arg.src });
      }
    }
  }
}

out.finished = new Date().toISOString();
fs.writeFileSync('/home/user/kit_extras_audit/work/audit_out.json', JSON.stringify(out, null, 1));
// summary
const tierA = (e) => e.face[0] >= 19 && e.face[0] <= 32 && e.face[1] >= 28 && e.face[1] <= 58;
console.log('S58 full-range improvements outside published 298:', out.s58FullRange.length,
  'tierA:', out.s58FullRange.filter(tierA).length);
console.log('extras improvements:', out.extras.length, 'tierA:', out.extras.filter(tierA).length);
console.log('frontier1520 improvements:', out.frontier1520.length, 'tierA:', out.frontier1520.filter(tierA).length);
const all = out.s58FullRange.concat(out.extras, out.frontier1520);
const byFace = {};
for (const e of all) { const k = e.face.join(','); if (!byFace[k] || e.windowMax > byFace[k].windowMax) byFace[k] = e; }
console.log('distinct improved faces:', Object.keys(byFace).length);
const faces = Object.entries(byFace).map(([k, e]) => ({ face: k, windowMax: e.windowMax, baseline: e.baseline, src: e.witness || 'S58', tierA: tierA(e) }));
faces.sort((x, y) => (y.tierA - x.tierA) || (y.windowMax - y.baseline) - (x.windowMax - x.baseline));
for (const f of faces.slice(0, 40)) console.log(JSON.stringify(f));
