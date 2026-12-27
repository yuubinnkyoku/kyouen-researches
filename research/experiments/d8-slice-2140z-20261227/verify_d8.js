'use strict';
// D8-SLICE verifier: batteries X0/V0*/V0ox/V0od7/V2/V3/V4/V5/V6, fail-closed, deterministic.
// Engine pin: engine.js sha256 865b2f71... (K3513 pin, same blob as d1..d7 kits).
// D8-SLICE LAW claims: required from claims_d8.js (this work).
// D6/D7/OFF0-D8 claims: taken from the K3573 kit blobs (claims_d6.js/claims_d7.js).
// D5 claim: taken from the K3573 kit verify_d7.js (published statement implementation).
// V0a verifies the D8 law engine-direct s=1..18 k=1..30 (in-sample, the range the
// law was extracted from); V0x1/2/3 verify out-of-sample s=19..23 k=1..24, s=24 k=1..20.
// V0ox1/2 are OOS PROBES at s=25..26 k<=8 (beyond the census; failures are reported
// as results, not fatal). V0od7 probes the published D7 law at s=25 for comparison.
// V2: D8-REDUCTION identity (engine child values), s=1..14, k=1..16:
//   d8(s,X,k) = mex{ H(s-1+k,Y,s-8) A-children (D7 points of Y at offset k),
//                    H(s-1+k,X\1,s-7) B (D6 point of Z at offset k),
//                    1^H(s+k-1,X,s-9) C (d9-offset point, s>=9) }.
// V3: D7-IMPLICATION step-rewrite from CLAIMS {D6,D5,D8,OFF0-D8}: the published
//   D7 law must be rebuilt exactly (claim-only, no engine), s=1..14, k=1..16.
// V4: D8 obstruction refinement: D8 claim rebuilt from {D7,D6 claims} + ENGINE d9
//   values, vs D8 claim and vs engine, s=1..14, k=1..16.
// V5: [m,1] staircase vs engine d=1..12 (d=12 is beyond the d7 kit's d<=11) +
//   d8claim/stairClaim consistency at d=8.
// V6: TAMPER: each perturbed d8claim must be detected (det>0), s=1..14, k=1..12.
// Each battery phase runs in a fresh child process (D8_PHASE env).
const { spawnSync } = require('child_process');
function parts(n, max) {
  if (n === 0) return [[]];
  const out = [];
  for (let x = Math.min(n, max || n); x >= 1; x--)
    for (const p of parts(n - x, x)) out.push([x].concat(p));
  return out;
}
const mex = (s) => { let g = 0; while (s.has(g)) g++; return g; };
const minOf = (X) => X[X.length - 1];
const allOnes = (X) => X.every(x => x === 1);
const { d6claim, off0d7claim } = require('./claims_d6.js');
const { d7claim, off0d8claim } = require('./claims_d7.js');
const { d8claim } = require('./claims_d8.js');
function aChildren(X) {
  const out = []; const seen = new Set();
  for (let i = 0; i < X.length; i++) {
    const x = X[i]; if (seen.has(x)) continue; seen.add(x);
    if (x >= 2) out.push(X.slice(0, i).concat([x - 1], X.slice(i + 1)).sort((a, b) => b - a));
  }
  return out;
}
const hasOne = (X) => X.includes(1);
const removeOne = (X) => { const i = X.indexOf(1); return X.slice(0, i).concat(X.slice(i + 1)); };
function stairClaim(m, d, k) {
  const s = m + 1;
  const base = s % 2;
  if (d <= 2 || d > m) return base;
  const depth = m - d + 1;
  const parity = (d % 2 === 1) ? (s + 1) % 2 : s % 2;
  if (k % 2 !== parity || k > depth) return base;
  return d === 3 ? 2 : (s + 1) % 2;
}
// ---- CLAIM: D5-SLICE LAW (K3557 kit, published conjecture) ----
function d5claim(s, X, k) {
  const base = s % 2;
  const flip = (s + 1) % 2;
  if (s <= 4) return base;
  if (allOnes(X)) {
    if (s === 5) return k === 2 ? 0 : base;
    if (s % 2 === 1) return (k === 2) ? 0 : ((k === 6) ? 2 : base);
    return (k === 4) ? 1 : base;
  }
  const r = X.filter(x => x === 1).length;
  const Y = X.filter(x => x !== 1);
  if (r === 0) {
    if (X.length === 1) {
      const m = X[0];
      if (m <= 6) return base;
      return (k % 2 === s % 2 && k <= s - 6) ? flip : base;
    }
    const mu = minOf(X);
    if (mu === 2) {
      if (X.every(x => x === 2)) {
        if (X.length === 3 && s === 6) return k === 1 ? 1 : base;
        if (X.length === 4 && s === 8) return k === 4 ? 1 : base;
        if (X.length === 5 && s === 10) return k === 7 ? 2 : base;
        return base;
      }
      const ks = '[' + X.join(',') + ']';
      if (ks === '[3,2,2]' && s === 7) return k === 2 ? 2 : base;
      if (ks === '[3,3,2]' && s === 8) return (k === 1 || k === 3) ? 2 : base;
      const nu2 = X[X.length - 2];
      return (k % 2 !== s % 2 && k <= nu2 - 2) ? 2 : base;
    }
    if (X.every(x => x === 3) && X.length % 2 === 1 && X.length >= 3) {
      if (k === 2) return 2;
      if (X.length === 3 && k === 4) return 2;
      return base;
    }
    return (k % 2 === s % 2 && k <= mu - 3) ? flip : base;
  }
  if (r === 1) {
    if (Y.length === 1) {
      const m = Y[0];
      return (k % 2 !== s % 2 && k <= m - 4) ? flip : base;
    }
    const muY = minOf(Y);
    if (muY === 2) {
      const ks = '[' + X.join(',') + ']';
      if (ks === '[3,2,1]' && s === 6) return k === 1 ? 2 : base;
      if (ks === '[2,2,2,1]' && s === 7) return k === 3 ? 0 : base;
      if (ks === '[2,2,2,2,1]' && s === 9) return k === 6 ? 2 : base;
      return base;
    }
    const ks = '[' + X.join(',') + ']';
    if (ks === '[3,3,1]' && s === 7) return k === 2 ? 2 : base;
    return (k % 2 !== s % 2 && k <= muY - 2) ? ((k === muY - 2) ? 2 : flip) : base;
  }
  if (r === 2) {
    if (Y.length === 1) {
      const m = Y[0];
      return (k % 2 === s % 2 && k <= m - 4) ? flip : base;
    }
    const muY = minOf(Y);
    const ks = '[' + X.join(',') + ']';
    if (ks === '[3,2,1,1]' && s === 7) return base;
    if (ks === '[3,3,1,1]' && s === 8) return base;
    if (ks === '[2,2,1,1]' && s === 6) return k === 2 ? 1 : base;
    if (ks === '[2,2,2,1,1]' && s === 8) return k === 5 ? 2 : base;
    return (k % 2 === s % 2 && k <= muY - 1) ? flip : base;
  }
  if (Y.length === 1) {
    const m = Y[0];
    if (m === 2) return s % 2 === 1 ? (k === 1 ? flip : base) : (k === 3 ? 2 : base);
    return base;
  }
  const ks = '[' + X.join(',') + ']';
  if (ks === '[2,2,1,1,1]' && s === 7) return k === 4 ? 2 : base;
  return base;
}
// ================= PHASES (each returns {frag, bad, fails, probe?}) =================
function phaseX0() {
  const { H, Hraw } = require('./engine.js');
  let bad = 0, c = 0; const fails = [];
  for (let s = 1; s <= 9; s++) for (const X of parts(s)) {
    for (let k = 1; k <= 12; k++) {
      if (H(s + k, X, s - 8) !== Hraw(s + k, X, s - 8)) { bad++; if (fails.length < 40) fails.push(`X0 d8 s=${s} X=[${X}] k=${k}`); }
      c++;
    }
    if (H(s, X, s - 9) !== Hraw(s, X, s - 9)) { bad++; if (fails.length < 40) fails.push(`X0 off0d9 s=${s} X=[${X}]`); }
    c++;
  }
  return { frag: { x0: c }, bad, fails };
}
function censusPhase(sList, kmaxOf, tag) {  // D8 law vs engine, self-contained
  const { H } = require('./engine.js');
  let bad = 0, c = 0, fams = 0; const fails = [];
  for (const s of sList) {
    const kmax = kmaxOf(s);
    for (const X of parts(s)) {
      fams++;
      const xs = X.join(',');
      for (let k = 1; k <= kmax; k++) {
        const exp = H(s + k, X, s - 8);
        const got = d8claim(s, X, k);
        if (got !== exp) { bad++; if (fails.length < 40) fails.push(`${tag} s=${s} X=[${xs}] k=${k} got=${got} exp=${exp}`); }
        c++;
      }
    }
  }
  return { frag: { points: c, families: fams }, bad, fails };
}
function d7Probe(sList, kmaxOf, tag) {  // D7 law vs engine at the SAME OOS sizes (comparison probe)
  const { H } = require('./engine.js');
  let bad = 0, c = 0, fams = 0; const fails = [];
  for (const s of sList) {
    const kmax = kmaxOf(s);
    for (const X of parts(s)) {
      fams++;
      const xs = X.join(',');
      for (let k = 1; k <= kmax; k++) {
        const exp = H(s + k, X, s - 7);
        const got = d7claim(s, X, k);
        if (got !== exp) { bad++; if (fails.length < 40) fails.push(`${tag} s=${s} X=[${xs}] k=${k} got=${got} exp=${exp}`); }
        c++;
      }
    }
  }
  return { frag: { points: c, families: fams }, bad, fails };
}
function phaseV0a() { return censusPhase([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18], () => 30, 'V0'); }
function phaseV0x1() { return censusPhase([19, 20, 21], () => 24, 'V0x'); }
function phaseV0x2() { return censusPhase([22, 23], () => 24, 'V0x'); }
function phaseV0x3() { return censusPhase([24], () => 20, 'V0x'); }
function phaseV0ox1() { return { ...censusPhase([25], () => 8, 'V0ox'), probe: true }; }   // OOS PROBE (beyond census; failures are reported, not fatal)
function phaseV0ox2() { return { ...censusPhase([26], () => 8, 'V0ox'), probe: true }; }   // OOS PROBE
function phaseV0od7() { return { ...d7Probe([25], () => 8, 'V0od7'), probe: true }; }       // D7-law comparison probe at s=25
function phaseV2() {   // D8-REDUCTION identity (engine child values), s=1..14, k=1..16
  const { H } = require('./engine.js');
  let bad = 0, c = 0; const fails = [];
  for (let s = 1; s <= 14; s++) for (const X of parts(s)) for (let k = 1; k <= 16; k++) {
    const opts = new Set();
    for (const Y of aChildren(X)) opts.add(H(s - 1 + k, Y, s - 8));   // d7 point of child Y at offset k
    if (hasOne(X)) opts.add(H(s - 1 + k, removeOne(X), s - 7));      // d6 point of Z=X\1 at offset k
    if (s >= 9) opts.add(1 ^ H(s + k - 1, X, s - 9));                // d9 offset k-1 (k>=2) / off0_d9 (k=1)
    const red = mex(opts);
    const v = H(s + k, X, s - 8);
    if (v !== red) { bad++; if (fails.length < 40) fails.push(`V2 s=${s} X=[${X.join(',')}] k=${k} v=${v} red=${red}`); }
    c++;
  }
  return { frag: { v2: c }, bad, fails };
}
function phaseV3() {   // D7-IMPLICATION step-rewrite from CLAIMS {D6,D5,D8,OFF0-D8}
  const { H } = require('./engine.js');
  let bad = 0, steps = 0, mismCl = 0, mismEng = 0; const fails = [];
  for (let s = 1; s <= 14; s++) for (const X of parts(s)) for (let k = 1; k <= 16; k++) {
    const opts = new Set();
    for (const Y of aChildren(X)) opts.add(d6claim(s - 1, Y, k));       // D6 point of child Y at offset k
    if (hasOne(X)) opts.add(d5claim(s - 1, removeOne(X), k));           // D5 point of Z at offset k
    if (s >= 8) opts.add(1 ^ (k >= 2 ? d8claim(s, X, k - 1) : off0d8claim(s, X)));
    const red = mex(opts);
    const cl = d7claim(s, X, k);
    const eng = H(s + k, X, s - 7);
    steps++;
    if (red !== cl) { mismCl++; bad++; if (fails.length < 40) fails.push(`V3 s=${s} X=[${X.join(',')}] k=${k} claim=${cl} rewrite=${red}`); }
    if (red !== eng) { mismEng++; bad++; if (fails.length < 40) fails.push(`V3e s=${s} X=[${X.join(',')}] k=${k} eng=${eng} rewrite=${red}`); }
  }
  return { frag: { v3: { steps, mismatches_claim: mismCl, mismatches_engine: mismEng } }, bad, fails };
}
function phaseV4() {   // D8 obstruction refinement: D8 claim rebuilt from {D7,D6 claims} + ENGINE d9 values
  const { H } = require('./engine.js');
  let bad = 0, steps = 0, mismCl = 0, mismEng = 0; const fails = [];
  for (let s = 1; s <= 14; s++) for (const X of parts(s)) for (let k = 1; k <= 16; k++) {
    const opts = new Set();
    for (const Y of aChildren(X)) opts.add(d7claim(s - 1, Y, k));       // D7 point of child Y at offset k
    if (hasOne(X)) opts.add(d6claim(s - 1, removeOne(X), k));            // D6 point of Z at offset k
    if (s >= 9) opts.add(1 ^ H(s + k - 1, X, s - 9));
    const red = mex(opts);
    const cl = d8claim(s, X, k);
    const eng = H(s + k, X, s - 8);
    steps++;
    if (red !== cl) { mismCl++; bad++; if (fails.length < 40) fails.push(`V4 s=${s} X=[${X.join(',')}] k=${k} claim=${cl} rewrite=${red}`); }
    if (red !== eng) { mismEng++; bad++; if (fails.length < 40) fails.push(`V4e s=${s} X=[${X.join(',')}] k=${k} eng=${eng} rewrite=${red}`); }
  }
  return { frag: { v4: { steps, mismatches_claim: mismCl, mismatches_engine: mismEng } }, bad, fails };
}
function phaseV5() {   // [m,1] staircase vs engine, d=1..12 + d8claim/stairClaim consistency at d=8
  const { H } = require('./engine.js');
  let bad = 0, c = 0; const fails = [];
  for (let m = 2; m <= 14; m++) {
    const X = [m, 1]; const s = m + 1;
    for (let d = 1; d <= 12; d++) for (let k = 1; k <= 16; k++) {
      const v = H(s + k, X, s - d);
      if (v !== stairClaim(m, d, k)) { bad++; if (fails.length < 40) fails.push(`V5 m=${m} d=${d} k=${k} got=${v} exp=${stairClaim(m, d, k)}`); }
      c++;
    }
    for (let k = 1; k <= 16; k++) {
      if (d8claim(s, X, k) !== stairClaim(m, 8, k)) { bad++; if (fails.length < 40) fails.push(`V5 consistency m=${m} k=${k}`); }
      c++;
    }
  }
  return { frag: { v5: c }, bad, fails };
}
function phaseV6() {   // TAMPER: each perturbed d8claim must be detected (det>0), s=1..14, k=1..12
  const { H } = require('./engine.js');
  let bad = 0; const fails = []; const frag = {};
  const flip0 = (s) => (s + 1) % 2;
  function d8claimT(s, X, k, fl) {
    const base = s % 2;
    const r = X.filter(x => x === 1).length;
    const Y = X.filter(x => x !== 1);
    if (fl.flipBase) { const v = d8claim(s, X, k); return v === base ? 1 - base : v; }
    if (fl.noAllOnesDefect && X.every(x => x === 1)) return base;      // drop all-ones defects
    if (fl.noSingleStair && r === 0 && Y.length === 1) return base;    // drop [m] staircase
    if (fl.singleThreshM10 && r === 0 && Y.length === 1 && Y[0] >= 10) {
      const m = Y[0];
      return (k % 2 !== s % 2 && k <= m - 10) ? flip0(s) : base;       // m-10 instead of m-9
    }
    if (fl.noStair && r === 1 && Y.length === 1) return base;           // drop [m,1] staircase
    if (fl.noR5Three && r >= 5 && Y.length === 1 && Y[0] === 3) {
      return base;                                                     // drop [3,1^r] k1->0
    }
    if (fl.noR0A3J && r === 0 && Y.length >= 1 && Y[Y.length - 1] === 3) {
      const n3 = Y.filter(y => y === 3).length;
      const nR = Y.filter(y => y >= 4).length;
      if (nR === 1 && Y[0] >= 5 && n3 >= 3) return base;               // drop [a,3^j] j>=3 census-fit block
    }
    if (fl.noR4Four3 && r === 4) {
      const n4 = Y.filter(y => y === 4).length;
      const n3 = Y.filter(y => y === 3).length;
      const n2 = Y.filter(y => y === 2).length;
      const R = Y.filter(y => y >= 5);
      if (R.length === 0 && n4 >= 1 && n3 >= 2 && n2 === 0) return base;  // drop [4^f,3^j,1^4] rule
    }
    return d8claim(s, X, k);
  }
  const variants = [
    ['T1-flip-base', { flipBase: true }],
    ['T2-allones-no-defect', { noAllOnesDefect: true }],
    ['T3-no-[m]-staircase', { noSingleStair: true }],
    ['T4-single-threshold-m-10', { singleThreshM10: true }],
    ['T5-no-[m,1]-staircase', { noStair: true }],
    ['T6-no-[3,1^r]-rule', { noR5Three: true }],
    ['T7-no-r0-[a,3^j]-block', { noR0A3J: true }],
    ['T8-no-r4-[4^f,3^j,1^4]-rule', { noR4Four3: true }],
  ];
  for (const [name, fl] of variants) {
    let det = 0;
    for (let s = 1; s <= 14; s++) for (const X of parts(s)) for (let k = 1; k <= 12; k++)
      if (d8claimT(s, X, k, fl) !== H(s + k, X, s - 8)) det++;
    frag[name] = det;
    if (!(det > 0)) { bad++; if (fails.length < 40) fails.push(`V6 ${name} det=${det}`); }
  }
  return { frag: { v6: frag }, bad, fails };
}

const PHASES = {
  x0: phaseX0, v0a: phaseV0a, v0x1: phaseV0x1, v0x2: phaseV0x2, v0x3: phaseV0x3,
  v0ox1: phaseV0ox1, v0ox2: phaseV0ox2, v0od7: phaseV0od7, v2: phaseV2, v3: phaseV3, v4: phaseV4, v5: phaseV5, v6: phaseV6,
};
const PHASE_ORDER = ['x0', 'v0a', 'v0x1', 'v0x2', 'v0x3', 'v0ox1', 'v0ox2', 'v0od7', 'v2', 'v3', 'v4', 'v5', 'v6'];

const PH = process.env.D8_PHASE;
if (PH) {
  if (!PHASES[PH]) { console.error('unknown phase ' + PH); process.exit(2); }
  const res = PHASES[PH]();
  const { frag, bad, fails } = res;
  console.log(JSON.stringify({ phase: PH, frag, bad, fails }));
  if (bad > 0 && !res.probe) process.exit(1);   // probes report OOS failures without failing the battery
  process.exit(0);
} else {
  const audit = { fails: [] };
  let bad = 0, checks = 0;
  const countOf = (ph, fr) => {
    if (ph === 'x0') return fr.x0;
    if (ph.startsWith('v0') && ph !== 'v0ox1' && ph !== 'v0ox2' && ph !== 'v0od7') return fr.points;
    if (ph === 'v2') return fr.v2;
    if (ph === 'v3') return fr.v3.steps * 2;
    if (ph === 'v4') return fr.v4.steps * 2;
    if (ph === 'v5') return fr.v5;
    if (ph === 'v6') return 8;
    return 0;
  };
  for (const ph of PHASE_ORDER) {
    const r = spawnSync(process.execPath, [__filename], { env: { ...process.env, D8_PHASE: ph }, maxBuffer: 64 * 1024 * 1024 });
    if (r.status !== 0) {
      console.error(`PHASE ${ph} FAILED (status ${r.status})`);
      if (r.stderr) console.error(r.stderr.toString().split('\n').slice(-5).join('\n'));
      process.exit(1);
    }
    const out = JSON.parse(r.stdout.toString());
    audit[ph] = out.frag;
    if (out.fails) for (const f of out.fails) if (audit.fails.length < 40) audit.fails.push(f);
    if (out.bad > 0 && (ph === 'v0ox1' || ph === 'v0ox2' || ph === 'v0od7')) {
      audit.oos_probe_failures = (audit.oos_probe_failures || 0) + out.bad;   // informational
    } else {
      bad += out.bad;
    }
    checks += countOf(ph, out.frag);
  }
  audit.total_checks = checks;
  audit.bad = bad;
  console.log(JSON.stringify(audit, null, 1));
  if (bad > 0) { console.error('FAIL-CLOSED: ' + bad + ' bad checks'); process.exit(1); }
  console.error('ALL PASS: ' + checks + ' checks' + (audit.oos_probe_failures ? ' (oos probe failures: ' + audit.oos_probe_failures + ', informational)' : ''));
}