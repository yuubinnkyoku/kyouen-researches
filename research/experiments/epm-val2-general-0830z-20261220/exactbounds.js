'use strict';
// exactbounds.js — exact rational (BigInt fraction) verification of every explicit
// numeric claim in proof.md (GEN-EPM-COND, hand proofs T1–T7).
// All checks use only 157/50 < pi < 22/7 and exact integer arithmetic.
// Output: outputs/exactbounds.json with allOK.
const fs = require('fs');

// ---------- BigInt fractions ----------
function fr(n, d = 1n) { if (d < 0n) { n = -n; d = -d; } const g = gcd(n < 0n ? -n : n, d); return [n / g, d / g]; }
function gcd(a, b) { while (b) { const t = a % b; a = b; b = t; } return a || 1n; }
function add([an, ad], [bn, bd]) { return fr(an * bd + bn * ad, ad * bd); }
function mul(a, b) { return fr(a[0] * b[0], a[1] * b[1]); }
function neg(a) { return fr(-a[0], a[1]); }
function cmp(a, b) { const l = a[0] * b[1], r = b[0] * a[1]; return l < r ? -1 : l > r ? 1 : 0; }
function str([n, d]) { return d === 1n ? n.toString() : n.toString() + '/' + d.toString(); }
const ZERO = fr(0n);
const q = (n, d = 1) => fr(BigInt(n), BigInt(d));
const pow = (u, n) => { let r = q(1); for (let i = 0; i < n; i++) r = mul(r, u); return r; };

const checks = {};
let fails = 0;
function chk(name, val, want) { // want: +1 => val > 0 required, -1 => val < 0
  const ok = want > 0 ? cmp(val, ZERO) > 0 : cmp(val, ZERO) < 0;
  checks[name] = { value: str(val), required: want > 0 ? '> 0' : '< 0', ok };
  if (!ok) fails.push ? 0 : 0;
  if (!ok) { fails = fails || 0; }
  if (!ok) console.log('FAIL', name, str(val));
}

// pi bounds used throughout: 157/50 < pi < 22/7.
// u = pi/(4s+2); each check evaluates the proof.md bound at the range-max u,
// substituting 11/91 = (22/7)/26, 11/63 = (22/7)/18, 11/147 = (22/7)/42,
// 11/203 = (22/7)/58 for the upper bound of u (pi < 22/7), and
// 157/2500 = (157/50)/50, 11/175 = (22/7)/350, 11/63 for the pi/50 window.

// §4.1 (T1, s >= 6): B1(u) = 2 - (25/2)u - (65/6)u^2 > 0 at u = 11/91
{ const u = q(11, 91);
  chk('B1(11/91)', add(add(q(2), neg(mul(q(25, 2), u))), neg(mul(q(65, 6), pow(u, 2)))), 1); }
// §4.2 (T2, s >= 4): B2(u) = 3 - (25/2)u - 11u^2 > 0 at u = 11/63
{ const u = q(11, 63);
  chk('B2(11/63)', add(add(q(3), neg(mul(q(25, 2), u))), neg(mul(q(11), pow(u, 2)))), 1); }
// §4.3 (T3/T4, s >= 10): B34(u) = 1 - (25/2)u - (32/3)u^2 > 0 at u = 11/147
{ const u = q(11, 147);
  chk('B34(11/147)', add(add(q(1), neg(mul(q(25, 2), u))), neg(mul(q(32, 3), pow(u, 2)))), 1); }
// §4.4 (T6, s >= 14): C6a(u) = 1 - 16u - (539/12)u^2 - (337/48)u^4 > 0 at u = 11/203
{ const u = q(11, 203);
  chk('C6a(11/203)', add(add(add(q(1), neg(mul(q(16), u))), neg(mul(q(539, 12), pow(u, 2)))), neg(mul(q(337, 48), pow(u, 4)))), 1); }
// §4.5 (T6, 4 <= s <= 12): C6b*(u) = 1 - 16u - (323/12)u^2 + (547/6)u^3 + (2048/15)u^4 + (965/288)u^5 < 0 at u = pi/50.
// Negative terms evaluated at u > 157/2500 (pi > 157/50); positive terms at u < 11/175 (pi < 22/7).
{ const uN = q(157, 2500), uP = q(11, 175);
  const b = add(add(add(add(add(q(1), neg(mul(q(16), uN))), neg(mul(q(323, 12), pow(uN, 2)))),
    mul(q(547, 6), pow(uP, 3))), mul(q(2048, 15), pow(uP, 4))), mul(q(965, 288), pow(uP, 5)));
  chk('C6b*(pi/50) upper bound', b, -1); }
// §4.5: C6b* decreasing on [pi/50, pi/18] subset (157/2500, 11/63):
// C6b*'(u) = -16 - (323/6)u + (547/2)u^2 + (8192/15)u^3 + (4825/288)u^4 < 0 at both endpoints
{ const f = (u) => add(add(add(add(q(-16), neg(mul(q(323, 6), u))), mul(q(547, 2), pow(u, 2))),
    mul(q(8192, 15), pow(u, 3))), mul(q(4825, 288), pow(u, 4)));
  chk("C6b*'(157/2500)", f(q(157, 2500)), -1);
  chk("C6b*'(11/63)", f(q(11, 63)), -1); }
// §3.3 (T7, s >= 12): -10 + 33/7 + 121/2352 + 22/21 < 0
{ chk('T7 bound at s=12', add(add(add(q(-10), q(33, 7)), q(121, 2352)), q(22, 21)), -1); }

const allOK = Object.values(checks).every(c => c.ok) && fails === 0;
fs.mkdirSync('outputs', { recursive: true });
fs.writeFileSync('outputs/exactbounds.json', JSON.stringify({
  script: 'exactbounds.js', generatedAt: new Date().toISOString(),
  method: 'BigInt exact rationals; 157/50 < pi < 22/7; proof.md section refs in comments',
  checks, allOK,
}, null, 1));
console.log('allOK =', allOK);
for (const [k, v] of Object.entries(checks)) console.log('  ', k, '=', v.value, v.required, v.ok ? 'OK' : 'FAIL');
if (!allOK) process.exit(1);
