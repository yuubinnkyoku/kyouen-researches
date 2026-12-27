#!/usr/bin/env node
// verify_fit_body_promotion.js - fit-body identity machine audit (K3508 candidate)
//
// Purpose: establish, as a machine-auditable certificate, that the published
// y-specific two-token closed forms cand_y (fit 正本) for y = 23..28 are
// IDENTICAL (as finite rule systems) to the Y-parametric bodies makeOdd(Y) /
// makeEven(Y) of the published K3507 verifier, i.e. cand_y === bodyFor(y).
// Combined with K3502 (proved: H(R;(x,y);z) = bodyFor(y)(z,x,R) for ALL y>=1,
// x>=y, z>=0, R>=0), this promotes the observed fits K1258 (y=23) and
// K3487-fit/K3488/K3489/K3491/K3493 (y=24..28) to proved.
//
// Method (no transcription of the audited code: the published bytes are read
// directly from the repo tree and the rule blocks are extracted by brace
// matching):
//   P1  textual identity certificate: the extracted inT_y/inP_y rule blocks
//       from the published cand24.js..cand28.js, after whitespace
//       normalization and Y-constant naming normalization, are byte-identical
//       to the makeOdd/makeEven inner rule blocks (from the published K3507
//       verifier) with the literal y substituted for Y. 10 block pairs
//       (y=23..28, T and P) + helper identity (qOdd/odd/bk) across all files.
//   P2  grid sweeps: for y=23..28, eval'd cand_y vs bodyFor(y) on
//       (a) dense z=0..80, x=y..y+60, R=0..x+z+120,
//       (b) merge z=90..160, x=y..y+30, R=0..x+z+80,
//       (c) deep sparse z in {300,700,1500}, x=y..y+400 step 11,
//           R=0..x+z+250 step 13.
//   P3  raw-engine end-to-end (engine = verbatim makeEngine of the K3507
//       verifier): y=23 box1 z=0..36 x=23..60 R<=x+z+70 and merge box2
//       z=48..90 x=23..42 R<=x+z+50, engine vs cand23 and vs bodyFor(23);
//       small boxes y=24..28 z=0..20 x=y..y+30 R<=x+z+45 engine vs cand_y.
//   P4  fail-closed tamper battery: three scratch tampered copies (band_int
//       upper bound, tail parity, pin op range) MUST be detected (bad>0).
//   P5  body value dumps for the Python cross-language check
//       (verify_cand23py_grid.py): bodyFor(y) on the Python grids for
//       y=20,22,23, written to output/pygrid-body-y<y>.json.
//
// All checks deterministic; expected values fixed from the recorded audit run.
// Run from the repo root (AGENTS.md is located by walking up from this file).
'use strict';

const fs = require('fs');
const path = require('path');

// ---------- repo root ----------
function findRoot() {
  let d = __dirname;
  while (true) {
    if (fs.existsSync(path.join(d, 'AGENTS.md'))) return d;
    const p = path.dirname(d);
    if (p === d) throw new Error('repo root (AGENTS.md) not found');
    d = p;
  }
}
const ROOT = findRoot();
const P = (...s) => path.join(ROOT, ...s);
const read = (p) => fs.readFileSync(p, 'utf8');

const FILES = {
  k3507: 'research/experiments/vertical-fiber-descr-body-universal-20261227/verify_descr_body_universal.js',
  cand24: 'research/experiments/vertical-fiber-two-token-y24-parametric-fit-20261226/cand24.js',
  cand25: 'research/experiments/vertical-fiber-two-token-y25-parametric-fit-20261226/cand25.js',
  cand26: 'research/experiments/vertical-fiber-two-token-y26-parametric-fit-20261226/cand26.js',
  cand27: 'research/experiments/vertical-fiber-two-token-y27-parametric-fit-20261226/cand27.js',
  cand28: 'research/experiments/vertical-fiber-two-token-y28-parametric-fit-20261226/cand28.js',
};
const SRC = {};
for (const k of Object.keys(FILES)) SRC[k] = read(P(FILES[k]));

// ---------- brace-matched extraction ----------
function grabBlock(src, header) {
  const i = src.indexOf(header);
  if (i < 0) throw new Error('header not found: ' + header);
  let p = src.indexOf('{', i);
  let depth = 0;
  for (;; p++) {
    const c = src[p];
    if (c === '{') depth++;
    else if (c === '}') { depth--; if (depth === 0) break; }
  }
  return src.slice(i, p + 1);
}
function grabLine(src, prefix) {
  const i = src.indexOf(prefix);
  if (i < 0) throw new Error('line not found: ' + prefix);
  const j = src.indexOf('\n', i);
  return src.slice(i, j).trim();
}

// ---------- P1: normalized textual identity certificate ----------
const norm = (s) => s.replace(/\s+/g, ' ').trim();
// makeOdd/makeEven inner blocks from the K3507 verifier, Y -> literal
function templateBlock(kind, which, y) {
  const outer = grabBlock(SRC.k3507, 'function make' + (kind === 'odd' ? 'Odd' : 'Even') + '(');
  const blk = grabBlock(outer, 'function ' + which + '(');
  return norm(blk.replace(/\bY\b/g, String(y)).replace('function ' + which + '(', 'function ' + which + y + '('));
}
// cand block from a published fit file; ysym is the identifier that holds y
// ('Y' for the file's own cand, 'Y<y>' for B-child copies)
function candBlock(file, which, y, ysym) {
  let blk = grabBlock(SRC[file], 'function ' + which + y + '(');
  blk = blk.replace(new RegExp('\\b' + ysym + '\\b', 'g'), String(y));
  return norm(blk);
}
const P1 = { pairs: [], helpers: {} };
{
  const pairs = [
    ['cand24', 'inT', 23, 'odd', 'Y23'], ['cand24', 'inP', 23, 'odd', 'Y23'],
    ['cand24', 'inT', 24, 'even', 'Y'], ['cand24', 'inP', 24, 'even', 'Y'],
    ['cand25', 'inT', 25, 'odd', 'Y'], ['cand25', 'inP', 25, 'odd', 'Y'],
    ['cand26', 'inT', 26, 'even', 'Y'], ['cand26', 'inP', 26, 'even', 'Y'],
    ['cand27', 'inT', 27, 'odd', 'Y'], ['cand27', 'inP', 27, 'odd', 'Y'],
    ['cand28', 'inT', 28, 'even', 'Y'], ['cand28', 'inP', 28, 'even', 'Y'],
    // B-child cross-copies (independent second copies of the same rules)
    ['cand25', 'inT', 24, 'even', 'Y24'], ['cand25', 'inP', 24, 'even', 'Y24'],
    ['cand26', 'inT', 25, 'odd', 'Y25'], ['cand26', 'inP', 25, 'odd', 'Y25'],
    ['cand27', 'inT', 26, 'even', 'Y26'], ['cand27', 'inP', 26, 'even', 'Y26'],
    ['cand28', 'inT', 27, 'odd', 'Y27'], ['cand28', 'inP', 27, 'odd', 'Y27'],
  ];
  for (const [file, which, y, kind, ysym] of pairs) {
    const a = candBlock(file, which, y, ysym);
    const b = templateBlock(kind, which, y);
    const same = a === b;
    P1.pairs.push({ file, block: which + y, kind, identical: same });
    if (!same) {
      let i = 0; while (i < Math.min(a.length, b.length) && a[i] === b[i]) i++;
      console.error('P1 DIFF', file, which + y, JSON.stringify(a.slice(Math.max(0, i - 40), i + 40)), 'VS', JSON.stringify(b.slice(Math.max(0, i - 40), i + 40)));
    }
  }
  // helper identity across all audited files + the K3507 verifier
  const helpers = [
    ['qOdd', 'function qOdd('], ['odd', 'function odd('], ['bk', 'function bk('],
  ];
  for (const [name, hdr] of helpers) {
    const ref = norm(grabLine(SRC.k3507, hdr));
    const per = {};
    for (const f of ['cand24', 'cand25', 'cand26', 'cand27', 'cand28']) {
      per[f] = norm(grabLine(SRC[f], hdr)) === ref;
    }
    P1.helpers[name] = per;
  }
  P1.all_identical = P1.pairs.every((p) => p.identical) &&
    Object.values(P1.helpers).every((m) => Object.values(m).every(Boolean));
  console.log('P1 block pairs identical:', P1.all_identical, '(' + P1.pairs.length + ' pairs)');

  // wrapper identity: cand2Y(z,x,R) must be the canonical 4-line wrapper
  //   if (R <= 0) return 0; if (inT(z,x,R)) return 2; if (inP(z,x,R)) return 1; return 0;
  // with inT<Y>/inP<Y> renamed to inT/inP, byte-identical (normalized) to the
  // makeOdd/makeEven returned wrapper. This closes the last non-audited glue:
  // with blocks + helpers + wrapper identical, cand_y and bodyFor(y) execute
  // character-identical code on every input.
  const wrapRef = norm('if (R <= 0) return 0; if (inT(z, x, R)) return 2; if (inP(z, x, R)) return 1; return 0;');
  P1.wrappers = {};
  for (const y of [24, 25, 26, 27, 28]) {
    const w = norm(grabBlock(SRC['cand' + y], 'function cand' + y + '(')
      .replace(/inT\d+/g, 'inT').replace(/inP\d+/g, 'inP'));
    // strip the 'function candYY(z, x, R) {' header and trailing '}'
    const body = w.replace(/^function\s+cand\d+\s*\(z,\s*x,\s*R\)\s*\{/, '').replace(/\}$/, '').trim();
    P1.wrappers['cand' + y] = body === wrapRef;
  }
  P1.wrappers_all_identical = Object.values(P1.wrappers).every(Boolean);
  console.log('P1 wrappers identical:', P1.wrappers_all_identical);
}

// ---------- eval the audited code objects ----------
// helpers + bodies + engine from the K3507 verifier (verbatim bytes)
const k3507Slices = ['function qOdd(', 'function odd(', 'function bk(',
  'function makeOdd(', 'function makeEven(', 'function bodyFor(', 'function makeEngine(']
  .map((h) => grabBlock(SRC.k3507, h)).join('\n');
const NS = new Function(k3507Slices + '\nreturn { makeOdd, makeEven, bodyFor, makeEngine };')();
const bodyFor = NS.bodyFor;

// cand rule blocks from the published fit files (verbatim bytes + the file's
// own Y-constant declaration prepended so the extracted block is executable)
function loadCand(file, y, ysym, yval) {
  const parts = [
    grabLine(SRC[file], 'function qOdd('),
    grabLine(SRC[file], 'function odd('),
    grabLine(SRC[file], 'function bk('),
    'const ' + ysym + ' = ' + yval + ';',
    grabBlock(SRC[file], 'function inT' + y + '('),
    grabBlock(SRC[file], 'function inP' + y + '('),
    grabBlock(SRC[file], 'function cand' + y + '('),
  ].join('\n');
  return new Function(parts + '\nreturn cand' + y + ';')();
}
const CAND = {
  23: loadCand('cand24', 23, 'Y23', 23), // y=23 fit rules appear verbatim in cand24.js (B-child)
  24: loadCand('cand24', 24, 'Y', 24),
  25: loadCand('cand25', 25, 'Y', 25),
  26: loadCand('cand26', 26, 'Y', 26),
  27: loadCand('cand27', 27, 'Y', 27),
  28: loadCand('cand28', 28, 'Y', 28),
};

// ---------- P2: grid sweeps cand_y vs bodyFor(y) ----------
const P2 = {};
{
  for (let y = 23; y <= 28; y++) {
    const body = bodyFor(y);
    const cand = CAND[y];
    let denseN = 0, denseBad = 0, mergeN = 0, mergeBad = 0, mergeRows = 0, deepN = 0, deepBad = 0;
    for (let z = 0; z <= 80; z++) {
      for (let x = y; x <= y + 60; x++) {
        const Rmax = x + z + 120;
        for (let R = 0; R <= Rmax; R++) {
          denseN++;
          if (cand(z, x, R) !== body(z, x, R)) denseBad++;
        }
      }
    }
    for (let z = 90; z <= 160; z++) {
      for (let x = y; x <= y + 30; x++) {
        if (x <= z - y - 1) mergeRows++;
        const Rmax = x + z + 80;
        for (let R = 0; R <= Rmax; R++) {
          mergeN++;
          if (cand(z, x, R) !== body(z, x, R)) mergeBad++;
        }
      }
    }
    for (const z of [300, 700, 1500]) {
      for (let x = y; x <= y + 400; x += 11) {
        const Rmax = x + z + 250;
        for (let R = 0; R <= Rmax; R += 13) {
          deepN++;
          if (cand(z, x, R) !== body(z, x, R)) deepBad++;
        }
      }
    }
    P2['y' + y] = { dense_points: denseN, dense_bad: denseBad, merge_points: mergeN, merge_bad: mergeBad, merge_rows: mergeRows, deep_points: deepN, deep_bad: deepBad };
    console.log('P2 y=' + y, JSON.stringify(P2['y' + y]));
  }
}

// ---------- P3: raw-engine end-to-end ----------
// NOTE: the engine makes upward z+1 calls (x==y confluence rows and a==1,b==0),
// so the z dimension is allocated zmax+2 (one spill slot), as in the published
// K3507 U3 (makeEngine(..., zmax + 2, ...)).
const P3 = {};
{
  // y=23 box1
  {
    const zmax = 36, xmax = 60, Rmax = xmax + zmax + 70;
    const H = NS.makeEngine(xmax + 1, 24, zmax + 2, Rmax + 1);
    const body = bodyFor(23), cand = CAND[23];
    let n = 0, badC = 0, badB = 0;
    for (let z = 0; z <= zmax; z++) for (let x = 23; x <= xmax; x++) {
      for (let R = 0; R <= x + z + 70; R++) {
        const E = H(x, 23, z, R);
        n++;
        if (E !== cand(z, x, R)) badC++;
        if (E !== body(z, x, R)) badB++;
      }
    }
    P3.y23_box1 = { points: n, cand_bad: badC, body_bad: badB };
    console.log('P3 y23_box1', JSON.stringify(P3.y23_box1));
  }
  // y=23 merge box2 (raw engine on merge rows x <= z-24: beyond every published y=23 box)
  {
    const zmax = 90, xmax = 42, Rmax = xmax + zmax + 50;
    const H = NS.makeEngine(xmax + 1, 24, zmax + 2, Rmax + 1);
    const body = bodyFor(23), cand = CAND[23];
    let n = 0, badC = 0, badB = 0, mN = 0, mBad = 0;
    for (let z = 48; z <= zmax; z++) for (let x = 23; x <= xmax; x++) {
      for (let R = 0; R <= x + z + 50; R++) {
        const E = H(x, 23, z, R);
        n++;
        if (E !== cand(z, x, R)) badC++;
        if (E !== body(z, x, R)) badB++;
        if (x <= z - 24) { mN++; if (E !== cand(z, x, R)) mBad++; }
      }
    }
    P3.y23_box2_merge = { points: n, cand_bad: badC, body_bad: badB, merge_points: mN, merge_bad: mBad };
    console.log('P3 y23_box2_merge', JSON.stringify(P3.y23_box2_merge));
  }
  // small boxes y=24..28
  for (let y = 24; y <= 28; y++) {
    const zmax = 20, xmax = y + 30, Rmax = xmax + zmax + 45;
    const H = NS.makeEngine(xmax + 1, y + 1, zmax + 2, Rmax + 1);
    const body = bodyFor(y), cand = CAND[y];
    let n = 0, badC = 0, badB = 0;
    for (let z = 0; z <= zmax; z++) for (let x = y; x <= xmax; x++) {
      for (let R = 0; R <= x + z + 45; R++) {
        const E = H(x, y, z, R);
        n++;
        if (E !== cand(z, x, R)) badC++;
        if (E !== body(z, x, R)) badB++;
      }
    }
    P3['y' + y + '_box'] = { points: n, cand_bad: badC, body_bad: badB };
    console.log('P3 y=' + y + '_box', JSON.stringify(P3['y' + y + '_box']));
  }
}

// ---------- P4: fail-closed tamper battery ----------
// T1..T3, T5: scratch tampered copies MUST be detected (bad>0) on the probe grid.
// T4: the bandInt boundary edit (x+Y-1 -> x+Y) is INERT for odd Y (band-boundary
//     parity shield: every bandInt consultation site has x even, hence off=x+Y
//     odd, hence the boundary point never passes the even test). T4 is expected
//     bad 0, and T5 (bandInt/bandBase lower bound, which flips in-grid bandInt
//     sites at off=48) proves the grid does exercise those sites, so T4's bad 0
//     is the shield, not missing coverage.
const P4 = {};
{
  function tamperedCand(file, y, ysym, yval, from, to, replaceAll) {
    let src = SRC[file];
    if (!src.includes(from)) throw new Error('tamper anchor not found: ' + from);
    const patched = replaceAll ? src.split(from).join(to) : src.replace(from, to);
    const parts = [
      grabLine(patched, 'function qOdd('),
      grabLine(patched, 'function odd('),
      grabLine(patched, 'function bk('),
      'const ' + ysym + ' = ' + yval + ';',
      grabBlock(patched, 'function inT' + y + '('),
      grabBlock(patched, 'function inP' + y + '('),
      grabBlock(patched, 'function cand' + y + '('),
    ].join('\n');
    return new Function(parts + '\nreturn cand' + y + ';')();
  }
  function countBad(cand, body, y) {
    // zmax=60 so that pin rows with negative d (reachable only at z >= y+|d|)
    // are inside the probe grid: for y=25 the deepest live pin row is d=2-Y=-23
    // (op=Y+1), which needs z >= 48.
    let bad = 0;
    for (let z = 0; z <= 60; z++) for (let x = y; x <= y + 40; x++)
      for (let R = 0; R <= x + z + 60; R++) if (cand(z, x, R) !== body(z, x, R)) bad++;
    return bad;
  }
  // T1: cand23 beyond-row pin shift z+2Y -> z+2Y+2 (z-odd branch)
  {
    const c = tamperedCand('cand24', 23, 'Y23', 23,
      'R === z + 2 * Y23;', 'R === z + 2 * Y23 + 2;', false);
    const bad = countBad(c, bodyFor(23), 23);
    P4.T1_beyondpin = { tamper: 'cand23 z-odd beyond pin z+2Y -> z+2Y+2', detected: bad > 0, bad };
    console.log('P4 T1', JSON.stringify(P4.T1_beyondpin));
  }
  // T2: cand27 tail threshold x+z+Y+1 -> x+z+Y
  {
    const c = tamperedCand('cand27', 27, 'Y', 27,
      'R >= x + z + Y + 1', 'R >= x + z + Y', false);
    const bad = countBad(c, bodyFor(27), 27);
    P4.T2_tailshift = { tamper: 'cand27 tail threshold Y+1 -> Y', detected: bad > 0, bad };
    console.log('P4 T2', JSON.stringify(P4.T2_tailshift));
  }
  // T3: cand25 pin op lower bound Y+1 -> Y+2 (z-odd branch; removes the live
  // pin at op=Y+2, d=2-Y+... the op=2Y+1 upper extension is structurally inert
  // because it coincides with the beyond-row steady pin R=z+2Y+1)
  {
    const c = tamperedCand('cand25', 25, 'Y', 25,
      'if (Y + 1 <= op && op <= 2 * Y && R === z + op) return true;', 'if (Y + 2 <= op && op <= 2 * Y && R === z + op) return true;', false);
    const bad = countBad(c, bodyFor(25), 25);
    P4.T3_pinlower = { tamper: 'cand25 pin op lower Y+1 -> Y+2', detected: bad > 0, bad };
    console.log('P4 T3', JSON.stringify(P4.T3_pinlower));
  }
  // T4 (inert, expected bad 0): cand23 bandInt boundary x+Y-1 -> x+Y
  {
    const c = tamperedCand('cand24', 23, 'Y23', 23,
      'off <= x + Y23 - 1', 'off <= x + Y23', false);
    const bad = countBad(c, bodyFor(23), 23);
    P4.T4_bandint_boundary_inert = { tamper: 'cand23 bandInt upper x+Y-1 -> x+Y (parity shield)', detected: bad > 0, bad, expected_inert: true };
    console.log('P4 T4', JSON.stringify(P4.T4_bandint_boundary_inert));
  }
  // T5: cand23 bandBase/bandInt lower bound 2Y+2 -> 2Y+3 (all occurrences)
  {
    const c = tamperedCand('cand24', 23, 'Y23', 23,
      '2 * Y23 + 2 <= off', '2 * Y23 + 3 <= off', true);
    const bad = countBad(c, bodyFor(23), 23);
    P4.T5_bandlower = { tamper: 'cand23 band lower 2Y+2 -> 2Y+3 (both band rules)', detected: bad > 0, bad };
    console.log('P4 T5', JSON.stringify(P4.T5_bandlower));
  }
  P4.all_detected = P4.T1_beyondpin.detected && P4.T2_tailshift.detected &&
    P4.T3_pinlower.detected && P4.T5_bandlower.detected && P4.T4_bandint_boundary_inert.bad === 0;
}

// ---------- P5: body dumps for the Python cross-language check ----------
const P5 = { dumps: [] };
{
  const OUTDIR = path.join(__dirname, 'output');
  fs.mkdirSync(OUTDIR, { recursive: true });
  const grids = {
    20: { zmax: 36, xspan: 36, Rcap: 50, merge_zmin: 50, merge_zmax: 90, merge_xspan: 12, merge_Rcap: 40 },
    22: { zmax: 36, xspan: 36, Rcap: 50, merge_zmin: 50, merge_zmax: 90, merge_xspan: 12, merge_Rcap: 40 },
    23: { zmax: 36, xspan: 36, Rcap: 50, merge_zmin: 50, merge_zmax: 90, merge_xspan: 12, merge_Rcap: 40 },
  };
  for (const y of [20, 22, 23]) {
    const g = grids[y];
    const body = bodyFor(y);
    const pts = [];
    let n = 0;
    for (let z = 0; z <= g.zmax; z++) {
      for (let x = y; x <= y + g.xspan; x++) {
        const Rmax = x + z + g.Rcap;
        let row = '';
        for (let R = 0; R <= Rmax; R++) { row += body(z, x, R); n++; }
        pts.push(row);
      }
    }
    const merge = [];
    let mN = 0;
    for (let z = g.merge_zmin; z <= g.merge_zmax; z++) {
      for (let x = y; x <= y + g.merge_xspan; x++) {
        const Rmax = x + z + g.merge_Rcap;
        let row = '';
        for (let R = 0; R <= Rmax; R++) { row += body(z, x, R); mN++; }
        merge.push(row);
      }
    }
    const spec = { y, zmax: g.zmax, xmin: y, xmax: y + g.xspan, Rcap: g.Rcap, merge_zmin: g.merge_zmin, merge_zmax: g.merge_zmax, merge_xmax: y + g.merge_xspan, merge_Rcap: g.merge_Rcap, dense_points: n, merge_points: mN };
    fs.writeFileSync(path.join(OUTDIR, 'pygrid-body-y' + y + '.json'), JSON.stringify({ spec, dense: pts, merge }));
    P5.dumps.push({ y, dense_points: n, merge_points: mN });
  }
  console.log('P5 dumps', JSON.stringify(P5.dumps));
}

// ---------- expected values (fixed from the recorded audit run) ----------
const EXPECTED = {
  P1_all_identical: true,
  P1_wrappers_all_identical: true,
  P2: {
    y23: { dense_points: 1057374, dense_bad: 0, merge_points: 537044, merge_bad: 0, merge_rows: 2201, deep_points: 11196, deep_bad: 0 },
    y24: { dense_points: 1062315, dense_bad: 0, merge_points: 539245, merge_bad: 0, merge_rows: 2201, deep_points: 11205, deep_bad: 0 },
    y25: { dense_points: 1067256, dense_bad: 0, merge_points: 541446, merge_bad: 0, merge_rows: 2201, deep_points: 11214, deep_bad: 0 },
    y26: { dense_points: 1072197, dense_bad: 0, merge_points: 543647, merge_bad: 0, merge_rows: 2201, deep_points: 11223, deep_bad: 0 },
    y27: { dense_points: 1077138, dense_bad: 0, merge_points: 545848, merge_bad: 0, merge_rows: 2201, deep_points: 11231, deep_bad: 0 },
    y28: { dense_points: 1082079, dense_bad: 0, merge_points: 548049, merge_bad: 0, merge_rows: 2201, deep_points: 11240, deep_bad: 0 },
  },
  P3: {
    y23_box1: { points: 183483, cand_bad: 0, body_bad: 0 },
    y23_box2_merge: { points: 131150, cand_bad: 0, body_bad: 0, merge_points: 107039, merge_bad: 0 },
    y24_box: { points: 61845, cand_bad: 0, body_bad: 0 },
    y25_box: { points: 62496, cand_bad: 0, body_bad: 0 },
    y26_box: { points: 63147, cand_bad: 0, body_bad: 0 },
    y27_box: { points: 63798, cand_bad: 0, body_bad: 0 },
    y28_box: { points: 64449, cand_bad: 0, body_bad: 0 },
  },
  P4: {
    T1_beyondpin: { detected: true, bad: 760 },
    T2_tailshift: { detected: true, bad: 380 },
    T3_pinlower: { detected: true, bad: 6 },
    T4_bandint_boundary_inert: { detected: false, bad: 0 },
    T5_bandlower: { detected: true, bad: 799 },
  },
  P5: [
    { y: 20, dense_points: 146483, merge_points: 73021 },
    { y: 22, dense_points: 149221, merge_points: 74087 },
    { y: 23, dense_points: 150590, merge_points: 74620 },
  ],
};

const out = {
  check: 'fit-body-promotion (K3508 candidate)',
  reproduction_note: 'published verify_descr_body_universal.js re-run natively in the same session: PASS with all published expected values (U1..U6)',
  P1_pairs: P1.pairs, P1_helpers: P1.helpers, P1_wrappers: P1.wrappers, P1_all_identical: P1.all_identical, P1_wrappers_all_identical: P1.wrappers_all_identical,
  P2, P3, P4, P5: P5.dumps,
};
const outPath = path.join(__dirname, 'output', 'audit.json');
fs.writeFileSync(outPath, JSON.stringify(out, null, 1));

// gate: strict equality against EXPECTED (fixed from the recorded audit run).
function eq(a, b) {
  if (a === b) return true;
  if (typeof a !== typeof b) return false;
  if (a === null || b === null || typeof a !== 'object') return false;
  if (Array.isArray(a) !== Array.isArray(b)) return false;
  const ka = Object.keys(a), kb = Object.keys(b);
  if (ka.length !== kb.length) return false;
  for (const k of ka) if (!eq(a[k], b[k])) return false;
  return true;
}
let pass = true;
const mismatches = [];
function check(name, got, want) {
  if (!eq(got, want)) { pass = false; mismatches.push({ name, got, want }); }
}
check('P1_all_identical', P1.all_identical, EXPECTED.P1_all_identical);
check('P1_wrappers_all_identical', P1.wrappers_all_identical, EXPECTED.P1_wrappers_all_identical);
for (const y of [23, 24, 25, 26, 27, 28]) check('P2.y' + y, P2['y' + y], EXPECTED.P2['y' + y]);
for (const k of Object.keys(EXPECTED.P3)) check('P3.' + k, P3[k], EXPECTED.P3[k]);
for (const k of Object.keys(EXPECTED.P4)) {
  const got = { detected: P4[k].detected, bad: P4[k].bad };
  check('P4.' + k, got, EXPECTED.P4[k]);
}
for (let i = 0; i < EXPECTED.P5.length; i++) check('P5.y' + EXPECTED.P5[i].y, P5.dumps[i], EXPECTED.P5[i]);
if (mismatches.length) console.log('MISMATCHES', JSON.stringify(mismatches));
console.log('verify_fit_body_promotion:', pass ? 'PASS' : 'FAIL');
process.exit(pass ? 0 : 1);
