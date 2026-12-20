'use strict';
// adapt48.js — prescan42.js -> prescan48.js (k=22 -> k=24) with occurrence-count asserts
// (same pattern as the K2735 kit's adapt.js: every replacement asserts its
// occurrence count; header block rewritten wholesale; full diff reviewed.)
const fs = require('fs');
let s = fs.readFileSync('prescan42.js', 'utf8');
const reps = [
  ["const K = 22;", "const K = 24;", 1],
  ["const NATOM = 2 * K + 1; // 45", "const NATOM = 2 * K + 1; // 49", 1],
  ["const n = 4 * K + 2; // 90", "const n = 4 * K + 2; // 98", 1],
  ["lo: cot(pi / 84), hi: cot(pi / 85),", "lo: cot(pi / 92), hi: cot(pi / 93),", 1],
  ["lo: cot(pi / 83), hi: cot(pi / 84),", "lo: cot(pi / 91), hi: cot(pi / 92),", 1],
  ["boxq0: { i: 1, j: 43, si: 1, sj: 1 },    // +g2+g44", "boxq0: { i: 1, j: 47, si: 1, sj: 1 },    // +g2+g48", 1],
  ["min: { i: 42, j: 38, si: 1, sj: -1 } },  // f44 - f40 (K2714 MIN-FAMILY ep-)", "min: { i: 46, j: 42, si: 1, sj: -1 } },  // f48 - f44 (K2714 MIN-FAMILY ep-)", 1],
  ["boxq0: { i: 42, j: 43, si: 1, sj: 1 },   // +f44+g44", "boxq0: { i: 46, j: 47, si: 1, sj: 1 },   // +f48+g48", 1],
  ["min: { i: 39, j: 43, si: 1, sj: -1 } },  // g40 - g44 (K2714 MIN-FAMILY ep+)", "min: { i: 43, j: 47, si: 1, sj: -1 } },  // g44 - g48 (K2714 MIN-FAMILY ep+)", 1],
  ["script: 'prescan42.js', k: K, s: 42,", "script: 'prescan48.js', k: K, s: 48,", 1],
  ["universeForms: NATOM * 4 + NATOM * (NATOM - 1) / 2 * 4, // 4140", "universeForms: NATOM * 4 + NATOM * (NATOM - 1) / 2 * 4, // 4900", 1],
  ["subsetsPerSpot: 43949268,", "subsetsPerSpot: 67910864,", 1],
  ["// atom indices for K=22: names = [f2,g2,f4,g4,...,f44,g44,1]", "// atom indices for K=24: names = [f2,g2,f4,g4,...,f48,g48,1]", 1],
  ["// g2 = idx 1, f34 = 32, g34 = 33, f36 = 34, g36 = 35, f38 = 36, g38 = 37, f40 = 38, g40 = 39, f42 = 40, g42 = 41, f44 = 42, g44 = 43, '1' = 44.", "// g2 = idx 1, f36 = 34, g36 = 35, f38 = 36, g38 = 37, f40 = 38, g40 = 39, f42 = 40, g42 = 41, f44 = 42, g44 = 43, f46 = 44, g46 = 45, f48 = 46, g48 = 47, '1' = 48.", 1],
  ["q0countEpMinus_4C_21_3_p2: 4 * 1330 + 2,           // 5322 = 4*C(21,3)+2", "q0countEpMinus_4C_23_3_p2: 4 * 1771 + 2,           // 7086 = 4*C(23,3)+2", 1],
  ["pred.q0countEpMinus_4C_21_3_p2", "pred.q0countEpMinus_4C_23_3_p2", 1],
  ["minFamily: wname === 'epminus' ? '+f44-f40 (x4)' : '+g40-g44 (x4)',", "minFamily: wname === 'epminus' ? '+f48-f44 (x4)' : '+g44-g48 (x4)',", 1],
  ["famACore: ['+g6+f38', '+g36+f38'], // watch only: g6 promoted to always at k=20, no-return check", "famACore: ['+g6+f42', '+g40+f42'], // watch only: g6 promoted to always at k=20, no-return check", 1],
  ["boxq0: wname === 'epminus' ? '+g2+g44' : '+f44+g44',", "boxq0: wname === 'epminus' ? '+g2+g48' : '+f48+g48',", 1],
  ["cd.form === '+f42+1'", "cd.form === '+f46+1'", 1],
  ["cd.form === '+g42+1'", "cd.form === '+g46+1'", 1],
  // probe regexes — actual file text has single backslashes: /^\+g\d+\+fNN$/
  ["\\+g\\d+\\+f36$", "\\+g\\d+\\+f40$", 2],
  ["\\+g\\d+\\+f34$", "\\+g\\d+\\+f38$", 2],
  ["\\+g\\d+\\+f32$", "\\+g\\d+\\+f36$", 1],
  // famF dual member -f6+g34 -> -f6+g38 (g_{2K-10} at K=24)
  ["'-f6+g34'", "'-f6+g38'", 2],
  ["epPlusFamFDual34", "epPlusFamFDual38", 1],
  ["epMinusFamFDual34", "epMinusFamFDual38", 1],
  ["'+g4+f38'", "'+g4+f42'", 1],
  // probe comments -> k=24 atlas values
  ["// famD (+f_s+1, s=42) high-t", "// famD (+f_s+1, s=48) high-t (atlas k=24: 36/42)", 1],
  ["// famC (+g_s+1) low-t (atlas k=22: valley 27/42)", "// famC (+g_s+1) valley (atlas k=24: 22/35 NONMONO, 2nd consecutive)", 1],
  ["// famE (f36 = f_{2K-8} at K=22) ep+ comeback probe (k=20/21 hollow, atlas: still empty)", "// famE (f40 = f_{2K-8} at K=24) ep+ comeback probe (4th consecutive hollow candidate, atlas: empty)", 1],
  ["// atlas k=22: +g8+f36 27/35, +g34+f36 24/35", "// atlas k=24: +g8+f40 28/42, +g38+f40 21/42", 1],
  ["// famF ep- (atlas k=22: -f6+g8 17/35)", "// famF ep- (atlas k=24: -f6+g8 12/42)", 1],
  ["// dual-window -f6+g34 (atlas ep+ 9/42; -f6+g_{2K-10} 3rd consecutive valley candidate)", "// dual-window -f6+g38 (g_{2K-10} at K=24; expected false — famF ep+ extinct since k=23)", 1],
  ["// famA g4 ep+ (atlas k=22 29/42)", "// famA g4 ep+ (atlas k=24: +g4+f42 28/35, series f38->f40->f42)", 1],
  ["// famG return predicted at k=22 (atlas: -f8+g12, -f8+g30)", "// famG ep- (atlas k=24: -f8+g12 11/42); ep+ 2nd consecutive hollow", 1],
  ["// famE2 (f34 = f_{2K-10} at K=22) ep+ {+g20+f32, +g22+f32} (f32 rung = famE3 debut watch)", "// famE2 (f38 = f_{2K-10} at K=24) ep+ (atlas: empty)", 1],
  ["// famE2 ep- {+g12+f34, +g14+f34, +g30+f34}", "// famE2 ep- (atlas k=24: +g12+f38 27/42, +g34+f38 23/42)", 1],
  ["// famE3 (f32 = f_{2K-12} at K=22) debut watch (atlas: ep+ {+g20+f32, +g22+f32} candidates)", "// famE3 (f36 = f_{2K-12} at K=24): ep- 6-form expansion + ep+ 1 form (atlas)", 1],
];
const fail = [];
for (const [oldS, newS, cnt] of reps) {
  const parts = s.split(oldS);
  if (parts.length !== cnt + 1) { fail.push("COUNT " + (parts.length - 1) + " != " + cnt + " for: " + JSON.stringify(oldS).slice(0, 80)); continue; }
  s = parts.join(newS);
}
if (fail.length) { console.error(fail.join("\n")); process.exit(1); }
// new famH (-f10+gX) probes, inserted right after famGWatch line
const anchor = "      famGWatch: conditional.some(cd => /^-f8\\+g\\d+$/.test(cd.form)), // famG ep- (atlas k=24: -f8+g12 11/42); ep+ 2nd consecutive hollow\n";
if (s.split(anchor).length !== 2) { console.error("famH anchor fail"); process.exit(1); }
const famH = anchor +
  "      epMinusFamHf10: wname === 'epminus'\n" +
  "        ? conditional.some(cd => /^-f10\\+g\\d+$/.test(cd.form)) : null, // famH (-f10+gX) ep- (atlas k=24: -f10+g18 26/42, -f10+g28 20/42)\n" +
  "      epPlusFamHf10: wname === 'epplus'\n" +
  "        ? conditional.some(cd => /^-f10\\+g\\d+$/.test(cd.form)) : null, // famH ep+ (atlas k=24: empty; k=23 -f10+g24 2/41 was the last ep+ member)\n";
s = s.replace(anchor, famH);
// header comment block rewrite
const hdrStart = s.indexOf("// prescan42.js");
const hdrEnd = s.indexOf("const fs = require('fs');");
if (hdrStart !== "'use strict';\n".length || hdrEnd < 0) { console.error("header locate fail"); process.exit(1); }
const header = `// prescan48.js — s=48 (k=24) q0 rank prescan (fast lane s11, 1625z)
// Windows (K2685 QG pin, all even s [PROVED]):
//   ep-: t in (cot(pi/92), cot(pi/93)), box_q0 = +g2+g48
//   ep+: t in (cot(pi/91), cot(pi/92)), box_q0 = +f48+g48 = 2Im(z^48)
// At each rational spot (B<=20, reduced): full C(98,5)=67,910,864 subset
// enumeration (BigInt exact), classify achieved box5 values vs box_q0,
// identify values in the K2701 finite form universe (49 atoms, support<=2,
// coefficients {±1,±2}: 196 single-atom + 4704 pair = 4900 forms),
// aggregate always/conditional/never-below, verify the K2714 MIN-FAMILY
// (global min = exactly 4 subsets; ep- box = f48-f44 / ep+ box = g44-g48),
// and check the pre-registered k-ladder predictions (20th point):
//   (a) s42 session log next-resume (K2735, subset-enumeration lane);
//   (b) K2728 FAMDEBUT atlas k=24 row (atom-level classification lane,
//       preregistered 12:10Z, method fully independent). Core predictions:
//   achieved total 2k^2-5 = 1147; q0count(ep-) = 4*C(23,3)+2 = 7086;
//   q0count(ep+) = 2; MIN-FAMILY ep- = -f44+f48 / ep+ = +g44-g48 (x4);
//   always-below 20th point: ep- 633 / ep+ 628 (jump +53/+54 vs k=23
//   +50/+50 — first acceleration candidate);
//   famD +f46+1 (ep-, 36/42); famC +g46+1 (ep+, 22/35 NONMONO valley,
//   2nd consecutive non-monotone);
//   famE (f40 = f_{2K-8} at K=24): ep- {+g8+f40 28/42, +g38+f40 21/42},
//     ep+ empty (4th consecutive hollow);
//   famE2 (f38 = f_{2K-10} at K=24): ep- {+g12+f38 27/42, +g34+f38 23/42},
//     ep+ empty;
//   famE3 (f36 = f_{2K-12} at K=24): ep- SIX forms {+g18+f36 35/42,
//     +g20+f36 20/42, +g22+f36 12/42, +g24+f36 12/42, +g26+f36 18/42,
//     +g28+f36 35/42} (k=23 had 3 — big expansion), ep+ {+g16+f36 28/35}
//     (shrunk from 2 at k=23);
//   famF (-f6+gX): ep- -f6+g8 12/42; ep+ EMPTY (k=23 -f10+g24 was the
//     last ep+ member — famF/famH ep+ extinction candidate);
//   famG (-f8+gX): ep- -f8+g12 11/42; ep+ empty (2nd consecutive hollow);
//   famH (-f10+gX, new probe): ep- {-f10+g18 26/42, -f10+g28 20/42};
//   famA: g4 ep+ (+g4+f42 28/35, series f38->f40->f42); g6 no-return;
//   single-atom law (K2736 RUNG-WITNESS, universal): ep- {+2g_2r r<=23,
//   +2f48}, ep+ {+2g_2r r<=22, +2f48, +2f46}, n=24, +2f48 always achieved.
// Execution modes (disclosed in kit README; identical to K2730/K2735 kits):
//   SPOTSLICE=a:b with SPOTJSONL=file (append-only per-spot JSONL),
//   MERGE=1 SPOTJSONL=f1[,f2...] (publication path), WINDOWS filter,
//   default in-window aggregation (compatibility, not used for output).
`;
s = s.slice(0, hdrStart) + header + s.slice(hdrEnd);
fs.writeFileSync('prescan48.js', s);
console.log("prescan48.js written: " + s.length + " chars");
