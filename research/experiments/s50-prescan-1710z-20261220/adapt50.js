'use strict';
// adapt50.js — prescan48.js -> prescan50.js (k=24 -> k=25) with occurrence-count asserts
// (same pattern as adapt48.js in the K2739 kit: every replacement asserts its
// occurrence count; header block rewritten wholesale; full diff reviewed.)
// NOTE (1716Z correction, pre-run): window denominators follow the K2685 QG rule
// ep- (cot(pi/(4k-4)), cot(pi/(4k-3))) / ep+ (cot(pi/(4k-5)), cot(pi/(4k-4))):
// k=25 -> ep- 96/97, ep+ 95/96 (the initial draft's 100/101, 99/100 was a
// transcription error, corrected before any computation; see claim 1710z).
const fs = require('fs');
let s = fs.readFileSync('prescan48.js', 'utf8');
const reps = [
  ["const K = 24;", "const K = 25;", 1],
  ["const NATOM = 2 * K + 1; // 49", "const NATOM = 2 * K + 1; // 51", 1],
  ["const n = 4 * K + 2; // 98", "const n = 4 * K + 2; // 102", 1],
  ["lo: cot(pi / 92), hi: cot(pi / 93),", "lo: cot(pi / 96), hi: cot(pi / 97),", 1],
  ["lo: cot(pi / 91), hi: cot(pi / 92),", "lo: cot(pi / 95), hi: cot(pi / 96),", 1],
  ["boxq0: { i: 1, j: 47, si: 1, sj: 1 },    // +g2+g48", "boxq0: { i: 1, j: 49, si: 1, sj: 1 },    // +g2+g50", 1],
  ["min: { i: 46, j: 42, si: 1, sj: -1 } },  // f48 - f44 (K2714 MIN-FAMILY ep-)", "min: { i: 48, j: 44, si: 1, sj: -1 } },  // f50 - f46 (K2714 MIN-FAMILY ep-)", 1],
  ["boxq0: { i: 46, j: 47, si: 1, sj: 1 },   // +f48+g48", "boxq0: { i: 48, j: 49, si: 1, sj: 1 },   // +f50+g50", 1],
  ["min: { i: 43, j: 47, si: 1, sj: -1 } },  // g44 - g48 (K2714 MIN-FAMILY ep+)", "min: { i: 45, j: 49, si: 1, sj: -1 } },  // g46 - g50 (K2714 MIN-FAMILY ep+)", 1],
  ["script: 'prescan48.js', k: K, s: 48,", "script: 'prescan50.js', k: K, s: 50,", 1],
  ["universeForms: NATOM * 4 + NATOM * (NATOM - 1) / 2 * 4, // 4900", "universeForms: NATOM * 4 + NATOM * (NATOM - 1) / 2 * 4, // 5100", 1],
  ["subsetsPerSpot: 67910864,", "subsetsPerSpot: 83291670,", 1],
  ["// atom indices for K=24: names = [f2,g2,f4,g4,...,f48,g48,1]", "// atom indices for K=25: names = [f2,g2,f4,g4,...,f50,g50,1]", 1],
  ["// g2 = idx 1, f36 = 34, g36 = 35, f38 = 36, g38 = 37, f40 = 38, g40 = 39, f42 = 40, g42 = 41, f44 = 42, g44 = 43, f46 = 44, g46 = 45, f48 = 46, g48 = 47, '1' = 48.", "// g2 = idx 1, f38 = 36, g38 = 37, f40 = 38, g40 = 39, f42 = 40, g42 = 41, f44 = 42, g44 = 43, f46 = 44, g46 = 45, f48 = 46, g48 = 47, f50 = 48, g50 = 49, '1' = 50.", 1],
  ["q0countEpMinus_4C_23_3_p2: 4 * 1771 + 2,           // 7086 = 4*C(23,3)+2", "q0countEpMinus_4C_24_3_p2: 4 * 2024 + 2,           // 8098 = 4*C(24,3)+2", 1],
  ["pred.q0countEpMinus_4C_23_3_p2", "pred.q0countEpMinus_4C_24_3_p2", 1],
  ["2 * K * K - 5,          // 963", "2 * K * K - 5,          // 1245", 1],
  ["minFamily: wname === 'epminus' ? '+f48-f44 (x4)' : '+g44-g48 (x4)',", "minFamily: wname === 'epminus' ? '+f50-f46 (x4)' : '+g46-g50 (x4)',", 1],
  ["famACore: ['+g6+f42', '+g40+f42'],", "famACore: ['+g6+f44', '+g42+f44'],", 1],
  ["boxq0: wname === 'epminus' ? '+g2+g48' : '+f48+g48',", "boxq0: wname === 'epminus' ? '+g2+g50' : '+f50+g50',", 1],
  ["cd.form === '+f46+1'", "cd.form === '+f48+1'", 1],
  ["cd.form === '+g46+1'", "cd.form === '+g48+1'", 1],
  // famE probe: regex f40$ UNCHANGED (famE = f40 = f_{2K-10} at K=25); comments updated
  ["? conditional.some(cd => /^\\+g\\d+\\+f40$/.test(cd.form)) : null, // famE (f40 = f_{2K-8} at K=24) ep+ comeback probe (4th consecutive hollow candidate, atlas: empty)", "? conditional.some(cd => /^\\+g\\d+\\+f40$/.test(cd.form)) : null, // famE (f40 = f_{2K-10} at K=25) ep+ comeback probe (atlas k=25: +g10+f40 39/41 — BREAKS the 4-window hollow)", 1],
  ["// atlas k=24: +g8+f40 28/42, +g38+f40 21/42", "// atlas k=25: +g12+f40 21/42, +g36+f40 14/42", 1],
  // famE2 probe: f38$ -> f42$ (f_{2K-8} at K=25); full-line replacements (order-safe)
  ["? conditional.some(cd => /^\\+g\\d+\\+f38$/.test(cd.form)) : null, // famE2 (f38 = f_{2K-10} at K=24) ep+ (atlas: empty)", "? conditional.some(cd => /^\\+g\\d+\\+f42$/.test(cd.form)) : null, // famE2 (f42 = f_{2K-8} at K=25) ep+ (atlas k=25: empty)", 1],
  ["? conditional.some(cd => /^\\+g\\d+\\+f38$/.test(cd.form)) : null, // famE2 ep- (atlas k=24: +g12+f38 27/42, +g34+f38 23/42)", "? conditional.some(cd => /^\\+g\\d+\\+f42$/.test(cd.form)) : null, // famE2 ep- (atlas k=25: +g40+f42 15/42, +g8+f42 25/42)", 1],
  // famE3 probe: f36$ -> f38$ (f_{2K-12} at K=25); AFTER the f38->f42 lines above (order-safe)
  ["famE3Watch: conditional.some(cd => /^\\+g\\d+\\+f36$/.test(cd.form)), // famE3 (f36 = f_{2K-12} at K=24): ep- 6-form expansion + ep+ 1 form (atlas)", "famE3Watch: conditional.some(cd => /^\\+g\\d+\\+f38$/.test(cd.form)), // famE3 (f38 = f_{2K-12} at K=25): ep- 3 forms + ep+ 2 forms (atlas)", 1],
  // famF dual member -f6+g38 -> -f6+g40 (g_{2K-10} at K=25)
  ["'-f6+g38'", "'-f6+g40'", 2],
  ["epPlusFamFDual38", "epPlusFamFDual40", 1],
  ["epMinusFamFDual38", "epMinusFamFDual40", 1],
  ["// dual-window -f6+g38 (g_{2K-10} at K=24; expected false — famF ep+ extinct since k=23)", "// dual-window -f6+g40 (g_{2K-10} at K=25; expected false — famF ep+ extinct since k=23)", 1],
  ["'+g4+f42'", "'+g4+f44'", 1],
  // probe comments -> k=25 atlas values
  ["// famD (+f_s+1, s=48) high-t (atlas k=24: 36/42)", "// famD (+f_s+1, s=50) high-t (atlas k=25: 36/42)", 1],
  ["// famC (+g_s+1) valley (atlas k=24: 22/35 NONMONO, 2nd consecutive)", "// famC (+g_s+1) valley (atlas k=25: 30/41 NONMONO, 3rd consecutive)", 1],
  ["// famF ep- (atlas k=24: -f6+g8 12/42)", "// famF ep- (atlas k=25: -f6+g8 5/42)", 1],
  ["// famA g4 ep+ (atlas k=24: +g4+f42 28/35, series f38->f40->f42)", "// famA g4 ep+ (atlas k=25: +g4+f44 27/41, series f38->f40->f42->f44)", 1],
  ["// famG ep- (atlas k=24: -f8+g12 11/42); ep+ 2nd consecutive hollow", "// famG (atlas k=25: ABSENT in both windows — first ep- famG absence candidate in the ladder)", 1],
  ["// famH (-f10+gX) ep- (atlas k=24: -f10+g18 26/42, -f10+g28 20/42)", "// famH (-f10+gX) ep- (atlas k=25: absent — k=24 ep- members were the last)", 1],
  ["// famH ep+ (atlas k=24: empty; k=23 -f10+g24 2/41 was the last ep+ member)", "// famH ep+ (atlas k=25: absent)", 1],
];
const fail = [];
for (const [oldS, newS, cnt] of reps) {
  const parts = s.split(oldS);
  if (parts.length !== cnt + 1) { fail.push("COUNT " + (parts.length - 1) + " != " + cnt + " for: " + JSON.stringify(oldS).slice(0, 80)); continue; }
  s = parts.join(newS);
}
if (fail.length) { console.error(fail.join("\n")); process.exit(1); }
// header comment block rewrite
const hdrStart = s.indexOf("// prescan48.js");
const hdrEnd = s.indexOf("const fs = require('fs');");
if (hdrStart !== "'use strict';\n".length || hdrEnd < 0) { console.error("header locate fail"); process.exit(1); }
const header = `// prescan50.js — s=50 (k=25) q0 rank prescan (fast lane s11, 1710z)
// Windows (K2685 QG pin, all even s [PROVED]):
//   ep-: t in (cot(pi/96), cot(pi/97)), box_q0 = +g2+g50
//   ep+: t in (cot(pi/95), cot(pi/96)), box_q0 = +f50+g50 = 2Im(z^50)
// At each rational spot (B<=20, reduced): full C(102,5)=83,291,670 subset
// enumeration (BigInt exact), classify achieved box5 values vs box_q0,
// identify values in the K2701 finite form universe (51 atoms, support<=2,
// coefficients {±1,±2}: 204 single-atom + 4896 pair = 5100 forms),
// aggregate always/conditional/never-below, verify the K2714 MIN-FAMILY
// (global min = exactly 4 subsets; ep- box = f50-f46 / ep+ box = g46-g50),
// and check the pre-registered k-ladder predictions (21st point):
//   (a) s48 session log next-resume (K2739, subset-enumeration lane);
//   (b) K2728 FAMDEBUT atlas k=25 row (atom-level classification lane,
//       preregistered 12:10Z, method fully independent). Core predictions:
//   achieved total 2k^2-5 = 1245; q0count(ep-) = 4*C(24,3)+2 = 8098;
//   q0count(ep+) = 2; MIN-FAMILY ep- = -f46+f50 / ep+ = +g46-g50 (x4);
//   always-below 21st point: ep- 693 / ep+ 686 (jump +60/+58 vs k=24
//   +53/+54 — second consecutive acceleration);
//   famD +f48+1 (ep-, 36/42); famC +g48+1 (ep+, 30/41 NONMONO valley,
//   3rd consecutive non-monotone);
//   famE (f40 = f_{2K-10} at K=25): ep- {+g12+f40 21/42, +g36+f40 14/42},
//     ep+ {+g10+f40 39/41} — COMEBACK after the 4-window hollow (k=20..24);
//   famE2 (f42 = f_{2K-8} at K=25): ep- {+g40+f42 15/42, +g8+f42 25/42},
//     ep+ empty;
//   famE3 (f38 = f_{2K-12} at K=25): ep- THREE forms {+g18+f38 22/42,
//     +g20+f38 4/42, +g30+f38 19/42} (shrunk from 6 at k=24), ep+ TWO forms
//     {+g16+f38 6/41, +g32+f38 10/41} (expanded from 1 at k=24);
//   famF (-f6+gX): ep- -f6+g8 5/42; ep+ empty (2nd consecutive);
//   famG (-f8+gX): ABSENT in both windows (atlas) — first ep- famG
//     absence candidate in the ladder;
//   famH (-f10+gX): ABSENT in both windows (atlas; k=24 ep- members
//     {-f10+g18, -f10+g28} were the last);
//   famA: g4 ep+ (+g4+f44 27/41, series f38->f40->f42->f44); g6 no-return;
//   single-atom law (K2736 RUNG-WITNESS, universal): ep- {+2g_2r r<=24,
//   +2f50}, ep+ {+2g_2r r<=23, +2f50, +2f48}, n=25, +2f50 always achieved.
// Execution modes (disclosed in kit README; identical to K2730/K2735/K2739 kits):
//   SPOTSLICE=a:b with SPOTJSONL=file (append-only per-spot JSONL),
//   MERGE=1 SPOTJSONL=f1[,f2...] (publication path), WINDOWS filter,
//   default in-window aggregation (compatibility, not used for output).
`;
s = s.slice(0, hdrStart) + header + s.slice(hdrEnd);
fs.writeFileSync('prescan50.js', s);
console.log("prescan50.js written: " + s.length + " chars");
