'use strict';
// verify_ext.js — fail-closed verification orchestrator for the D7-SLICE OOS-extension kit.
// Phases:
//   P0  sha256 pins (engine.js = 1937z K3513 pin, claims_d7.js v7) + H vs Hraw agreement.
//   P1  census s=1..18, k=1..30 (child).
//   P2  census s=19..24, k=1..30, chunks 19-21 / 22-23 / 24 (children, 2048MB).
//   P3  census s=1..18, k=1..40 (child).
//   P4  census s=19..24, k=1..40, chunks 19-21 / 22-23 / 24 (children, 2048MB).
//   P5  probes_ext k=1..40 (child), all 160 families.
//   P6  tamper battery: probes TAMPER=1..6 and census TAMPER=1,2 must yield bad>0.
// Exit 0 only if every phase passes. Output is deterministic: two runs are byte-identical.
const { spawnSync } = require('child_process');
const crypto = require('crypto');

const PINS = {
  'engine.js': '865b2f7168e311792d9c49dd1e96a0ae7f30db6e372631a8d948493dca29b48d',
  'claims_d7.js': 'a475ab45e6c2a686a0a02cc6597c58f47c81576bfb8e76740bd8e8546f924db6',
};

let failed = false;
function fail(msg) { console.log(`FAIL ${msg}`); failed = true; }
function ok(msg) { console.log(`PASS ${msg}`); }

// ---- P0: pins ----
for (const [f, want] of Object.entries(PINS)) {
  const got = crypto.createHash('sha256').update(require('fs').readFileSync(f)).digest('hex');
  if (got === want) ok(`P0 pin ${f} ${got.slice(0, 12)}`);
  else fail(`P0 pin ${f}: got ${got} want ${want}`);
}

// ---- P0b: H vs Hraw agreement (s<=12 partitions, k<=20) ----
{
  const { H, Hraw } = require('./engine.js');
  function parts(n, max) {
    if (n === 0) return [[]];
    const out = [];
    for (let x = Math.min(n, max || n); x >= 1; x--)
      for (const p of parts(n - x, x)) out.push([x].concat(p));
    return out;
  }
  let tot = 0, bad = 0;
  for (let s = 1; s <= 12; s++)
    for (const X of parts(s))
      for (let k = 1; k <= 20; k++) {
        tot++;
        if (H(s + k, X, s - 7) !== Hraw(s + k, X, s - 7)) bad++;
      }
  if (bad === 0) ok(`P0 H==Hraw s<=12 k<=20 tot=${tot}`);
  else fail(`P0 H vs Hraw: ${bad}/${tot} mismatches`);
}

// ---- child runner ----
function runChild(script, env, expectBad0, label) {
  const r = spawnSync('node', ['--max-old-space-size=2048', script],
    { env: Object.assign({}, process.env, env), encoding: 'utf8' });
  const out = (r.stdout || '').trim().split('\n').filter(l => l.startsWith('#'));
  const last = out[out.length - 1] || '';
  const m = last.match(/tot=(\d+) bad=(\d+)/);
  if (r.status !== 0 || !m) { fail(`${label}: child error status=${r.status} out=${JSON.stringify(last)}`); return; }
  const tot = +m[1], bad = +m[2];
  if (expectBad0 ? bad === 0 : bad > 0) ok(`${label} tot=${tot} bad=${bad}`);
  else fail(`${label} tot=${tot} bad=${bad} (expected ${expectBad0 ? 'bad=0' : 'bad>0'})`);
}

// ---- P1..P5 ----
runChild('iterate_ext.js', { SMIN: '1', SMAX: '18', KMAX: '30' }, true, 'P1 census s1-18 k1-30');
runChild('iterate_ext.js', { SMIN: '19', SMAX: '21', KMAX: '30' }, true, 'P2a census s19-21 k1-30');
runChild('iterate_ext.js', { SMIN: '22', SMAX: '23', KMAX: '30' }, true, 'P2b census s22-23 k1-30');
runChild('iterate_ext.js', { SMIN: '24', SMAX: '24', KMAX: '30' }, true, 'P2c census s24 k1-30');
runChild('iterate_ext.js', { SMIN: '1', SMAX: '18', KMAX: '40' }, true, 'P3 census s1-18 k1-40');
runChild('iterate_ext.js', { SMIN: '19', SMAX: '21', KMAX: '40' }, true, 'P4a census s19-21 k1-40');
runChild('iterate_ext.js', { SMIN: '22', SMAX: '23', KMAX: '40' }, true, 'P4b census s22-23 k1-40');
runChild('iterate_ext.js', { SMIN: '24', SMAX: '24', KMAX: '40' }, true, 'P4c census s24 k1-40');
runChild('probes_ext.js', { KMAX: '40' }, true, 'P5 probes k1-40');

// ---- P6: tamper battery ----
for (const t of [1, 2, 3, 4, 5, 6])
  runChild('probes_ext.js', { KMAX: '40', TAMPER: String(t) }, false, `P6 probes TAMPER=${t}`);
runChild('iterate_ext.js', { SMIN: '1', SMAX: '18', KMAX: '30', TAMPER: '1' }, false, 'P6 census s1-18 TAMPER=1');
runChild('iterate_ext.js', { SMIN: '1', SMAX: '18', KMAX: '30', TAMPER: '2' }, false, 'P6 census s1-18 TAMPER=2');

console.log(failed ? 'RESULT FAIL' : 'RESULT ALL-PASS');
process.exit(failed ? 1 : 0);
