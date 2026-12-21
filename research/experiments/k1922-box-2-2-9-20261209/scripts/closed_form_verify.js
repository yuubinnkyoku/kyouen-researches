// closed_form_verify.js — K1925追加定理（定理6-10）の機械検証: 7対合（yz・anti-transposeは共役）の危険組集合が
// 分類族と全等であることをm=2..16（偶数限定対合は偶数m）で全数比較し、閉形式とも照合する。
// 座標系: centered (X,Y,Z) = (2x-1, 2y-1, 2z-(m-1)), Zr = {-(m-1), -(m-3), ..., m-1}
'use strict';
const { points, forbidden } = require('./boxlib.js');

const Zr = (m) => Array.from({ length: m }, (_, i) => -(m - 1) + 2 * i);
const key = (Q) => Q.map(p => p.join(',')).sort().join(';');
const addQ = (set, Q) => { if (new Set(Q.map(p=>p.join(','))).size !== 4) throw new Error('dup point ' + JSON.stringify(Q)); set.add(key(Q)); };

// ---- brute force ----
function bruteSet(m, sigma) {
  const pts = points(2, 2, m);
  const kk = p => p.join(',');
  const img = new Map(pts.map(p => [kk(p), kk(sigma(p, m))]));
  const out = new Set();
  const n = pts.length;
  for (let i = 0; i < n; i++) for (let j = i + 1; j < n; j++) for (let k = j + 1; k < n; k++) for (let l = k + 1; l < n; l++) {
    const Q = [pts[i], pts[j], pts[k], pts[l]];
    if (!forbidden(...Q)) continue;
    const Qs = new Set(Q.map(kk));
    if (Q.some(p => Qs.has(img.get(kk(p))))) out.add(key(Q));
  }
  return out;
}
// centered -> original coords helper for construction
const toOrig = (m) => (p) => [(p[0] + 1) / 2, (p[1] + 1) / 2, (p[2] + (m - 1)) / 2];

// ---- classified families ----
function antipodalClassified(m) {
  const set = new Set(); const O = toOrig(m); const Z = Zr(m);
  const pairsA = Z.map(z => [[1,1,z],[-1,1,-z]].map(p=>[p[0],p[1],p[2]])); // careful: [-1,-1,-z]
  // fix: A_z = {(1,1,z), (-1,-1,-z)}
  const A = Z.map(z => [[1,1,z],[-1,-1,-z]]);
  const B = Z.map(z => [[1,-1,z],[-1,1,-z]]);
  const allPairs = [...A, ...B];
  // ORG: same-norm pair unions
  const byNorm = new Map();
  for (const P of allPairs) { const n0 = P[0][0]**2+P[0][1]**2+P[0][2]**2 + P[1][0]**2+P[1][1]**2+P[1][2]**2; if (!byNorm.has(n0)) byNorm.set(n0, []); byNorm.get(n0).push(P); }
  for (const [n0, ps] of byNorm) for (let i = 0; i < ps.length; i++) for (let j = i + 1; j < ps.length; j++) addQ(set, [...ps[i], ...ps[j]].map(O));
  // TRAP: (z,h), h notin {z,-z,-3z}, h+2z in Zr
  for (const [cols] of [[[[1,1],[-1,-1]]], [[[1,-1],[-1,1]]]].map(x=>x)) {
    for (const z of Z) for (const h of Z) {
      const h2 = h + 2 * z;
      if (!Z.includes(h2)) continue;
      if (h === z || h === -z || h === -3 * z) continue;
      addQ(set, [[cols[0][0],cols[0][1],z],[cols[1][0],cols[1][1],-z],[cols[0][0],cols[0][1],h],[cols[1][0],cols[1][1],h2]].map(O));
    }
  }
  return set;
}
function xzClassified(m) {
  const set = new Set(); const O = toOrig(m); const Z = Zr(m);
  // within-slab: (Y, z, h), h notin {z,-3z}
  for (const Y of [1,-1]) for (const z of Z) for (const h of Z) {
    const h2 = h + 2 * z;
    if (!Z.includes(h2)) continue;
    if (h === z || h === -3 * z) continue;
    addQ(set, [[1,Y,z],[-1,Y,-z],[1,Y,h],[-1,Y,h2]].map(O));
  }
  // cross w-rectangles: w in Zr
  for (const w of Z) addQ(set, [[1,1,w],[-1,1,-w],[1,-1,w],[-1,-1,-w]].map(O)); // [-1,-1,w]
  // cross 0-t rectangles (odd m only: needs Z=0 in Zr; t=0 is the w-rect w=0 square, excluded)
  for (const Y of [1,-1]) for (const t of Z) { if (t === 0 || !Z.includes(0)) continue; addQ(set, [[1,Y,0],[-1,Y,0],[1,-Y,t],[-1,-Y,t]].map(O)); }
  return set;
}
function zflipClassified(m) { // even m
  const set = new Set(); const O = toOrig(m); const Z = Zr(m);
  const pos = Z.filter(z => z > 0);
  const cols = [[1,1],[1,-1],[-1,1],[-1,-1]];
  // collinear: 4-subsets of a column containing a symmetric pair
  for (const [cx, cy] of cols) {
    for (let a = 0; a < m; a++) for (let b = a+1; b < m; b++) for (let c = b+1; c < m; c++) for (let d = c+1; d < m; d++) {
      const hs = [Z[a],Z[b],Z[c],Z[d]];
      let has = false;
      for (const h of hs) if (hs.includes(-h) && h > 0) has = true;
      if (has) addQ(set, hs.map(h => [cx,cy,h]).map(O));
    }
  }
  // concyclic: symmetric vertical pair in col1 + symmetric vertical pair in col2 != col1
  for (let i = 0; i < 4; i++) for (let j = i+1; j < 4; j++) for (const z of pos) for (const w of pos)
    addQ(set, [[cols[i][0],cols[i][1],z],[cols[i][0],cols[i][1],-z],[cols[j][0],cols[j][1],w],[cols[j][0],cols[j][1],-w]].map(O));
  return set;
}
function transposeClassified(m) { // even m
  const set = new Set(); const O = toOrig(m); const Z = Zr(m);
  const pos = Z.filter(z => z > 0);
  const Acols = [[1,1],[-1,-1]], Bcols = [[1,-1],[-1,1]];
  const allCols = [...Acols, ...Bcols];
  // V-collinear: 4-subsets of A-columns containing symmetric pair
  for (const [cx, cy] of Acols) {
    for (let a = 0; a < m; a++) for (let b = a+1; b < m; b++) for (let c = b+1; c < m; c++) for (let d = c+1; d < m; d++) {
      const hs = [Z[a],Z[b],Z[c],Z[d]];
      let has = false; for (const h of hs) if (hs.includes(-h) && h > 0) has = true;
      if (has) addQ(set, hs.map(h => [cx,cy,h]).map(O));
    }
  }
  // V-concyclic: A-vertical pair + symmetric pair in another column
  for (const [ax, ay] of Acols) for (const z of pos) for (const [cx, cy] of allCols) {
    if (cx === ax && cy === ay) continue;
    for (const w of pos) addQ(set, [[ax,ay,z],[ax,ay,-z],[cx,cy,w],[cx,cy,-w]].map(O));
  }
  // D-inB: (z,h) in B-columns, h notin {z,-3z}
  for (const z of Z) for (const h of Z) {
    const h2 = h + 2 * z;
    if (!Z.includes(h2)) continue;
    if (h === z || h === -3 * z) continue;
    addQ(set, [[1,-1,z],[-1,1,-z],[1,-1,h],[-1,1,h2]].map(O));
  }
  // D-crossORG: D_z + antipodal-A-pair A_w with |w|=|z|
  for (const z of Z) for (const w of [z, -z]) addQ(set, [[1,-1,z],[-1,1,-z],[1,1,w],[-1,-1,-w]].map(O));
  return set;
}
function zhalfClassified(m) { // even m
  const set = new Set(); const O = toOrig(m); const Z = Zr(m);
  const lower = Z.filter(z => z < 0);
  const cols = [[1,1],[1,-1],[-1,1],[-1,-1]];
  // collinear: 4-subsets containing a halfturn pair {z, z+m}
  for (const [cx, cy] of cols) {
    for (let a = 0; a < m; a++) for (let b = a+1; b < m; b++) for (let c = b+1; c < m; c++) for (let d = c+1; d < m; d++) {
      const hs = [Z[a],Z[b],Z[c],Z[d]];
      let has = false; for (const z of lower) if (hs.includes(z) && hs.includes(z + m)) has = true;
      if (has) addQ(set, hs.map(h => [cx,cy,h]).map(O));
    }
  }
  // concyclic: pair {z,z+m} in col1 + extras (c, 2z+m-c) in col2 != col1, c != c'
  for (const [x1,y1] of cols) for (const z of lower) for (const [x2,y2] of cols) {
    if (x1 === x2 && y1 === y2) continue;
    for (const c of Z) {
      const c2 = 2 * z + m - c;
      if (!Z.includes(c2)) continue;
      if (c2 === c) continue;
      addQ(set, [[x1,y1,z],[x1,y1,z+m],[x2,y2,c],[x2,y2,c2]].map(O));
    }
  }
  return set;
}

// ---- closed forms ----
const fl = Math.floor;
function closedForms(m) {
  const out = {};
  out['antipodal'] = (m % 2) ? m*m + m - 1 - 8*fl((m-1)/6) : m*m + m - 8*fl((m+2)/6);
  out['xz-flip'] = (m % 2) ? m*m + 2*m - 2 - 8*fl((m-1)/6) : m*m - 8*fl((m+2)/6);
  out['yz-flip'] = out['xz-flip'];
  if (m % 2 === 0) {
    out['z-flip'] = m*m*m - 4*m*m + 7*m;
    out['transpose-z-flip'] = m*m*m/2 - m*m + 5*m - 4*fl((m+2)/6);
    out['anti-transpose-z-flip'] = out['transpose-z-flip'];
    out['z-halfturn'] = (m % 4 === 0) ? m*(4*m*m - 13*m + 4)/4 : (m-2)*(m-2)*(4*m+3)/4 + 3*m;
  }
  return out;
}

const SIGMAS = {
  'antipodal': (p, m) => [1 - p[0], 1 - p[1], m - 1 - p[2]],
  'xz-flip': (p, m) => [1 - p[0], p[1], m - 1 - p[2]],
  'yz-flip': (p, m) => [p[0], 1 - p[1], m - 1 - p[2]],
  'z-flip': (p, m) => [p[0], p[1], m - 1 - p[2]],
  'transpose-z-flip': (p, m) => [p[1], p[0], m - 1 - p[2]],
  'anti-transpose-z-flip': (p, m) => [1 - p[1], 1 - p[0], m - 1 - p[2]],
  'z-halfturn': (p, m) => [p[0], p[1], (p[2] + (m >> 1)) % m],
};
const CLASSIFY = {
  'antipodal': antipodalClassified,
  'xz-flip': xzClassified,
  'yz-flip': (m) => { // conjugate xz by (x,y,z)->(y,x,z)
    const s = xzClassified(m); const out = new Set();
    for (const k of s) out.add(k.split(';').map(p => { const [x,y,z] = p.split(',').map(Number); return [y,x,z].join(','); }).sort().join(';'));
    return out;
  },
  'z-flip': zflipClassified,
  'transpose-z-flip': transposeClassified,
  'anti-transpose-z-flip': (m) => { // conjugate transpose by y-flip (x,y,z)->(x,1-y,z)
    const s = transposeClassified(m); const out = new Set();
    for (const k of s) out.add(k.split(';').map(p => { const [x,y,z] = p.split(',').map(Number); return [x,1-y,z].join(','); }).sort().join(';'));
    return out;
  },
  'z-halfturn': zhalfClassified,
};

const MMAX = parseInt(process.argv[2] || '16');
let allOk = true;
const summary = {};
for (let m = 2; m <= MMAX; m++) {
  const cf = closedForms(m);
  summary[m] = {};
  for (const [name, sig] of Object.entries(SIGMAS)) {
    if (cf[name] === undefined) continue;
    const bs = bruteSet(m, sig);
    const cs = CLASSIFY[name](m);
    const setEq = bs.size === cs.size && [...bs].every(k => cs.has(k));
    const countOk = bs.size === cf[name];
    const ok = setEq && countOk;
    if (!ok) allOk = false;
    summary[m][name] = { brute: bs.size, classified: cs.size, closed: cf[name], setEq, countOk };
    console.log(`m=${m} ${name}: brute=${bs.size} classified=${cs.size} closed=${cf[name]} setEq=${setEq} countOk=${countOk}`);
  }
}
console.log('ALL_CLASSIFIED_AND_CLOSED:', allOk);
console.log('DONE');
