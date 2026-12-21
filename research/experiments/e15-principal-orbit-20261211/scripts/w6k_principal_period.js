#!/usr/bin/env node
// w6k_principal_period.js — numeric preregistration instrument for K2149
// prediction (c): "w6k's first eventful cycle lambda == principal period".
// Walks the w6k principal orbit ((s,1) tau-orbit) from scratch with mid-walk
// ckpt every CKPT_K steps (atomic tmp+rename, auto-resume across sessions /
// container resets). When the orbit closes, records period + events.
// No pool, no judgment, no verdict. 11x11 remains UNKNOWN.
'use strict';
const fs = require('fs');
const path = require('path');
function isqrt(n) { if (n < 2n) return n; let x = n, y = (n + 1n) / 2n; while (y < x) { x = y; y = (x + n / x) / 2n; } return x; }
function floorDiv(a, b) { const q = a / b, r = a % b; return (r !== 0n && ((a < 0n) !== (b < 0n))) ? q - 1n : q; }

const HERE = __dirname;
const CKPT = path.join(HERE, 'ckpt', 'w6k-principal-period.ckpt.json');
const LOG = path.join(HERE, 'runs', 'w6k-principal-period.log');
const CKPT_K = 500000000;
const GUARD = 300000000000; // graceful runaway guard; ckpt allows later resume anyway

// w6k branch: neg(17305348,12046613) — same pinned derivation as principal_orbit.js (K2038)
const sign = 'neg', p = 17305348n, q = 12046613n;
const P0 = p * q, C = sign === 'pos' ? p - q : p + q;
const aL = 9n * P0 + (sign === 'pos' ? 2n : -2n) * C * C, D = aL * P0;
const s = isqrt(D);
const log = (msg) => { fs.appendFileSync(LOG, msg + '\n'); };
log('=== launch ' + new Date().toISOString() + ' pid=' + process.pid + ' Ddigits=' + D.toString().length + ' resume=' + (fs.existsSync(CKPT) ? 'yes' : 'fresh') + ' ===');

let hp = s, hq = 1n, pos = 0;
const evPos = [[0, 1]];
if (fs.existsSync(CKPT)) {
  const c = JSON.parse(fs.readFileSync(CKPT, 'utf8'));
  if (!c.complete) {
    hp = BigInt(c.hp); hq = BigInt(c.hq); pos = c.pos;
    evPos.length = 0; for (const e of (c.evPos || [])) evPos.push(e);
    log('resumed pos=' + pos + ' events=' + evPos.length);
  }
}
const writeCkpt = (complete) => {
  const tmp = CKPT + '.tmp';
  fs.writeFileSync(tmp, JSON.stringify({ v: 1, complete: !!complete, hp: hp.toString(), hq: hq.toString(), pos, evPos }));
  fs.renameSync(tmp, CKPT);
};
const eP = s, eQ = 1n;
const t0 = Date.now();
let lastCkptPos = pos;
let chunkT0 = Date.now();
writeCkpt(false);
for (;;) {
  const a = hq > 0n ? floorDiv(hp + s, hq) : -floorDiv(hp + s, -hq) - 1n;
  const Pn = a * hq - hp, Qn = (D - Pn * Pn) / hq;
  hp = Pn; hq = Qn; pos++;
  if (hp === eP && hq === eQ) break;
  if (hq === 1n || hq === -1n) evPos.push([pos, hq === 1n ? 1 : -1]);
  if (pos - lastCkptPos >= CKPT_K) {
    writeCkpt(false);
    const chunkSec = Math.max(1, (Date.now() - chunkT0) / 1000);
    log('  pos=' + pos + ' elapsed=' + ((Date.now() - t0) / 1000 | 0) + 's events=' + evPos.length + ' rate=' + (CKPT_K / chunkSec / 1e6).toFixed(2) + 'M/s');
    lastCkptPos = pos; chunkT0 = Date.now();
  }
  if (pos > GUARD) { log('RUNAWAY pos=' + pos + ' exceeds guard ' + GUARD + ' — stopping (ckpt kept for diagnosis)'); process.exit(1); }
}
writeCkpt(true);
log('RESULT w6k-principal-period: period=' + pos + ' events=' + evPos.length + ' evPos=' + JSON.stringify(evPos.slice(0, 12)) + ' elapsed=' + ((Date.now() - t0) / 1000 | 0) + 's');
fs.writeFileSync(path.join(HERE, 'runs', 'w6k-principal-period-result.json'), JSON.stringify({ period: pos, events: evPos.length, evPos: evPos.slice(0, 12) }, null, 1));
log('DONE complete=true period=' + pos + ' — this is the numeric value of K2149 prediction (c) pending the w6k judgment walk landing its first eventful cycle');
console.log('RESULT period=' + pos + ' events=' + evPos.length);
