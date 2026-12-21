#!/usr/bin/env node
// classical_cf_period.js — independent re-implementation of the principal-period
// walk using the CLASSICAL continued-fraction recurrence for sqrt(D), instead of
// the (P,Q) tau-state walk of principal_orbit.js / w6k_principal_period.js.
//   classical: m0=0, d0=1, a0=floor(sqrt(D));
//   m' = d*a - m;  d' = (D - m'^2)/d;  a' = floor((a0 + m')/d')
//   period L = minimal n>=1 with a_n == 2*a0.
// Equivalence (proved): a_n = 2*a0  <=>  (m_n, d_n) = (a0, 1), since 0 < m_n <= a0
// and d_n >= 1 give a_n = floor((a0+m_n)/d_n) <= a0+m_n <= 2*a0 with equality
// iff m_n = a0 and d_n = 1; and the classical states (m_n,d_n), n>=1, are exactly
// the tau-walk states at pos n when started from (s,1). So classical L must equal
// the tau-walk period (return to (s,1)). This script checks that empirically too.
// Usage:
//   node classical_cf_period.js small          # validate on 9 small Ds vs tau-walk
//   node classical_cf_period.js w6k            # the real run (ckpt every 500M)
// No pool, no judgment, no verdict. 11x11 remains UNKNOWN.
'use strict';
const fs = require('fs');
const path = require('path');
function isqrt(n) { if (n < 2n) return n; let x = n, y = (n + 1n) / 2n; while (y < x) { x = y; y = (x + n / x) / 2n; } return x; }
function fdiv(a, b) { const q = a / b, r = a % b; return (r !== 0n && ((a < 0n) !== (b < 0n))) ? q - 1n : q; }

// branch params -> D (same pinned derivation K2038, re-derived here independently)
function deriveD(sign, p, q) {
  const P0 = p * q;
  const C = sign === 'pos' ? p - q : p + q;
  const aL = 9n * P0 + (sign === 'pos' ? 2n : -2n) * C * C;
  return aL * P0;
}

// classical CF period of sqrt(D): minimal n>=1 with a_n == 2*a0. maxSteps guard.
function classicalPeriod(D, maxSteps, onProgress) {
  const a0 = isqrt(D);
  let m = 0n, d = 1n, n = 0;
  for (;;) {
    const a = fdiv(a0 + m, d);
    if (n >= 1 && a === 2n * a0) return n;
    const m2 = d * a - m;
    const d2 = fdiv(D - m2 * m2, d);
    if (D - m2 * m2 !== d2 * d) throw new Error('divisibility invariant broken at n=' + (n + 1));
    m = m2; d = d2; n++;
    if (maxSteps && n > maxSteps) return -1;
    if (onProgress && n % 500000000 === 0) onProgress(n);
  }
}

// tau-walk period from (s,1) (reference semantics of the published instrument)
function tauPeriod(D, maxSteps) {
  const s = isqrt(D);
  let P = s, Q = 1n, pos = 0;
  for (;;) {
    const a = Q > 0n ? fdiv(P + s, Q) : -fdiv(P + s, -Q) - 1n;
    const P2 = a * Q - P;
    const Q2 = fdiv(D - P2 * P2, Q);
    if (D - P2 * P2 !== Q2 * Q) throw new Error('tau divisibility broken at pos=' + (pos + 1));
    P = P2; Q = Q2; pos++;
    if (P === s && Q === 1n) return pos;
    if (maxSteps && pos > maxSteps) return -1;
  }
}

const mode = process.argv[2] || 'small';
if (mode === 'small') {
  // validation: 9 small Ds (same set as principal_selfconj_verify.js) + a few extra
  const Ds = [2026n, 5035n, 12345n, 104729n, 61n, 110n, 421n, 157n, 2027n, 9949n, 2n, 3n, 5n, 6n, 7n, 8n, 10n, 11n, 12n, 13n, 99n];
  let bad = 0;
  for (const D of Ds) {
    const Lc = classicalPeriod(D, 0);
    const Lt = tauPeriod(D, 0);
    const ok = Lc === Lt && Lc > 0;
    if (!ok) bad++;
    console.log('D=' + D + ' classical=' + Lc + ' tau=' + Lt + (ok ? ' OK' : ' MISMATCH'));
  }
  console.log(bad === 0 ? 'VALIDATION ALL-OK (' + Ds.length + ' Ds)' : 'VALIDATION BAD=' + bad);
  process.exit(bad === 0 ? 0 : 1);
}

if (mode === 'w6k') {
  const HERE = __dirname;
  const CKPT = path.join(HERE, 'ckpt-classical.json');
  const LOG = path.join(HERE, 'classical-w6k.log');
  const CKPT_K = 500000000;   // Number counter (n < 2^53 always here)
  const GUARD = 30000000000;
  const D = deriveD('neg', 17305348n, 12046613n);
  const a0 = isqrt(D);
  const TWO_A0 = 2n * a0;      // precomputed once (termination test)
  const log = (msg) => { fs.appendFileSync(LOG, msg + '\n'); };
  log('=== launch ' + new Date().toISOString() + ' pid=' + process.pid + ' Ddigits=' + D.toString().length + ' a0digits=' + a0.toString().length + ' resume=' + (fs.existsSync(CKPT) ? 'yes' : 'fresh') + ' ===');
  let m = 0n, d = 1n, n = 0;
  if (fs.existsSync(CKPT)) {
    const c = JSON.parse(fs.readFileSync(CKPT, 'utf8'));
    if (!c.complete) { m = BigInt(c.m); d = BigInt(c.d); n = Number(c.n); log('resumed n=' + n); }
  }
  const writeCkpt = (complete) => {
    const tmp = CKPT + '.tmp';
    fs.writeFileSync(tmp, JSON.stringify({ v: 1, complete: !!complete, m: m.toString(), d: d.toString(), n: n }));
    fs.renameSync(tmp, CKPT);
  };
  const t0 = Date.now(); let chunkT0 = Date.now(); let lastCkptN = n;
  writeCkpt(false);
  for (;;) {
    const a = fdiv(a0 + m, d);
    if (n >= 1 && a === TWO_A0) break;
    const m2 = d * a - m;
    const d2 = fdiv(D - m2 * m2, d);
    if (D - m2 * m2 !== d2 * d) { log('BAD divisibility at n=' + (n + 1)); process.exit(1); }
    m = m2; d = d2; n++;
    if (n - lastCkptN >= CKPT_K) {
      writeCkpt(false);
      const chunkSec = Math.max(1, (Date.now() - chunkT0) / 1000);
      log('  n=' + n + ' elapsed=' + ((Date.now() - t0) / 1000 | 0) + 's rate=' + (CKPT_K / chunkSec / 1e6).toFixed(2) + 'M/s');
      lastCkptN = n; chunkT0 = Date.now();
    }
    if (n > GUARD) { log('RUNAWAY n=' + n); process.exit(1); }
  }
  writeCkpt(true);
  log('RESULT classical-w6k: period=' + n + ' elapsed=' + ((Date.now() - t0) / 1000 | 0) + 's');
  log('DONE complete=true period=' + n + ' — compare with tau-walk period 18277453592');
  console.log('RESULT period=' + n);
} else { console.log('unknown mode'); process.exit(1); }
