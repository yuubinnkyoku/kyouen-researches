// ROW-T4 COLLAPSE kit (1115z-20261227): single-row collapse law for 1-free min=2
// families at row z = t-4, plus the K3538 antecedent-(i) repair (B2-prime).
//
// LAW (conjecture, complete machine verification t=6..20):
//   For every 1-free family X with min(X)=2, |X|>=3, sum t (classes alleq/z0/mixed),
//   row_{t-4}(X) = row_{t-4}(body (t-2,2)) at EVERY R in [0, t+(t-4)+n-2] (T-CSUM, K1312)
//   EXCEPT exactly two recorded points:
//     (2,2,2)   @ t=6, row 2, R=8:  X=1, body=0
//     (2,2,2,2) @ t=8, row 4, R=13: X=2, body=0
//   Both exceptions are alleq families whose needed row t-4 lies strictly BELOW their
//   collapse band (alleq zstar: (2^3)->4 > 2, (2^4)->5 > 4; for k>=5 the needed row
//   2k-4 IS the band edge (K3513 dist=4), and no further exceptions occur (verified
//   (2^5)..(2^10) = t=10..20 clean).
//
// K3538 ANTICEDENT-(i) REPAIR (machine-verified, s=6..18, 221 families):
//   K3538's B2 assumed every A-child equals the shared body (s-3,2) at row s-5
//   [= ZSTAR-2M(s-1)]. That antecedent is FALSE at exactly the two child points above
//   (parents (3,2,2)@s7 R9, (3,2,2,2)@s9 R14). B2-prime: with TRUE engine A-child
//   values (i) + the K3537 UPSILON form (ii) + engine C-child (iii), the mex equals
//   the K3532 EDGE-BLOCK value v(R) at EVERY R for ALL 126 families s=6..16 (and the
//   extension s=17,18, 95 families). The published B2 (body-assumed (i)) also passes:
//   the two exception points are mex-innocent (R3 records the option sets).
//   => K3538's dependency (i) ZSTAR-2M(s-1) is replaced by the strictly weaker
//   single-row law ROW-T4 + 2 recorded A-child points.
//
// Batteries:
//   X0  engine sanity: H vs Hraw (spot)
//   R1  ROW-T4 complete census t=6..20 (367 fams, 12,511 pts, exactly 2 exception pts)
//   R2  exception structure (alleq table, z0 clean, exception local context)
//   R3  mex-innocence of the 2 exception points (option sets with true vs body (i))
//   R4  B2-prime s=6..16 (126 fams): mex{true (i), K3537 (ii), engine (iii)} = v(R)
//   R5  B2-prime extension s=17,18 (95 fams)
//   R6  TAMPER: ii-noblk / v-E+2 / v-tailflip / i-xor / iii-xor (all must flag)
//
// Fail-closed: any assertion failure -> nonzero exit. Deterministic: no Date/random.
'use strict';
const { H, Hraw, norm } = require('./engine.js');

function q(k) { return (k % 2 === 1) ? k : k - 1; }
function p(k) { return (k % 2 === 0) ? k : k - 1; }
function fail(msg) { console.error('FAIL-CLOSED: ' + msg); process.exitCode = 1; throw new Error(msg); }
function assert(cond, msg) { if (!cond) fail(msg); }
function mex(S) { let g = 0; while (S.has(g)) g++; return g; }

// all 1-free families with min=2, |X|>=3, sum t (no length cap needed: max tokens
// at t=20 is (2^10); enumeration completeness asserted via per-t counts in R1)
function famsMin2(t) {
  const out = [];
  (function rec(rem, max, cur) {
    if (rem === 0) { if (cur.length >= 3 && Math.min(...cur) === 2) out.push(cur.slice()); return; }
    for (let pt = Math.min(max, rem); pt >= 2; pt--) rec(rem - pt, pt, cur.concat([pt]));
  })(t, t, []);
  return out;
}
// all 1-free families, |X|>=2, sum s (cap 12: max tokens at s=18 is 9)
function famsAll(s) {
  const out = [];
  (function rec(rem, max, cur) {
    if (rem === 0 && cur.length >= 2) { out.push(cur.slice()); return; }
    if (cur.length >= 12) return;
    for (let pt = Math.min(max, rem); pt >= 2; pt--) rec(rem - pt, pt, cur.concat([pt]));
  })(s, s, []);
  return out;
}
function classify(X) {
  const n = X.length;
  if (n === 2) return 'two';
  let alleq = true; for (const t of X) if (t !== X[0]) { alleq = false; break; }
  if (alleq) return 'alleq';
  if (n === 3) {
    const [a, b, c] = X;
    if ((a === b + 1 && b === c) || (a === b && b === c + 1)) return 'z0';
  }
  return 'mixed';
}

// ---- R1: ROW-T4 complete census t=6..20 ----
function r1() {
  const perT = {}; const cls = { alleq: 0, z0: 0, mixed: 0 };
  let fams = 0, pts = 0;
  const bad = [];
  for (let t = 6; t <= 20; t++) {
    const z = t - 4, body = norm([t - 2, 2]);
    let famT = 0;
    for (const X of famsMin2(t)) {
      fams++; famT++;
      cls[classify(X)]++;
      const Rm = t + z + X.length - 2;
      for (let R = 0; R <= Rm; R++) {
        pts++;
        const a = H(R, X, z), b = H(R, body, z);
        if (a !== b) bad.push({ t, X: X.join(','), cls: classify(X), R, Xval: a, bodyVal: b });
      }
    }
    perT[t] = famT;
  }
  return { fams, cls, pts, bad, perT };
}

// ---- B2-prime pass over one family.
// mode: 'true' (i)=engine | 'body' (i)=body value (published B2)
//       | 'ii-noblk' | 'v-E+2' | 'v-tailflip' | 'i-xor' | 'iii-xor'
// returns { bad, diffPts } where diffPts = points where true (i) != body (i)
function passB2(X, mode) {
  const s = X.reduce((a, b) => a + b, 0);
  const kind = classify(X);
  const z = s - 5, Y = norm([s - 2, 2]);
  const nn = X.length, Rm = s + z + nn - 2;
  const srt = X.slice().sort((a, b) => b - a);
  const m2 = srt[nn - 2];
  let EX = (kind === 'mixed') ? q(s - 2 + m2) : -1;
  if (mode === 'v-E+2') EX += 2;
  const end = 2 * s - 5;
  const v = (R) => {
    const b = H(R, Y, z);
    if (kind === 'mixed' && R % 2 === 1 && R > EX && R <= end) {
      return (mode === 'v-tailflip') ? (s + 1) % 2 : s % 2;
    }
    return b;
  };
  let bad = 0; const diffPts = [];
  for (let R = 1; R <= Rm; R++) {
    const opts = new Set();
    for (const t of new Set(X)) {
      let child;
      if (t === 2) child = norm(X.map((u, i) => i === X.indexOf(2) ? 1 : u));
      else { const i = X.indexOf(t); child = norm(X.map((u, j) => j === i ? u - 1 : u)); }
      if (t === 2) {
        // (ii) the 2->1 child Z, K3537 UPSILON-ROW form
        const tp = s - 1, zz = tp - 4;
        const srtZ = child.slice().sort((a, b) => b - a);
        const m2p = srtZ[srtZ.length - 2];
        const S2 = p(tp + m2p), E2 = tp + zz;
        const inBlk = (R - 1) % 2 === 0 && (R - 1) >= S2 && (R - 1) <= E2;
        let val;
        if (mode === 'ii-noblk') val = H(R - 1, norm([tp - 1, 1]), zz);
        else val = inBlk ? tp % 2 : H(R - 1, norm([tp - 1, 1]), zz);
        opts.add(val);
      } else {
        // (i) min-m A-child at row z = s-5 = (child sum) - 4
        const trueVal = H(R - 1, child, z);
        const bodyVal = H(R - 1, norm([s - 3, 2]), s - 5);
        if (trueVal !== bodyVal) diffPts.push({ s, X: X.join(','), R, child: child.join(','), rr: R - 1, trueVal, bodyVal });
        let val;
        if (mode === 'true' || mode === 'ii-noblk' || mode === 'v-E+2' || mode === 'v-tailflip' || mode === 'iii-xor') val = trueVal;
        else if (mode === 'body') val = bodyVal;
        else if (mode === 'i-xor') val = (trueVal + 1) % 3;
        else fail('unknown mode ' + mode);
        opts.add(val);
      }
    }
    // (iii) C-child
    if (z - 1 >= 0) {
      const w = (mode === 'iii-xor') ? (2 ^ H(R - 1, X, z - 1)) : (1 ^ H(R - 1, X, z - 1));
      opts.add(w);
    }
    if (mex(opts) !== v(R)) bad++;
  }
  return { bad, diffPts };
}

// ---- R3: option-set dump at one parent point ----
function optDump(X, Rpoint, useTrueI) {
  const s = X.reduce((a, b) => a + b, 0);
  const kind = classify(X);
  const z = s - 5, Y = norm([s - 2, 2]);
  const opts = new Set(); const items = [];
  for (const t of new Set(X)) {
    let child;
    if (t === 2) child = norm(X.map((u, i) => i === X.indexOf(2) ? 1 : u));
    else { const i = X.indexOf(t); child = norm(X.map((u, j) => j === i ? u - 1 : u)); }
    if (t === 2) {
      const tp = s - 1, zz = tp - 4;
      const srtZ = child.slice().sort((a, b) => b - a);
      const m2p = srtZ[srtZ.length - 2];
      const S2 = p(tp + m2p), E2 = tp + zz;
      const inBlk = (Rpoint - 1) % 2 === 0 && (Rpoint - 1) >= S2 && (Rpoint - 1) <= E2;
      const val = inBlk ? tp % 2 : H(Rpoint - 1, norm([tp - 1, 1]), zz);
      opts.add(val); items.push('ii:' + val + (inBlk ? '(blk)' : ''));
    } else {
      const trueVal = H(Rpoint - 1, child, z);
      const bodyVal = H(Rpoint - 1, norm([s - 3, 2]), s - 5);
      const val = useTrueI ? trueVal : bodyVal;
      opts.add(val); items.push('i:' + val + (useTrueI ? '(true)' : '(body)'));
    }
  }
  if (z - 1 >= 0) { const w = 1 ^ H(Rpoint - 1, X, z - 1); opts.add(w); items.push('iii:' + w); }
  const srt = X.slice().sort((a, b) => b - a);
  const m2 = srt[X.length - 2];
  const EX = (kind === 'mixed') ? q(s - 2 + m2) : -1;
  let vR;
  { const b = H(Rpoint, Y, z); vR = (kind === 'mixed' && Rpoint % 2 === 1 && Rpoint > EX && Rpoint <= 2 * s - 5) ? s % 2 : b; }
  return { items, mex: mex(opts), v: vR };
}

function main() {
  const audit = { kit: 'row-t4-collapse-1115z-20261227', batteries: {}, pass: true };

  // X0 engine sanity
  let c0bad = 0, c0n = 0;
  for (let s = 3; s <= 8; s++) {
    for (const X of (function () {
      const out = [];
      (function rec(rem, max, cur) {
        if (rem === 0) { if (cur.length >= 2) out.push(cur.slice()); return; }
        if (cur.length >= 8) return;
        for (let t = Math.min(max, rem); t >= 1; t--) rec(rem - t, t, cur.concat([t]));
      })(s, s, []);
      return out;
    })()) {
      for (let z = 0; z <= s + 1; z++) {
        for (let t = 0; t <= s + z; t += 3) { c0n++; if (H(t, X, z) !== Hraw(t, X, z)) c0bad++; }
      }
    }
  }
  assert(c0bad === 0, 'X0 H vs Hraw ' + c0bad);
  audit.batteries.X0_engine_sanity = { pts: c0n, bad: c0bad };

  // R1 ROW-T4 complete census t=6..20
  const r1r = r1();
  assert(r1r.fams === 367, 'R1 family count ' + r1r.fams);
  assert(r1r.cls.alleq === 8, 'R1 alleq ' + r1r.cls.alleq);
  assert(r1r.cls.z0 === 2, 'R1 z0 ' + r1r.cls.z0);
  assert(r1r.cls.mixed === 357, 'R1 mixed ' + r1r.cls.mixed);
  assert(r1r.pts === 12511, 'R1 points ' + r1r.pts);
  const EXP_PER_T = { 6: 1, 7: 1, 8: 3, 9: 3, 10: 6, 11: 7, 12: 11, 13: 13, 14: 20, 15: 23, 16: 33, 17: 40, 18: 54, 19: 65, 20: 87 };
  for (const k of Object.keys(EXP_PER_T)) {
    assert(r1r.perT[k] === EXP_PER_T[k], 'R1 perT[' + k + '] = ' + r1r.perT[k] + ' != ' + EXP_PER_T[k]);
  }
  assert(r1r.bad.length === 2, 'R1 exception count ' + r1r.bad.length);
  const e1 = r1r.bad[0], e2 = r1r.bad[1];
  assert(e1.t === 6 && e1.X === '2,2,2' && e1.cls === 'alleq' && e1.R === 8 && e1.Xval === 1 && e1.bodyVal === 0, 'R1 exception1 ' + JSON.stringify(e1));
  assert(e2.t === 8 && e2.X === '2,2,2,2' && e2.cls === 'alleq' && e2.R === 13 && e2.Xval === 2 && e2.bodyVal === 0, 'R1 exception2 ' + JSON.stringify(e2));
  audit.batteries.R1_rowt4_census_t6_20 = {
    fams: r1r.fams, cls: r1r.cls, pts: r1r.pts, perT: r1r.perT,
    exceptions: r1r.bad,
    note: 'row_{t-4}(X) = row_{t-4}((t-2,2)) on all of [0, T-CSUM] except exactly 2 recorded points'
  };

  // R2 exception structure
  const alleqTable = [];
  for (let k = 3; k <= 10; k++) {
    const t = 2 * k;
    const X = new Array(k).fill(2);
    const z = t - 4, body = norm([t - 2, 2]);
    const Rm = t + z + X.length - 2;
    let bad = 0, badR = -1;
    for (let R = 0; R <= Rm; R++) if (H(R, X, z) !== H(R, body, z)) { bad++; badR = R; }
    alleqTable.push({ k, t, row: z, bad, badR: bad === 1 ? badR : null });
  }
  assert(alleqTable.filter(e => e.k === 3)[0].bad === 1 && alleqTable.filter(e => e.k === 3)[0].badR === 8, 'R2 (2^3)');
  assert(alleqTable.filter(e => e.k === 4)[0].bad === 1 && alleqTable.filter(e => e.k === 4)[0].badR === 13, 'R2 (2^4)');
  for (const e of alleqTable) if (e.k >= 5) assert(e.bad === 0, 'R2 (2^' + e.k + ') bad ' + e.bad);
  // z0 clean
  for (const X of [[3, 2, 2], [3, 3, 2]]) {
    const t = X.reduce((a, b) => a + b, 0);
    const z = t - 4, body = norm([t - 2, 2]);
    const Rm = t + z + 3 - 2;
    for (let R = 0; R <= Rm; R++) assert(H(R, norm(X), z) === H(R, body, z), 'R2 z0 ' + X.join(',') + ' R' + R);
  }
  // exception local context (row dump around the exception points)
  const ctx = [];
  for (const [X, t, Rc] of [[[2, 2, 2], 6, 8], [[2, 2, 2, 2], 8, 13]]) {
    const z = t - 4, body = norm([t - 2, 2]);
    const row = [];
    for (let R = Rc - 3; R <= Rc + 3; R++) row.push(R + ':X' + H(R, norm(X), z) + '/b' + H(R, body, z));
    ctx.push({ X: X.join(','), t, around: row });
  }
  audit.batteries.R2_exception_structure = { alleqTable, z0Clean: ['3,2,2', '3,3,2'], context: ctx };

  // R3 mex-innocence at the 2 exception parent points
  const r3 = {};
  {
    const d1 = optDump(norm([3, 2, 2]), 9, true);
    const d1b = optDump(norm([3, 2, 2]), 9, false);
    assert(d1.mex === d1.v && d1b.mex === d1b.v && d1.v === d1b.v, 'R3 point1 ' + JSON.stringify([d1, d1b]));
    const d2 = optDump(norm([3, 2, 2, 2]), 14, true);
    const d2b = optDump(norm([3, 2, 2, 2]), 14, false);
    assert(d2.mex === d2.v && d2b.mex === d2b.v && d2.v === d2b.v, 'R3 point2 ' + JSON.stringify([d2, d2b]));
    r3.point1 = { parent: '3,2,2', s: 7, R: 9, trueI: d1, bodyI: d1b };
    r3.point2 = { parent: '3,2,2,2', s: 9, R: 14, trueI: d2, bodyI: d2b };
  }
  audit.batteries.R3_mex_innocence = r3;

  // R4 B2-prime s=6..16 (the 126 K3538 families)
  let famN = 0, bad = 0; const counts = { two: 0, z0: 0, mixed: 0 }; const allDiff = [];
  for (let s = 6; s <= 16; s++) {
    for (const X of famsAll(s)) {
      if (Math.min(...X) !== 2) continue;
      const kind = classify(X);
      if (kind === 'alleq') continue;
      counts[kind]++; famN++;
      const r = passB2(X, 'true');
      bad += r.bad;
      for (const d of r.diffPts) allDiff.push(d);
    }
  }
  assert(famN === 126, 'R4 family count ' + famN);
  assert(bad === 0, 'R4 B2-prime violations ' + bad);
  assert(allDiff.length === 2, 'R4 true-(i)-differs points ' + allDiff.length);
  const d1 = allDiff[0], d2 = allDiff[1];
  assert(d1.s === 7 && d1.X === '3,2,2' && d1.R === 9 && d1.child === '2,2,2' && d1.rr === 8 && d1.trueVal === 1 && d1.bodyVal === 0, 'R4 diff1 ' + JSON.stringify(d1));
  assert(d2.s === 9 && d2.X === '3,2,2,2' && d2.R === 14 && d2.child === '2,2,2,2' && d2.rr === 13 && d2.trueVal === 2 && d2.bodyVal === 0, 'R4 diff2 ' + JSON.stringify(d2));
  audit.batteries.R4_b2prime_s6_16 = { fams: famN, counts, bad, trueIDiffersFromBody: allDiff };

  // R5 B2-prime extension s=17,18
  let famN5 = 0, bad5 = 0; const counts5 = { two: 0, z0: 0, mixed: 0 }; const diff5 = [];
  for (let s = 17; s <= 18; s++) {
    for (const X of famsAll(s)) {
      if (Math.min(...X) !== 2) continue;
      const kind = classify(X);
      if (kind === 'alleq') continue;
      counts5[kind]++; famN5++;
      const r = passB2(X, 'true');
      bad5 += r.bad;
      for (const d of r.diffPts) diff5.push(d);
    }
  }
  assert(famN5 === 95, 'R5 family count ' + famN5);
  assert(bad5 === 0, 'R5 B2-prime violations ' + bad5);
  assert(diff5.length === 0, 'R5 true-(i) diff points ' + diff5.length);
  audit.batteries.R5_b2prime_ext_s17_18 = { fams: famN5, counts: counts5, bad: bad5, trueIDiffersFromBody: diff5 };

  // R6 TAMPER on s=6..14 (each wrong variant must be strongly detected)
  const tamp = {};
  for (const mode of ['ii-noblk', 'v-E+2', 'v-tailflip', 'i-xor', 'iii-xor']) {
    let n = 0, flagged = 0;
    for (let s = 6; s <= 14; s++) {
      for (const X of famsAll(s)) {
        if (Math.min(...X) !== 2) continue;
        const kind = classify(X);
        if (kind === 'alleq') continue;
        n++;
        const r = passB2(X, mode);
        if (r.bad > 0) flagged++;
      }
    }
    tamp[mode] = { n, flagged };
    assert(flagged >= Math.floor(n * 0.2), 'R6 TAMPER ' + mode + ' weak: ' + flagged + '/' + n);
  }
  audit.batteries.R6_tamper = tamp;

  audit.pass = true;
  const out = JSON.stringify(audit, null, 2);
  require('fs').writeFileSync('output/audit.json', out + '\n');
  console.log(out);
  console.log('AUDIT PASS');
}
try { main(); } catch (e) { console.error('KIT FAILED: ' + e.message); process.exit(1); }
