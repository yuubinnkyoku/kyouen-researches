// analyze_333_delta.js: Lemma DELTA analysis for the (3,3,3) family.
// Lemma DELTA (paper): comp_c(m+1) - comp_c(m) = sum_{s=2..m} B_c(s), where
// B_c(s) = sum over canonical span-s classes of perU_c. Proof: comp_c(m) =
// sum over concrete classes C in [0,m) of comp_c(C); the classes of [0,m+1)
// not contained in [0,m) are exactly those with max coordinate m; a span-s
// class sits at translation m-s there, and comp is translation-invariant. QED.
// Consequences used here:
//  (1) counter-internal check: comp3(m+1)-comp3(m) == sum_{s<=m} B3(s)  (m=4..12)
//  (2) walk-derived per-span values: B_c(34),B_c(35),B_c(36) from the
//      published walk perProfile (3,3,3) comp arrays at m=33..37.
//  (3) partial reconstruction of walk comp3(33..37) from measured B(s<=12)
//      and the residual carried by s>=13.
'use strict';

// measured B_c(s), s=2..12, from counter333_perspan.js m=13 run (map-based,
// cross-validated against m=12 run for s<=11 and against counter333_stream.js)
const B13 = {
  2: [0, 8, 20, 6], 3: [400, 736, 782, 84], 4: [2444, 3658, 3558, 558],
  5: [2676, 6512, 8866, 1824], 6: [5210, 12108, 18262, 4614],
  7: [5090, 17760, 34750, 10116], 8: [15270, 43076, 68414, 18762],
  9: [24952, 66876, 113938, 33432], 10: [17180, 64832, 146034, 53046],
  11: [23894, 90876, 214178, 84168], 12: [20532, 86804, 259822, 121290]
};
// counter comp totals m=4..13 (published counter333_calculus runs)
const CTR = { 4: 96, 5: 744, 6: 3216, 7: 10302, 8: 27504, 9: 63468, 10: 132864, 11: 255306, 12: 461916, 13: 789816 };
// walk perProfile (3,3,3) comp arrays, m=33..37 (published q4_delta3_fast64 logs)
const WALK = {
  33: [21620234, 104470642, 421982222, 317380956],
  34: [24378916, 119447712, 495102336, 382554864],
  35: [27354400, 135908266, 577600492, 458443014],
  36: [30657832, 154185592, 671037654, 546568476],
  37: [34194718, 174103214, 775689598, 648288360]
};
// kc2 B_comp3(s) for (2,3,3), s=2..46 (published closed-form enumeration)
const B233 = { 2: 72, 3: 504, 4: 1164, 5: 3060, 6: 5160, 7: 9984, 8: 13932, 9: 23196, 10: 29760, 11: 44604, 12: 54744, 13: 76452, 14: 90468, 15: 121020, 16: 139500, 17: 179568, 18: 203940, 19: 254988, 20: 285084, 21: 349200, 22: 385788, 23: 463536, 24: 508152, 25: 600816, 26: 653184, 27: 763320, 28: 824028, 29: 951732, 30: 1022784, 31: 1169520, 32: 1250172, 33: 1418604, 34: 1509624, 35: 1699740, 36: 1803240, 37: 2016324, 38: 2131452, 39: 2370636, 40: 2497980, 41: 2762784, 42: 2904924, 43: 3196812, 44: 3352428, 45: 3674640, 46: 3844500 };
// walk (2,3,3) comp3, m=33..37
const W233 = { 33: 23816052, 34: 27782064, 35: 32251284, 36: 37287084, 37: 42923964 };

const out = [];
const log = s => out.push(s);

// (0) B(12) delta-identity prediction check (counter-internal)
let pref = 0;
for (let s = 2; s <= 11; s++) pref += B13[s][3];
const pred12 = CTR[13] - CTR[12] - pref;
log('B3(12) delta-predicted=' + pred12 + ' measured=' + B13[12][3] + ' match=' + (pred12 === B13[12][3]));

// (1) counter-internal delta identity, m=4..12
let allOk = true;
for (let m = 4; m <= 12; m++) {
  // need B(s) for s<=m; only have s<=12, so m<=12
  let sumB = 0;
  for (let s = 2; s <= m; s++) sumB += B13[s][3];
  const d = CTR[m + 1] - CTR[m];
  if (d !== sumB) { allOk = false; log('DELTA FAIL m=' + m + ' d=' + d + ' sumB=' + sumB); }
}
log('counter-internal delta identity m=4..12: ' + (allOk ? 'ALL PASS' : 'FAIL'));

// (2) walk-derived B_c(34..36), all four channels
const chans = ['comp0', 'comp1', 'comp2', 'comp3'];
for (let c = 0; c < 4; c++) {
  const D = [];
  for (let m = 33; m <= 36; m++) D.push(WALK[m + 1][c] - WALK[m][c]); // Delta(m) = sum_{s<=m}B
  log(chans[c] + ': Delta(33..36)=' + JSON.stringify(D));
  const b34 = D[1] - D[0], b35 = D[2] - D[1], b36 = D[3] - D[2];
  log(chans[c] + ': B(34)=' + b34 + ' B(35)=' + b35 + ' B(36)=' + b36);
}

// (2b) 233 cross-engine: Delta walk(2,3,3)(m) == sum_{s<=m} B233(s)/3
let ok233 = true;
for (let m = 33; m <= 36; m++) {
  let sumB = 0;
  for (let s = 2; s <= m; s++) sumB += B233[s];
  if (sumB % 3 !== 0) { ok233 = false; log('233 sumB not divisible by 3 at m=' + m); }
  const d = W233[m + 1] - W233[m];
  if (d !== sumB / 3) { ok233 = false; log('233 DELTA FAIL m=' + m + ' d=' + d + ' sumB/3=' + (sumB / 3)); }
}
log('233 cross-engine delta identity m=33..36 (kc2 B_comp3 vs walk): ' + (ok233 ? 'ALL PASS' : 'FAIL'));

// (3) partial reconstruction of walk comp3(33..37) from B(s<=12)
for (const m of [33, 34, 35, 36, 37]) {
  let part = 0;
  for (let s = 2; s <= 12; s++) part += (m - s) * B13[s][3];
  const tot = WALK[m][3];
  log('m=' + m + ' comp3=' + tot + ' partial(s<=12)=' + part + ' residual(s>=13)=' + (tot - part) + ' frac=' + (part / tot).toFixed(6));
}

// (4) growth structure: B3_off(s) = B3(s) - 6(s-1) (diagonal = 6(s-1) measured)
log('B3_off(s) s=2..12: ' + JSON.stringify(Array.from({ length: 11 }, (_, i) => B13[i + 2][3] - 6 * (i + 1))));
const walkB3 = { 34: 382554864 - 317380956 - (458443014 - 382554864), 35: 0, 36: 0 };
// recompute cleanly
const D3 = [];
for (let m = 33; m <= 36; m++) D3.push(WALK[m + 1][3] - WALK[m][3]);
const B34 = D3[1] - D3[0], B35 = D3[2] - D3[1], B36 = D3[3] - D3[2];
log('B3_off(34)=' + (B34 - 6 * 33) + ' B3_off(35)=' + (B35 - 6 * 34) + ' B3_off(36)=' + (B36 - 6 * 35));
log('B3(s)/s^4: s=12: ' + (B13[12][3] / 20736).toFixed(4) + ' s=34: ' + (B34 / 1336336).toFixed(4) + ' s=35: ' + (B35 / 1500625).toFixed(4) + ' s=36: ' + (B36 / 1679616).toFixed(4));
// comp3(m)/m^6 drift
for (const m of [13, 33, 34, 35, 36, 37]) {
  const v = m === 13 ? CTR[13] : WALK[m][3];
  log('comp3(' + m + ')/m^6 = ' + (v / Math.pow(m, 6)).toFixed(6));
}
console.log(out.join('\n'));
