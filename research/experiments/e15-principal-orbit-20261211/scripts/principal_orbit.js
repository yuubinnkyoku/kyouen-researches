#!/usr/bin/env node
// principal_orbit.js — 各 family D の (s,1) 軌道（principal orbit）の完全同定
// 定理: σ(s,1) = (s, D−s²) = τ(s,1) ∈ orbit ⟹ (s,1) を含む τ-軌道は常に σ-不変（自己共役）。
// よって各 D の唯一の eventful 周期（events=1）が principal orbit であるという
// 予測を、周期の直接ウォークで検証する。11x11 remains UNKNOWN.
'use strict';
const fs = require('fs');
function isqrt(n) { if (n < 2n) return n; let x = n, y = (n + 1n) / 2n; while (y < x) { x = y; y = (x + n / x) / 2n; } return x; }
function floorDiv(a, b) { const q = a / b, r = a % b; return (r !== 0n && ((a < 0n) !== (b < 0n))) ? q - 1n : q; }
const fam = process.argv[2]; // w6g|w6j|w6h|w6k
const setFile = process.argv[3]; // optional entry-state set (P/Q lines)
const br = {
  w6g: { sign: 'neg', p: 1338397n, q: 1020548n },
  w6j: { sign: 'neg', p: 2992580n, q: 1533781n },
  w6h: { sign: 'pos', p: 8875105n, q: 825266n },
  w6k: { sign: 'neg', p: 17305348n, q: 12046613n },
}[fam];
const P0 = br.p * br.q, C = br.sign === 'pos' ? br.p - br.q : br.p + br.q;
const aL = 9n * P0 + (br.sign === 'pos' ? 2n : -2n) * C * C, D = aL * P0;
const s = isqrt(D);
let S = null;
if (setFile) { S = new Set(fs.readFileSync(setFile, 'utf8').split('\n').filter(Boolean).map(l => l.trim())); console.log(fam + ' set size=' + S.size); }
console.log(fam + ' D digits=' + D.toString().length);
const key = (P, Q) => P.toString() + '/' + Q.toString();
let hp = s, hq = 1n; const eP = hp, eQ = hq;
let pos = 0, s6hits = 0;
const evPos = [[0, 1]]; // (position, sign) — entry is an event
const t0 = Date.now();
for (;;) {
  const k = S ? key(hp, hq) : null;
  if (S && S.has(k)) s6hits++;
  const a = hq > 0n ? floorDiv(hp + s, hq) : -floorDiv(hp + s, -hq) - 1n;
  const Pn = a * hq - hp, Qn = (D - Pn * Pn) / hq;
  hp = Pn; hq = Qn; pos++;
  if (hp === eP && hq === eQ) break;
  if (hq === 1n || hq === -1n) evPos.push([pos, hq === 1n ? 1 : -1]);
  if ((pos & 0x3FFFFFFF) === 0) console.log('  ' + fam + ' pos=' + pos + ' elapsed=' + ((Date.now() - t0) / 1000 | 0) + 's events=' + evPos.length + ' hits=' + s6hits);
  if (pos > 40000000000) { console.log(fam + ' RUNAWAY'); process.exit(1); }
}
console.log('RESULT ' + fam + ': period=' + pos + ' events=' + evPos.length + ' evPos=' + JSON.stringify(evPos.slice(0, 12)) + ' hits=' + s6hits + ' elapsed=' + ((Date.now() - t0) / 1000 | 0) + 's');
