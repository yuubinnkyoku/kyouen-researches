'use strict';
// adapt.js — prescan40.js -> prescan42.js (k=21 -> k=22) with occurrence-count asserts
const fs = require('fs');
let s = fs.readFileSync('prescan40.js', 'utf8');
const reps = [
  ["const K = 21;", "const K = 22;", 1],
  ["const NATOM = 2 * K + 1; // 43", "const NATOM = 2 * K + 1; // 45", 1],
  ["const n = 4 * K + 2; // 86", "const n = 4 * K + 2; // 90", 1],
  ["lo: cot(pi / 80), hi: cot(pi / 81),", "lo: cot(pi / 84), hi: cot(pi / 85),", 1],
  ["lo: cot(pi / 79), hi: cot(pi / 80),", "lo: cot(pi / 83), hi: cot(pi / 84),", 1],
  ["boxq0: { i: 1, j: 41, si: 1, sj: 1 },    // +g2+g42", "boxq0: { i: 1, j: 43, si: 1, sj: 1 },    // +g2+g44", 1],
  ["min: { i: 40, j: 36, si: 1, sj: -1 } },  // f42 - f38 (K2714 MIN-FAMILY ep-)", "min: { i: 42, j: 38, si: 1, sj: -1 } },  // f44 - f40 (K2714 MIN-FAMILY ep-)", 1],
  ["boxq0: { i: 40, j: 41, si: 1, sj: 1 },   // +f42+g42", "boxq0: { i: 42, j: 43, si: 1, sj: 1 },   // +f44+g44", 1],
  ["min: { i: 37, j: 41, si: 1, sj: -1 } },  // g38 - g42 (K2714 MIN-FAMILY ep+)", "min: { i: 39, j: 43, si: 1, sj: -1 } },  // g40 - g44 (K2714 MIN-FAMILY ep+)", 1],
  ["script: 'prescan40.js', k: K, s: 40,", "script: 'prescan42.js', k: K, s: 42,", 1],
  ["universeForms: NATOM * 4 + NATOM * (NATOM - 1) / 2 * 4, // 3784", "universeForms: NATOM * 4 + NATOM * (NATOM - 1) / 2 * 4, // 4140", 1],
  ["subsetsPerSpot: 34826302,", "subsetsPerSpot: 43949268,", 1],
  ["// atom indices for K=21: names = [f2,g2,f4,g4,...,f42,g42,1]", "// atom indices for K=22: names = [f2,g2,f4,g4,...,f44,g44,1]", 1],
  ["// g2 = idx 1, f32 = 30, g32 = 31, f34 = 32, g34 = 33, f36 = 34, g36 = 35, f38 = 36, g38 = 37, f40 = 38, g40 = 39, f42 = 40, g42 = 41, '1' = 42.", "// g2 = idx 1, f34 = 32, g34 = 33, f36 = 34, g36 = 35, f38 = 36, g38 = 37, f40 = 38, g40 = 39, f42 = 40, g42 = 41, f44 = 42, g44 = 43, '1' = 44.", 1],
  ["q0countEpMinus_4C_20_3_p2: 4 * 1140 + 2,           // 4562 = 4*C(20,3)+2", "q0countEpMinus_4C_21_3_p2: 4 * 1330 + 2,           // 5322 = 4*C(21,3)+2", 1],
  ["minFamily: wname === 'epminus' ? '+f42-f38 (x4)' : '+g38-g42 (x4)',", "minFamily: wname === 'epminus' ? '+f44-f40 (x4)' : '+g40-g44 (x4)',", 1],
  ["famACore: ['+g6+f36', '+g34+f36'], // watch only: g6 promoted to always at k=20, no-return check", "famACore: ['+g6+f38', '+g36+f38'], // watch only: g6 promoted to always at k=20, no-return check", 1],
  ["boxq0: wname === 'epminus' ? '+g2+g42' : '+f42+g42',", "boxq0: wname === 'epminus' ? '+g2+g44' : '+f44+g44',", 1],
  ["pred.q0countEpMinus_4C_20_3_p2", "pred.q0countEpMinus_4C_21_3_p2", 1],
  ["cd.form === '+f40+1'", "cd.form === '+f42+1'", 1],
  ["cd.form === '+g40+1'", "cd.form === '+g42+1'", 1],
  // probe regexes — actual file text has single backslashes: /^\+g\d+\+fNN$/
  ["\\+g\\d+\\+f34$", "\\+g\\d+\\+f36$", 2],
  ["\\+g\\d+\\+f32$", "\\+g\\d+\\+f34$", 2],
  ["\\+g\\d+\\+f30$", "\\+g\\d+\\+f32$", 1],
  // famF dual member -f6+g32 -> -f6+g34 (g_{2K-10} at K=22)
  ["'-f6+g32'", "'-f6+g34'", 2],
  ["epPlusFamFDual32", "epPlusFamFDual34", 1],
  ["epMinusFamFDual32", "epMinusFamFDual34", 1],
  ["// dual-window -f6+g32 (atlas ep+ 21/43; 3rd dual member)", "// dual-window -f6+g34 (atlas ep+ 9/42; -f6+g_{2K-10} 3rd consecutive valley candidate)", 1],
  ["// famF ep- (atlas: -f6+g8, -f6+g32)", "// famF ep- (atlas k=22: -f6+g8 17/35)", 1],
  ["'+g4+f36'", "'+g4+f38'", 1],
  // comments referencing K=21 rungs in probes
  ["// famE (f34 = f_{2K-8} at K=21) ep+ comeback probe (k=20 hollow, atlas: still empty)", "// famE (f36 = f_{2K-8} at K=22) ep+ comeback probe (k=20/21 hollow, atlas: still empty)", 1],
  ["// atlas: +g8+f34 36/41, +g32+f34 35/41", "// atlas k=22: +g8+f36 27/35, +g34+f36 24/35", 1],
  ["// famE2 (f32 = f_{2K-10} at K=21) ep+ {+g12+f32, +g28+f32}", "// famE2 (f34 = f_{2K-10} at K=22) ep+ {+g20+f32, +g22+f32} (f32 rung = famE3 debut watch)", 1],
  ["// famE2 ep- {+g14+f32, +g26+f32}", "// famE2 ep- {+g12+f34, +g14+f34, +g30+f34}", 1],
  ["// famE3 (f30 = f_{2K-12} at K=21) debut watch (atlas: no debut)", "// famE3 (f32 = f_{2K-12} at K=22) debut watch (atlas: ep+ {+g20+f32, +g22+f32} candidates)", 1],
  ["// famA g4 ep+ (atlas 31/43)", "// famA g4 ep+ (atlas k=22 29/42)", 1],
  ["// famG absence predicted at k=21 (atlas: return k=22)", "// famG return predicted at k=22 (atlas: -f8+g12, -f8+g30)", 1],
  ["// famD (+f_s+1, s=40) high-t", "// famD (+f_s+1, s=42) high-t", 1],
  ["// famC (+g_s+1) low-t", "// famC (+g_s+1) low-t (atlas k=22: valley 27/42)", 1],
];
const fail = [];
for (const [oldS, newS, cnt] of reps) {
  const parts = s.split(oldS);
  if (parts.length !== cnt + 1) { fail.push("COUNT " + (parts.length - 1) + " != " + cnt + " for: " + JSON.stringify(oldS).slice(0, 80)); continue; }
  s = parts.join(newS);
}
if (fail.length) { console.error(fail.join("\n")); process.exit(1); }
// header comment block rewrite
const hdrStart = s.indexOf("// prescan40.js");
const hdrEnd = s.indexOf("const fs = require('fs');");
if (hdrStart !== "'use strict';\n".length || hdrEnd < 0) { console.error("header locate fail"); process.exit(1); }
const header = `// prescan42.js — s=42 (k=22) q0 rank prescan (fast lane s11, 1355z)
// Windows (K2685 QG pin, all even s [PROVED]):
//   ep-: t in (cot(pi/84), cot(pi/85)), box_q0 = +g2+g44
//   ep+: t in (cot(pi/83), cot(pi/84)), box_q0 = +f44+g44 = 2Im(z^44)
// At each rational spot (B<=20, reduced): full C(90,5)=43,949,268 subset
// enumeration (BigInt exact), classify achieved box5 values vs box_q0,
// identify values in the K2701 finite form universe (45 atoms, support<=2,
// coefficients {±1,±2}: 180 single-atom + 3960 pair = 4140 forms),
// aggregate always/conditional/never-below, verify the K2714 MIN-FAMILY
// (global min = exactly 4 subsets; ep+ box = g40-g44 / ep- box = f44-f40),
// and check the pre-registered k-ladder predictions (18th point):
//   (a) s40 session log next-resume (K2730, subset-enumeration lane);
//   (b) K2728 FAMDEBUT atlas k=22 row (atom-level classification lane,
//       preregistered 12:10Z, method fully independent). Core predictions
//       (both sources agree):
//   achieved total 2k^2-5 = 963; q0count(ep-) = 4*C(21,3)+2 = 5322;
//   q0count(ep+) = 2; MIN-FAMILY ep- = -f40+f44 / ep+ = +g40-g44 (x4);
//   famD +f42+1 (ep-, high-t, 29/35); famC +g42+1 (ep+, valley 27/42);
//   famE (f36 = f_{2K-8} at K=22): ep- {+g8+f36 27/35, +g34+f36 24/35},
//     ep+ empty (3rd consecutive hollow, atlas);
//   famE2 (f34 = f_{2K-10} at K=22): ep- {+g12+f34 33/35, +g14+f34 1/35,
//     +g30+f34 32/35};
//   famE3 (f32 = f_{2K-12} at K=22) debut watch: ep+ {+g20+f32 29/42,
//     +g22+f32 30/42} are the first f_{2K-12} conditional candidates;
//   famF (-f6+gX): ep- -f6+g8 17/35; -f6+g34 (ep+ 9/42 valley,
//     -f6+g_{2K-10} 3rd consecutive valley candidate);
//   famG (-f8+gX): RETURN at k=22 (atlas): ep- {-f8+g12 32/35,
//     -f8+g30 30/35}, ep+ -f8+g30 35/42 (valley);
//   famA: g4 ep+ (+g4+f38 29/42); g6 conditional no-return;
//   always-below 18th point: ep- 530 / ep+ 524 (jump +49/+49 — k=21 was
//   +50/+50; equal-jump continuation?);
//   rank shape: ep+ valley/hump evolution; ep- simultaneous cross jumps.
// Execution modes (disclosed in kit README; identical to K2730 kit):
//   SPOTSLICE=a:b with SPOTJSONL=file (append-only per-spot JSONL),
//   MERGE=1 SPOTJSONL=f1[,f2...] (publication path), WINDOWS filter,
//   default in-window aggregation (compatibility, not used for output).
`;
s = s.slice(0, hdrStart) + header + s.slice(hdrEnd);
fs.writeFileSync('prescan42.js', s);
console.log('prescan42.js written, length', s.length);
