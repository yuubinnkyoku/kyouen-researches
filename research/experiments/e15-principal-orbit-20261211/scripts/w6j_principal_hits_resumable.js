#!/usr/bin/env node
// w6j_principal_hits_resumable.js — K2149 Amendment 2 instrument (2026-12-11).
// Same walk and hit semantics as published scripts/principal_orbit.js w6j with
// the data/w6j-states.txt pool (hit checked at every state, pos counted from
// the (s,1) entry), plus reset-survivability: mid-walk ckpt every CKPT_K steps
// (atomic tmp+rename) and exact auto-resume. Pool prefilter: the P-part set
// (769 distinct) is checked first; the full "P/Q" key only on P-hit. This is
// a pure optimization — hit semantics are identical to principal_orbit.js.
// Expected period (published): 2,128,387,404 = lam(w6j measure cycle#6).
// 11x11 remains UNKNOWN. No verdicts consumed here.
'use strict';
const fs = require('fs');
const path = require('path');
function isqrt(n) { if (n < 2n) return n; let x = n, y = (n + 1n) / 2n; while (y < x) { x = y; y = (x + n / x) / 2n; } return x; }
function floorDiv(a, b) { const q = a / b, r = a % b; return (r !== 0n && ((a < 0n) !== (b < 0n))) ? q - 1n : q; }

const HERE = __dirname;
const KIT = path.join(HERE, '..');
const STATES = path.join(KIT, 'data', 'w6j-states.txt');
const CKPT_DIR = process.env.W6J_HITS_CKPT_DIR || path.join(HERE, 'ckpt');
const CKPT = path.join(CKPT_DIR, 'w6j-principal-hits.ckpt.json');
const CKPT_K = 200000000;
const GUARD = 2200000000;

// w6j branch: neg(2992580,1533781) — same pinned derivation as principal_orbit.js (K2038)
const sign = 'neg', p = 2992580n, q = 1533781n;
const P0 = p * q, C = sign === 'pos' ? p - q : p + q;
const aL = 9n * P0 + (sign === 'pos' ? 2n : -2n) * C * C, D = aL * P0;
const s = isqrt(D);

const poolLines = fs.readFileSync(STATES, 'utf8').split('\n').filter(Boolean).map(l => l.trim());
const S = new Set(poolLines);
const pset = new Set(poolLines.map(k => k.split('/')[0]));
console.log('w6j set size=' + S.size);
console.log('w6j D digits=' + D.toString().length);
fs.mkdirSync(CKPT_DIR, { recursive: true });

let hp = s, hq = 1n, pos = 0, hits = 0;
const hitKeys = [];
const evPos = [[0, 1]];
if (fs.existsSync(CKPT)) {
  const c = JSON.parse(fs.readFileSync(CKPT, 'utf8'));
  if (!c.complete) {
    hp = BigInt(c.hp); hq = BigInt(c.hq); pos = c.pos; hits = c.hits;
    for (const h of c.hitKeys) hitKeys.push(h);
    evPos.length = 0; for (const e of (c.evPos || [])) evPos.push(e);
    console.log('resumed pos=' + pos + ' hits=' + hits);
  }
}
const writeCkpt = (complete) => {
  const tmp = CKPT + '.tmp';
  fs.writeFileSync(tmp, JSON.stringify({ v: 1, complete: !!complete, hp: hp.toString(), hq: hq.toString(), pos, hits, hitKeys, evPos }));
  fs.renameSync(tmp, CKPT);
};
const eP = s, eQ = 1n;
const t0 = Date.now();
let lastCkptPos = pos;
writeCkpt(false);
for (;;) {
  const ps = hp.toString();
  if (pset.has(ps)) {
    const k = ps + '/' + hq.toString();
    if (S.has(k)) { hits++; hitKeys.push([k, pos]); }
  }
  const a = hq > 0n ? floorDiv(hp + s, hq) : -floorDiv(hp + s, -hq) - 1n;
  const Pn = a * hq - hp, Qn = (D - Pn * Pn) / hq;
  hp = Pn; hq = Qn; pos++;
  if (hp === eP && hq === eQ) break;
  if (hq === 1n || hq === -1n) evPos.push([pos, hq === 1n ? 1 : -1]);
  if (pos - lastCkptPos >= CKPT_K) { writeCkpt(false); lastCkptPos = pos; }
  if (pos > GUARD) { console.log('RUNAWAY ' + pos); process.exit(1); }
}
writeCkpt(true);
console.log('RESULT w6j: period=' + pos + ' events=' + evPos.length + ' evPos=' + JSON.stringify(evPos.slice(0, 12)) + ' hits=' + hits + ' elapsed=' + ((Date.now() - t0) / 1000 | 0) + 's');
