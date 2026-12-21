// Independent verification of the E1/E2 closed forms against the deterministic
// component table (quad_classify_24m.js comp mode, m=1..40), and the full
// Q(2,4,m) = A + A' + B + C + E1 + E2 reconstruction.
//
// E1(m) = 14 m^2 - 6 m + 4*sum_{t>=1}(m-3t)^+ + 24(m-2)^+ + 40(m-3)^+ + 8(m-6)^+
//   [universal theorem: 13 V4-orbits of general-position 2+2 patterns; each P4
//    factors over Q into (solution conic)*(positive-definite quadratic + const),
//    the latter with no real zeros; solution sets are lines + isolated points]
// E2(m) = 2 [ m^2 - m + sum_{p in Off}(m - span(p))^+ ]
//   [Off = off-line census of the cubic D=0, complete to span 30000 (192 points);
//    exact for m <= 30001. Off is INFINITE (Pell-10 family, proven separately).]
const pos = (x) => Math.max(0, x);
const E1 = (m) => { let s = 0; for (let t = 1; 3 * t < m; t++) s += m - 3 * t; return 14 * m * m - 6 * m + 4 * s + 24 * pos(m - 2) + 40 * pos(m - 3) + 8 * pos(m - 6); };

// off-line census spans (from e2_census_big.js 30000, 192 points): [span, count]
const OFF = [[2,4],[3,8],[8,4],[14,4],[19,4],[54,4],[62,8],[68,16],[111,4],[302,4],[437,4],[530,4],[691,4],[721,4],[818,4],[834,4],[1658,4],[1864,4],[2052,4],[2354,8],[2582,16],[2835,4],[3684,4],[9343,4],[10920,4],[11143,4],[11346,4],[11468,4],[12228,4],[12248,4],[13439,4],[17354,4],[18440,4],[19614,4],[20126,4],[21124,4],[23268,4],[27379,4],[28254,4]];
const E2 = (m) => { let s = m * m - m; for (const [sp, c] of OFF) s += c * pos(m - sp); return 2 * s; };

// comp table (m, A, Ap, B, C, E1, E2, Q) from quad_classify_24m.js comp mode
const COMP = `1, 0, 2, 0, 0, 8, 0, 10
2, 0, 4, 28, 0, 44, 4, 80
3, 0, 6, 84, 52, 132, 20, 294
4, 8, 12, 224, 216, 292, 56, 808
5, 40, 18, 448, 428, 480, 96, 1510
6, 120, 24, 812, 680, 696, 140, 2472
7, 280, 34, 1316, 988, 952, 188, 3758
8, 560, 44, 2016, 1376, 1236, 240, 5472
9, 1008, 54, 2912, 1828, 1548, 304, 7654
10, 1680, 68, 4060, 2376, 1892, 372, 10448
11, 2640, 82, 5460, 2948, 2264, 444, 13838
12, 3960, 96, 7168, 3608, 2664, 520, 18016
13, 5720, 114, 9184, 4300, 3096, 600, 23014
14, 8008, 132, 11564, 5096, 3556, 684, 29040
15, 10920, 150, 14308, 5948, 4044, 780, 36150
16, 14560, 172, 17472, 6848, 4564, 880, 44496
17, 19040, 194, 21056, 7796, 5112, 984, 54182
18, 24480, 216, 25116, 8808, 5688, 1092, 65400
19, 31008, 242, 29652, 9892, 6296, 1204, 78294
20, 38760, 268, 34720, 11040, 6932, 1328, 93048
21, 47880, 294, 40320, 12204, 7596, 1456, 109750
22, 58520, 324, 46508, 13496, 8292, 1588, 128728
23, 70840, 354, 53284, 14804, 9016, 1724, 150022
24, 85008, 384, 60704, 16192, 9768, 1864, 173920
25, 101200, 418, 68768, 17660, 10552, 2008, 200606
26, 119600, 452, 77532, 19184, 11364, 2156, 230288
27, 140400, 486, 86996, 20772, 12204, 2308, 263166
28, 163800, 524, 97216, 22384, 13076, 2464, 299464
29, 190008, 562, 108192, 24028, 13976, 2624, 339390
30, 219240, 600, 119980, 25792, 14904, 2788, 383304
31, 251720, 642, 132580, 27604, 15864, 2956, 431366
32, 287680, 684, 146048, 29520, 16852, 3128, 483912
33, 327360, 726, 160384, 31508, 17868, 3304, 541150
34, 371008, 772, 175644, 33528, 18916, 3484, 603352
35, 418880, 818, 191828, 35628, 19992, 3668, 670814
36, 471240, 864, 208992, 37792, 21096, 3856, 743840
37, 528360, 914, 227136, 40012, 22232, 4048, 822702
38, 590520, 964, 246316, 42288, 23396, 4244, 907728
39, 658008, 1014, 266532, 44588, 24588, 4444, 999174
40, 731120, 1068, 287840, 46960, 25812, 4648, 1097448`;

let ok = true;
console.log('# E1/E2 closed-form vs comp table, m=1..40:');
for (const line of COMP.trim().split('\n')) {
  const [m, A, Ap, B, C, e1c, e2c, Q] = line.split(',').map(Number);
  const e1f = E1(m), e2f = E2(m);
  const okm = e1f === e1c && e2f === e2c;
  if (!okm) { ok = false; console.log(`  MISMATCH m=${m}: E1 ${e1f} vs ${e1c}, E2 ${e2f} vs ${e2c}`); }
}
console.log(`# ${ok ? 'ALL_MATCH m=1..40 (E1 and E2 closed forms)' : 'FAILED'}`);

// spot values
console.log(`# spot: E1(40)=${E1(40)} (expect 25812), E2(40)=${E2(40)} (expect 4648), E1(1)=${E1(1)}, E2(2)=${E2(2)}`);

// Q reconstruction check: A+Ap+B+C+E1+E2 = Q
let okQ = true;
for (const line of COMP.trim().split('\n')) {
  const [m, A, Ap, B, C, e1c, e2c, Q] = line.split(',').map(Number);
  if (A + Ap + B + C + e1c + e2c !== Q) { okQ = false; console.log(`  Q MISMATCH m=${m}`); }
}
console.log(`# Q = A+A'+B+C+E1+E2 reconstruction: ${okQ ? 'ALL_MATCH m=1..40' : 'FAILED'}`);
const row4 = COMP.trim().split('\n').map(l => l.split(',').map(Number)).find(r => r[0] === 4);
console.log(`# Q(2,4,4) = ${row4[1] + row4[2] + row4[3] + row4[4] + row4[5] + row4[6]} (comp table ${row4[7]}, census value 808)`);
