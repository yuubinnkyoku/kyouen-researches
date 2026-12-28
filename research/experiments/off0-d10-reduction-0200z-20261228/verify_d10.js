'use strict';
// OFF0-D10 verifier: batteries X0/V0*/V2/V3/V4/V5, fail-closed, deterministic.
// Engine pin: engine.js sha256 865b2f71... (K3513 pin, same blob as d1..d9 kits).
// OFF0-D10 claim: claims_d10.js (this work). OFF0-D9: claims_d9.js (K3588).
// OFF0-D8: claims_d7.js exports off0d8claim (K-published). D8/D7 slice claims:
//   claims_d8.js / claims_d7.js (published kit blobs). D9 slice: claims_d9slice.js (K3588).
// X0 verifies H vs Hraw on D10-slice and off0-D10/off0-D11 points (s=1..10).
// V0a verifies the OFF0-D10 law engine-direct s=1..24 (census range);
// V0x1/2 verify out-of-sample s=25..30; V0x3/4/5 the extension s=31..32, 33, 34.
// V2: D10-REDUCTION identity (engine child values), s=1..14, k=1..16:
//   d10(s,X,k) = mex{ H(s-1+k,Y,s-10)  A-children (D9 points of Y at offset k),
//                     H(s-1+k,X\1,s-9) B (D8 point of Z at offset k, 1 in X),
//                     1^H(s+k-1,X,s-11) C (d11-offset point, s>=11) }.
// V3: OFF0-D10 IMPLICATION step-rewrite from CLAIMS {OFF0-D9, OFF0-D8} + raw
//   engine C-child: the OFF0-D10 claim must be rebuilt exactly, s=1..24:
//   off0d10(s,X) = mex{ off0d9claim(s-1,Y), off0d8claim(s-1,Z) if 1 in X,
//                       1^H(s-1,X,s-11) if s>=11 }.
// V4: D9-SLICE IMPLICATION with the new OFF0-D10 anchor: d9claim rebuilt from
//   {D8,D7 claims} + ENGINE d10-slice (k>=2) + OFF0-D10 CLAIM (k=1), s=1..14, k=1..16.
// V5: TAMPER: each perturbed off0d10claim must be detected (det>0), s=1..16.
// Each battery phase runs in a fresh child process (D10_PHASE env).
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
const { off0d8claim } = require('./claims_d7.js');
const { d7claim } = require('./claims_d7.js');
const { d8claim } = require('./claims_d8.js');
const { off0d9claim } = require('./claims_d9.js');
const { d9claim } = require('./claims_d9slice.js');
const { off0d10claim } = require('./claims_d10.js');
// ================= PHASES =================
function phaseX0() {
  const { H, Hraw } = require('./engine.js');
  let bad = 0, c = 0; const fails = [];
  for (let s = 1; s <= 10; s++) for (const X of parts(s)) {
    for (let k = 0; k <= 12; k++) {
      if (H(s + k, X, s - 10) !== Hraw(s + k, X, s - 10)) { bad++; if (fails.length < 40) fails.push(`X0 d10 s=${s} X=[${X}] k=${k}`); }
      c++;
    }
    if (H(s, X, s - 11) !== Hraw(s, X, s - 11)) { bad++; if (fails.length < 40) fails.push(`X0 off0d11 s=${s} X=[${X}]`); }
    c++;
  }
  return { frag: { x0: c }, bad, fails };
}
function censusPhase(lo, hi, tag) {
  const { H } = require('./engine.js');
  let bad = 0, c = 0, fams = 0; const fails = [];
  for (let s = lo; s <= hi; s++) {
    for (const X of parts(s)) {
      fams++;
      const exp = H(s, X, s - 10);
      const got = off0d10claim(s, X);
      if (got !== exp) { bad++; if (fails.length < 40) fails.push(`${tag} s=${s} X=[${X.join(',')}] got=${got} exp=${exp}`); }
      c++;
    }
  }
  return { frag: { points: c, families: fams }, bad, fails };
}
function phaseV0a() { return censusPhase(1, 24, 'V0'); }
function phaseV0x1() { return censusPhase(25, 30, 'V0x'); }
function phaseV0x3() { return censusPhase(31, 32, 'V0x'); }
function phaseV0x4() { return censusPhase(33, 33, 'V0x'); }
function phaseV0x5() { return censusPhase(34, 34, 'V0x'); }
function phaseV2() {   // D10-REDUCTION identity (engine child values), s=1..14, k=1..16
  const { H } = require('./engine.js');
  let bad = 0, c = 0; const fails = [];
  for (let s = 1; s <= 14; s++) for (const X of parts(s)) for (let k = 1; k <= 16; k++) {
    const opts = new Set();
    for (const Y of aChildren(X)) opts.add(H(s - 1 + k, Y, s - 10));  // D9 point of child Y at offset k
    if (hasOne(X)) opts.add(H(s - 1 + k, removeOne(X), s - 9));      // D8 point of Z=X\1 at offset k
    if (s >= 11) opts.add(1 ^ H(s + k - 1, X, s - 11));               // d11 offset k-1 (k>=2) / off0_d11 (k=1)
    const red = mex(opts);
    const v = H(s + k, X, s - 10);
    if (v !== red) { bad++; if (fails.length < 40) fails.push(`V2 s=${s} X=[${X.join(',')}] k=${k} v=${v} red=${red}`); }
    c++;
  }
  return { frag: { v2: c }, bad, fails };
}
function phaseV3() {   // OFF0-D10 IMPLICATION from CLAIMS {OFF0-D9, OFF0-D8} + engine C-child
  const { H } = require('./engine.js');
  let bad = 0, steps = 0, mismCl = 0, mismEng = 0; const fails = [];
  for (let s = 1; s <= 24; s++) for (const X of parts(s)) {
    const opts = new Set();
    for (const Y of aChildren(X)) opts.add(off0d9claim(s - 1, Y));     // OFF0-D9 point of child Y
    if (hasOne(X)) opts.add(off0d8claim(s - 1, removeOne(X)));         // OFF0-D8 point of Z
    if (s >= 11) opts.add(1 ^ H(s - 1, X, s - 11));                   // raw C-child (off0-D11-shifted)
    const red = mex(opts);
    const cl = off0d10claim(s, X);
    const eng = H(s, X, s - 10);
    steps++;
    if (red !== cl) { mismCl++; bad++; if (fails.length < 40) fails.push(`V3 s=${s} X=[${X.join(',')}] claim=${cl} rewrite=${red}`); }
    if (red !== eng) { mismEng++; bad++; if (fails.length < 40) fails.push(`V3e s=${s} X=[${X.join(',')}] eng=${eng} rewrite=${red}`); }
  }
  return { frag: { v3: { steps, mismatches_claim: mismCl, mismatches_engine: mismEng } }, bad, fails };
}
function phaseV4() {   // D9-SLICE IMPLICATION: d9claim rebuilt from {D8,D7} + engine d10 (k>=2) + OFF0-D10 claim (k=1)
  const { H } = require('./engine.js');
  let bad = 0, steps = 0, mismCl = 0, mismEng = 0; const fails = [];
  for (let s = 1; s <= 14; s++) for (const X of parts(s)) for (let k = 1; k <= 16; k++) {
    const opts = new Set();
    for (const Y of aChildren(X)) opts.add(d8claim(s - 1, Y, k));       // D8 point of child Y at offset k
    if (hasOne(X)) opts.add(d7claim(s - 1, removeOne(X), k));           // D7 point of Z at offset k
    if (s >= 10) opts.add(1 ^ (k >= 2 ? H(s + k - 1, X, s - 10) : off0d10claim(s, X)));
    const red = mex(opts);
    const cl = d9claim(s, X, k);
    const eng = H(s + k, X, s - 9);
    steps++;
    if (red !== cl) { mismCl++; bad++; if (fails.length < 40) fails.push(`V4 s=${s} X=[${X.join(',')}] k=${k} claim=${cl} rewrite=${red}`); }
    if (red !== eng) { mismEng++; bad++; if (fails.length < 40) fails.push(`V4e s=${s} X=[${X.join(',')}] k=${k} eng=${eng} rewrite=${red}`); }
  }
  return { frag: { v4: { steps, mismatches_claim: mismCl, mismatches_engine: mismEng } }, bad, fails };
}
function phaseV5() {   // TAMPER: each perturbed off0d10claim must be detected (det>0), s=1..16
  const { H } = require('./engine.js');
  let bad = 0; const fails = []; const frag = {};
  const Yof = (X) => X.filter(x => x !== 1);
  function claimT(s, X, fl) {
    const base = s % 2;
    const r = X.filter(x => x === 1).length;
    const Y = Yof(X);
    if (fl.flipBase) { const v = off0d10claim(s, X); return v === base ? 1 - base : v; }
    if (fl.noOnesTail && Y.length === 0 && s >= 11) return base;               // drop all-ones tail rule
    if (fl.noMu5Const && Y.length && Y[Y.length - 1] >= 5 && r >= 1 && r <= 4) return base; // drop mu5 r-constants
    if (fl.noTight && Y.length && Y[Y.length - 1] === 3 && Y.filter(y => y === 3).length >= 2 && r === 0) {
      const R = Y.filter(y => y !== 3);
      const tight = (R.length === 1 && R[0] === 6) || (R.length === 2 && R[0] === 5 && R[1] === 4) ||
                    (R.length === 3 && R[0] === 4 && R[1] === 4 && R[2] === 4);
      if (tight) return 0;                                                     // drop mu3R tight rule
    }
    if (fl.wrongP2j3 && Y.length >= 3 && Y.every(y => y === 2) && Y.length === 3 && r >= 1) return base; // wrong p2 j=3
    if (fl.no444 && Y.length && Y[Y.length - 1] === 4 && r === 0 && Y.every(y => y === 4) && Y.length === 3) return 0; // drop [4,4,4]
    if (fl.wrongMu3n1R1 && Y.length && Y[Y.length - 1] === 3 && Y.filter(y => y === 3).length === 1 && r === 1) return 0; // wrong mu3n1 r=1
    return off0d10claim(s, X);
  }
  const variants = [
    ['T1-flip-base', { flipBase: true }],
    ['T2-no-ones-tail', { noOnesTail: true }],
    ['T3-no-mu5-constants', { noMu5Const: true }],
    ['T4-no-mu3R-tight', { noTight: true }],
    ['T5-wrong-p2-j3', { wrongP2j3: true }],
    ['T6-no-[4,4,4]-exc', { no444: true }],
    ['T7-wrong-mu3n1-r1', { wrongMu3n1R1: true }],
  ];
  for (const [name, fl] of variants) {
    let det = 0;
    for (let s = 1; s <= 16; s++) for (const X of parts(s))
      if (claimT(s, X, fl) !== H(s, X, s - 10)) det++;
    frag[name] = det;
    if (!(det > 0)) { bad++; if (fails.length < 40) fails.push(`V5 ${name} det=${det}`); }
  }
  return { frag: { v5: frag }, bad, fails };
}

const PHASES = {
  x0: phaseX0, v0a: phaseV0a, v0x1: phaseV0x1, v0x3: phaseV0x3, v0x4: phaseV0x4, v0x5: phaseV0x5,
  v2: phaseV2, v3: phaseV3, v4: phaseV4, v5: phaseV5,
};
const PHASE_ORDER = ['x0', 'v0a', 'v0x1', 'v0x3', 'v0x4', 'v0x5', 'v2', 'v3', 'v4', 'v5'];

const PH = process.env.D10_PHASE;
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
    if (ph === 'v5') return Object.keys(fr.v5).length;
    return 0;
  };
  for (const ph of PHASE_ORDER) {
    const r = spawnSync(process.execPath, ['--max-old-space-size=2048', __filename], { env: { ...process.env, D10_PHASE: ph }, maxBuffer: 64 * 1024 * 1024 });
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
