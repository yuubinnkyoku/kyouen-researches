#!/usr/bin/env node
// CRT mask-decomposition hunter for single-modulus QR0 window counts.
// Usage: node maskhunt.js <W> [maxMs]
//
// Identity (exact, by CRT): for pairwise-coprime m_1..m_r,
//   maxhits(m_1*...*m_r, W) = max over component masks t_i of popcount(AND t_i),
// because R-(c+2k)^2 is a square mod M iff square mod every m_i, and the
// hit pattern of a CRT lift (R,c) is the AND of component patterns.
//
// Antichain pruning (exact for a MAXIMUM, at every width W <= WMAX):
// if s1 is a subset of s2 then popcount(t&s1) <= popcount(t&s2) for all t,
// and prefix_W(s1) is a subset of prefix_W(s2); so inclusion-dominated masks
// can be dropped from component sets and folded sets alike.
//
// Phase 1: exhaustive DFS over products of strong prime-power components
//          (one power per prime, solo maxhits <= minSolo+3), heuristic prune
//          h > best.h+3 (disclosed; positives stay exact). Time cap MAXMS
//          (default 240000) aborts the DFS (disclosed; positives stay exact).
// Phase 2: best-level nodes are folded with EVERY full-list component;
//          improving chains are extended iteratively.
// Witnesses are recovered only for the final best (witnessed refold).

'use strict';

const W = parseInt(process.argv[2], 10);
const MAXMS = parseInt(process.argv[3] || '240000', 10);
if (!(W >= 5 && W <= 20)) { console.error('need W in [5,20]'); process.exit(2); }
const WMAX = 20;
const CUTW = (1 << W) - 1;

function popcount(x) { let n = 0; while (x) { x &= x - 1; n++; } return n; }

function squaresMod(m) {
  const s = new Uint8Array(m);
  for (let x = 0; x < m; x++) s[(x * x) % m] = 1;
  return s;
}

function antichainOf(map) { // Map mask -> witness; returns pruned Map
  const arr = [...map.entries()].map(e => [e[0], e[1], popcount(e[0])]);
  arr.sort((a, b) => b[2] - a[2]);
  const kept = new Map();
  for (const [a, wt] of arr) {
    let dominated = false;
    for (const k of kept.keys()) if ((a & k) === a) { dominated = true; break; }
    if (!dominated) kept.set(a, wt);
  }
  return kept;
}

function maskSet(m) { // antichain-pruned Map mask -> [R,c]
  const SQ = squaresMod(m);
  const map = new Map();
  const v2 = new Int32Array(WMAX);
  for (let c = 0; c < m; c++) {
    for (let k = 0; k < WMAX; k++) {
      const v = (c + 2 * k) % m;
      v2[k] = (v * v) % m;
    }
    for (let R = 0; R < m; R++) {
      let mask = 0;
      for (let k = 0; k < WMAX; k++) {
        let d = (R - v2[k]) % m;
        if (d < 0) d += m;
        if (SQ[d]) mask |= (1 << k);
      }
      if (!map.has(mask)) map.set(mask, [R, c]);
    }
  }
  return antichainOf(map);
}

// fast fold without witnesses: arrays in, array out
function foldFast(Tarr, Sarr) {
  const seen = new Set();
  for (let i = 0; i < Tarr.length; i++) {
    const t = Tarr[i];
    for (let j = 0; j < Sarr.length; j++) seen.add(t & Sarr[j]);
  }
  const arr = [...seen];
  const idx = arr.map((_, i) => i);
  const cnt = new Array(arr.length);
  for (let i = 0; i < arr.length; i++) cnt[i] = popcount(arr[i]);
  idx.sort((a, b) => cnt[b] - cnt[a]);
  const kept = [];
  for (const i of idx) {
    const a = arr[i];
    let dom = false;
    for (const k of kept) if ((a & k) === a) { dom = true; break; }
    if (!dom) kept.push(a);
  }
  return kept;
}

function maxhitsArr(Tarr, cut) {
  let best = 0;
  for (const t of Tarr) {
    const n = popcount(t & cut);
    if (n > best) best = n;
  }
  return best;
}

// witnessed fold for final witness recovery
function foldWit(T, S) {
  const raw = new Map();
  for (const [t, wt] of T) {
    for (const [s, ws] of S) {
      const a = t & s;
      if (!raw.has(a)) raw.set(a, wt.concat([ws]));
    }
  }
  return antichainOf(raw);
}

function crtCombine(witnesses, moduli) {
  let R = 0, C = 0, M = 1;
  for (let i = 0; i < witnesses.length; i++) {
    const mi = moduli[i];
    const [ri, ci] = witnesses[i];
    let t = 0;
    for (; t < mi; t++) if ((R + M * t) % mi === ri % mi) break;
    R = R + M * t;
    let u = 0;
    for (; u < mi; u++) if ((C + M * u) % mi === ci % mi) break;
    C = C + M * u;
    M = M * mi;
  }
  return { R: R % M, c: C % M, M };
}

function buildComponents() {
  const primePowers = [
    [2, [2, 4, 8, 16, 32, 64]],
    [3, [3, 9, 27, 81, 243, 729, 2187]],
    [5, [5, 25, 125, 625, 3125]],
    [7, [7, 49, 343, 2401]],
    [11, [11, 121, 1331]],
    [13, [13, 169, 2197]],
    [17, [17, 289]],
    [19, [19, 361]],
    [23, [23, 529]],
    [29, [29, 841]],
    [31, [31, 961]],
    [37, [37, 1369]],
    [41, [41, 1681]],
    [43, [43, 1849]],
    [47, [47, 2209]],
    [53, [53, 2809]],
  ];
  const comps = [];
  for (const [p, powers] of primePowers) for (const m of powers) comps.push({ p, m });
  const medPrimes = [59, 61, 67, 71, 73, 79, 83, 89, 97, 101, 103, 107, 109, 113, 127, 131, 137, 139, 149, 151, 157, 163, 167, 173, 179, 181, 191, 193, 197, 199, 211, 223, 227, 229, 233, 239, 241, 251];
  for (const p of medPrimes) comps.push({ p, m: p });
  return comps;
}

function main() {
  const t0 = Date.now();
  const comps = buildComponents();
  for (const c of comps) {
    c.S = maskSet(c.m);
    c.arr = [...c.S.keys()];
    c.soloW = maxhitsArr(c.arr, CUTW);
  }
  console.log('W=' + W + ' mask sets (antichain-pruned) built (' + (Date.now() - t0) + ' ms)');
  console.log('solo/antichain-size: ' + comps.map(c => c.m + ':' + c.soloW + '/' + c.arr.length).join(' '));

  // sanity: mask-method vs published values
  const byM = new Map(comps.map(c => [c.m, c]));
  function maskMaxhits(mods, w) {
    const cut = (1 << w) - 1;
    let T = [(1 << w) - 1];
    for (const m of mods) T = foldFast(T, byM.get(m).arr);
    return maxhitsArr(T, cut);
  }
  const pub = {
    16: [[63, [9, 7], 9], [441, [9, 49], 8], [693, [9, 7, 11], 8]],
    17: [[63, [9, 7], 10], [441, [9, 49], 9]],
    18: [[63, [9, 7], 10], [441, [9, 49], 9]],
    19: [[63, [9, 7], 10], [441, [9, 49], 10]],
    20: [[63, [9, 7], 10], [441, [9, 49], 10]],
  }[W] || [];
  let sane = true;
  for (const [M, mods, want] of pub) {
    const got = maskMaxhits(mods, W);
    if (got !== want) sane = false;
    console.log('SANITY M=' + M + ' W=' + W + ' mask=' + got + ' published=' + want + (got === want ? ' OK' : ' MISMATCH'));
  }
  if (!sane) { console.log('SANITY FAILED'); process.exit(1); }

  const knownMin = { 16: 8, 17: 9, 18: 9, 19: 10, 20: 10 }[W] || W;
  const knownMods = [9, 49];
  const tgt = { 16: 7, 17: 8, 18: 8, 19: 9, 20: 9 }[W];
  const minSolo = Math.min(...comps.map(c => c.soloW));
  const universe = comps.filter(c => c.soloW <= minSolo + 3)
    .sort((a, b) => a.soloW - b.soloW || a.m - b.m);
  console.log('universe (' + universe.length + ' comps, solo<=' + (minSolo + 3) + '): ' +
    universe.map(c => c.m + ':' + c.soloW).join(' '));

  const primes = [];
  const byPrime = new Map();
  for (const c of universe) {
    if (!byPrime.has(c.p)) { byPrime.set(c.p, []); primes.push(c.p); }
    byPrime.get(c.p).push(c);
  }

  let best = { h: knownMin, comps: knownMods.slice(), M: 441 };
  const atBest = [];
  let nodes = 0, edges = 0, aborted = false;

  function dfs(pi, Tarr, h, chosen, M) {
    nodes++;
    if (nodes % 500 === 0 && Date.now() - t0 > MAXMS) {
      if (!aborted) console.log('TIME CAP hit at nodes=' + nodes + ' - aborting DFS (heuristic coverage disclosed)');
      aborted = true;
    }
    if (aborted) return;
    if (h < best.h || (h === best.h && M < best.M)) {
      best = { h, comps: chosen.slice(), M };
      console.log('NEW BEST h=' + h + ' M=' + M + ' comps=[' + chosen.join(',') + '] nodes=' + nodes + ' t=' + (Date.now() - t0) + 'ms');
    }
    if (h === best.h && chosen.length > 0) {
      atBest.push({ h, comps: chosen.slice(), M });
      if (atBest.length > 2000) atBest.shift();
    }
    const pruneH = Math.min(knownMin + 3, best.h + 3);
    for (let i = pi; i < primes.length; i++) {
      for (const c of byPrime.get(primes[i])) {
        edges++;
        const T2 = foldFast(Tarr, c.arr);
        const h2 = maxhitsArr(T2, CUTW);
        if (h2 > pruneH) continue;
        dfs(i + 1, T2, h2, chosen.concat([c.m]), M * c.m);
      }
    }
    if (nodes % 2000 === 0) console.log('...nodes=' + nodes + ' edges=' + edges + ' t=' + (Date.now() - t0) + 'ms');
  }
  dfs(0, [CUTW], W, [], 1);
  console.log('phase 1 done: nodes=' + nodes + ' edges=' + edges + ' aborted=' + aborted +
    ' best h=' + best.h + ' M=' + best.M + ' comps=[' + best.comps.join(',') + '] (' + (Date.now() - t0) + ' ms)');

  // phase 2: extend best-level nodes with every full-list component (iterative)
  // (needs the folded arrays; rebuild per node on demand)
  const seenP2 = new Set();
  let worklist = atBest.filter(n => n.h === best.h && n.comps.length > 0);
  let p2folds = 0, pass = 0;
  while (worklist.length > 0 && best.h > tgt) {
    pass++;
    const next = [];
    for (const node of worklist) {
      // rebuild node's folded array (cheap, few comps)
      let Tarr = [CUTW];
      for (const m of node.comps) Tarr = foldFast(Tarr, byM.get(m).arr);
      for (const c of comps) {
        if (node.M % c.p === 0) continue;
        const key = node.comps.join(',') + '|' + c.m;
        if (seenP2.has(key)) continue;
        seenP2.add(key);
        p2folds++;
        const T2 = foldFast(Tarr, c.arr);
        const h2 = maxhitsArr(T2, CUTW);
        if (h2 < best.h) {
          const comps2 = node.comps.concat([c.m]);
          const M2 = node.M * c.m;
          best = { h: h2, comps: comps2, M: M2 };
          next.push({ h: h2, comps: comps2, M: M2 });
          console.log('PHASE2 IMPROVE h=' + h2 + ' M=' + M2 + ' comps=[' + comps2.join(',') + '] t=' + (Date.now() - t0) + 'ms');
        }
      }
    }
    worklist = next;
  }
  console.log('W=' + W + ' FINAL maxhits=' + best.h + ' M=' + best.M + ' comps=[' + best.comps.join(',') + ']');
  console.log('phase-2: passes=' + pass + ' folds=' + p2folds + ' atBest=' + atBest.length);

  // witness recovery for the final best (witnessed refold)
  let T = new Map([[CUTW, []]]);
  for (const m of best.comps) T = foldWit(T, byM.get(m).S);
  let bm = null, bh = -1;
  for (const [t, wt] of T) {
    const n = popcount(t & CUTW);
    if (n > bh) { bh = n; bm = t; }
  }
  const wchain = T.get(bm);
  if (best.comps.length > 0 && wchain && wchain.length === best.comps.length) {
    const { R, c } = crtCombine(wchain, best.comps);
    const SQs = best.comps.map(m => squaresMod(m));
    let dh = 0;
    for (let k = 0; k < W; k++) {
      let hit = true;
      for (let i = 0; i < best.comps.length; i++) {
        const m = best.comps[i];
        const v = ((c % m) + 2 * k) % m;
        let d = (R - (v * v) % m) % m;
        if (d < 0) d += m;
        if (!SQs[i][d]) { hit = false; break; }
      }
      if (hit) dh++;
    }
    let line = 'witness R=' + R + ' c=' + c + ' mod ' + best.M +
      ' hits=' + dh + ' (mask popcount=' + bh + ') component-wise ' + (dh === bh ? 'OK' : 'MISMATCH');
    if (best.M <= 2000000) {
      const SQ = squaresMod(best.M);
      let dh2 = 0;
      for (let k = 0; k < W; k++) {
        const v = ((c % best.M) + 2 * k) % best.M;
        let d = (R - (v * v) % best.M) % best.M;
        if (d < 0) d += best.M;
        if (SQ[d]) dh2++;
      }
      line += ' | single-QR0(M) hits=' + dh2 + ' ' + (dh2 === bh ? 'OK' : 'MISMATCH');
    }
    console.log(line);
  } else {
    console.log('no witness chain (best is the seeded known product [9,49])');
  }
  console.log('done in ' + (Date.now() - t0) + ' ms');
}

main();
