// patch_canon65b.js — derive canon65b.js from canon65.js (published blobs) by
// exact string replacement. Adds the budget-coupled displacement prunes P1/P2
// (canon65b experiment, 1100z session). Run: node patch_canon65b.js
// Verifies each replacement occurs exactly once. Output sha256 is printed.
const fs = require('fs');
const crypto = require('crypto');
let src = fs.readFileSync('canon65.js', 'utf8');
const edits = [];
function rep(oldS, newS, tag) {
  const n = src.split(oldS).length - 1;
  if (n !== 1) throw new Error('PATCH ' + tag + ': expected 1 occurrence, found ' + n);
  src = src.replace(oldS, newS);
  edits.push(tag);
}
// (1) buildCaseTables: suffix coordinate sums + prefix flo sums
rep(`  return { bound, effBound, extraC, fd, order, fflo, fvx, fvy, nF, need, nE, TX, TY, threshold, SM, mnX, mxX, mnY, mxY, angIdx, angPin, angCX, angCY };
}`,
`  // canon65b additions: suffix coordinate sums and prefix flo sums for the
  // budget-coupled displacement prunes (P1/P2). All values are exact integers
  // (Int32 coordinate sums; Float64 flo sums stay far below 2^53).
  const SUFx = new Int32Array(nF + 1), SUFy = new Int32Array(nF + 1);
  for (let i = nF - 1; i >= 0; i--) { SUFx[i] = SUFx[i + 1] + fvx[i]; SUFy[i] = SUFy[i + 1] + fvy[i]; }
  const preflo = new Float64Array(nF + 1);
  for (let i = 0; i < nF; i++) preflo[i + 1] = preflo[i] + fflo[i];
  return { bound, effBound, extraC, fd, order, fflo, fvx, fvy, nF, need, nE, TX, TY, threshold, SM, mnX, mxX, mnY, mxY, angIdx, angPin, angCX, angCY, SUFx, SUFy, preflo };
}`, 'tables');
// (2) runCaseCanon destructure
rep(`  const { extraC, order, fflo, fvx, fvy, nF, nE, effBound, threshold, SM, mnX, mxX, mnY, mxY, angIdx, angPin, angCX, angCY, TX, TY } = T;`,
    `  const { extraC, order, fflo, fvx, fvy, nF, nE, effBound, threshold, SM, mnX, mxX, mnY, mxY, angIdx, angPin, angCX, angCY, TX, TY, SUFx, SUFy, preflo, need } = T;`, 'destructure');
// (3) flags in runCaseCanon (identified by the canon-only closedSets line above)
rep(`  const closedSets = opts.recordClosedSets ? [] : null;
  const useSumPrune = opts.noSumPrune ? 0 : 1;
  const capNodes = (opts.maxNodes !== undefined) ? opts.maxNodes : Infinity;`,
`  const closedSets = opts.recordClosedSets ? [] : null;
  const useSumPrune = opts.noSumPrune ? 0 : 1;
  // canon65b: budget-coupled displacement prunes (default ON; opts.noChordR disables).
  //  P1 (chord side): future chord positions (skips among i..nF-1) must sum to
  //     (SUFx[i]-(TX-sx), SUFy[i]-(TY-sy)) exactly at closure; their flo budget is
  //     R = effBound - (preflo[i]-s) (total chord budget minus flo already spent),
  //     and |sum| <= sum|c| <= (R + ncf)/1e12 (each floor(|v|*1e12) loses < 1).
  //     Violation => no completion within budget can close => prune.
  //     ncf = need - (i - cnt) = future chord count; ncf < 0 (too many chords
  //     already skipped) also prunes via negative R.
  //  P2 (taken side): future taken positions (rem = nE - cnt) must sum to
  //     (TX-sx, TY-sy); their flo sum is at most SM[i][rem] (rem largest of the
  //     flo-descending tail), so |sum| <= (SM + rem)/1e12.
  //  Both use Math.sqrt with +1 absolute slack so Float64 rounding can only make
  //  the prune weaker, never unsound. Closed/closedMultSum/cyclic are invariant;
  //  only leaves/nodes diagnostics change.
  const useChordR = opts.noChordR ? 0 : 1;
  const effBoundNum = Number(effBound);
  const capNodes = (opts.maxNodes !== undefined) ? opts.maxNodes : Infinity;`, 'flags');
// (4) dfs prune block (canon dfs identified by the xy2 variable)
rep(`    if (useSumPrune) {
      const base = i * (nE + 1) + rem;
      const nx = sx + mnX[base], xx = sx + mxX[base];
      if (nx > TX || xx < TX) return;
      const ny = sy + mnY[base], xy2 = sy + mxY[base];
      if (ny > TY || xy2 < TY) return;
    }`,
`    if (useChordR) {
      // P1: chord-budget-coupled bound on the required future chord displacement.
      //     Future chords (skips among positions i..nF-1) must sum to
      //     (SUFx[i]-(TX-sx), SUFy[i]-(TY-sy)); |sum| <= sum|c| <= (R+ncf)/1e12.
      const ncf = need - (i - cnt);
      const R = effBoundNum - (preflo[i] - s) + ncf + 1; // +1: sqrt rounding slack
      const cx = SUFx[i] - TX + sx, cy = SUFy[i] - TY + sy;
      if (Math.sqrt(cx * cx + cy * cy) * 1e12 > R) return;
      // P2: max-remaining-flo bound on the required future taken displacement.
      //     Future taken (rem positions) sum to (TX-sx, TY-sy); flo <= SM[i][rem].
      const sm = SM[i * (nE + 1) + rem] + rem + 1; // +1: sqrt rounding slack
      const dx = TX - sx, dy = TY - sy;
      if (Math.sqrt(dx * dx + dy * dy) * 1e12 > sm) return;
    }
    if (useSumPrune) {
      const base = i * (nE + 1) + rem;
      const nx = sx + mnX[base], xx = sx + mxX[base];
      if (nx > TX || xx < TX) return;
      const ny = sy + mnY[base], xy2 = sy + mxY[base];
      if (ny > TY || xy2 < TY) return;
    }`, 'dfs-prune');
// (5) modeCanonRun65: --nochordr flag + pass-through
rep(`  const bgi = args.indexOf('--budget-ms'); const budgetMs = bgi >= 0 ? +args[bgi + 1] : 240000;
  const plan = [];`,
`  const bgi = args.indexOf('--budget-ms'); const budgetMs = bgi >= 0 ? +args[bgi + 1] : 240000;
  const ncrIdx = args.indexOf('--nochordr'); const nochordR = ncrIdx >= 0;
  const plan = [];`, 'run65-flag');
rep(`      const r = runCaseCanon(65, 65, row.k, row.extras, DOM65B, { recordCyclic: true, forcePrefix: prefix, maxNodes });
      if (!r.complete) { console.error('  [run65 rep ' + row.rep + ' prefix ' + pstr + ' ABORTED at maxNodes=' + maxNodes + ' nodes=' + r.nodes + ']'); continue; }`,
`      const r = runCaseCanon(65, 65, row.k, row.extras, DOM65B, { recordCyclic: true, forcePrefix: prefix, maxNodes, noChordR: nochordR });
      if (!r.complete) { console.error('  [run65 rep ' + row.rep + ' prefix ' + pstr + ' ABORTED at maxNodes=' + maxNodes + ' nodes=' + r.nodes + ']'); continue; }`, 'run65-pass');
// (6) modeCanonSlice65: --nochordr flag + pass-through
rep(`  const ti = args.indexOf('--thresh'); const thresh = ti >= 0 ? BigInt(args[ti + 1]) : 1000000000n;
  const mi = args.indexOf('--maxnodes'); const maxNodes = mi >= 0 ? +args[mi + 1] : 2.5e9;
  const bgi = args.indexOf('--budget-ms'); const budgetMs = bgi >= 0 ? +args[bgi + 1] : 240000;`,
`  const ti = args.indexOf('--thresh'); const thresh = ti >= 0 ? BigInt(args[ti + 1]) : 1000000000n;
  const mi = args.indexOf('--maxnodes'); const maxNodes = mi >= 0 ? +args[mi + 1] : 2.5e9;
  const bgi = args.indexOf('--budget-ms'); const budgetMs = bgi >= 0 ? +args[bgi + 1] : 240000;
  const ncrIdx = args.indexOf('--nochordr'); const nochordR = ncrIdx >= 0;`, 'slice65-flag');
rep(`      const r = runCaseCanon(65, 65, k, extras, DOM65B, { recordCyclic: true, forcePrefix: prefix, maxNodes });
      if (r.complete) {`,
`      const r = runCaseCanon(65, 65, k, extras, DOM65B, { recordCyclic: true, forcePrefix: prefix, maxNodes, noChordR: nochordR });
      if (r.complete) {`, 'slice65-pass');
fs.writeFileSync('canon65b.js', src);
const h = crypto.createHash('sha256').update(src).digest('hex');
console.log(JSON.stringify({ mode: 'patch_canon65b', edits, bytes: Buffer.byteLength(src), sha256: h }));
