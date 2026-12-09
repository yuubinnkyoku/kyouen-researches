// span_lucas.js: orbit span Lucas-type recurrence law for E2 census branches (110, K1947 table).
//
// LAW (per orbit, proven where the unit is known): let (u,v) be the fundamental unit of the branch
// field D = a*b (automorphism act: (w,r) -> (u w + b v r, a v w + u r); w, r, t and each point
// coordinate satisfy X_{k+2} = 2u X_{k+1} - X_k along an orbit). Span candidates are {0, d1, d2, r}.
// For candidates X,Y the difference Delta_k = X_k - Y_k satisfies the same recurrence. If at two
// consecutive indices Delta has fixed nonzero sign with |Delta_{k0+1}| >= |Delta_{k0}|, then
// forever: |Delta_{k+2}| = |2u Delta_{k+1} - Delta_k| >= (2u-1)|Delta_{k+1}| >= |Delta_{k+1}|
// (u >= 2) and sign(Delta_{k+2}) = sign(Delta_{k+1}). Induction => argmax/argmin constant for
// k >= k0 => span_k = argmax_k - argmin_k satisfies
//     span_{k+2} = 2u * span_{k+1} - span_k   (k >= k0),
// i.e. span_k = A*eps^k + O(eps^{-k}): every orbit's spans grow by the factor eps = u + v sqrt(D)
// per step (Lucas-type law). Pairs of candidates with Delta_k = Delta_{k+1} = 0 are identical
// forever (recurrence determinism) and are dropped from the comparison.
//
// Machine scope: per branch, min-class orbits (w, +-r), 11 walked members (k = -3..7), two t-sign
// tracks; UNIFORM tracks only; stabilization k0 + 3-fold span recurrence verification; min-class
// span cross-check against the K1947 table; point-level spot checks against K1947 census rows.
'use strict';
const fs = require('fs');
const C = require('./common.js');
const B = BigInt;
const BUDGET = Number(process.argv[2] || 80000);
const START = Date.now();
const DL = () => START + BUDGET;

const branches = C.parseBranchTable(__dirname + '/branches_110.txt');
const log = [];
let BAD = 0;
const bad = m => { BAD++; log.push('!!! BAD: ' + m); };
const L = s => log.push(s);
const CENSUS_MAX_SPAN = 16536848n; // K1947 complete box: span <= 16536848 (complete spectrum = 115 spans)

// spot-check data from K1947 analyze_census16m.log (verbatim census points, non-min classes)
const SPOTS = [
  // branch, w, r, expected points (d1,d2,r) as a set (both t-signs), expected span
  ['neg(5,4)', '13853287', '13142382', ['16536848,2683561,13142382', '10458821,-3394466,13142382'], '16536848'],
  ['neg(5,4)', '-13853287', '-13142382', ['-16536848,-2683561,-13142382', '-10458821,3394466,-13142382'], '16536848'],
  ['neg(1338397,1020548)', '-3407365', '3145260', ['345721,3753086,3145260', '-607826,2799539,3145260'], '3753086'],
  ['neg(24373,12356)', '-3750439', '-759066', ['-4219532,-469093,-759066', '-289973,3460466,-759066'], '4219532'],
  ['pos(9962,6997)', '-1775442', '5400451', ['1600517,3375959,5400451', '2024492,3799934,5400451'], '5400451'],
  ['neg(13108,9113)', '-8529903', '7301826', ['1029904,9559807,7301826', '-2257981,6271922,7301826'], '9559807'],
];

const FU_CACHE = new Map();
const cachePath = __dirname + '/../output/fu_cache.json';
if (fs.existsSync(cachePath)) { for (const [k, v] of Object.entries(JSON.parse(fs.readFileSync(cachePath, 'utf8')))) if (v) FU_CACHE.set(k, v.map(B)); }
function saveCache() { const o = {}; for (const [k, v] of FU_CACHE) o[k] = v.map(String); fs.writeFileSync(cachePath, JSON.stringify(o)); }
function FU(D) {
  const key = D.toString();
  if (FU_CACHE.has(key)) return FU_CACHE.get(key);
  const res = C.fundamentalUnit(D, DL(), 6000, 8000);
  if (res === 'DEADLINE') return 'DEADLINE';
  if (res) FU_CACHE.set(key, res);
  return res;
}

// reconstruction with canonical t-sign tracks: plus = t as computed, minus = -t
function reconstruct2(br, w, r) {
  const A = r - 3n * w, Bv = r + 3n * w;
  if (A === 0n) return { tInt: false, plus: null, minus: null };
  const tF = C.fMul(br.tau, C.frac(Bv, 1n));
  if (tF[1] !== 1n) return { tInt: false, plus: null, minus: null };
  const t = tF[0];
  const out = { tInt: true, plus: null, minus: null };
  for (const [sg, slot] of [[t, 'plus'], [-t, 'minus']]) {
    const num = r - w + sg;
    if (num % 2n !== 0n) continue;
    const d2 = num / 2n, d1 = d2 + w;
    if (C.Dfun(d1, d2, r) !== 0n) { bad(`${br.name}: Dfun != 0 at (${w},${r}) ${slot}`); continue; }
    if (d1 === d2 && r === 0n) continue; // degenerate (identical circles)
    if (d2 === 2n * d1 && r === 3n * d1) continue; // degenerate (companion collapse)
    out[slot] = [d1, d2, r];
  }
  return out;
}

let nOrbits = 0, nTracks = 0, nUniform = 0, nNone = 0, nMixed = 0, nDeferredBr = 0;
const spanSeqs = new Map(); // key: name|w,r|slot -> span array (for pair span-sequence comparison)
let nK0 = new Map(), nStab = 0, nNoStab = 0, nBeyond = 0;
const beyondByBranch = [];
const pairGrowth = new Map(); // name -> u (for pair synchronization summary)
const PAIRS = [
  ['pos(2,1)', 'neg(5,4)'], ['neg(25,13)', 'pos(37,1)'], ['pos(25,2)', 'neg(52,29)'],
  ['neg(949,493)', 'pos(1405,37)'], ['neg(29,17)', 'pos(41,5)'], ['neg(36037,18721)', 'pos(53353,1405)'],
  ['neg(53,41)', 'pos(65,29)'], ['neg(277,145)', 'pos(409,13)'], ['pos(16690,593)', 'neg(33973,17876)'],
  ['pos(1018,101)', 'neg(2137,1220)'], ['neg(65,41)', 'pos(89,17)'], ['pos(21865,3074)', 'neg(46804,28013)'],
  ['neg(1368457,710905)', 'pos(2026009,53353)'], ['neg(3977,2105)', 'pos(5849,233)'],
];
L('# span_lucas: orbit span Lucas recurrence law over K1947 110-branch census table');
L('# law: candidate-difference stabilization at two consecutive indices + u>=2 => stabilization forever');
L('#      (induction), hence span_{k+2} = 2u span_{k+1} - span_k for k >= k0; span_k = A eps^k + O(eps^-k)');
let deferredAny = false;
for (const br of branches) {
  const [A, Bb, Cc] = C.rawBranch(br.type, br.p, br.q);
  const [a, b, c] = C.primitive(A, Bb, Cc);
  br.a = a; br.b = b; br.c = c; br.D = a * b;
  br.tau = C.tauOf(a, b, br.p, br.q);
  // min-class span cross-check vs table
  const minRec = reconstruct2(br, br.w, br.r);
  const spans = [minRec.plus, minRec.minus].filter(Boolean).map(C.spanOf);
  if (!spans.some(s => s === BigInt(br.span))) bad(`${br.name}: min-class spans [${spans.join(',')}] != table ${br.span}`);
  if (C.isSquareB(br.D)) { L(`  ${br.name}: D square (finite branch): min-class span cross-check OK; no walk`); continue; }
  const U = FU(br.D);
  if (U === 'DEADLINE') { L(`  ${br.name}: DEADLINE (rerun)`); deferredAny = true; break; }
  if (!U) { nDeferredBr++; L(`  ${br.name}: D=${br.D}: unit NOT computable (CF cap): walk DEFERRED; min-class span cross-check OK`); continue; }
  const [u, v] = U;
  if (u * u - br.D * v * v !== 1n) { bad(`${br.name}: unit equation fails`); continue; }
  if (u < 2n) { bad(`${br.name}: u < 2 (induction premise)`); continue; }
  pairGrowth.set(br.name, u);
  const act = (w, r, s) => C.actOf(a, b, u, v, w, r, s);
  const lines = [];
  for (const sr of [1n, -1n]) {
    const seed = [br.w, sr * br.r];
    const members = [];
    let cur = seed;
    for (let k = 0; k <= 7; k++) { members.push(cur); cur = act(cur[0], cur[1], 1); }
    cur = seed;
    for (let k = 1; k <= 3; k++) { cur = act(cur[0], cur[1], -1); members.unshift(cur); }
    const recs = members.map(([w, r]) => {
      if (a * w * w - b * r * r !== c) { bad(`${br.name}: walk member off-branch`); return null; }
      return reconstruct2(br, w, r);
    });
    nOrbits++;
    for (const slot of ['plus', 'minus']) {
      const track = recs.map(x => x[slot]);
      const nRec = track.filter(Boolean).length;
      if (nRec === 0) { nNone++; continue; }
      if (nRec !== track.length) { nMixed++; lines.push(`orbit (${seed[0]},${seed[1]}) ${slot}-track: ${nRec}/${track.length} members reconstruct (MIXED - not claimed)`); continue; }
      nUniform++;
      // coordinate recurrence check
      let recOK = true;
      for (let k = 1; k + 1 < track.length; k++) for (let j = 0; j < 3; j++)
        if (track[k + 1][j] - 2n * u * track[k][j] + track[k - 1][j] !== 0n) recOK = false;
      if (!recOK) { bad(`${br.name} orbit (${seed[0]},${seed[1]}) ${slot}: coordinate recurrence FAILS`); lines.push(`orbit (${seed[0]},${seed[1]}) ${slot}-track: coord recurrence FAILS (sign-swap suspected; not claimed)`); continue; }
      const spanK = track.map(C.spanOf);
      for (const s of spanK) if (s > CENSUS_MAX_SPAN) { nBeyond++; }
      // stabilization over candidate pairs {0,d1,d2,r}
      const valOf = (name, k) => name === '0' ? 0n : track[k][['d1', 'd2', 'r'].indexOf(name)];
      const cand = ['d1', 'd2', 'r', '0'];
      let k0 = -1;
      for (let k = 0; k + 1 < track.length; k++) {
        let ok = true;
        for (let i = 0; i < cand.length && ok; i++) for (let j = i + 1; j < cand.length && ok; j++) {
          const d0 = valOf(cand[i], k) - valOf(cand[j], k);
          const d1v = valOf(cand[i], k + 1) - valOf(cand[j], k + 1);
          if (d0 === 0n && d1v === 0n) continue; // identical forever (recurrence determinism)
          if (d0 === 0n || d1v === 0n || (d0 > 0n) !== (d1v > 0n) || C.absB(d1v) < C.absB(d0)) ok = false;
        }
        if (ok) { k0 = k; break; }
      }
      if (k0 < 0) { nNoStab++; lines.push(`orbit (${seed[0]},${seed[1]}) ${slot}-track: UNIFORM ${track.length} members, NO stabilization within walk depth (honest: k0 undetermined)`); continue; }
      nStab++;
      nK0.set(k0.toString(), (nK0.get(k0.toString()) || 0) + 1);
      let spanRecOK = true;
      for (let k = k0; k + 2 < track.length && k < k0 + 3; k++)
        if (spanK[k + 2] - 2n * u * spanK[k + 1] + spanK[k] !== 0n) spanRecOK = false;
      if (!spanRecOK) bad(`${br.name} orbit (${seed[0]},${seed[1]}) ${slot}: span recurrence FAILS at k0=${k0}`);
      const beyond = spanK.filter(s => s > CENSUS_MAX_SPAN).length;
      if (beyond) beyondByBranch.push(`${br.name}:${beyond}`);
      lines.push(`orbit (${seed[0]},${seed[1]}) ${slot}-track: UNIFORM, k0=${k0}, span recurrence ${spanRecOK ? 'OK' : 'FAIL'} (2u=${2n * u}), span[k0..k0+2]=${spanK.slice(k0, k0 + 3).join(',')}, members beyond census box: ${beyond}`);
      spanSeqs.set(`${br.name}|${seed[0]},${seed[1]}|${slot}`, spanK);
    }
  }
  L(`  ${br.name}: D=${br.D}, u digits=${u.toString().length}: ${lines.length} track results`);
  for (const l of lines) L('    ' + l);
  if (Date.now() > DL()) { deferredAny = true; L('  ... budget exhausted, remaining branches deferred (rerun)'); break; }
}

// spot checks against K1947 census points (point-level)
L('SPOT: point-level reconstruction checks against K1947 census rows (non-min classes):');
for (const [name, ws, rs, expStrs, expSpan] of SPOTS) {
  const br = branches.find(x => x.name === name);
  if (!br) { bad(`SPOT ${name}: branch not in table`); continue; }
  if (!br.tau) { const [A, Bb, Cc] = C.rawBranch(br.type, br.p, br.q); const [a, b, c] = C.primitive(A, Bb, Cc); br.a = a; br.b = b; br.c = c; br.D = a * b; br.tau = C.tauOf(a, b, br.p, br.q); }
  const rec = reconstruct2(br, B(ws), B(rs));
  const got = [rec.plus, rec.minus].filter(Boolean).map(p => p.join(','));
  const exp = expStrs.slice().sort();
  const gotS = got.slice().sort();
  const ok = gotS.length === exp.length && gotS.every((s, i) => s === exp[i]) && (rec.plus ? C.spanOf(rec.plus) : 0n) === BigInt(expSpan);
  if (!ok) bad(`SPOT ${name} (${ws},${rs}): got [${gotS.join(' | ')}] expected [${exp.join(' | ')}] span ${expSpan}`);
  else L(`  ${name} (${ws},${rs}): points exact match (${expSpan}) OK`);
}

// pair synchronization summary (shared eps => identical span growth rate on both pair sides)
L('PAIRS: same-field pairs with shared fundamental unit (unit law) => identical span growth factor eps on both sides:');
for (const [n1, n2] of PAIRS) {
  const u1 = pairGrowth.get(n1), u2 = pairGrowth.get(n2);
  if (u1 && u2) {
    if (u1 !== u2) bad(`pair ${n1} x ${n2}: walked u differ (${u1} vs ${u2}) despite unit law`);
    L(`  ${n1} x ${n2}: u = ${u1} shared: both branches' orbit spans grow by identical eps (Lucas coefficient 2u equal)`);
  } else {
    L(`  ${n1} x ${n2}: unit unavailable on ${!u1 ? n1 : n2} side (CF cap) - synchronization holds by unit law theorem (Dsm=1 mod 3), machine walk deferred`);
  }
}
// pair orbit span-sequence identity: corresponding orbits under the monomial correspondence
// (K1948) share d1; empirically the walked min-class span SEQUENCES coincide exactly on pairs.
L('PAIR-SPAN-SEQ: exact span-sequence identity between pair branches walked tracks:');
for (const [n1, n2] of PAIRS) {
  const s1 = [...spanSeqs.entries()].filter(([k]) => k.startsWith(n1 + '|'));
  const s2 = [...spanSeqs.entries()].filter(([k]) => k.startsWith(n2 + '|'));
  if (!s1.length || !s2.length) { L(`  ${n1} x ${n2}: no comparable walked tracks`); continue; }
  const matched = [];
  for (const [k1, v1] of s1) for (const [k2, v2] of s2) {
    if (v1.length === v2.length && v1.every((x, i) => x === v2[i])) matched.push(`${k1.split('|').slice(1).join(' ')} == ${k2.split('|').slice(1).join(' ')}`);
  }
  // also check shifted identity (v1[i] === v2[i+shift])
  // aligned-run identity: span tails from some (i,j) coincide elementwise (same Lucas sequence)
  // dedupe: one line per (orbit1, orbit2) seed pair, best run over all 4 slot combos
  const tr = v => { const s = v.toString(); return s.length > 40 ? s.slice(0, 40) + '...(' + s.length + 'd)' : s; };
  const byOrbit = new Map(); // o1#o2 -> best run
  for (const [k1, v1] of s1) for (const [k2, v2] of s2) {
    const o1 = k1.split('|')[1], o2 = k2.split('|')[1];
    const pk = o1 + '#' + o2;
    let best = null;
    for (let i = 0; i < v1.length; i++) for (let j = 0; j < v2.length; j++) {
      if (v1[i] !== v2[j]) continue;
      let n = 1;
      while (i + n < v1.length && j + n < v2.length && v1[i + n] === v2[j + n]) n++;
      if (n >= 4 && (!best || n > best.n)) best = { i, j, n, vals: v1.slice(i, i + 3) };
    }
    if (best && (!byOrbit.has(pk) || byOrbit.get(pk).n < best.n)) byOrbit.set(pk, { o1, o2, ...best });
  }
  const aligned = [...byOrbit.values()];
  L(`  ${n1} x ${n2}: aligned span runs (>=4): ${aligned.length ? aligned.map(b => `orbit ${b.o1} ~ orbit ${b.o2}: common span run ${b.n} from (k=${b.i - 3},k'=${b.j - 3}): ${b.vals.map(tr).join(', ')}, ...`).join(' ; ') : 'NONE (consistent with K1948: no integer monomial image at table reps)'}`);
}
saveCache();
L(`SUMMARY: branches=${branches.length}, orbits (min-class +-r)=${nOrbits}, tracks uniform=${nUniform} none=${nNone} mixed=${nMixed}, branch-unit-deferred=${nDeferredBr}`);
L(`SUMMARY: stabilization: found k0=${nStab} tracks (k0 distribution: ${[...nK0.entries()].map(([k, n]) => `k0=${k}:${n}`).join(' ') || 'none'}), no-stabilization-within-depth=${nNoStab}`);
L(`SUMMARY: walked member spans beyond complete census box (${CENSUS_MAX_SPAN}): ${nBeyond} member-spans (existence rigorous by construction, completeness not claimed); by branch: ${[...new Set(beyondByBranch)].join(' ') || 'none'}`);
L(`===== TOTAL_BAD = ${BAD} =====${deferredAny ? ' STATUS=DEFERRED (rerun)' : ' STATUS=COMPLETE'}`);
fs.writeFileSync(__dirname + '/../output/span_lucas.log', log.join('\n') + '\n');
console.error('span_lucas done: BAD=' + BAD + (deferredAny ? ' DEFERRED' : ' COMPLETE') + ' elapsed=' + (Date.now() - START) + 'ms');
if (BAD > 0) process.exitCode = 1;
