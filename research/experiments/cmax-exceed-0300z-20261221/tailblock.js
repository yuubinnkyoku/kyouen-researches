// famlane 0300z: TAIL middle-range block check (supporting evidence for next-run proof).
// Claim to support: for k beyond the PROVED blocks (m >= max(13, 3.4j)), the c-side
// upper bound g(k) = k - holeR(k) satisfies g(k) < ceil(K_lo'/2), so no c-exceed.
// g(k) = k - (pi/4 + eps_lo)/(2u), u = pi/(4k-3), eps_lo = acos(T_lo(j,k)).
// Method: exact evaluation on a log-spaced grid over [kStart, kDeathEst] per j;
// track grid max of g, g at kStart, and monotonicity violations on the grid.
// Deterministic. Usage: node tailblock.js
'use strict';
const PI = Math.PI;

function tLo(j, k) {
  const u = PI / (4 * k - 3);
  return Math.cos(2 * u - PI / 4) + 2 * Math.sin((j + 2) * u + PI / 4) * Math.sin((2 * j + 1) * u / 2);
}
function tHi(j, k) {
  const w = PI / (2 * k - 2);
  return Math.cos(w - PI / 4) + 2 * Math.sin((j + 2) * w / 2 + PI / 4) * Math.sin(j * w / 2);
}
function khi(j) {
  let lo = 2 * j + 5, hi = Math.ceil(4.5 * j + 40);
  while (lo < hi) { const mid = (lo + hi) >> 1; if (tHi(j, mid) < 1) hi = mid; else lo = mid + 1; }
  return lo;
}
function klo(j, kLo0) {
  let lo = kLo0, hi = Math.ceil(4.5 * j + 40);
  if (tLo(j, lo) <= 1) return lo - 1;
  while (lo < hi) { const mid = (lo + hi + 1) >> 1; if (tLo(j, mid) > 1) lo = mid; else hi = mid - 1; }
  return lo;
}
function gOf(j, k) {
  const u = PI / (4 * k - 3);
  const TL = tLo(j, k);
  const epsLo = Math.acos(TL);
  return k - (PI / 4 + epsLo) / (2 * u);
}
function hOf(j, k) { // s-side mirror bound: holeL(k); blocked iff holeL < floor(Klo/2)+1
  const u = PI / (4 * k - 3);
  const TL = tLo(j, k);
  const epsLo = Math.acos(TL);
  return (PI / 4 - epsLo) / (2 * u);
}

const JS = [];
for (let j = 1; j <= 100; j++) JS.push(j);
for (const j of [150, 200, 250, 300, 375, 400, 500, 750, 1000, 2000, 5000, 5013, 10000, 52404]) JS.push(j);

let allBlocked = true, monoViol = 0;
const rows = [];
for (const j of JS) {
  const Kh = khi(j), Kl = klo(j, Kh);
  const target = Math.ceil(Kl / 2);            // c-exceed threshold
  const targetS = Math.floor(Kl / 2) + 1;     // s-exceed threshold (holeL must stay below)
  const mStart = Math.max(13, Math.ceil(3.4 * j));
  const kStart = Kl + mStart;
  const kEnd = Math.ceil(PI * (4 * j * j + 13 * j + 8) / 4 + 3 / 4) + 20;
  const n = 200;
  let gMax = -Infinity, gMaxAt = -1, prev = Infinity;
  let hMax = -Infinity, hMaxAt = -1, prevH = Infinity;
  let viol = 0, violH = 0;
  for (let i = 0; i <= n; i++) {
    const k = i === n ? kEnd : Math.min(kEnd, Math.round(kStart * Math.pow(kEnd / kStart, i / n)));
    if (k <= Kl) continue;
    const g = gOf(j, k);
    if (g > gMax) { gMax = g; gMaxAt = k; }
    if (g > prev + 1e-12) viol++;
    prev = g;
    const h = hOf(j, k);
    if (h > hMax) { hMax = h; hMaxAt = k; }
    if (h > prevH + 1e-12) violH++;
    prevH = h;
  }
  const gStart = gOf(j, kStart);
  const blocked = gMax < target && hMax < targetS;
  if (!blocked) allBlocked = false;
  monoViol += viol + violH;
  rows.push({ j, Kl, target, targetS, kStart, kEnd, gStart: +gStart.toFixed(4), gMax: +gMax.toFixed(4), gMaxAt, hMax: +hMax.toFixed(4), hMaxAt, margin: +(target - gMax).toFixed(4), marginS: +(targetS - hMax).toFixed(4), viol: viol + violH });
}
console.log(`TAIL middle-range grid check: j-set size ${JS.length}, all blocked (grid max g < ceil(Klo/2)): ${allBlocked}, monotonicity violations on grids: ${monoViol}`);
console.log(`worst margins (target - gridMax g): ${JSON.stringify(rows.slice().sort((a, b) => Math.min(a.margin, a.marginS) - Math.min(b.margin, b.marginS)).slice(0, 5).map(r => ({j: r.j, margin: r.margin, marginS: r.marginS, gMax: r.gMax, hMax: r.hMax})))}`);
console.log(`largest gMax/kStart ratio rows: ${JSON.stringify(rows.slice().sort((a, b) => b.gMax / b.target - a.gMax / a.target).slice(0, 5).map(r => ({j: r.j, gMax: r.gMax, target: r.target, ratio: +(r.gMax / r.target).toFixed(4)})))}`);
console.log(`fires j=375/5013/52404 rows: ${JSON.stringify(rows.filter(r => [375, 5013, 52404].includes(r.j)))}`);
