'use strict';
// adapt52.js — prescan50.js -> prescan52.js (k=25 -> k=26) with occurrence-count
// asserts (same pattern as adapt50.js in the K2740 kit: every replacement asserts
// its occurrence count; header block rewritten wholesale; full diff reviewed).
// Window denominators follow the K2685 QG rule
// ep- (cot(pi/(4k-4)), cot(pi/(4k-3))) / ep+ (cot(pi/(4k-5)), cot(pi/(4k-4))):
// k=26 -> ep- 100/101, ep+ 99/100 (matches the 1815z claim and atlas k=26 row).
// NOTE (min-index correction, 0048Z, post first pipeline): the first
// generation used min ep- {i:50, j:47} and ep+ {i:48, j:51}, but atom index
// 47 is g48 (not f48) and 48 is f50 (not g48) — names are
// [f2,g2,...,f48,g48,f50,g50,f52,g52,'1'] so f48 = 46, g48 = 47, f52 = 50.
// The full enumeration (minVal/minCount/minFormNames from the value->form
// map) was correct and matched the atlas, but the minEqFormula guard
// (K2714 closed-form cross-check) compared against f52-g48 / f50-g52 and
// failed, and the xcheck lane flagged it (minEqFormula: false at all spots).
// Corrected to {i:50, j:46} / {i:47, j:51} BEFORE publication; the entire
// pipeline was re-run from the fixed prescan52.js (JSONLs deterministic —
// only the minEqFormula field flips false->true). No published output used
// the buggy indices. A second env reset at 0103Z destroyed the working
// directory again; this adapt52.js was rebuilt from context and prescan52.js
// re-generated — output verified byte-identical (sha256 115976a3…) to the
// pre-reset generation.
// Family labels follow the K2719 regular definition F_j = +g_{2r}+f_{2K-4-2j}:
// famE = f_{2K-8} = f44, famE2 = f_{2K-10} = f42, famE3 = f_{2K-12} = f40.
// Replacement order is significant: the f42->f44 (famE2->famE) full-line
// replacements run BEFORE the f40->f42 (famE->famE2) ones, then f38->f40
// (famE3), so no created string is re-replaced.
const fs = require('fs');
let s = fs.readFileSync('prescan50.js', 'utf8');
const reps = [
  ["const K = 25;", "const K = 26;", 1],
  ["const NATOM = 2 * K + 1; // 51", "const NATOM = 2 * K + 1; // 53", 1],
  ["const n = 4 * K + 2; // 102", "const n = 4 * K + 2; // 106", 1],
  ["lo: cot(pi / 96), hi: cot(pi / 97),", "lo: cot(pi / 100), hi: cot(pi / 101),", 1],
  ["lo: cot(pi / 95), hi: cot(pi / 96),", "lo: cot(pi / 99), hi: cot(pi / 100),", 1],
  ["boxq0: { i: 1, j: 49, si: 1, sj: 1 },    // +g2+g50", "boxq0: { i: 1, j: 51, si: 1, sj: 1 },    // +g2+g52", 1],
  ["min: { i: 48, j: 44, si: 1, sj: -1 } },  // f50 - f46 (K2714 MIN-FAMILY ep-)", "min: { i: 50, j: 46, si: 1, sj: -1 } },  // f52 - f48 (K2714 MIN-FAMILY ep-)", 1],
  ["boxq0: { i: 48, j: 49, si: 1, sj: 1 },   // +f50+g50", "boxq0: { i: 50, j: 51, si: 1, sj: 1 },   // +f52+g52", 1],
  ["min: { i: 45, j: 49, si: 1, sj: -1 } },  // g46 - g50 (K2714 MIN-FAMILY ep+)", "min: { i: 47, j: 51, si: 1, sj: -1 } },  // g48 - g52 (K2714 MIN-FAMILY ep+)", 1],
  ["script: 'prescan50.js', k: K, s: 50,", "script: 'prescan52.js', k: K, s: 52,", 1],
  ["universeForms: NATOM * 4 + NATOM * (NATOM - 1) / 2 * 4, // 5100", "universeForms: NATOM * 4 + NATOM * (NATOM - 1) / 2 * 4, // 5724", 1],
  ["subsetsPerSpot: 83291670,", "subsetsPerSpot: 101340876,", 1],
  ["// atom indices for K=25: names = [f2,g2,f4,g4,...,f50,g50,1]", "// atom indices for K=26: names = [f2,g2,f4,g4,...,f52,g52,1]", 1],
  ["// g2 = idx 1, f38 = 36, g38 = 37, f40 = 38, g40 = 39, f42 = 40, g42 = 41, f44 = 42, g44 = 43, f46 = 44, g46 = 45, f48 = 46, g48 = 47, f50 = 48, g50 = 49, '1' = 50.", "// g2 = idx 1, f40 = 38, g40 = 39, f42 = 40, g42 = 41, f44 = 42, g44 = 43, f46 = 44, g46 = 45, f48 = 46, g48 = 47, f50 = 48, g50 = 49, f52 = 50, g52 = 51, '1' = 52.", 1],
  ["q0countEpMinus_4C_24_3_p2: 4 * 2024 + 2,           // 8098 = 4*C(24,3)+2", "q0countEpMinus_4C_25_3_p2: 4 * 2300 + 2,           // 9202 = 4*C(25,3)+2", 1],
  ["pred.q0countEpMinus_4C_24_3_p2", "pred.q0countEpMinus_4C_25_3_p2", 1],
  ["2 * K * K - 5,          // 1245", "2 * K * K - 5,          // 1347", 1],
  ["minFamily: wname === 'epminus' ? '+f50-f46 (x4)' : '+g46-g50 (x4)',", "minFamily: wname === 'epminus' ? '+f52-f48 (x4)' : '+g48-g52 (x4)',", 1],
  ["famACore: ['+g6+f44', '+g42+f44'],", "famACore: ['+g6+f46', '+g44+f46'],", 1],
  ["boxq0: wname === 'epminus' ? '+g2+g50' : '+f50+g50',", "boxq0: wname === 'epminus' ? '+g2+g52' : '+f52+g52',", 1],
  ["cd.form === '+f48+1'", "cd.form === '+f50+1'", 1],
  ["cd.form === '+g48+1'", "cd.form === '+g50+1'", 1],
  // (a) famE2 -> famE shift FIRST (f42$ -> f44$), before f40$ -> f42$ lines exist
  ["? conditional.some(cd => /^\\+g\\d+\\+f42$/.test(cd.form)) : null, // famE2 (f42 = f_{2K-8} at K=25) ep+ (atlas k=25: empty)", "? conditional.some(cd => /^\\+g\\d+\\+f44$/.test(cd.form)) : null, // famE (f44 = f_{2K-8} at K=26) ep+ (atlas k=26: empty)", 1],
  ["? conditional.some(cd => /^\\+g\\d+\\+f42$/.test(cd.form)) : null, // famE2 ep- (atlas k=25: +g40+f42 15/42, +g8+f42 25/42)", "? conditional.some(cd => /^\\+g\\d+\\+f44$/.test(cd.form)) : null, // famE ep- (atlas k=26: +g8+f44 17/39, +g42+f44 16/39)", 1],
  ["epPlusFamE2Nonempty", "epPlusFamENonempty44", 1],
  ["epMinusFamE2Nonempty", "epMinusFamENonempty44", 1],
  // (b) famE -> famE2 shift (f40$ -> f42$)
  ["? conditional.some(cd => /^\\+g\\d+\\+f40$/.test(cd.form)) : null, // famE (f40 = f_{2K-10} at K=25) ep+ comeback probe (atlas k=25: +g10+f40 39/41 — BREAKS the 4-window hollow)", "? conditional.some(cd => /^\\+g\\d+\\+f42$/.test(cd.form)) : null, // famE2 (f42 = f_{2K-10} at K=26) ep+ (atlas k=26: +g10+f42 33/41 — 2nd consecutive)", 1],
  ["? conditional.some(cd => /^\\+g\\d+\\+f40$/.test(cd.form)) : null, // atlas k=25: +g12+f40 21/42, +g36+f40 14/42", "? conditional.some(cd => /^\\+g\\d+\\+f42$/.test(cd.form)) : null, // atlas k=26: +g12+f42 16/39, +g38+f42 7/39", 1],
  ["epPlusFamENonempty: wname === 'epplus'", "epPlusFamE2Nonempty42: wname === 'epplus'", 1],
  ["epMinusFamENonempty: wname === 'epminus'", "epMinusFamE2Nonempty42: wname === 'epminus'", 1],
  // (c) famE3 shift (f38$ -> f40$)
  ["famE3Watch: conditional.some(cd => /^\\+g\\d+\\+f38$/.test(cd.form)), // famE3 (f38 = f_{2K-12} at K=25): ep- 3 forms + ep+ 2 forms (atlas)", "famE3Watch: conditional.some(cd => /^\\+g\\d+\\+f40$/.test(cd.form)), // famE3 (f40 = f_{2K-12} at K=26): ep- 4 forms + ep+ 0 (atlas)", 1],
  // famF dual member -f6+g40 -> -f6+g42 (g_{2K-10} at K=26)
  ["'-f6+g40'", "'-f6+g42'", 2],
  ["epPlusFamFDual40", "epPlusFamFDual42", 1],
  ["epMinusFamFDual40", "epMinusFamFDual42", 1],
  ["// dual-window -f6+g40 (g_{2K-10} at K=25; expected false — famF ep+ extinct since k=23)", "// dual-window -f6+g42 (g_{2K-10} at K=26; expected false — famF ep+ extinct since k=23)", 1],
  ["'+g4+f44'", "'+g4+f46'", 1],
  // probe comments -> k=26 atlas values
  ["// famD (+f_s+1, s=50) high-t (atlas k=25: 36/42)", "// famD (+f_s+1, s=52) high-t (atlas k=26: 33/39)", 1],
  ["// famC (+g_s+1) valley (atlas k=25: 30/41 NONMONO, 3rd consecutive)", "// famC (+g_s+1) valley (atlas k=26: 30/41 NONMONO, 4th consecutive)", 1],
  ["// famF ep- (atlas k=25: -f6+g8 5/42)", "// famF ep- (atlas k=26: ABSENT — first famF ep- absence candidate in the ladder)", 1],
  ["// famA g4 ep+ (atlas k=25: +g4+f44 27/41, series f38->f40->f42->f44)", "// famA g4 ep+ (atlas k=26: +g4+f46 25/41, series f38->f40->f42->f44->f46)", 1],
  ["// famG (atlas k=25: ABSENT in both windows — first ep- famG absence candidate in the ladder)", "// famG (atlas k=26: ABSENT in both windows — 2nd consecutive ep- famG absence)", 1],
  ["// famH (-f10+gX) ep- (atlas k=25: absent — k=24 ep- members were the last)", "// famH (-f10+gX) ep- (atlas k=26: COMEBACK {-f10+g16 27/39, -f10+g34 17/39})", 1],
  ["// famH ep+ (atlas k=25: absent)", "// famH ep+ (atlas k=26: COMEBACK -f10+g34 13/41 NONMONO)", 1],
];
const fail = [];
for (const [oldS, newS, cnt] of reps) {
  const parts = s.split(oldS);
  if (parts.length !== cnt + 1) { fail.push("COUNT " + (parts.length - 1) + " != " + cnt + " for: " + JSON.stringify(oldS).slice(0, 90)); continue; }
  s = parts.join(newS);
}
if (fail.length) { console.error(fail.join("\n")); process.exit(1); }
// header comment block rewrite
const hdrStart = s.indexOf("// prescan50.js");
const hdrEnd = s.indexOf("const fs = require('fs');");
if (hdrStart !== "'use strict';\n".length || hdrEnd < 0) { console.error("header locate fail"); process.exit(1); }
const header = `// prescan52.js — s=52 (k=26) q0 rank prescan (fast lane s11, 0010z resume of the 1815z claim)
// Windows (K2685 QG pin, all even s [PROVED]):
//   ep-: t in (cot(pi/100), cot(pi/101)), box_q0 = +g2+g52
//   ep+: t in (cot(pi/99), cot(pi/100)), box_q0 = +f52+g52 = 2Im(z^52)
// At each rational spot (B<=20, reduced): full C(106,5)=101,340,876 subset
// enumeration (BigInt exact), classify achieved box5 values vs box_q0,
// identify values in the K2701 finite form universe (53 atoms, support<=2,
// coefficients {±1,±2}: 212 single-atom + 5512 pair = 5724 forms),
// aggregate always/conditional/never-below, verify the K2714 MIN-FAMILY
// (global min = exactly 4 subsets; ep- box = f52-f48 / ep+ box = g48-g52),
// and check the pre-registered k-ladder predictions (22nd point):
//   (a) 1815z claim 8342627c (subset-enumeration lane; predictions unchanged
//       by the 0010z takeover — kit was never published before this session);
//   (b) K2728 FAMDEBUT atlas k=26 row (atom-level classification lane,
//       preregistered 12:10Z, method fully independent). Core predictions:
//   achieved total 2k^2-5 = 1347; q0count(ep-) = 4*C(25,3)+2 = 9202;
//   q0count(ep+) = 2; MIN-FAMILY ep- = -f48+f52 / ep+ = +g48-g52 (x4);
//   always-below 22nd point: ep- 752 / ep+ 747 (jump +59/+61 vs k=25
//   +60/+58 — first deceleration-vs-acceleration divergence candidate);
//   famD +f50+1 (ep-, 33/39); famC +g50+1 (ep+, 30/41 NONMONO valley,
//   4th consecutive non-monotone);
//   famE (f44 = f_{2K-8} at K=26): ep- {+g8+f44 17/39, +g42+f44 16/39},
//     ep+ empty;
//   famE2 (f42 = f_{2K-10} at K=26): ep- {+g12+f42 16/39, +g38+f42 7/39},
//     ep+ {+g10+f42 33/41} — 2nd consecutive;
//   famE3 (f40 = f_{2K-12} at K=26): ep- FOUR forms {+g16+f40 33/39,
//     +g34+f40 33/39, +g18+f40 11/39, +g32+f40 4/39} (expanded from 3 at
//     k=25), ep+ empty;
//   famF (-f6+gX): ep- ABSENT (first famF ep- absence candidate in the
//     ladder); famG (-f8+gX): ABSENT in both windows (2nd consecutive);
//   famH (-f10+gX): COMEBACK in both windows (ep- {-f10+g16 27/39,
//     -f10+g34 17/39}, ep+ {-f10+g34 13/41 NONMONO});
//   famA: g4 ep+ (+g4+f46 25/41, series f38->f40->f42->f44->f46); g6 no-return;
//   single-atom law (K2736 RUNG-WITNESS, universal): ep- {+2g_2r r<=25,
//   +2f52}, ep+ {+2g_2r r<=24, +2f50, +2f52}, n=26, +2f52 always achieved.
// Execution modes (disclosed in kit README; identical to K2730/K2735/K2739/K2740 kits):
//   SPOTSLICE=a:b with SPOTJSONL=file (append-only per-spot JSONL),
//   MERGE=1 SPOTJSONL=f1[,f2...] (publication path), WINDOWS filter,
//   default in-window aggregation (compatibility, not used for output).
`;
s = s.slice(0, hdrStart) + header + s.slice(hdrEnd);
fs.writeFileSync('prescan52.js', s);
console.log("prescan52.js written: " + s.length + " chars");
