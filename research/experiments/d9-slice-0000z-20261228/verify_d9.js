'use strict';
// D9-SLICE verifier: batteries X0/V0*/V2/V3/V4/V5/V6, fail-closed, deterministic.
// Engine pin: engine.js sha256 865b2f71... (K3513 pin, same blob as d1..d8 kits).
// D9-SLICE LAW claim: required from claims_d9slice.js (this work) + d9slice_exc.js.
// OFF0-D9 claim: claims_d9.js (this work, K-kit). D6/D7/D8 claims: published kit blobs.
// V0a verifies the D9 law engine-direct s=1..18 k=1..30 (census range);
// V0x1/2/3 verify out-of-sample s=19..23 k=1..24, s=24 k=1..20;
// V0ox1/2 verify the holdout s=25,26 k<=8 (recorded into EXC, engine-confirmed).
// V2: D9-REDUCTION identity (engine child values), s=1..14, k=1..16:
//   d9(s,X,k) = mex{ H(s-1+k,Y,s-9)   A-children (D8 points of Y at offset k),
//                    H(s-1+k,X\1,s-8) B (D7 point of Z at offset k, 1 in X),
//                    1^H(s+k-1,X,s-10) C (d10-offset point, s>=10) }.
// V3: D8-IMPLICATION step-rewrite from CLAIMS {D7,D6,D9,OFF0-D9}: the published
//   D8 law must be rebuilt exactly (claim-only, no engine), s=1..14, k=1..16:
//   d8(s,X,k) = mex{ d7claim(s-1,Y,k), d6claim(s-1,Z,k) if 1 in X,
//                    1^(k>=2 ? d9claim(s,X,k-1) : off0d9claim(s,X)) if s>=9 }.
// V4: D9 obstruction refinement: D9 claim rebuilt from {D8,D7 claims} + ENGINE d10
//   values, vs D9 claim and vs engine, s=1..14, k=1..16.
// V5: [m,1] staircase vs engine d=1..13 (d=13 beyond the d8 kit's d<=12) +
//   d9claim/stairClaim consistency at d=9.
// V6: TAMPER: each perturbed d9claim must be detected (det>0), s=1..14, k=1..12.
// Each battery phase runs in a fresh child process (D9_PHASE env).
const { spawnSync } = require('child_process');
function parts(n, max) {
  if (n === 0) return [[]];
  const out = [];
  for (let x = Math.min(n, max || n); x >= 1; x--)
    for (const p of parts(n - x, x)) out.push([x].concat(p));
  return out;
}
const mex = (s) => { let g = 0; while (s.has(g)) g++; return g; };
const hasOne = (X) => X.includes(1);
const removeOne = (X) => { const i = X.indexOf(1); return X.slice(0, i).concat(X.slice(i + 1)); };
function aChildren(X) {
  const out = []; const seen = new Set();
  for (let i = 0; i < X.length; i++) {
    const x = X[i]; if (seen.has(x)) continue; seen.add(x);
    if (x >= 2) out.push(X.slice(0, i).concat([x - 1], X.slice(i + 1)).sort((a, b) => b - a));
  }
  return out;
}
const { d6claim } = require('./claims_d6.js');
const { d7claim } = require('./claims_d7.js');
const { d8claim } = require('./claims_d8.js');
const { off0d9claim } = require('./claims_d9.js');
const { d9claim } = require('./claims_d9slice.js');
function stairClaim(m, d, k) {
  const s = m + 1;
  const base = s % 2;
  if (d <= 2 || d > m) return base;
  const depth = m - d + 1;
  const parity = (d % 2 === 1) ? (s + 1) % 2 : s % 2;
  if (k % 2 !== parity || k > depth) return base;
  return d === 3 ? 2 : (s + 1) % 2;
}
// ================= PHASES =================
function phaseX0() {
  const { H, Hraw } = require('./engine.js');
  let bad = 0, c = 0; const fails = [];
  for (let s = 1; s <= 10; s++) for (const X of parts(s)) {
    for (let k = 1; k <= 12; k++) {
      if (H(s + k, X, s - 9) !== Hraw(s + k, X, s - 9)) { bad++; if (fails.length < 40) fails.push(`X0 d9 s=${s} X=[${X}] k=${k}`); }
      c++;
    }
    if (H(s, X, s - 10) !== Hraw(s, X, s - 10)) { bad++; if (fails.length < 40) fails.push(`X0 off0d10 s=${s} X=[${X}]`); }
    c++;
  }
  return { frag: { x0: c }, bad, fails };
}
function censusPhase(sList, kmaxOf, tag) {
  const { H } = require('./engine.js');
  let bad = 0, c = 0, fams = 0; const fails = [];
  for (const s of sList) {
    const kmax = kmaxOf(s);
    for (const X of parts(s)) {
      fams++;
      const xs = X.join(',');
      for (let k = 1; k <= kmax; k++) {
        const exp = H(s + k, X, s - 9);
        const got = d9claim(s, X, k);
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
function phaseV0ox1() { return censusPhase([25], () => 8, 'V0ox'); }
function phaseV0ox2() { return censusPhase([26], () => 8, 'V0ox'); }
function phaseV2() {   // D9-REDUCTION identity (engine child values), s=1..14, k=1..16
  const { H } = require('./engine.js');
  let bad = 0, c = 0; const fails = [];
  for (let s = 1; s <= 14; s++) for (const X of parts(s)) for (let k = 1; k <= 16; k++) {
    const opts = new Set();
    for (const Y of aChildren(X)) opts.add(H(s - 1 + k, Y, s - 9));   // D8 point of child Y at offset k
    if (hasOne(X)) opts.add(H(s - 1 + k, removeOne(X), s - 8));       // D7 point of Z=X\1 at offset k
    if (s >= 10) opts.add(1 ^ H(s + k - 1, X, s - 10));               // d10 offset k-1 (k>=2) / off0_d10 (k=1)
    const red = mex(opts);
    const v = H(s + k, X, s - 9);
    if (v !== red) { bad++; if (fails.length < 40) fails.push(`V2 s=${s} X=[${X.join(',')}] k=${k} v=${v} red=${red}`); }
    c++;
  }
  return { frag: { v2: c }, bad, fails };
}
function phaseV3() {   // D8-IMPLICATION step-rewrite from CLAIMS {D7,D6,D9,OFF0-D9}
  const { H } = require('./engine.js');
  let bad = 0, steps = 0, mismCl = 0, mismEng = 0; const fails = [];
  for (let s = 1; s <= 14; s++) for (const X of parts(s)) for (let k = 1; k <= 16; k++) {
    const opts = new Set();
    for (const Y of aChildren(X)) opts.add(d7claim(s - 1, Y, k));       // D7 point of child Y at offset k
    if (hasOne(X)) opts.add(d6claim(s - 1, removeOne(X), k));           // D6 point of Z at offset k
    if (s >= 9) opts.add(1 ^ (k >= 2 ? d9claim(s, X, k - 1) : off0d9claim(s, X)));
    const red = mex(opts);
    const cl = d8claim(s, X, k);
    const eng = H(s + k, X, s - 8);
    steps++;
    if (red !== cl) { mismCl++; bad++; if (fails.length < 40) fails.push(`V3 s=${s} X=[${X.join(',')}] k=${k} claim=${cl} rewrite=${red}`); }
    if (red !== eng) { mismEng++; bad++; if (fails.length < 40) fails.push(`V3e s=${s} X=[${X.join(',')}] k=${k} eng=${eng} rewrite=${red}`); }
  }
  return { frag: { v3: { steps, mismatches_claim: mismCl, mismatches_engine: mismEng } }, bad, fails };
}
function phaseV4() {   // D9 obstruction refinement: D9 rebuilt from {D8,D7 claims} + ENGINE d10
  const { H } = require('./engine.js');
  let bad = 0, steps = 0, mismCl = 0, mismEng = 0; const fails = [];
  for (let s = 1; s <= 14; s++) for (const X of parts(s)) for (let k = 1; k <= 16; k++) {
    const opts = new Set();
    for (const Y of aChildren(X)) opts.add(d8claim(s - 1, Y, k));       // D8 point of child Y at offset k
    if (hasOne(X)) opts.add(d7claim(s - 1, removeOne(X), k));           // D7 point of Z at offset k
    if (s >= 10) opts.add(1 ^ H(s + k - 1, X, s - 10));
    const red = mex(opts);
    const cl = d9claim(s, X, k);
    const eng = H(s + k, X, s - 9);
    steps++;
    if (red !== cl) { mismCl++; bad++; if (fails.length < 40) fails.push(`V4 s=${s} X=[${X.join(',')}] k=${k} claim=${cl} rewrite=${red}`); }
    if (red !== eng) { mismEng++; bad++; if (fails.length < 40) fails.push(`V4e s=${s} X=[${X.join(',')}] k=${k} eng=${eng} rewrite=${red}`); }
  }
  return { frag: { v4: { steps, mismatches_claim: mismCl, mismatches_engine: mismEng } }, bad, fails };
}
function phaseV5() {   // [m,1] staircase vs engine d=1..13 + d9claim/stairClaim consistency at d=9
  const { H } = require('./engine.js');
  let bad = 0, c = 0; const fails = [];
  for (let m = 2; m <= 14; m++) {
    const X = [m, 1]; const s = m + 1;
    for (let d = 1; d <= 13; d++) for (let k = 1; k <= 16; k++) {
      const v = H(s + k, X, s - d);
      if (v !== stairClaim(m, d, k)) { bad++; if (fails.length < 40) fails.push(`V5 m=${m} d=${d} k=${k} got=${v} exp=${stairClaim(m, d, k)}`); }
      c++;
    }
    for (let k = 1; k <= 16; k++) {
      if (d9claim(s, X, k) !== stairClaim(m, 9, k)) { bad++; if (fails.length < 40) fails.push(`V5 consistency m=${m} k=${k}`); }
      c++;
    }
  }
  return { frag: { v5: c }, bad, fails };
}
function phaseV6() {   // TAMPER: each perturbed d9claim must be detected (det>0), s=1..14, k=1..12
  const { H } = require('./engine.js');
  let bad = 0; const fails = []; const frag = {};
  const flip0 = (s) => (s + 1) % 2;
  function d9claimT(s, X, k, fl) {
    const base = s % 2;
    const r = X.filter(x => x === 1).length;
    const Y = X.filter(x => x !== 1);
    if (fl.flipBase) { const v = d9claim(s, X, k); return v === base ? 1 - base : v; }
    if (fl.noAllOnesDefect && Y.length === 0) return base;             // drop all-ones defects
    if (fl.noSingleStair && r === 0 && Y.length === 1) return base;    // drop [m] staircase
    if (fl.singleThreshOff && r === 0 && Y.length === 1 && Y[0] >= 11) {
      const m = Y[0];
      return (k % 2 !== s % 2 && k <= m - 10) ? flip0(s) : base;       // wrong parity+threshold
    }
    if (fl.noStair && r === 1 && Y.length === 1) return base;          // drop [m,1] staircase
    if (fl.noR0M3 && r === 0 && Y.length === 2 && Y[1] === 3 && Y[0] >= 7) return base;  // drop r0 [m,3]
    if (fl.noMu2abJ2 && r === 1 && Y.length === 2 && Y[1] === 2 && Y[0] >= 7) {
      const a = Y[0];
      return (k % 2 === s % 2 && k <= (a % 2 === 0 ? a - 6 : a - 7)) ? flip0(s) : base;   // wrong: j=1 rule shape
    }
    if (fl.noTail21 && r >= 5 && Y.length === 1 && Y[0] === 2) return base;  // drop [2,1^r] tail rules
    return d9claim(s, X, k);
  }
  const variants = [
    ['T1-flip-base', { flipBase: true }],
    ['T2-allones-no-defect', { noAllOnesDefect: true }],
    ['T3-no-[m]-staircase', { noSingleStair: true }],
    ['T4-single-wrong-parity-thresh', { singleThreshOff: true }],
    ['T5-no-[m,1]-staircase', { noStair: true }],
    ['T6-no-r0-[m,3]-rule', { noR0M3: true }],
    ['T7-mu2ab-j2-wrong-window', { noMu2abJ2: true }],
    ['T8-no-[2,1^r]-tail', { noTail21: true }],
  ];
  for (const [name, fl] of variants) {
    let det = 0;
    for (let s = 1; s <= 14; s++) for (const X of parts(s)) for (let k = 1; k <= 12; k++)
      if (d9claimT(s, X, k, fl) !== H(s + k, X, s - 9)) det++;
    frag[name] = det;
    if (!(det > 0)) { bad++; if (fails.length < 40) fails.push(`V6 ${name} det=${det}`); }
  }
  return { frag: { v6: frag }, bad, fails };
}

const PHASES = {
  x0: phaseX0, v0a: phaseV0a, v0x1: phaseV0x1, v0x2: phaseV0x2, v0x3: phaseV0x3,
  v0ox1: phaseV0ox1, v0ox2: phaseV0ox2, v2: phaseV2, v3: phaseV3, v4: phaseV4, v5: phaseV5, v6: phaseV6,
};
const PHASE_ORDER = ['x0', 'v0a', 'v0x1', 'v0x2', 'v0x3', 'v0ox1', 'v0ox2', 'v2', 'v3', 'v4', 'v5', 'v6'];

const PH = process.env.D9_PHASE;
if (PH) {
  if (!PHASES[PH]) { console.error('unknown phase ' + PH); process.exit(2); }
  const res = PHASES[PH]();
  const { frag, bad, fails } = res;
  console.log(JSON.stringify({ phase: PH, frag, bad, fails }));
  if (bad > 0) process.exit(1);
  process.exit(0);
} else {
  const audit = { fails: [] };
  let bad = 0, checks = 0;
  const countOf = (ph, fr) => {
    if (ph === 'x0') return fr.x0;
    if (ph.startsWith('v0')) return fr.points;
    if (ph === 'v2') return fr.v2;
    if (ph === 'v3') return fr.v3.steps * 2;
    if (ph === 'v4') return fr.v4.steps * 2;
    if (ph === 'v5') return fr.v5;
    if (ph === 'v6') return 8;
    return 0;
  };
  for (const ph of PHASE_ORDER) {
    const r = spawnSync(process.execPath, ['--max-old-space-size=6144', __filename], { env: { ...process.env, D9_PHASE: ph }, maxBuffer: 64 * 1024 * 1024 });
    if (r.status !== 0) {
      console.error(`PHASE ${ph} FAILED (status ${r.status})`);
      if (r.stderr) console.error(r.stderr.toString().split('\n').slice(-5).join('\n'));
      process.exit(1);
    }
    const out = JSON.parse(r.stdout.toString());
    audit[ph] = out.frag;
    if (out.fails) for (const f of out.fails) if (audit.fails.length < 40) audit.fails.push(f);
    bad += out.bad;
    checks += countOf(ph, out.frag);
  }
  audit.total_checks = checks;
  audit.bad = bad;
  console.log(JSON.stringify(audit, null, 1));
  if (bad > 0) { console.error('FAIL-CLOSED: ' + bad + ' bad checks'); process.exit(1); }
  console.error('ALL PASS: ' + checks + ' checks');
  process.exit(0);
}
