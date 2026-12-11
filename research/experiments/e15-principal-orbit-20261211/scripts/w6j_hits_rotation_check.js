#!/usr/bin/env node
// w6j_hits_rotation_check.js — K2149 Amendment 2 verifier (2026-12-11).
// Independently re-derives the w6j branch parameters, loads the published
// pool (data/w6j-states.txt), the published per-state measure steps
// (../e15-cf-step-conjugacy-20261211/data/w6j-assigned-steps.json), and the
// hit list produced by the w6j principal-orbit pool walk, then checks:
//   V1  every hit key is a published pool state AND a published assigned key
//   V2  the (s,1) entry state itself is a hit at walk pos 0 (principal orbit
//       contains its own entry) and its published measure step defines the
//       rotation delta
//   V3  rotation consistency: for EVERY hit, published pi(key) is congruent
//       to (walk pos of the hit + delta) modulo lam(w6j cycle#6) = 2,128,387,404
//       (i.e. the measure walk's cycle#6 and the principal-orbit walk are the
//       same cyclic sequence up to one rotation — position-level match)
//   V4  the 62 hit positions are distinct and the hit count equals the
//       measure census cycle#6 groups (62)
// Usage: node scripts/w6j_hits_rotation_check.js <hits-json>
// where <hits-json> = { period, events, evPos, hits, hitKeys: [[key,pos],...] }
'use strict';
const fs = require('fs');
const path = require('path');
function isqrt(n) { if (n < 2n) return n; let x = n, y = (n + 1n) / 2n; while (y < x) { x = y; y = (x + n / x) / 2n; } return x; }
const HERE = __dirname;
const KIT = path.join(HERE, '..');
const LAM6 = 2128387404n;      // published measure census lam(w6j cycle#6)
const GROUPS6 = 62;           // published measure census cycle#6 groups
const EXPECTED_PERIOD = 2128387404;

const p = 2992580n, q = 1533781n;
const P0 = p * q, C = p + q;
const aL = 9n * P0 - 2n * C * C, D = aL * P0;
const s = isqrt(D);

const pool = new Set(fs.readFileSync(path.join(KIT, 'data', 'w6j-states.txt'), 'utf8').split('\n').filter(Boolean).map(l => l.trim()));
const assigned = JSON.parse(fs.readFileSync(path.join(KIT, '..', 'e15-cf-step-conjugacy-20261211', 'data', 'w6j-assigned-steps.json'), 'utf8'));
const res = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
let bad = 0;
const fail = (m) => { console.log('[BAD] ' + m); bad++; };

// V0: walk-level facts
if (res.period !== EXPECTED_PERIOD) fail('period ' + res.period + ' != expected ' + EXPECTED_PERIOD);
if (res.events !== 1) fail('events ' + res.events + ' != 1');
if (JSON.stringify(res.evPos) !== JSON.stringify([[0, 1]])) fail('evPos ' + JSON.stringify(res.evPos) + ' != [[0,1]]');
if (res.hits !== GROUPS6) fail('hits ' + res.hits + ' != cycle#6 groups ' + GROUPS6);

// V1
for (const [k] of res.hitKeys) {
  if (!pool.has(k)) fail('hit key not in published pool: ' + k);
  if (!(k in assigned)) fail('hit key not in published assigned-steps: ' + k);
}
// V2
const sKey = s.toString() + '/1';
if (!(sKey in assigned)) fail('(s,1) not in assigned-steps');
const delta = BigInt(assigned[sKey]);
const hitAtEntry = res.hitKeys.find(([k, pos]) => k === sKey && pos === 0);
if (!hitAtEntry) fail('(s,1) not hit at pos 0');
// V3
const seenPos = new Set();
for (const [k, pos] of res.hitKeys) {
  if (seenPos.has(pos)) fail('duplicate hit pos ' + pos);
  seenPos.add(pos);
  const pi = BigInt(assigned[k]);
  const want = (BigInt(pos) + delta) % LAM6;
  if (pi !== want) fail('rotation mismatch for ' + k + ': pi=' + pi + ' pos=' + pos + ' delta=' + delta + ' want=' + want);
}
console.log('checked: period=' + res.period + ' events=' + res.events + ' hits=' + res.hits + ' hitKeys=' + res.hitKeys.length +
  ' pool=' + pool.size + ' delta=' + delta + ' (s,1)=' + sKey);
console.log(bad === 0 ? 'ALL-OK (V0..V4 pass: hits=' + res.hits + ' = cycle#6 groups, position-level rotation consistent)' : 'BAD=' + bad);
process.exit(bad === 0 ? 0 : 1);
