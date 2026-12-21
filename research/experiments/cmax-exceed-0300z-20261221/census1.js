// famlane 0300z: single-j member-based full-life-window census (targeted verification
// of BAD_c fires found by badscan.js). Same core logic as census.js (band separation:
// c = k-r only for r > k/2, s = r-j only for r <= k/2), one j, detailed witness output.
// Deterministic. Usage: node census1.js J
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
function condMembers(j, k) {
  const u = PI / (4 * k - 3), w = PI / (2 * k - 2);
  const TL = tLo(j, k), TH = tHi(j, k);
  const out = [];
  if (TH >= 1) return out;
  const epsHi = Math.acos(TH);
  const loT = (PI / 4 - epsHi) / w, hiT = (PI / 4 + epsHi) / w;
  let segs;
  if (TL > 1) {
    segs = [[loT, hiT]];
  } else {
    const epsLo = Math.acos(TL);
    const holeL = (PI / 4 - epsLo) / (2 * u), holeR = (PI / 4 + epsLo) / (2 * u);
    segs = [[loT, holeL], [holeR, hiT]];
  }
  const rMin = j + 2, rMax = k - j - 3, ex = k - j - 2;
  for (const [a, b] of segs) {
    if (!(b > a)) continue;
    const lo = Math.max(rMin, Math.floor(a) - 2 + 1);
    const hi = Math.min(rMax, Math.ceil(b) + 2 - 1);
    for (let r = lo; r <= hi; r++) {
      if (r === ex) continue;
      const hlo = Math.cos(2 * r * u - PI / 4) - TL;
      const hhi = Math.cos(r * w - PI / 4) - TH;
      if (hlo < 0 && hhi > 0) out.push(r);
    }
  }
  return out;
}

const j = parseInt(process.argv[2], 10);
let k = 2 * j + 5;
if (tLo(j, k) <= 1) { console.log(`j=${j}: T_lo(2j+5)<=1, unexpected`); process.exit(1); }
while (tHi(j, k) >= 1) k++;
const Khi = k;
while (tLo(j, k) > 1) k++;
const Klo = k - 1;
const kDeathEst = Math.ceil(PI * (4 * j * j + 13 * j + 8) / 4 + 3 / 4) + 20;
let cMax = -1, sMax = -1, cMaxAt = -1, sMaxAt = -1, cMaxR = -1, sMaxR = -1;
let lastAlive = -1, aliveCount = 0;
const cExceedWitnesses = [];
for (let kk = Khi; kk <= kDeathEst; kk++) {
  const mem = condMembers(j, kk);
  if (mem.length > 0) {
    lastAlive = kk; aliveCount++;
    for (const r of mem) {
      const c = kk - r, s = r - j;
      if (r > kk / 2 && c > cMax) { cMax = c; cMaxAt = kk; cMaxR = r; }
      if (r <= kk / 2 && s > sMax) { sMax = s; sMaxAt = kk; sMaxR = r; }
    }
  }
}
// death extension
{
  let kk = kDeathEst;
  while (lastAlive >= kk) { kk++; const mem = condMembers(j, kk); if (mem.length > 0) { lastAlive = kk; aliveCount++; for (const r of mem) { const c = kk - r, s = r - j; if (r > kk / 2 && c > cMax) { cMax = c; cMaxAt = kk; cMaxR = r; } if (r <= kk / 2 && s > sMax) { sMax = s; sMaxAt = kk; sMaxR = r; } } } }
}
// collect all c-exceed witnesses (c > cForm) by a second pass over near-Klo k only
const cForm = Math.ceil(Klo / 2) - 1, sForm = Math.floor(Klo / 2) - j;
const seenW = new Set();
for (let kk = Khi; kk <= Klo + 40 && kk <= lastAlive; kk++) {
  const mem = condMembers(j, kk);
  for (const r of mem) if (r > kk / 2 && kk - r > cForm) { const key = kk + ":" + r; if (!seenW.has(key)) { seenW.add(key); cExceedWitnesses.push({ k: kk, r, c: kk - r }); } }
}
console.log(`j=${j}  Khi=${Khi}  Klo=${Klo}  gap=${Klo - Khi}  kDeath=${lastAlive}  aliveK=${aliveCount}`);
console.log(`cMax=${cMax} (k=${cMaxAt}, r=${cMaxR})  cForm=${cForm}  cExceed=${cMax > cForm}`);
console.log(`sMax=${sMax} (k=${sMaxAt}, r=${sMaxR})  sForm=${sForm}  sExceed=${sMax > sForm}`);
console.log(`c-exceed witnesses (k <= Klo+40): ${JSON.stringify(cExceedWitnesses)}`);
