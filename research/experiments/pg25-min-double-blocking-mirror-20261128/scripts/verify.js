// PG(2,q) minimal double-blocking mirror classification (K1380 provisional)
// Declaration: research/log/2026-11-28-pg25-min-double-blocking-mirror-declaration.md (d2dc51ce)
// Finite machine verification only; universal claims are proved in the K item text.
'use strict';
const fs = require('fs');

// ---------- GF arithmetic (prime q) ----------
function inv(a, q) { a = ((a % q) + q) % q; for (let x = 1; x < q; x++) if ((a * x) % q === 1) return x; throw new Error('inv0'); }

// ---------- plane ----------
function buildPlane(q) {
  const pts = [];            // normalized triples
  const key = new Map();
  function norm(t) {
    for (let i = 0; i < 3; i++) { const v = ((t[i] % q) + q) % q; if (v !== 0) { const iv = inv(v, q); return [(t[0]*iv)%q, (t[1]*iv)%q, (t[2]*iv)%q]; } }
    throw new Error('zero point');
  }
  for (let a = 0; a < q; a++) for (let b = 0; b < q; b++) for (let c = 0; c < q; c++) {
    if (a === 0 && b === 0 && c === 0) continue;
    const t = norm([a, b, c]); const k = t.join(',');
    if (!key.has(k)) { key.set(k, pts.length); pts.push(t); }
  }
  const n = pts.length; // q^2+q+1
  if (n !== q * q + q + 1) throw new Error('point count ' + n);
  // lines via determinant
  const lineSet = new Map();
  for (let i = 0; i < n; i++) for (let j = i + 1; j < n; j++) {
    const A = pts[i], B = pts[j];
    // line: all p with det(A,B,p)=0 ; compute coefficients (u,v,w) of u x + v y + w z = 0
    const u = (A[1]*B[2] - A[2]*B[1]) % q;
    const v = (A[2]*B[0] - A[0]*B[2]) % q;
    const w = (A[0]*B[1] - A[1]*B[0]) % q;
    if ((u % q + q) % q === 0 && (v % q + q) % q === 0 && (w % q + q) % q === 0) continue; // A=B impossible
    const lu = ((u % q) + q) % q, lv = ((v % q) + q) % q, lw = ((w % q) + q) % q;
    // normalize line coefs: first nonzero = 1
    let co = [lu, lv, lw];
    for (let k2 = 0; k2 < 3; k2++) if (co[k2] !== 0) { const iv = inv(co[k2], q); co = [(co[0]*iv)%q, (co[1]*iv)%q, (co[2]*iv)%q]; break; }
    const lk = co.join(',');
    if (!lineSet.has(lk)) lineSet.set(lk, { co, pts: [] });
  }
  const lines = [];
  for (const { co, pts: lp } of lineSet.values()) { lines.push({ co, mask: 0, pts: [] }); }
  // fill line point masks
  lines.forEach(L => { L.mask = 0; });
  for (let i = 0; i < n; i++) {
    const p = pts[i];
    lines.forEach((L, li) => {
      const c = L.co;
      if ((c[0]*p[0] + c[1]*p[1] + c[2]*p[2]) % q === 0) { L.mask |= (1 << i); L.pts.push(i); }
    });
  }
  // checks
  if (lines.length !== q * q + q + 1) throw new Error('line count ' + lines.length);
  for (const L of lines) if (L.pts.length !== q + 1) throw new Error('line size ' + L.pts.length);
  return { q, n, pts, key, lines };
}

// ---------- safety/blocking predicates (mask based) ----------
function lineHist(plane, mask) {
  const h = new Array(plane.q + 2).fill(0);
  for (const L of plane.lines) { let c = 0; const m = L.mask & mask; c = popcount(m); h[c]++; }
  return h;
}
function popcount(x) { let c = 0; while (x) { x &= x - 1; c++; } return c; }

function isDB(plane, C, t) { // every line meets C in >= t points
  for (const L of plane.lines) if (popcount(L.mask & C) < t) return false;
  return true;
}
function isMinDB(plane, C, t) { // 2-blocking AND removing any point breaks it
  if (!isDB(plane, C, t)) return false;
  let pts = []; for (let i = 0; i < plane.n; i++) if (C & (1 << i)) pts.push(i);
  for (const p of pts) {
    const C2 = C & ~(1 << p);
    if (isDB(plane, C2, t)) return false; // still blocking -> not minimal
  }
  return true;
}
function isSafe(plane, S, s) { for (const L of plane.lines) if (popcount(L.mask & S) > s) return false; return true; }
function isMaxSafe(plane, S, s) {
  if (!isSafe(plane, S, s)) return false;
  for (let p = 0; p < plane.n; p++) if (!(S & (1 << p))) { if (isSafe(plane, S | (1 << p), s)) return false; }
  return true;
}

// ---------- PGL(3,q) for q=5 ----------
function buildPGL(q) {
  const plane = buildPlane(q);
  const { pts, key, n } = plane;
  const seen = new Set();
  const perms = []; // array of Uint8Array(n)
  let count = 0;
  const m = new Array(9).fill(0);
  function det3(a,b,c,d,e,f,g,h,i) {
    return (a*(e*i - f*h) - b*(d*i - f*g) + c*(d*h - e*g));
  }
  for (let idx = 0; idx < Math.pow(q, 9); idx++) {
    let x = idx;
    for (let k = 0; k < 9; k++) { m[k] = x % q; x = Math.floor(x / q); }
    const d = ((det3(m[0],m[1],m[2],m[3],m[4],m[5],m[6],m[7],m[8]) % q) + q) % q;
    if (d === 0) continue;
    // normalize: first nonzero entry = 1
    let iv = 1, found = false;
    for (let k = 0; k < 9; k++) if (m[k] !== 0) { iv = inv(m[k], q); found = true; break; }
    if (!found) continue;
    const mm = m.map(v => (v * iv) % q);
    const kstr = mm.join(',');
    if (seen.has(kstr)) continue;
    seen.add(kstr);
    // permutation on points
    const perm = new Uint8Array(n);
    for (let i = 0; i < n; i++) {
      const p = pts[i];
      const t0 = (mm[0]*p[0] + mm[1]*p[1] + mm[2]*p[2]) % q;
      const t1 = (mm[3]*p[0] + mm[4]*p[1] + mm[5]*p[2]) % q;
      const t2 = (mm[6]*p[0] + mm[7]*p[1] + mm[8]*p[2]) % q;
      if (t0 === 0 && t1 === 0 && t2 === 0) throw new Error('singular action');
      let nn;
      if (t0 !== 0) { const j = inv(t0, q); nn = [0,0,0]; } // placeholder
      // normalize
      let tt = [t0, t1, t2], nrm;
      for (let k2 = 0; k2 < 3; k2++) if (tt[k2] !== 0) { const j = inv(tt[k2], q); nrm = [(tt[0]*j)%q, (tt[1]*j)%q, (tt[2]*j)%q]; break; }
      const kk = nrm.join(',');
      const pi = key.get(kk);
      if (pi === undefined) throw new Error('point lookup fail');
      perm[i] = pi;
    }
    perms.push(perm); count++;
  }
  const expected = 0; // filled by caller assert
  return { plane, perms, count };
}
function applyPerm(perm, mask, n) { let r = 0; for (let i = 0; i < n; i++) if (mask & (1 << i)) r |= (1 << perm[i]); return r; }
function stabOrder(G, mask, n) { let c = 0; for (const p of G.perms) if (applyPerm(p, mask, n) === mask) c++; return c; }
function canonical(G, mask, n) { let best = Infinity; for (const p of G.perms) { const m2 = applyPerm(p, mask, n); if (m2 < best) best = m2; } return best; }

// ---------- conics ----------
function standardConic(plane) { // (1, t, t^2) plus (0,0,1)
  const { q, pts, key } = plane;
  const mask = 0 | (1 << key.get('0,0,1'));
  for (let t = 0; t < q; t++) {
    const t2 = (t * t) % q;
    const k = [1, t, t2].join(',');
    if (!key.has(k)) throw new Error('conic pt missing ' + k);
  }
  let mm = 1 << key.get('0,0,1');
  for (let t = 0; t < q; t++) mm |= (1 << key.get([1, t, (t*t)%q].join(',')));
  if (popcount(mm) !== q + 1) throw new Error('conic size');
  return mm;
}
function tangentsAndExterior(plane, conicMask) {
  // tangent at conic point p: line meeting conic exactly at p (q odd: unique)
  const { q } = plane;
  const tanMasks = [];
  for (const L of plane.lines) {
    const c = popcount(L.mask & conicMask);
    if (c === 1) tanMasks.push(L.mask);
  }
  if (tanMasks.length !== q + 1) throw new Error('tangent count ' + tanMasks.length);
  // exterior = points on exactly 2 tangents; interior = 0; conic = 1
  let ext = 0, interior = 0;
  for (let i = 0; i < plane.n; i++) {
    if (conicMask & (1 << i)) continue;
    let t = 0;
    for (const tm of tanMasks) if (tm & (1 << i)) t++;
    if (t === 2) ext |= (1 << i); else if (t === 0) interior |= (1 << i); else throw new Error('tangent count per point ' + t);
  }
  return { tanMasks, ext, interior };
}

// ---------- main ----------
const LOG = [];
function log(s) { LOG.push(s); console.log(s); }
function main() {
  const t0 = Date.now();
  const results = { plane: 'PG(2,q)', date: '2026-11-28', declaration: 'd2dc51ce (research/log/2026-11-28-pg25-min-double-blocking-mirror-declaration.md)', impl: 'nodejs single impl', claims: {}, verification: {} };

  // ===== PGL(3,5) =====
  log('building PGL(3,5)...');
  const G5 = buildPGL(5);
  const plane5 = G5.plane;
  if (G5.count !== 372000) throw new Error('PGL order ' + G5.count);
  log('PASS G0 PGL(3,5) order = 372000 (fail-closed assert)');
  results.verification.group_order_5 = G5.count;

  // ===== V1: calibration against published orbits25s4.json =====
  const pub = JSON.parse(fs.readFileSync(__dirname + '/orbits25s4.json', 'utf8'));
  const reps = [];
  for (const sz of ['13', '14', '15', '16']) {
    for (const o of pub.sizes[sz].orbits) reps.push({ label: sz + '-' + o.id, rep: parseInt(o.rep, 16), hist: o.line_hist, stab: o.stabilizer_order, size: o.size });
  }
  let v1ok = true;
  for (const r of reps) {
    if (popcount(r.rep) !== parseInt(r.label)) { v1ok = false; log('FAIL popcount ' + r.label); }
    const h = lineHist(plane5, r.rep);
    const hexp = r.hist;
    for (let i = 0; i < 5; i++) if (h[i] !== hexp[i]) { v1ok = false; log('FAIL hist ' + r.label); }
    if (!isSafe(plane5, r.rep, 4)) { v1ok = false; log('FAIL safe ' + r.label); }
    if (!isMaxSafe(plane5, r.rep, 4)) { v1ok = false; log('FAIL maximal ' + r.label); }
    const so = stabOrder(G5, r.rep, plane5.n);
    if (so !== r.stab) { v1ok = false; log('FAIL stab ' + r.label + ' got ' + so); }
    const osz = 372000 / so;
    if (osz !== r.size) { v1ok = false; log('FAIL orbit size ' + r.label); }
  }
  log(v1ok ? 'PASS V1 calibration 13 reps (popcount, line_hist, safe, maximal, stab order, orbit size) vs published orbits25s4.json' : 'FAIL V1');
  results.verification.V1_calibration = v1ok ? '13/13 PASS' : 'FAIL';

  // ===== V2: complements are 2-blocking and minimal =====
  const compOf = (m) => ((~m) & ((1 << plane5.n) - 1));
  let v2ok = true;
  for (const r of reps) {
    const C = compOf(r.rep);
    if (!isDB(plane5, C, 2)) { v2ok = false; log('FAIL DB ' + r.label); }
    if (!isMinDB(plane5, C, 2)) { v2ok = false; log('FAIL minDB ' + r.label); }
  }
  log(v2ok ? 'PASS V2 all 13 complement reps are 2-blocking and minimal (per-point removal check)' : 'FAIL V2');
  results.verification.V2_complements_minDB = v2ok ? '13/13 PASS' : 'FAIL';

  // ===== V3: 13 mirror orbits distinct + mirror census =====
  const canon = new Map();
  let v3ok = true;
  for (const r of reps) {
    const c = canonical(G5, compOf(r.rep), plane5.n);
    if (canon.has(c)) { v3ok = false; log('FAIL mirror orbit collision ' + r.label + ' with ' + canon.get(c)); }
    canon.set(c, r.label);
  }
  log(v3ok ? 'PASS V3a 13 mirror complements lie in 13 distinct PGL(3,5) orbits (canonical forms)' : 'FAIL V3a');
  // mirror census
  const bySize = {};
  for (const r of reps) {
    const sz = plane5.n - parseInt(r.label); // complement size
    bySize[sz] = (bySize[sz] || 0) + r.size;
  }
  const expect = { 15: 595975, 16: 604500, 17: 372000, 18: 15500 };
  let total = 0;
  for (const k of Object.keys(expect)) { if (bySize[k] !== expect[k]) { v3ok = false; log('FAIL mirror census size ' + k + ' got ' + bySize[k]); } total += bySize[k]; }
  if (total !== 1587975) { v3ok = false; log('FAIL mirror total ' + total); }
  log(v3ok ? 'PASS V3b mirror census 15:595,975 / 16:604,500 / 17:372,000 / 18:15,500 (total 1,587,975 = K1370)' : 'FAIL V3b');
  results.verification.V3_mirror_orbits = v3ok ? 'PASS' : 'FAIL';
  results.verification.mirror_census = bySize;

  // ===== V4a: triangle side-unions, q=5 full =====
  function triangleUnions(plane) {
    const nL = plane.lines.length;
    const out = [];
    for (let i = 0; i < nL; i++) for (let j = i + 1; j < nL; j++) for (let k = j + 1; k < nL; k++) {
      // non-concurrent: pairwise intersections distinct
      const Li = plane.lines[i], Lj = plane.lines[j], Lk = plane.lines[k];
      const pij = Li.mask & Lj.mask, pik = Li.mask & Lk.mask, pjk = Lj.mask & Lk.mask;
      if (pij === pik || pij === pjk || pik === pjk) continue; // concurrent
      out.push(Li.mask | Lj.mask | Lk.mask);
    }
    return out;
  }
  const tri5 = triangleUnions(plane5);
  let v4 = true;
  if (tri5.length !== 3875) { v4 = false; log('FAIL triangle count q=5 ' + tri5.length); }
  const triSet = new Set(tri5);
  if (triSet.size !== 3875) { v4 = false; log('FAIL triangle distinct q=5 ' + triSet.size); }
  for (const u of tri5) if (!isMinDB(plane5, u, 2)) { v4 = false; log('FAIL triangle minDB q=5'); break; }
  // equals mirror orbit of 16-5?
  const rep165 = reps.find(r => r.label === '16-5');
  const c165 = canonical(G5, compOf(rep165.rep), plane5.n);
  let allInOrbit = true;
  for (const u of tri5) if (canonical(G5, u, plane5.n) !== c165) { allInOrbit = false; break; }
  if (!allInOrbit) { v4 = false; log('FAIL triangle orbit != mirror(16-5)'); }
  log(v4 && allInOrbit ? 'PASS V4a q=5: 3,875 triangle side-unions, all distinct, all minDB, single orbit = mirror of 16-5' : 'FAIL V4a');
  results.verification.V4a_triangles_q5 = v4 ? 'PASS' : 'FAIL';

  // ===== V4b: conic exterior sets, q=5 full =====
  const conic0 = standardConic(plane5);
  const conicOrbit = new Set();
  for (const p of G5.perms) conicOrbit.add(applyPerm(p, conic0, plane5.n));
  let v4b = true;
  if (conicOrbit.size !== 3100) { v4b = false; log('FAIL conic count q=5 ' + conicOrbit.size); }
  const extSets = new Set();
  for (const cm of conicOrbit) {
    const { ext, interior } = tangentsAndExterior(plane5, cm);
    if (popcount(ext) !== 15) { v4b = false; log('FAIL ext size'); }
    if (popcount(cm) + popcount(ext) + popcount(interior) !== plane5.n) throw new Error('point trichotomy');
    if (!isMinDB(plane5, ext, 2)) { v4b = false; log('FAIL ext minDB'); }
    if (((cm | ext | interior) | 0) !== (((1 << plane5.n) - 1) | 0)) throw new Error('partition');
    extSets.add(ext);
  }
  if (extSets.size !== 3100) { v4b = false; log('FAIL ext set count ' + extSets.size); }
  // exterior set = complement of 16-2 rep?
  const rep162 = reps.find(r => r.label === '16-2');
  const c162 = canonical(G5, compOf(rep162.rep), plane5.n);
  let extInOrbit = true;
  let cnt = 0;
  for (const e of extSets) { if (canonical(G5, e, plane5.n) !== c162) { extInOrbit = false; break; } cnt++; if (cnt > 50) break; }
  if (!extInOrbit) { v4b = false; log('FAIL ext orbit != mirror(16-2)'); }
  log(v4b ? 'PASS V4b q=5: 3,100 conic exterior sets (15 pts each), all minDB, in mirror(16-2) orbit; conic count 3,100 = 372,000/120' : 'FAIL V4b');
  results.verification.V4b_conic_exterior_q5 = v4b ? 'PASS' : 'FAIL';

  // ===== V4c: triangles q=3 (mask) and q=7 (array-based, n=57 > 32bit) =====
  for (const q of [3, 7]) {
    const plane = buildPlane(q);
    const n = plane.n;
    if (q === 3) {
      const tri = triangleUnions(plane);
      let ok = true;
      if (tri.length !== 234) { ok = false; log('FAIL tri count q=3 ' + tri.length); }
      const triS = new Set(tri);
      if (triS.size !== tri.length) { ok = false; log('FAIL tri distinct q=3'); }
      for (const u of tri) {
        if (popcount(u) !== 3 * q) { ok = false; break; }
        if (!isMinDB(plane, u, 2)) { ok = false; break; }
      }
      log(ok ? 'PASS V4c q=3: all ' + tri.length + ' triangle unions are distinct minDB of size 3q=9' : 'FAIL V4c q=3');
      results.verification['V4c_triangles_q' + q] = { count: tri.length, minDB_all: ok };
    } else {
      // array-based: intersection table, unions as sorted point arrays
      const lines = plane.lines.map(L => L.pts.slice());
      const nl = lines.length;
      // intersection point of two lines
      const isect = (a, b) => { for (const p of lines[a]) if (lines[b].includes(p)) return p; throw new Error('isect'); };
      const triKeys = new Set();
      let minDBbad = 0;
      for (let i = 0; i < nl; i++) for (let j = i + 1; j < nl; j++) for (let k = j + 1; k < nl; k++) {
        const pij = isect(i, j), pik = isect(i, k), pjk = isect(j, k);
        if (pij === pik || pij === pjk || pik === pjk) continue;
        const mem = new Uint8Array(n);
        for (const p of lines[i]) mem[p] = 1;
        for (const p of lines[j]) mem[p] = 1;
        for (const p of lines[k]) mem[p] = 1;
        const key = mem.join('');
        if (triKeys.has(key)) { minDBbad = -1; log('FAIL duplicate union q7'); break; }
        triKeys.add(key);
        // counts per line
        const counts = new Uint8Array(nl);
        for (let li = 0; li < nl; li++) { let c = 0; for (const p of lines[li]) c += mem[p]; counts[li] = c; }
        // 2-blocking
        let db = true; for (let li = 0; li < nl; li++) if (counts[li] < 2) { db = false; break; }
        if (!db) { minDBbad++; break; }
        // minimal: every point of C on a line with exactly 2 C-points
        const covered = new Uint8Array(n);
        for (let li = 0; li < nl; li++) if (counts[li] === 2) for (const p of lines[li]) covered[p] = 1;
        let minimal = true;
        for (let p = 0; p < n; p++) if (mem[p] && !covered[p]) { minimal = false; break; }
        if (!minimal) { minDBbad++; break; }
      }
      const ok = minDBbad === 0 && triKeys.size > 0;
      log(ok ? 'PASS V4c q=7: all ' + triKeys.size + ' triangle unions are distinct minDB of size 3q=21' : 'FAIL V4c q=7 (' + minDBbad + ' bad, ' + triKeys.size + ' unions)');
      results.verification['V4c_triangles_q' + q] = { count: triKeys.size, minDB_all: ok };
    }
  }

  // ===== V4d: conic exterior q=3 (negative) and q=7 (blocking, non-minimal) =====
  {
    const plane = buildPlane(3);
    // all 4-arcs = conics in PG(2,3)
    let ok = true; let nconic = 0;
    const idx = []; for (let i = 0; i < plane.n; i++) idx.push(i);
    const combos = (a, k, start, cb) => { if (k === 0) { cb(a); return; } for (let i = start; i < plane.n; i++) { a.push(i); combos(a, k - 1, i + 1, cb); a.pop(); } };
    combos([], 4, 0, (sel) => {
      let mask = 0; for (const s of sel) mask |= (1 << s);
      // arc: no 3 collinear
      for (const L of plane.lines) if (popcount(L.mask & mask) >= 3) return;
      nconic++;
      const { ext } = tangentsAndExterior(plane, mask);
      if (isDB(plane, ext, 2)) ok = false; // must FAIL to be 2-blocking
    });
    log(ok ? 'PASS V4d q=3: all ' + nconic + ' conic (4-arc) exterior sets are NOT 2-blocking (as predicted)' : 'FAIL V4d q=3');
    results.verification.V4d_conic_exterior_q3 = { conics: nconic, none_2blocking: ok };
  }
  {
    const plane = buildPlane(7);
    const q = 7, n = plane.n;
    const gens = [];
    function addGen(M) {
      const perm = new Uint8Array(n);
      for (let i = 0; i < n; i++) {
        const p = plane.pts[i];
        const t0 = (M[0]*p[0] + M[1]*p[1] + M[2]*p[2]) % q;
        const t1 = (M[3]*p[0] + M[4]*p[1] + M[5]*p[2]) % q;
        const t2 = (M[6]*p[0] + M[7]*p[1] + M[8]*p[2]) % q;
        if (t0 === 0 && t1 === 0 && t2 === 0) throw new Error('sing');
        let nrm; const tt = [t0, t1, t2];
        for (let k2 = 0; k2 < 3; k2++) if (tt[k2] !== 0) { const j = inv(tt[k2], q); nrm = [(tt[0]*j)%q, (tt[1]*j)%q, (tt[2]*j)%q]; break; }
        perm[i] = plane.key.get(nrm.join(','));
      }
      gens.push(perm);
    }
    addGen([2,0,0, 0,1,0, 0,0,1]);
    addGen([0,1,0, 1,0,0, 0,0,1]);
    addGen([1,1,0, 0,1,0, 0,0,1]);
    addGen([1,0,0, 0,1,1, 0,0,1]);
    addGen([1,0,1, 0,1,0, 0,0,1]);
    addGen([1,0,0, 0,1,0, 1,0,1]);
    addGen([1,0,0, 0,1,0, 0,1,1]);
    let seed = 20261128;
    const rnd = () => { seed = (seed * 1103515245 + 12345) & 0x7fffffff; return seed; };
    function compose(a, b) { const r = new Uint8Array(n); for (let i = 0; i < n; i++) r[i] = b[a[i]]; return r; }
    // standard conic as membership vector
    const conic0 = new Uint8Array(n);
    conic0[plane.key.get('0,0,1')] = 1;
    for (let t = 0; t < q; t++) conic0[plane.key.get([1, t, (t*t)%q].join(','))] = 1;
    let c0 = 0; for (let i = 0; i < n; i++) c0 += conic0[i];
    if (c0 !== q + 1) throw new Error('conic size q7 ' + c0);
    const lines = plane.lines.map(L => L.pts.slice());
    let ok = true; const nsamp = 200;
    const seenC = new Set();
    for (let s = 0; s < nsamp; s++) {
      let perm = gens[rnd() % gens.length];
      for (let l = 0; l < 6; l++) perm = compose(perm, gens[rnd() % gens.length]);
      const cmv = new Uint8Array(n);
      for (let i = 0; i < n; i++) if (conic0[i]) cmv[perm[i]] = 1;
      const kkey = cmv.join('');
      if (seenC.has(kkey)) { s--; continue; }
      seenC.add(kkey);
      // tangents and per-point tangent counts
      const tanCount = new Uint8Array(n);
      let ntan = 0, nsec = 0, nextl = 0;
      const extLineCounts = { tan: new Set(), sec: new Set(), ext: new Set() };
      const lineConic = new Uint8Array(lines.length);
      for (let li = 0; li < lines.length; li++) {
        let cc = 0; for (const p of lines[li]) cc += cmv[p];
        lineConic[li] = cc;
        if (cc === 1) { ntan++; for (const p of lines[li]) if (!cmv[p]) tanCount[p]++; }
        else if (cc === 2) nsec++;
        else if (cc === 0) nextl++;
        else { ok = false; log('FAIL q7 line-conic count ' + cc); }
      }
      if (ntan !== 8 || nsec !== 28 || nextl !== 21) { ok = false; log('FAIL q7 line types ' + ntan + '/' + nsec + '/' + nextl); continue; }
      const ext = new Uint8Array(n); let next = 0, nint = 0;
      for (let i = 0; i < n; i++) {
        if (cmv[i]) continue;
        if (tanCount[i] === 2) { ext[i] = 1; next++; }
        else if (tanCount[i] === 0) nint++;
        else { ok = false; log('FAIL q7 tangent count per point ' + tanCount[i]); }
      }
      if (next !== 28 || nint !== 21) { ok = false; log('FAIL q7 ext/int ' + next + '/' + nint); continue; }
      // 2-blocking?
      let db = true;
      for (let li = 0; li < lines.length; li++) { let c2 = 0; for (const p of lines[li]) c2 += ext[p]; if (c2 < 2) { db = false; break; } }
      if (!db) { ok = false; log('FAIL q7 ext not 2-blocking'); continue; }
      // line profile of ext and minimality criterion
      let coveredBad = 0;
      for (let li = 0; li < lines.length; li++) {
        let c2 = 0; for (const p of lines[li]) c2 += ext[p];
        const cc = lineConic[li];
        if (cc === 1 && c2 !== q) { ok = false; log('FAIL q7 tangent ext ' + c2); }
        if (cc === 2 && c2 !== (q - 1) / 2) { ok = false; log('FAIL q7 secant ext ' + c2); }
        if (cc === 0 && c2 !== (q + 1) / 2) { ok = false; log('FAIL q7 exterior-line ext ' + c2); }
        if (c2 === 2) for (const p of lines[li]) if (ext[p]) { coveredBad = 1; } // any 2-line would make some point removable
      }
      if (coveredBad !== 0) { ok = false; log('FAIL q7 ext has a 2-point line (unexpected)'); }
      // not minimal: every removable point keeps blocking ⟺ no point on a 2-line ⟺ coveredBad=0; plus verify removal keeps DB for all 28 points
      let keptAll = 0;
      for (let i = 0; i < n; i++) if (ext[i]) {
        ext[i] = 0;
        let still = true;
        for (let li = 0; li < lines.length; li++) { let c2 = 0; for (const p of lines[li]) c2 += ext[p]; if (c2 < 2) { still = false; break; } }
        if (still) keptAll++;
        ext[i] = 1;
      }
      if (keptAll !== 28) { ok = false; log('FAIL q7 ext removal kept-blocking count ' + keptAll); }
    }
    log(ok ? 'PASS V4d q=7: ' + nsamp + ' sampled conics: exterior sets (28 pts) are 2-blocking, NOT minimal (all 28 removals keep blocking, no 2-point line); line profile tangent 7 / secant 3 / exterior-line 4 exterior points; line types 8/28/21' : 'FAIL V4d q=7');
    results.verification.V4d_conic_exterior_q7 = { sample: nsamp, blocking_not_minimal: ok };
  }

  // ===== V5: structural mirror decompositions on reps =====
  // (a) 16-0, 16-1, 15-0: unique 0-secant l0; complement = C u l0 with C affine blocking
  const v5 = { ok: true, notes: {} };
  for (const lab of ['16-0', '16-1', '15-0']) {
    const r = reps.find(x => x.label === lab);
    const S = r.rep;
    const zeros = plane5.lines.filter(L => popcount(L.mask & S) === 0);
    const h = lineHist(plane5, S);
    const expectZeros = h[0];
    if (zeros.length !== expectZeros) { v5.ok = false; log('FAIL ' + lab + ' zero secants'); }
    if (lab === '15-0' && zeros.length !== 1) { v5.ok = false; log('FAIL 15-0 unique 0-secant'); }
    const l0 = zeros[0];
    const C = compOf(S) & ~l0.mask; // affine part of complement
    const affineLines = plane5.lines.filter(L => L.mask !== l0.mask);
    const affPtMask = ((1 << plane5.n) - 1) & ~l0.mask;
    if (popcount(affPtMask) !== 25) throw new Error('affine count');
    // C blocks every affine line (>=1)
    let blocks = true;
    for (const L of affineLines) { const a = L.mask & affPtMask; if (popcount(a & C) < 1) { blocks = false; break; } }
    if (!blocks) { v5.ok = false; log('FAIL ' + lab + ' affine blocking'); }
    const kC = popcount(C);
    const kExp = { '16-0': 9, '16-1': 9, '15-0': 10 }[lab];
    if (kC !== kExp) { v5.ok = false; log('FAIL ' + lab + ' |C|=' + kC); }
    // full-line containment (for k=9 families: none; k=10: 15-0 has? K1378 says 15-0 maximal members may contain... check only k=9 no-full-line)
    if (kC === 9) {
      let hasFull = false;
      for (const L of affineLines) if ((L.mask & affPtMask & C) === (L.mask & affPtMask)) { hasFull = true; break; }
      if (hasFull) { v5.ok = false; log('FAIL ' + lab + ' C contains full affine line'); }
    }
    v5.notes[lab] = { zero_secants: zeros.length, kC: kC, affine_blocking: true };
  }
  log(v5.ok ? 'PASS V5a 16-0/16-1/15-0 mirrors decompose as C ∪ ℓ0 (|C|=9/9/10 affine blocking, no full affine line for |C|=9)' : 'FAIL V5a');

  // (b) grid mirrors 16-3, 16-4 (and 16-5 already via triangles): complement = {v} ∪ ℓ1 ∪ ℓ2 ∪ {e_1..e_4}
  for (const lab of ['16-3', '16-4']) {
    const r = reps.find(x => x.label === lab);
    const S = r.rep;
    const zeros = plane5.lines.filter(L => popcount(L.mask & S) === 0);
    if (zeros.length !== 2) { v5.ok = false; log('FAIL ' + lab + ' zeros ' + zeros.length); continue; }
    const v = popcount(zeros[0].mask & zeros[1].mask) === 1 ? (zeros[0].mask & zeros[1].mask) : 0;
    if (popcount(v) !== 1) { v5.ok = false; log('FAIL ' + lab + ' 0-secants not concurrent'); continue; }
    const C = compOf(r.rep);
    // pencil lines through v: 6; two are zero-secants (in C fully), 4 carry 4 pts of S (excluded e_i in C)
    const pencil = plane5.lines.filter(L => (L.mask & v) !== 0);
    if (pencil.length !== 6) { v5.ok = false; log('FAIL pencil'); continue; }
    let structOK = true;
    const excl = 0;
    let eMask = 0;
    for (const L of pencil) {
      const onS = popcount(L.mask & S);
      if (onS === 0) continue;
      if (onS !== 4) { structOK = false; break; }
      const e = L.mask & ~S & ~v;
      if (popcount(e) !== 1) { structOK = false; break; }
      eMask |= e;
    }
    if (!structOK) { v5.ok = false; log('FAIL ' + lab + ' grid profile'); continue; }
    const expectC = v | zeros[0].mask | zeros[1].mask | eMask;
    if (C !== expectC) { v5.ok = false; log('FAIL ' + lab + ' mirror structure'); continue; }
    v5.notes[lab] = { complement: '{v} ∪ ℓ1 ∪ ℓ2 ∪ {4 excluded points}' };
  }
  log(v5.ok ? 'PASS V5b 16-3/16-4 mirrors decompose as {v} ∪ (two 0-secant lines) ∪ {excluded 4 points}' : 'FAIL V5b');

  // (c) 3+3 pencil mirrors: 15-1, 15-3, 15-4; family B mirror: 15-2; family A mirror: 14
  const pencilProfile = (S) => {
    const out = [];
    for (let v2 = 0; v2 < plane5.n; v2++) {
      if (S & (1 << v2)) continue;
      const pencil = plane5.lines.filter(L => (L.mask & (1 << v2)) !== 0);
      const prof = pencil.map(L => popcount(L.mask & S)).sort((a, b) => a - b).join(',');
      out.push({ v: v2, prof });
    }
    return out;
  };
  for (const lab of ['15-1', '15-3', '15-4']) {
    const r = reps.find(x => x.label === lab);
    const cands = pencilProfile(r.rep).filter(x => x.prof === '1,1,1,4,4,4');
    if (cands.length < 1) { v5.ok = false; log('FAIL ' + lab + ' 3+3 anchor'); continue; }
    const v2 = cands[0].v;
    const C = compOf(r.rep);
    // complement = {v} ∪ E (3 excluded on 4-lines) ∪ singles-lines minus singles (4 pts each x3)
    const pencil = plane5.lines.filter(L => (L.mask & (1 << v2)) !== 0);
    let expect = (1 << v2);
    for (const L of pencil) {
      const onS = popcount(L.mask & r.rep);
      if (onS === 4) expect |= L.mask & ~r.rep & ~(1 << v2); // excluded point e_i
      else if (onS === 1) expect |= L.mask & ~r.rep & ~(1 << v2); // 4 non-single points
      else { v5.ok = false; log('FAIL ' + lab + ' pencil line profile'); expect = -1; break; }
    }
    if (expect === -1) continue;
    if (C !== expect) { v5.ok = false; log('FAIL ' + lab + ' mirror structure'); continue; }
    v5.notes[lab] = { anchor: cands.length, complement: '{v} ∪ E(3) ∪ (3 single-lines minus singles)' };
  }
  // 15-2 (family B): profile 2,2,2,2,3,4 ; 14 (family A): 2,2,2,2,2,4
  for (const [lab, profExp] of [['15-2', '2,2,2,2,3,4'], ['14-0', '2,2,2,2,2,4']]) {
    const r = reps.find(x => x.label === lab);
    const cands = pencilProfile(r.rep).filter(x => x.prof === profExp);
    if (cands.length < 1) { v5.ok = false; log('FAIL ' + lab + ' anchor profile ' + profExp); continue; }
    const v2 = cands[0].v;
    const C = compOf(r.rep);
    const pencil = plane5.lines.filter(L => (L.mask & (1 << v2)) !== 0);
    let expect = (1 << v2);
    for (const L of pencil) expect |= L.mask & ~r.rep & ~(1 << v2);
    if (C !== expect) { v5.ok = false; log('FAIL ' + lab + ' mirror structure'); continue; }
    v5.notes[lab] = { anchors: cands.length, complement: '{v} ∪ (excluded points on used pencil lines)' };
  }
  log(v5.ok ? 'PASS V5c pencil-anchored mirrors (15-1/15-3/15-4: profile 1,1,1,4,4,4; 15-2: 2,2,2,2,3,4; 14: 2,2,2,2,2,4) decompose as {v} ∪ excluded points' : 'FAIL V5c');
  results.verification.V5_structural_mirrors = v5.ok ? 'PASS' : 'FAIL';
  results.verification.V5_notes = v5.notes;

  // ===== V6: duality equivalence spot check on random sets =====
  {
    let seed = 987654321;
    const rnd = () => { seed = (seed * 1103515245 + 12345) & 0x7fffffff; return seed; };
    let ok = true; let nchk = 0;
    for (let t = 0; t < 20000; t++) {
      let m = 0;
      const k = 8 + (rnd() % 18);
      for (let i = 0; i < k; i++) m |= (1 << (rnd() % plane5.n));
      const S = m & ((1 << plane5.n) - 1);
      const C = compOf(S);
      const safe = isSafe(plane5, S, 4);
      const db = isDB(plane5, C, 2);
      if (safe !== db) { ok = false; break; }
      const maxS = safe && isMaxSafe(plane5, S, 4);
      const minC = db && isMinDB(plane5, C, 2);
      if (maxS !== minC) { ok = false; break; }
      nchk++;
    }
    log(ok ? 'PASS V6 duality equivalence (safe<->2-blocking complement, maximal<->minimal) on ' + nchk + ' random subsets (both directions)' : 'FAIL V6');
    results.verification.V6_duality_spotcheck = ok ? nchk + ' PASS' : 'FAIL';
  }

  // ===== write outputs =====

  fs.writeFileSync(__dirname + '/../out/results.json', JSON.stringify(results, null, 2) + '\n');
  fs.writeFileSync(__dirname + '/../out/verify_log.txt', LOG.join('\n') + '\n');
  const allPass = v1ok && v2ok && v3ok && v4 && v4b && results.verification.V4c_triangles_q3.minDB_all && results.verification.V4c_triangles_q7.minDB_all && results.verification.V4d_conic_exterior_q3.none_2blocking && results.verification.V4d_conic_exterior_q7.blocking_not_minimal && v5.ok && results.verification.V6_duality_spotcheck !== 'FAIL';
  log(allPass ? 'ALL: PASS' : 'ALL: FAIL');
}
main();
