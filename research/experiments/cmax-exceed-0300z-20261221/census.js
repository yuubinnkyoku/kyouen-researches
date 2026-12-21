// famlane 0300z: CROSSING-REDUCTION gap-(b) census + BIRTH-DETERMINATION census
// Conventions (K2753 PHASE-EXACT, machine-checked):
//   u = PI/(4k-3), w = PI/(2k-2)
//   T_lo(j,k) = cos(2u-PI/4) + 2 sin((j+2)u+PI/4) sin((2j+1)u/2)
//   T_hi(j,k) = cos(w-PI/4) + 2 sin((j+2)w/2+PI/4) sin(jw/2)
//   conditional(j,k,r) <=> h_lo(r)<0 AND h_hi(r)>0
//   h_lo(r) = cos(2ru-PI/4) - T_lo ; h_hi(r) = cos(rw-PI/4) - T_hi
//   valid r: j+2 <= r <= k-j-3, r != k-j-2 (excluded, 2r=fi), k >= 2j+5
'use strict';
const PI = Math.PI, SQ2H = Math.SQRT1_2;

function tLo(j, k) {
  const u = PI / (4 * k - 3);
  return Math.cos(2 * u - PI / 4) + 2 * Math.sin((j + 2) * u + PI / 4) * Math.sin((2 * j + 1) * u / 2);
}
function tHi(j, k) {
  const w = PI / (2 * k - 2);
  return Math.cos(w - PI / 4) + 2 * Math.sin((j + 2) * w / 2 + PI / 4) * Math.sin(j * w / 2);
}
function isCond(j, k, r) {
  const u = PI / (4 * k - 3), w = PI / (2 * k - 2);
  const hlo = Math.cos(2 * r * u - PI / 4) - tLo(j, k);
  const hhi = Math.cos(r * w - PI / 4) - tHi(j, k);
  return hlo < 0 && hhi > 0;
}
// conditional members of (j,k) via WINDOW-HOLE band edges (widened +-2), each verified directly.
function condMembers(j, k) {
  const u = PI / (4 * k - 3), w = PI / (2 * k - 2);
  const TL = tLo(j, k), TH = tHi(j, k);
  const out = [];
  if (TH >= 1) return out; // DEAD-BELOW
  const epsHi = Math.acos(TH);
  const loT = (PI / 4 - epsHi) / w, hiT = (PI / 4 + epsHi) / w;
  let segs;
  if (TL > 1) {
    segs = [[loT, hiT]]; // HOLE-EMPTY
  } else {
    const epsLo = Math.acos(TL);
    const holeL = (PI / 4 - epsLo) / (2 * u), holeR = (PI / 4 + epsLo) / (2 * u);
    segs = [[loT, holeL], [holeR, hiT]];
  }
  const rMin = j + 2, rMax = k - j - 3, ex = k - j - 2;
  for (const [a, b] of segs) {
    if (!(b > a)) continue;
    const lo = Math.max(rMin, Math.floor(a) - 2 + 1); // first integer > a-2
    const hi = Math.min(rMax, Math.ceil(b) + 2 - 1);   // last integer < b+2
    for (let r = lo; r <= hi; r++) {
      if (r === ex) continue;
      const hlo = Math.cos(2 * r * u - PI / 4) - TL;
      const hhi = Math.cos(r * w - PI / 4) - TH;
      if (hlo < 0 && hhi > 0) out.push(r);
    }
  }
  return out;
}

function census(J) {
  const t0 = Date.now();
  const rows = [];
  let exceedC = 0, exceedS = 0, birthOK = 0, birthDet = 0, birthDetFail = [];
  let kLoGeKHi = 0;
  for (let j = 1; j <= J; j++) {
    // K_hi, K_lo'
    let k = 2 * j + 5;
    if (tLo(j, k) <= 1) { rows.push({ j, note: 'T_lo(2j+5)<=1' }); continue; }
    while (tHi(j, k) >= 1) k++;
    const Khi = k;
    while (tLo(j, k) > 1) k++;
    const Klo = k - 1;
    if (Klo < Khi) { rows.push({ j, note: 'K_lo<K_hi!' }); continue; }
    kLoGeKHi++;
    // birth: first k with a conditional, scanning from Khi (cover may fail at even Khi)
    let kBirth = -1;
    for (let kk = Khi; kk <= Khi + 3; kk++) { if (condMembers(j, kk).length > 0) { kBirth = kk; break; } }
    // death estimate and scan
    const kDeathEst = Math.ceil(PI * (4 * j * j + 13 * j + 8) / 4 + 3 / 4) + 20;
    let cMax = -1, sMax = -1, cMaxAt = -1, sMaxAt = -1;
    let lastAlive = -1;
    for (let kk = Khi; kk <= kDeathEst; kk++) {
      const mem = condMembers(j, kk);
      if (mem.length > 0) {
        lastAlive = kk;
        for (const r of mem) {
          const c = kk - r, s = r - j;
          if (r > kk / 2 && c > cMax) { cMax = c; cMaxAt = kk; }
          if (r <= kk / 2 && s > sMax) { sMax = s; sMaxAt = kk; }
        }
      }
    }
    // verify death: extend scan while alive beyond estimate
    let kk = kDeathEst;
    while (lastAlive >= kk) { kk++; const mem = condMembers(j, kk); if (mem.length > 0) lastAlive = kk; }
    const kDeath = lastAlive;
    const cForm = Math.ceil(Klo / 2) - 1, sForm = Math.floor(Klo / 2) - j;
    const cExceed = cMax > cForm, sExceed = sMax > sForm;
    if (cExceed) exceedC++;
    if (sExceed) exceedS++;
    // birth determination: Khi odd => kBirth==Khi; Khi even => kBirth==Khi iff cover holds, else Khi+1
    const wKhi = PI / (2 * Khi - 2);
    const coverHolds = tHi(j, Khi) < Math.cos(wKhi / 2);
    let expect;
    if (Khi % 2 === 1) expect = Khi;
    else expect = coverHolds ? Khi : Khi + 1;
    if (kBirth === expect) birthOK++; else birthDetFail.push(j);
    // bad-event diagnostics at k = Klo+1 (c-side near-miss)
    const u1 = PI / (4 * (Klo + 1) - 3);
    const step = tLo(j, Klo) - tLo(j, Klo + 1);
    const eta = tLo(j, Klo) - 1;
    const thr = 1 - Math.cos(7 * u1 / 4);
    const gap1 = (1 - tLo(j, Klo + 1)) - thr; // >0 => safe
    rows.push({
      j, Khi, Klo, kBirth, kDeath, cMax, cForm, sMax, sForm,
      cMaxAt, sMaxAt, cExceed, sExceed,
      cover: Khi % 2 === 1 ? 'odd' : (coverHolds ? 'even-ok' : 'even-FAIL'),
      step, eta, etaOverStep: step > 0 ? eta / step : -1, gap1
    });
  }
  const dt = Date.now() - t0;
  return { rows, exceedC, exceedS, birthOK, birthDetFail, kLoGeKHi, J, dt };
}

const J = parseInt(process.argv[2] || '200', 10);
const res = census(J);
// summary
let cExRows = res.rows.filter(r => r.cExceed);
let sExRows = res.rows.filter(r => r.sExceed);
console.log(`J=${res.J} K_lo>=K_hi: ${res.kLoGeKHi}/${res.J}`);
console.log(`c_max exceed (c_max > ceil(K_lo'/2)-1): ${res.exceedC}   s_max exceed: ${res.exceedS}`);
console.log(`birth determination matches (odd=>Khi, even&cover=>Khi, even&!cover=>Khi+1): ${res.birthOK}/${res.J}  fails: ${JSON.stringify(res.birthDetFail.slice(0, 20))}`);
// worst gap1 (near-miss margin for the c-side bad event at k=K_lo'+1)
const g1 = res.rows.filter(r => r.gap1 !== undefined).map(r => r.gap1).sort((a, b) => a - b);
console.log(`gap1 min (bad-event margin at k=K_lo'+1): ${g1.slice(0, 8).map(x => x.toExponential(3)).join(' ')}`);
// eta/step distribution extremes (near-miss of the T_lo=1 crossing)
const es = res.rows.filter(r => r.etaOverStep >= 0).map(r => r.etaOverStep).sort((a, b) => b - a);
console.log(`eta/step top8: ${es.slice(0, 8).map(x => x.toFixed(4)).join(' ')}`);
if (cExRows.length) {
  console.log('c-exceed witnesses:');
  for (const r of cExRows.slice(0, 30)) console.log(JSON.stringify(r));
}
if (sExRows.length) {
  console.log('s-exceed witnesses:');
  for (const r of sExRows.slice(0, 30)) console.log(JSON.stringify(r));
}
// cover failures at even K_hi
const cf = res.rows.filter(r => r.cover === 'even-FAIL');
console.log(`even K_hi cover FAIL count: ${cf.length}${cf.length ? ' -> ' + cf.map(r => r.j).join(',') : ''}`);
// first/last few rows for eyeball
for (const r of res.rows.slice(0, 6)) console.log(JSON.stringify(r));
