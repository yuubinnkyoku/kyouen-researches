// syscheck123.js: 3-system Diophantine characterization verifier for the
// (1,2,3) family (K2076 amend 10, T6i).
//
// Type-X atom of a (1,2,3) class: pair (u,v) on the 3-point row (height h3),
// single b on the 2-point row (height h2), common point c on the 1-point row
// (height h1). Normalized to c=0 the true-circle condition is
//   (b-u)(b-v)/(h2-h3) + uv/(h3-h1) = h1-h2,
// which for the 6 permutation keys collapses to 3 systems:
//   I   (keys 2,3,1 / 1,3,2): b^2 - b(u+v) + 2uv = -2
//   II  (keys 3,1,2 / 2,1,3): b^2 - b(u+v) - uv  = -2
//   III (keys 3,2,1 / 1,2,3): 2b^2 - 2b(u+v) + uv = 2
//     (III <=> u^2 + v^2 + 4 = w^2 with w = 2b-u-v: the (1,2,2) template
//      surface of K2070, with the sign conventions w = +-(2b-u-v).)
//
// A class is the integer solution (x,y,z,s,t): 3-row columns {x,y,z} with
// z = shared ak, 2-row columns {s,t}, 1-row point c (=0 after translation),
// atoms (x,z)@s and (y,z)@t, Omega chord sum x+y = s+t (this is exactly the
// unique valid 220: 3-row pair {x,y} x 2-row pair {s,t} with equal sums).
// Given (x,z,s) satisfying atom 1, t is DETERMINED (linear, the t^2 cancels
// against the chord substitution y = s+t-x):
//   I:   t (x-s+z)   = 2z(x-s) - 2
//   II:  t (x-s-2z)  = -(z(x-s) + 2)
//   III: t (2(x-s)-z) = 2 + z(x-s)
// Zero-denominator cases have no solution (numerators -2z^2-2, -(2z^2+2),
// 2+z^2/2 are never 0), so the solution set is effectively 1-dimensional
// (Pell-type, sparse): atom 1 is a quadratic in s with 0..2 integer roots.
//
// Modes:
//   node syscheck123.js <classes123.json>     forward + converse on a dump
//     forward: every dumped class has v=2 (exactly 2 valid 211s, both
//       type-X, pairs {x,z}/{y,z} sharing ak, distinct b), exactly 1 valid
//       220 = the Omega pair, perU=(0,1,0,0), and satisfies the system
//       equations + chord sum + t-formula after c=0 normalization.
//     converse: integer solutions with span <= maxSpan(dump) (values bounded
//       by the span since c=0 is one of the columns) must reproduce the dump
//       class set EXACTLY (both directions).
//     CHECKT env (optional): JSON {key: T} cross-check of per-key
//       T(m) = sum (m - span) at m = maxSpan+1 against the counter log.
//   PREDM=100 node syscheck123.js             prediction only:
//     span table <= PREDM-1, T(PREDM) = sum n(s)(PREDM-s), signature check
//     (v=2 + unique 220) on every predicted class, spans beyond PREDM-1
//     found within R (complete up to span R).
//   R env: enumeration radius, default 130 (complete for span <= 130 since
//     c=0 pins min <= 0 <= max).
//
// Epistemic note: "system solution => triple-holding class" is unconditional
// algebra; "class => system solution" (the 2-atom ansatz) is machine-verified
// here only up to the dumped range. Predicted spans beyond that range are
// predictions, not universal claims.
'use strict';
const fs = require('fs');

// ---- det4zero (verbatim from counter123.js) ----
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

const KEYS = ['1,2,3', '2,1,3', '1,3,2', '3,1,2', '2,3,1', '3,2,1'];
function keyRows(key) {
  const sz = key.split(',').map(Number);
  let r3 = -1, r2 = -1, r1 = -1;
  for (let r = 0; r < 3; r++) { if (sz[r] === 3) r3 = r; else if (sz[r] === 2) r2 = r; else r1 = r; }
  return { r3, r2, r1 };
}
function sysForKey(key) {
  if (key === '2,3,1' || key === '1,3,2') return 1;
  if (key === '3,1,2' || key === '2,1,3') return 2;
  return 3;
}
function atomOK(sys, u, v, b) {
  if (sys === 1) return b * b - b * (u + v) + 2 * u * v === -2;
  if (sys === 2) return b * b - b * (u + v) - u * v === -2;
  return 2 * b * b - 2 * b * (u + v) + u * v === 2;
}
function tFrom(sys, x, z, s) {
  let den, num;
  if (sys === 1) { den = x - s + z; num = 2 * z * (x - s) - 2; }
  else if (sys === 2) { den = x - s - 2 * z; num = -(z * (x - s) + 2); }
  else { den = 2 * (x - s) - z; num = 2 + z * (x - s); }
  if (den === 0) return null;
  if (num % den !== 0) return null;
  return num / den;
}
function isqrt(n) {
  if (n < 0) return null;
  let r = Math.floor(Math.sqrt(n));
  while (r * r > n) r--;
  while ((r + 1) * (r + 1) <= n) r++;
  return r;
}

// ---- forward core: structural signature of one class ----
// Returns { ok, reason, sol: [x,y,z,s,t] (translated, c=0) }.
function checkCore(cls, key) {
  const rows = cls.split('|').map(r => r.split(',').map(Number));
  const sz = key.split(',').map(Number);
  for (let r = 0; r < 3; r++) if (rows[r].length !== sz[r]) return { ok: false, reason: 'key/size mismatch' };
  const { r3, r2, r1 } = keyRows(key);
  const R3 = rows[r3], R2 = rows[r2], R1 = rows[r1];
  const c = R1[0];
  const valid = [];
  for (let i = 0; i < 3; i++) for (let j = i + 1; j < 3; j++) {
    const u = Math.min(R3[i], R3[j]), v = Math.max(R3[i], R3[j]);
    for (const b of R2) {
      if (det4zero([[u, r3], [v, r3], [b, r2], [c, r1]])) valid.push({ type: 'X', pair: [u, v], b });
    }
  }
  for (const u3 of R3) {
    if (det4zero([[R2[0], r2], [R2[1], r2], [u3, r3], [c, r1]])) valid.push({ type: 'Y', pair: null, b: null });
  }
  if (valid.length !== 2) return { ok: false, reason: 'v=' + valid.length + ' (expected 2 valid 211s)' };
  if (valid[0].type !== 'X' || valid[1].type !== 'X') return { ok: false, reason: 'non-type-X atom present' };
  const p1 = valid[0].pair, p2 = valid[1].pair;
  let shared = null;
  for (const w of p1) if (p2.includes(w)) shared = w;
  if (shared === null) return { ok: false, reason: 'no shared ak' };
  const x1 = p1[0] === shared ? p1[1] : p1[0];
  const x2 = p2[0] === shared ? p2[1] : p2[0];
  const b1 = valid[0].b, b2 = valid[1].b;
  if (b1 === b2) return { ok: false, reason: 'b not distinct' };
  const sum2 = R2[0] + R2[1];
  const pairs220 = [];
  for (let i = 0; i < 3; i++) for (let j = i + 1; j < 3; j++) if (R3[i] + R3[j] === sum2) pairs220.push([R3[i], R3[j]]);
  if (pairs220.length !== 1) return { ok: false, reason: 'valid220 count ' + pairs220.length };
  const q = pairs220[0];
  if (!((q[0] === x1 && q[1] === x2) || (q[0] === x2 && q[1] === x1))) return { ok: false, reason: '220 pair != Omega pair' };
  if (x1 + x2 !== sum2) return { ok: false, reason: 'Omega chord sum fails' };
  const sys = sysForKey(key);
  const X1 = x1 - c, X2 = x2 - c, Z = shared - c, B1 = b1 - c, B2 = b2 - c;
  if (!atomOK(sys, X1, Z, B1)) return { ok: false, reason: 'atom1 system equation fails' };
  if (!atomOK(sys, X2, Z, B2)) return { ok: false, reason: 'atom2 system equation fails' };
  const tA = tFrom(sys, X1, Z, B1), tB = tFrom(sys, X2, Z, B2);
  if (tA === null || tA !== B2 || tB === null || tB !== B1) return { ok: false, reason: 't-formula mismatch' };
  return { ok: true, sol: [X1, X2, Z, B1, B2] };
}

// ---- converse: enumerate integer solutions ----
// Returns { byCls: Map(cls -> {span,key}), spanSets: Map(span -> Set(cls)) }
// for span <= collectMax (byCls restricted to span <= spanMax).
function enumerate(R, spanMax, collectMax) {
  const byCls = new Map();
  const spanSets = new Map();
  let nSol = 0;
  for (const key of KEYS) {
    const sys = sysForKey(key);
    const { r3, r2, r1 } = keyRows(key);
    for (let x = -R; x <= R; x++) for (let z = -R; z <= R; z++) {
      let roots = [];
      if (sys === 1) {
        const D = x * x - 6 * x * z + z * z - 8;
        const w = isqrt(D);
        if (w !== null && w * w === D) {
          if (((x + z) + w) % 2 === 0) roots.push(((x + z) + w) / 2);
          if (((x + z) - w) % 2 === 0) roots.push(((x + z) - w) / 2);
        }
      } else if (sys === 2) {
        // b^2 - b(x+z) - xz + 2 = 0: D = (x+z)^2 - 4(-xz+2) = x^2+6xz+z^2-8
        const D = x * x + 6 * x * z + z * z - 8;
        const w = isqrt(D);
        if (w !== null && w * w === D) {
          if (((x + z) + w) % 2 === 0) roots.push(((x + z) + w) / 2);
          if (((x + z) - w) % 2 === 0) roots.push(((x + z) - w) / 2);
        }
      } else {
        const D = x * x + z * z + 4;
        const w = isqrt(D);
        if (w !== null && w * w === D) {
          if (((x + z) + w) % 2 === 0) roots.push(((x + z) + w) / 2);
          if (((x + z) - w) % 2 === 0) roots.push(((x + z) - w) / 2);
        }
      }
      for (const s of roots) {
        if (!atomOK(sys, x, z, s)) continue; // defensive: root must satisfy atom 1
        const t = tFrom(sys, x, z, s);
        if (t === null) continue;
        const y = s + t - x;
        if (!atomOK(sys, y, z, t)) continue; // defensive: auto by derivation
        // non-degeneracy: rows are SETS of distinct columns
        if (x === y || x === z || y === z || s === t) continue;
        nSol++;
        const cols3 = [x, y, z].sort((a, b) => a - b);
        const cols2 = [s, t].sort((a, b) => a - b);
        const all = [x, y, z, s, t, 0];
        const mn = Math.min(...all), mx = Math.max(...all);
        const span = mx - mn;
        if (span > collectMax) continue;
        const rs = ['', '', ''];
        rs[r3] = cols3.map(v => v - mn).join(',');
        rs[r2] = cols2.map(v => v - mn).join(',');
        rs[r1] = String(-mn);
        const cls = rs.join('|');
        if (!spanSets.has(span)) spanSets.set(span, new Set());
        spanSets.get(span).add(cls);
        if (span <= spanMax) byCls.set(cls, { span, key });
      }
    }
  }
  return { byCls, spanSets, nSol };
}

// ---- self-test on a known span-15 system-III solution ----
(function selfTest() {
  const ok = atomOK(3, 3, 6, 1) && atomOK(3, -9, 6, -7) && tFrom(3, 3, 6, 1) === -7
    && atomOK(1, 0, 0, 2) === false && tFrom(3, 3, 6, 8) === null;
  console.log('SELF-TEST ' + (ok ? 'PASS' : 'FAIL'));
  if (!ok) process.exit(1);
})();

const args = process.argv.slice(2);
const R = parseInt(process.env.R || '130', 10);
const PREDM = process.env.PREDM ? parseInt(process.env.PREDM, 10) : null;
let allOk = true;

if (args[0]) {
  const dump = JSON.parse(fs.readFileSync(args[0], 'utf8'));
  console.log('# dump ' + args[0] + ': ' + dump.length + ' classes');
  // forward
  let fpass = 0;
  for (const rec of dump) {
    let mn = Infinity, mx = -Infinity;
    for (const r of rec.cls.split('|')) for (const c of r.split(',').map(Number)) { if (c < mn) mn = c; if (c > mx) mx = c; }
    if (mx - mn !== rec.span) { console.log('FAIL span mismatch ' + rec.cls); allOk = false; continue; }
    if (JSON.stringify(rec.perU) !== JSON.stringify([0, 1, 0, 0])) { console.log('FAIL perU ' + rec.cls); allOk = false; continue; }
    const res = checkCore(rec.cls, rec.key);
    if (!res.ok) { console.log('FAIL ' + rec.cls + ' (' + rec.key + '): ' + res.reason); allOk = false; }
    else fpass++;
  }
  console.log('FORWARD ' + fpass + '/' + dump.length + (fpass === dump.length ? ' ALL PASS' : ' FAIL'));
  if (fpass !== dump.length) allOk = false;
  // converse
  const maxSpan = Math.max(...dump.map(r => r.span));
  const { byCls, nSol } = enumerate(R, maxSpan, maxSpan);
  const dumpSet = new Set(dump.map(r => r.cls));
  let missing = 0, extra = 0;
  for (const rec of dump) if (!byCls.has(rec.cls)) { missing++; console.log('MISSING-IN-CONVERSE ' + rec.cls + ' (' + rec.key + ')'); }
  for (const [cls, v] of byCls) if (!dumpSet.has(cls)) { extra++; console.log('EXTRA-IN-CONVERSE ' + cls + ' (' + v.key + ') span ' + v.span); }
  const spanAgree = dump.every(r => byCls.has(r.cls) && byCls.get(r.cls).span === r.span && byCls.get(r.cls).key === r.key);
  console.log('CONVERSE (R=' + R + ', span<=' + maxSpan + ', ' + nSol + ' raw solutions) ' + byCls.size + ' classes: '
    + (missing === 0 && extra === 0 && spanAgree && byCls.size === dumpSet.size ? 'EXACT MATCH' : 'MISMATCH missing=' + missing + ' extra=' + extra));
  if (missing !== 0 || extra !== 0 || !spanAgree || byCls.size !== dumpSet.size) allOk = false;
  // per-key T at m (CHECKM, default maxSpan+1)
  const m = process.env.CHECKM ? parseInt(process.env.CHECKM, 10) : maxSpan + 1;
  const perT = {};
  for (const rec of dump) perT[rec.key] = (perT[rec.key] || 0) + (m - rec.span);
  console.log('per-key T(' + m + ') from classes: ' + JSON.stringify(perT));
  if (process.env.CHECKT) {
    const exp = JSON.parse(process.env.CHECKT);
    const ok = Object.keys(exp).length === Object.keys(perT).length && Object.keys(exp).every(k => perT[k] === exp[k]);
    console.log('CROSS-CHECK vs counter log: ' + (ok ? 'PASS' : 'FAIL'));
    if (!ok) allOk = false;
  }
}

if (PREDM) {
  const spanMax = PREDM - 1;
  const { byCls, spanSets } = enumerate(R, spanMax, R);
  // span table
  const spans = Array.from(spanSets.keys()).filter(s => s <= spanMax).sort((a, b) => a - b);
  let total = 0, T = 0;
  console.log('# predicted (1,2,3) span table m<=' + PREDM + ' (R=' + R + ')');
  const perKeySpan = new Map();
  for (const [cls, v] of byCls) {
    const k = v.span + ':' + v.key;
    perKeySpan.set(k, (perKeySpan.get(k) || 0) + 1);
  }
  for (const s of spans) {
    const n = spanSets.get(s).size;
    total += n; T += n * (PREDM - s);
    const byKey = {};
    for (const key of KEYS) if (perKeySpan.get(s + ':' + key)) byKey[key] = perKeySpan.get(s + ':' + key);
    console.log('span ' + s + ' -> ' + n + 'cls ' + JSON.stringify(byKey));
  }
  console.log('total classes span<=' + spanMax + ': ' + total + '   T(1,2,3)(' + PREDM + ') = ' + T);
  // signature check on every predicted class
  let sig = 0, sigFail = 0;
  for (const [cls, v] of byCls) {
    const res = checkCore(cls, v.key);
    if (res.ok) sig++; else { sigFail++; console.log('SIGNATURE FAIL ' + cls + ' (' + v.key + '): ' + res.reason); }
  }
  console.log('SIGNATURE (v=2 + unique 220) on predicted classes: ' + sig + '/' + byCls.size + (sigFail === 0 ? ' ALL PASS' : ' FAIL'));
  if (sigFail !== 0) allOk = false;
  // spans beyond
  const beyond = Array.from(spanSets.keys()).filter(s => s > spanMax).sort((a, b) => a - b);
  if (beyond.length) console.log('spans beyond ' + spanMax + ' (complete up to R=' + R + '): ' + beyond.map(s => s + ':' + spanSets.get(s).size + 'cls').join('  '));
}
console.log('SYSCHECK ' + (allOk ? 'ALL PASS' : 'FAIL'));
