// Addon: GF(4) triangle theorem (even q) + orbit identification; GF(9) conic exterior (q=9 odd)
// Extends K1380 corollaries' machine coverage: triangle q=4 full, conic exterior q=9 sample.
'use strict';
const fs = require('fs');
const LOG = [];
function log(s) { LOG.push(s); console.log(s); }

// ---------- GF(p^2) fields ----------
function makeField(p, poly) {
  // element = [a, b] meaning a + b*t, t root of t^2 + poly[0]*t + poly[1] = 0
  const mulv = (x, y) => {
    const a = x[0], b = x[1], c = y[0], d = y[1];
    // (a+bt)(c+dt) = ac + (ad+bc)t + bd t^2 ; t^2 = -poly[0] t - poly[1]
    const bd = (b * d) % p;
    const t2c = ((-poly[1] * bd) % p + p) % p;      // constant from t^2
    const t2t = ((-poly[0] * bd) % p + p) % p;      // t coeff from t^2
    return [((a * c + t2c) % p), ((a * d + b * c + t2t) % p)];
  };
  const elems = [];
  for (let a = 0; a < p; a++) for (let b = 0; b < p; b++) elems.push([a, b]);
  const zero = [0, 0], one = [1, 0];
  const eq = (x, y) => x[0] === y[0] && x[1] === y[1];
  const addv = (x, y) => [(x[0] + y[0]) % p, (x[1] + y[1]) % p];
  const negv = (x) => [(-x[0] + p) % p, (-x[1] + p) % p];
  const mulc = (c, x) => [((c % p) * x[0]) % p, ((c % p) * x[1]) % p];
  const invv = (x) => { for (const e of elems) { if (eq(e, zero)) continue; if (eq(mulv(x, e), one)) return e; } throw new Error('inv0'); };
  return { p, q: p * p, elems, zero, one, eq, add: addv, neg: negv, mul: mulv, mulc, inv: invv };
}

// ---------- plane over field ----------
function buildPlaneF(F) {
  const pts = []; const key = new Map();
  function norm(t) {
    for (let i = 0; i < 3; i++) { const v = t[i]; if (!F.eq(v, F.zero)) { const iv = F.inv(v); return [F.mul(iv, t[0]), F.mul(iv, t[1]), F.mul(iv, t[2])]; } }
    throw new Error('zero');
  }
  for (const a of F.elems) for (const b of F.elems) for (const c of F.elems) {
    if (F.eq(a, F.zero) && F.eq(b, F.zero) && F.eq(c, F.zero)) continue;
    const t = norm([a, b, c]); const k = t.map(x => x.join('.')).join(',');
    if (!key.has(k)) { key.set(k, pts.length); pts.push(t); }
  }
  const n = pts.length;
  if (n !== F.q * F.q + F.q + 1) throw new Error('pts ' + n);
  // lines: coefs (u,v,w), ux+vy+wz=0, from pairs
  const seen = new Map();
  for (let i = 0; i < n; i++) for (let j = i + 1; j < n; j++) {
    const A = pts[i], B = pts[j];
    const u = F.add(F.mul(A[1], B[2]), F.neg(F.mul(A[2], B[1])));
    const v = F.add(F.mul(A[2], B[0]), F.neg(F.mul(A[0], B[2])));
    const w = F.add(F.mul(A[0], B[1]), F.neg(F.mul(A[1], B[0])));
    if (F.eq(u, F.zero) && F.eq(v, F.zero) && F.eq(w, F.zero)) continue;
    const trip = [u, v, w];
    let lead = null;
    for (const x of trip) if (!F.eq(x, F.zero)) { lead = x; break; }
    if (lead === null) continue;
    const iv = F.inv(lead);
    const co = trip.map(x => F.mul(iv, x));
    const lk = co.map(x => x.join('.')).join(',');
    if (!seen.has(lk)) seen.set(lk, co);
  }
  const lines = [];
  for (const co of seen.values()) {
    const m = [];
    for (let i = 0; i < n; i++) {
      const p = pts[i];
      const s = F.add(F.add(F.mul(co[0], p[0]), F.mul(co[1], p[1])), F.mul(co[2], p[2]));
      if (F.eq(s, F.zero)) m.push(i);
    }
    if (m.length !== F.q + 1) throw new Error('line size');
    lines.push(m);
  }
  if (lines.length !== F.q * F.q + F.q + 1) throw new Error('lines ' + lines.length);
  return { F, n, pts, key, lines };
}

// ---------- GF(4): triangles full + PGL(3,4) orbit ----------
function gf4main() {
  // GF(4): t^2 + t + 1 = 0 -> poly = [1, 1]
  const F = makeField(2, [1, 1]);
  const plane = buildPlaneF(F);
  const q = 4, n = plane.n;
  log('GF(4) plane: ' + n + ' points, ' + plane.lines.length + ' lines (assert 21/21)');
  // triangles
  const lines = plane.lines;
  const nl = lines.length;
  const isect = (a, b) => { for (const p of lines[a]) if (lines[b].includes(p)) return p; throw new Error('isect'); };
  const triKeys = new Set();
  let bad = 0;
  const firstUnion = [];
  for (let i = 0; i < nl; i++) for (let j = i + 1; j < nl; j++) for (let k = j + 1; k < nl; k++) {
    const pij = isect(i, j), pik = isect(i, k), pjk = isect(j, k);
    if (pij === pik || pij === pjk || pik === pjk) continue;
    const mem = new Uint8Array(n);
    for (const p of lines[i]) mem[p] = 1;
    for (const p of lines[j]) mem[p] = 1;
    for (const p of lines[k]) mem[p] = 1;
    const key = mem.join('');
    if (triKeys.has(key)) { bad = -1; log('FAIL dup union'); break; }
    triKeys.add(key);
    if (triKeys.size === 1) { for (let x = 0; x < n; x++) if (mem[x]) firstUnion.push(x); }
    // 2-blocking + minimal (criterion lemma)
    const counts = new Uint8Array(nl);
    for (let li = 0; li < nl; li++) { let c = 0; for (const p of lines[li]) c += mem[p]; counts[li] = c; }
    let db = true; for (let li = 0; li < nl; li++) if (counts[li] < 2) { db = false; break; }
    if (!db) { bad++; break; }
    const covered = new Uint8Array(n);
    for (let li = 0; li < nl; li++) if (counts[li] === 2) for (const p of lines[li]) covered[p] = 1;
    for (let p = 0; p < n; p++) if (mem[p] && !covered[p]) { bad++; break; }
  }
  log((bad === 0 && triKeys.size === 1120) ? 'PASS A1 q=4: all ' + triKeys.size + ' triangle unions are distinct minDB of size 3q=12' : 'FAIL A1 q=4 (' + bad + ' bad, ' + triKeys.size + ')');
  // PGL(3,4)
  const elems = F.elems;
  const seen = new Set(); const perms = [];
  const M = new Array(9).fill(null);
  // det over GF(4)
  function det4(m) {
    const a = m[0], b = m[1], c = m[2], d = m[3], e = m[4], f = m[5], g = m[6], h = m[7], i = m[8];
    return F.add(F.add(F.mul(a, F.add(F.mul(e, i), F.neg(F.mul(f, h)))), F.neg(F.mul(b, F.add(F.mul(d, i), F.neg(F.mul(f, g)))))), F.mul(c, F.add(F.mul(d, h), F.neg(F.mul(e, g)))));
  }
  for (const e0 of elems) for (const e1 of elems) for (const e2 of elems) for (const e3 of elems) for (const e4 of elems) for (const e5 of elems) for (const e6 of elems) for (const e7 of elems) for (const e8 of elems) {
    M[0] = e0; M[1] = e1; M[2] = e2; M[3] = e3; M[4] = e4; M[5] = e5; M[6] = e6; M[7] = e7; M[8] = e8;
    if (F.eq(det4(M), F.zero)) continue;
    // normalize: first nonzero = 1
    let iv = null;
    for (let k = 0; k < 9; k++) if (!F.eq(M[k], F.zero)) { iv = F.inv(M[k]); break; }
    const mm = M.map(x => F.mul(iv, x));
    const ks = mm.map(x => x.join('.')).join(',');
    if (seen.has(ks)) continue;
    seen.add(ks);
    const perm = new Uint8Array(n);
    for (let i = 0; i < n; i++) {
      const p = plane.pts[i];
      const t0 = F.add(F.add(F.mul(mm[0], p[0]), F.mul(mm[1], p[1])), F.mul(mm[2], p[2]));
      const t1 = F.add(F.add(F.mul(mm[3], p[0]), F.mul(mm[4], p[1])), F.mul(mm[5], p[2]));
      const t2 = F.add(F.add(F.mul(mm[6], p[0]), F.mul(mm[7], p[1])), F.mul(mm[8], p[2]));
      if (F.eq(t0, F.zero) && F.eq(t1, F.zero) && F.eq(t2, F.zero)) throw new Error('sing');
      let nrm; const tt = [t0, t1, t2];
      for (let k2 = 0; k2 < 3; k2++) if (!F.eq(tt[k2], F.zero)) { const j = F.inv(tt[k2]); nrm = [F.mul(j, t0), F.mul(j, t1), F.mul(j, t2)]; break; }
      const kk = nrm.map(x => x.join('.')).join(',');
      const pi = plane.key.get(kk);
      if (pi === undefined) throw new Error('lookup');
      perm[i] = pi;
    }
    perms.push(perm);
  }
  let ok2 = perms.length === 60480;
  log(ok2 ? 'PASS A2 PGL(3,4) order = 60,480 (fail-closed)' : 'FAIL A2 order ' + perms.length);
  // stabilizer of first triangle union
  const memMask = new Uint8Array(n); for (const p of firstUnion) memMask[p] = 1;
  function applyVec(perm, mem) { const r = new Uint8Array(n); for (let i = 0; i < n; i++) if (mem[i]) r[perm[i]] = 1; return r; }
  let stab = 0;
  for (const perm of perms) { const r = applyVec(perm, memMask); let same = true; for (let i = 0; i < n; i++) if (r[i] !== memMask[i]) { same = false; break; } if (same) stab++; }
  const orbit = perms.length / stab;
  ok2 = ok2 && stab === 54 && orbit === 1120;
  log(ok2 ? 'PASS A3 triangle-union stabilizer = 54 (S3 x diagonal (q-1)^2=9), orbit = 60,480/54 = 1,120 = the published 1,120 orbit of 12-point minDBs (K1372)' : 'FAIL A3 stab ' + stab + ' orbit ' + orbit);
  return { triangles: triKeys.size, minDB_all: bad === 0, pgl_order: perms.length, stab, orbit, pass: bad === 0 && ok2 };
}

// ---------- GF(9): conic exterior sample ----------
function gf9main() {
  const F = makeField(3, [0, 1]); // t^2 + 1 = 0
  const plane = buildPlaneF(F);
  const q = 9, n = plane.n;
  log('GF(9) plane: ' + n + ' points, ' + plane.lines.length + ' lines (assert 91/91)');
  const lines = plane.lines;
  // standard conic: (1, t, t^2) plus (0,0,1)
  const one = F.one, tElem = [0, 1];
  const conic0 = new Uint8Array(n);
  conic0[plane.key.get([[0,0],[0,0],[1,0]].map(x=>x.join('.')).join(','))] = 1;
  for (const t of F.elems) {
    const t2 = F.mul(t, t);
    const k = [one, t, t2].map(x => x.join('.')).join(',');
    conic0[plane.key.get(k)] = 1;
  }
  let c0 = 0; for (let i = 0; i < n; i++) c0 += conic0[i];
  if (c0 !== q + 1) throw new Error('conic ' + c0);
  // generators: elementary matrices over GF(9)
  const gens = [];
  function addGen(M) {
    const perm = new Uint8Array(n);
    for (let i = 0; i < n; i++) {
      const p = plane.pts[i];
      const t0 = F.add(F.add(F.mul(M[0], p[0]), F.mul(M[1], p[1])), F.mul(M[2], p[2]));
      const t1 = F.add(F.add(F.mul(M[3], p[0]), F.mul(M[4], p[1])), F.mul(M[5], p[2]));
      const t2 = F.add(F.add(F.mul(M[6], p[0]), F.mul(M[7], p[1])), F.mul(M[8], p[2]));
      if (F.eq(t0, F.zero) && F.eq(t1, F.zero) && F.eq(t2, F.zero)) throw new Error('sing');
      let nrm; const tt = [t0, t1, t2];
      for (let k2 = 0; k2 < 3; k2++) if (!F.eq(tt[k2], F.zero)) { const j = F.inv(tt[k2]); nrm = [F.mul(j, t0), F.mul(j, t1), F.mul(j, t2)]; break; }
      perm[i] = plane.key.get(nrm.map(x => x.join('.')).join(','));
    }
    gens.push(perm);
  }
  const O = one, Z = F.zero, T = [0, 1];
  addGen([T,Z,Z, Z,O,Z, Z,Z,O]);         // diag(t,1,1)
  addGen([O,Z,Z, Z,T,Z, Z,Z,O]);         // diag(1,t,1)
  addGen([O,Z,Z, Z,O,Z, Z,Z,T]);         // diag(1,1,t)
  addGen([Z,O,Z, O,Z,Z, Z,Z,O]);         // swap x y
  addGen([O,Z,Z, Z,Z,O, Z,O,Z]);         // swap y z
  addGen([O,O,Z, Z,O,Z, Z,Z,O]);         // transvection x += y (on coords)
  addGen([O,Z,Z, Z,O,O, Z,Z,O]);         // y += z
  addGen([O,Z,O, O,O,Z, Z,Z,O]);         // invertible mix (det=1)
  let seed = 20261128;
  const rnd = () => { seed = (seed * 1103515245 + 12345) & 0x7fffffff; return seed; };
  function compose(a, b) { const r = new Uint8Array(n); for (let i = 0; i < n; i++) r[i] = b[a[i]]; return r; }
  function applyVec(perm, mem) { const r = new Uint8Array(n); for (let i = 0; i < n; i++) if (mem[i]) r[perm[i]] = 1; return r; }
  // random invertible matrices via rejection sampling (seeded); any image of a conic is a conic
  function randPermFromMatrix() {
    for (;;) {
      const M = [];
      for (let k = 0; k < 9; k++) M.push(F.elems[rnd() % F.elems.length]);
      // det over GF(9)
      const a = M[0], b = M[1], c = M[2], d = M[3], e = M[4], f = M[5], g = M[6], h = M[7], ii = M[8];
      const det = F.add(F.add(F.mul(a, F.add(F.mul(e, ii), F.neg(F.mul(f, h)))), F.neg(F.mul(b, F.add(F.mul(d, ii), F.neg(F.mul(f, g)))))), F.mul(c, F.add(F.mul(d, h), F.neg(F.mul(e, g)))));
      if (F.eq(det, F.zero)) continue;
      const perm = new Uint8Array(n);
      for (let i = 0; i < n; i++) {
        const p = plane.pts[i];
        const t0 = F.add(F.add(F.mul(M[0], p[0]), F.mul(M[1], p[1])), F.mul(M[2], p[2]));
        const t1 = F.add(F.add(F.mul(M[3], p[0]), F.mul(M[4], p[1])), F.mul(M[5], p[2]));
        const t2 = F.add(F.add(F.mul(M[6], p[0]), F.mul(M[7], p[1])), F.mul(M[8], p[2]));
        let nrm; const tt = [t0, t1, t2];
        for (let k2 = 0; k2 < 3; k2++) if (!F.eq(tt[k2], F.zero)) { const j = F.inv(tt[k2]); nrm = [F.mul(j, t0), F.mul(j, t1), F.mul(j, t2)]; break; }
        perm[i] = plane.key.get(nrm.map(x => x.join('.')).join(','));
      }
      return perm;
    }
  }
  let ok = true; const nsamp = 200;
  const seenC = new Set();
  for (let s = 0; s < nsamp; s++) {
    const perm = randPermFromMatrix();
    const cmv = applyVec(perm, conic0);
    const kk = cmv.join(''); if (seenC.has(kk)) { s--; continue; }
    seenC.add(kk);
    // line types
    const tanCount = new Uint8Array(n);
    let ntan = 0, nsec = 0, nextl = 0;
    const lineConic = new Uint16Array(lines.length);
    for (let li = 0; li < lines.length; li++) {
      let cc = 0; for (const p of lines[li]) cc += cmv[p];
      lineConic[li] = cc;
      if (cc === 1) { ntan++; for (const p of lines[li]) if (!cmv[p]) tanCount[p]++; }
      else if (cc === 2) nsec++;
      else if (cc === 0) nextl++;
      else { ok = false; log('FAIL q9 line-conic ' + cc); }
    }
    if (ntan !== 10 || nsec !== 45 || nextl !== 36) { ok = false; log('FAIL q9 types ' + ntan + '/' + nsec + '/' + nextl); continue; }
    const ext = new Uint8Array(n); let next = 0, nint = 0;
    for (let i = 0; i < n; i++) {
      if (cmv[i]) continue;
      if (tanCount[i] === 2) { ext[i] = 1; next++; }
      else if (tanCount[i] === 0) nint++;
      else { ok = false; log('FAIL q9 tan/pt ' + tanCount[i]); }
    }
    if (next !== 45 || nint !== 36) { ok = false; log('FAIL q9 ext/int ' + next + '/' + nint); continue; }
    // 2-blocking + line profile + non-minimality
    let db = true, twoLine = false;
    for (let li = 0; li < lines.length; li++) {
      let c2 = 0; for (const p of lines[li]) c2 += ext[p];
      if (c2 < 2) { db = false; break; }
      if (c2 === 2) twoLine = true;
      const cc = lineConic[li];
      if (cc === 1 && c2 !== 9) { ok = false; log('FAIL q9 tangent ext ' + c2); }
      if (cc === 2 && c2 !== 4) { ok = false; log('FAIL q9 secant ext ' + c2); }
      if (cc === 0 && c2 !== 5) { ok = false; log('FAIL q9 extline ext ' + c2); }
    }
    if (!db) { ok = false; log('FAIL q9 not blocking'); continue; }
    if (twoLine) { ok = false; log('FAIL q9 has 2-line (unexpected)'); continue; }
    // all removals keep blocking
    let keptAll = 0;
    for (let i = 0; i < n; i++) if (ext[i]) {
      ext[i] = 0;
      let still = true;
      for (let li = 0; li < lines.length; li++) { let c2 = 0; for (const p of lines[li]) c2 += ext[p]; if (c2 < 2) { still = false; break; } }
      if (still) keptAll++;
      ext[i] = 1;
    }
    if (keptAll !== 45) { ok = false; log('FAIL q9 removal ' + keptAll); }
  }
  log(ok ? 'PASS B1 q=9: ' + nsamp + ' sampled conics: exterior sets (45 pts) are 2-blocking, NOT minimal (all 45 removals keep blocking, no 2-point line); line profile tangent 9 / secant 4 / exterior-line 5; line types 10/45/36' : 'FAIL B1 q=9');
  return { sample: nsamp, pass: ok };
}

const t0 = Date.now();
const gf4 = gf4main();
const gf9 = gf9main();
const results = {
  date: '2026-11-28',
  purpose: 'K1380 addon: triangle theorem at even q=4 (full + orbit identification) and conic exterior at q=9 (sample)',
  gf4_triangles: gf4,
  gf9_conic_exterior: gf9,
  wall_ms_noop: 0
};
fs.writeFileSync(__dirname + '/../out/addon-results.json', JSON.stringify(results, null, 2) + '\n');
fs.writeFileSync(__dirname + '/../out/addon_log.txt', LOG.join('\n') + '\n');
const all = gf4.pass && gf9.pass;
log(all ? 'ADDON ALL: PASS' : 'ADDON ALL: FAIL');
console.error('wall ' + (Date.now() - t0) + 'ms');
