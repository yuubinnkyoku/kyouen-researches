'use strict';
// OFF0-D10 verifier: batteries X0/V0a/V0x/V1/V2/V3/V4, fail-closed, deterministic.
// Engine pin: engine.js sha256 865b2f71... (K3513 pin, same blob as d1..d9 kits).
// OFF0-D10 LAW claim: claims_d10.js (this work): H(s; X; s-10), s=sum(X).
//   census s=1..24 (7,337 families) bad=0 + OOS s=25..30 (21,291) bad=0.
// X0   engine pin (fail-closed).
// V0a  claim vs engine, s=1..24, all families; recomputed dump must be
//      byte-identical to output/off0d10_census.txt (TAMPER).
// V0x  OOS s=25..30 claim vs engine; recomputed dump byte-identical to
//      output/off0d10_oos.txt (TAMPER).
// V1   determinism: two independent in-process census recomputes byte-identical.
// V2   OFF0-D10 REDUCTION identity, s=1..20 (engine child values):
//      v10(s,X) = mex{ off0d9claim(s-1, Y)  A-children (published OFF0-D9 law,
//                      K3588; A-child of X at s-1 is an OFF0-D9 point),
//                      H(s-1, X\1, s-9)     B (OFF0-D8 point, engine: no
//                                            published OFF0-D8 claim yet),
//                      1^H(s-1, X, s-11)    C (deficit-1 D10 point, engine,
//                                            s>=11) }.
//      Checked against BOTH the OFF0-D10 claim and the engine.
// V3   TAMPER: 8 perturbed claim variants, each must be detected (det>0)
//      on census s=1..24.
// V4   mod-6 spine audit: [6,3^j]/[5,4,3^j]/[4,4,4,3^j] r=0 families,
//      s=1..30, engine vs (s%6===3 ? 2 : 0); count reported.
const { spawnSync } = require('child_process');
const fs = require('fs');
const crypto = require('crypto');

function parts(n, max) {
  if (n === 0) return [[]];
  const out = [];
  for (let x = Math.min(n, max || n); x >= 1; x--)
    for (const p of parts(n - x, x)) out.push([x].concat(p));
  return out;
}
function mex(s) { let g = 0; while (s.has(g)) g++; return g; }
function aChildren(X) {
  const out = [], seen = new Set();
  for (let i = 0; i < X.length; i++) {
    const x = X[i];
    if (seen.has(x)) continue;
    seen.add(x);
    if (x >= 2) {
      out.push(X.slice(0, i).concat([x - 1], X.slice(i + 1)).sort((a, b) => b - a));
    }
  }
  return out;
}
function removeOne(X) {
  const i = X.indexOf(1);
  return X.slice(0, i).concat(X.slice(i + 1));
}
function dumpRange(H, smin, smax) {
  const out = [];
  for (let s = smin; s <= smax; s++)
    for (const X of parts(s)) out.push(s + ' ' + X.join(',') + ' ' + H(s, X, s - 10));
  return out.join('\n') + '\n';
}

function phaseX0() {
  const pin = '865b2f7168e311792d9c49dd1e96a0ae7f30db6e372631a8d948493dca29b48d';
  const h = crypto.createHash('sha256').update(fs.readFileSync(__dirname + '/engine.js')).digest('hex');
  const bad = h === pin ? 0 : 1;
  return { frag: { x0: { engine_sha256: h, pin_ok: bad === 0 } }, bad, fails: bad ? ['X0 engine pin mismatch'] : [] };
}

function phaseV0a() {
  const { H } = require('./engine.js');
  const { off0d10par } = require('./claims_d10.js');
  let bad = 0, n = 0;
  const fails = [];
  const rows = [];
  for (let s = 1; s <= 24; s++) {
    for (const X of parts(s)) {
      const eng = H(s, X, s - 10);
      rows.push(s + ' ' + X.join(',') + ' ' + eng);
      const pred = off0d10par(s, X);
      n++;
      if (pred !== eng) { bad++; if (fails.length < 40) fails.push(`V0a s=${s} X=[${X.join(',')}] eng=${eng} pred=${pred}`); }
    }
  }
  const recomputed = rows.join('\n') + '\n';
  const published = fs.readFileSync(__dirname + '/output/off0d10_census.txt', 'utf8');
  if (recomputed !== published) { bad++; fails.push('V0a census dump TAMPER: recomputed != published'); }
  return { frag: { v0a: { points: n, dump_bytes: recomputed.length } }, bad, fails };
}

function phaseV0x() {
  const { H } = require('./engine.js');
  const { off0d10par } = require('./claims_d10.js');
  let bad = 0, n = 0;
  const fails = [];
  const rows = [];
  for (let s = 25; s <= 30; s++) {
    for (const X of parts(s)) {
      const eng = H(s, X, s - 10);
      rows.push(s + ' ' + X.join(',') + ' ' + eng);
      const pred = off0d10par(s, X);
      n++;
      if (pred !== eng) { bad++; if (fails.length < 40) fails.push(`V0x s=${s} X=[${X.join(',')}] eng=${eng} pred=${pred}`); }
    }
  }
  const recomputed = rows.join('\n') + '\n';
  const published = fs.readFileSync(__dirname + '/output/off0d10_oos.txt', 'utf8');
  if (recomputed !== published) { bad++; fails.push('V0x OOS dump TAMPER: recomputed != published'); }
  return { frag: { v0x: { points: n, dump_bytes: recomputed.length } }, bad, fails };
}

function phaseV1() {
  const { H } = require('./engine.js');
  const d1 = dumpRange(H, 1, 24);
  const d2 = dumpRange(H, 1, 24);
  const bad = d1 === d2 ? 0 : 1;
  return { frag: { v1: { deterministic: bad === 0, bytes: d1.length } }, bad, fails: bad ? ['V1 double-run not byte-identical'] : [] };
}

function phaseV2() {
  const { H } = require('./engine.js');
  const { off0d10par } = require('./claims_d10.js');
  const { off0d9claim } = require('./claims_d9.js');
  let bad = 0, steps = 0, mismCl = 0, mismEng = 0;
  const fails = [];
  for (let s = 1; s <= 20; s++) {
    for (const X of parts(s)) {
      const opts = new Set();
      for (const Y of aChildren(X)) opts.add(off0d9claim(s - 1, Y));   // A: OFF0-D9 law (K3588)
      if (X.includes(1)) opts.add(H(s - 1, removeOne(X), s - 9));      // B: OFF0-D8 point (engine)
      if (s >= 11) opts.add(1 ^ H(s - 1, X, s - 11));                  // C: deficit-1 D10 (engine)
      const red = mex(opts);
      const cl = off0d10par(s, X);
      const eng = H(s, X, s - 10);
      steps++;
      if (red !== cl) { mismCl++; bad++; if (fails.length < 40) fails.push(`V2 s=${s} X=[${X.join(',')}] claim=${cl} rewrite=${red}`); }
      if (red !== eng) { mismEng++; bad++; if (fails.length < 40) fails.push(`V2e s=${s} X=[${X.join(',')}] eng=${eng} rewrite=${red}`); }
    }
  }
  return { frag: { v2: { steps, mismatches_claim: mismCl, mismatches_engine: mismEng } }, bad, fails };
}

function phaseV3() {
  const { H } = require('./engine.js');
  const { off0d10par } = require('./claims_d10.js');
  let bad = 0;
  const fails = [];
  const frag = {};
  const sp = (s) => s % 2;
  function claimT(s, X, fl) {
    const v = off0d10par(s, X);
    if (fl.flipBase) return v === sp(s) ? 1 - sp(s) : v;
    const r = X.filter(x => x === 1).length;
    const Y = X.filter(x => x !== 1);
    if (fl.noOnesDefect && r === X.length) return sp(s);               // drop all-ones law
    if (fl.noMu2abSpine && r === 0 && Y.length >= 3 && Y.filter(y => y === 2).length === 1
        && Y.filter(y => y !== 2).length === 2) return 2 * sp(s);      // drop mu2ab r0 j=1 spine
    if (fl.noMod6 && r === 0 && Y.length >= 3) {
      const n3 = Y.filter(y => y === 3).length;
      const isSpine = (Y[0] === 6 && n3 === Y.length - 1) ||
                      (Y[0] === 5 && Y[1] === 4 && n3 === Y.length - 2) ||
                      (Y.length === n3 + 3 && Y[0] === 4 && Y[1] === 4 && Y[2] === 4);
      if (isSpine) return 0;                                          // drop mod-6 law
    }
    if (fl.no3332 && r === 1 && Y.length >= 4) {
      const R = Y.filter(y => y !== 2);
      const j = Y.filter(y => y === 2).length;
      if (j >= 2 && R.length === 3 && R.every(x => x === 3)) return 1; // drop [3,3,3,2^j,1] rule
    }
    if (fl.mu2aJ3wrong && r === 1) {
      const R = Y.filter(y => y !== 2);
      const j = Y.filter(y => y === 2).length;
      if (R.length === 1 && j >= 3) return (R[0] % 2 === 0 || R[0] === 3) ? 1 : 0; // old wrong rule
    }
    if (fl.noExc) {
      const key = s + '|' + X.join(',');
      const EXCKeys = ['9|3,2,2,2', '9|3,2,1,1,1,1', '9|5,3,1', '9|4,3,1,1', '10|4,3,3', '11|5,3,3'];
      if (EXCKeys.includes(key)) return 2 * sp(s);                   // drop EXC table
    }
    if (fl.no43j1 && r === 1 && Y.length >= 3 && Y[0] === 4) {
      const n3 = Y.filter(y => y === 3).length;
      if (n3 === Y.length - 1) return 2 * sp(s);                      // drop [4,3^j,1]->0
    }
    return v;
  }
  const variants = [
    ['T1-flip-base', { flipBase: true }],
    ['T2-allones-no-defect', { noOnesDefect: true }],
    ['T3-no-mu2ab-spine', { noMu2abSpine: true }],
    ['T4-no-mod6-spine-law', { noMod6: true }],
    ['T5-no-3332j-rule', { no3332: true }],
    ['T6-mu2a-j3-wrong', { mu2aJ3wrong: true }],
    ['T7-no-EXC-table', { noExc: true }],
    ['T8-no-43j1-rule', { no43j1: true }],
  ];
  for (const [name, fl] of variants) {
    let det = 0;
    for (let s = 1; s <= 24; s++)
      for (const X of parts(s))
        if (claimT(s, X, fl) !== H(s, X, s - 10)) det++;
    frag[name] = det;
    if (!(det > 0)) { bad++; if (fails.length < 40) fails.push(`V3 ${name} det=${det}`); }
  }
  return { frag: { v3: frag }, bad, fails };
}

function phaseV4() {
  const { H } = require('./engine.js');
  let bad = 0, n = 0;
  const fails = [];
  for (let s = 1; s <= 30; s++) {
    for (const X of parts(s)) {
      const r = X.filter(x => x === 1).length;
      if (r !== 0) continue;
      const Y = X;
      const n3 = Y.filter(y => y === 3).length;
      if (n3 < 2) continue;                                           // spines are mu3R (n3>=2)
      const isSpine = (Y[0] === 6 && n3 === Y.length - 1) ||
                      (Y[0] === 5 && Y[1] === 4 && n3 === Y.length - 2) ||
                      (Y.length === n3 + 3 && Y[0] === 4 && Y[1] === 4 && Y[2] === 4);
      if (!isSpine) continue;
      const exp = s % 6 === 3 ? 2 : 0;
      const eng = H(s, X, s - 10);
      n++;
      if (eng !== exp) { bad++; if (fails.length < 40) fails.push(`V4 s=${s} X=[${X.join(',')}] eng=${eng} exp=${exp}`); }
    }
  }
  return { frag: { v4: { spine_families: n, range: 's=1..30' } }, bad, fails };
}

const PHASES = {
  x0: phaseX0, v0a: phaseV0a, v0x: phaseV0x, v1: phaseV1, v2: phaseV2, v3: phaseV3, v4: phaseV4,
};
const PHASE_ORDER = ['x0', 'v0a', 'v0x', 'v1', 'v2', 'v3', 'v4'];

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
    if (ph === 'x0') return 1;
    if (ph === 'v0a' || ph === 'v0x') return fr[ph === 'v0a' ? 'v0a' : 'v0x'].points + 1;
    if (ph === 'v1') return 1;
    if (ph === 'v2') return fr.v2.steps * 2;
    if (ph === 'v3') return 8;
    if (ph === 'v4') return fr.v4.spine_families;
    return 0;
  };
  for (const ph of PHASE_ORDER) {
    const r = spawnSync(process.execPath, ['--max-old-space-size=6144', __filename], { env: { ...process.env, D10_PHASE: ph }, maxBuffer: 64 * 1024 * 1024 });
    if (r.status !== 0) {
      console.error(`PHASE ${ph} FAILED (status ${r.status})`);
      if (r.stderr) console.error(r.stderr.toString().split('\n').slice(-5).join('\n'));
      process.exit(1);
    }
    const out = JSON.parse(r.stdout.toString());
    audit[ph] = out.frag[ph];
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
