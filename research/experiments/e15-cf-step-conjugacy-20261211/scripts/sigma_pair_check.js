#!/usr/bin/env node
// sigma_pair_check.js — independent-generation reproduction check (Amendment 1)
//
// The "pair" walkers (16:02Z lane) are fresh instances of the same
// deterministic walk. Their ckpt backup diffs for cycles #7..#10 are compared
// byte-for-byte (as sets) with the base publication data (main-generation
// extraction), then the σ witness counts are recomputed on the pair sets.
// Result documented in the base publication V2: w6j #8↔#9 = 6+6 witnesses,
// w6g #8↔#9 = 1+1; this script shows the fresh generation reproduces both,
// plus the w6g #7 intra-pair count (2), with identical cycle sets.
// Note: pair ckpts record assigned states WITHOUT steps (plain strings),
// so the step-sum signature is not computable on the pair generation; the
// set-identity + witness-count reproduction is the claim tested here.
'use strict';
const fs = require('fs');
const crypto = require('crypto');
const DATA = 'data/';

function sigma(D, P, Q) { const N = D - P * P; if (N % Q !== 0n) return null; const Q2 = N / Q; return Q2 > 0n ? [P, Q2] : null; }
const key = (st) => `${st[0]}/${st[1]}`;
function parseState(s) { const i = s.indexOf('/'); return [BigInt(s.slice(0, i)), BigInt(s.slice(i + 1))]; }
function branchD(sign, p, q) {
  const P = p * q, C = sign === 'pos' ? p - q : p + q, eps = sign === 'pos' ? 1n : -1n;
  return (9n * P + eps * 2n * C * C) * P;
}
const sha = (s) => crypto.createHash('sha256').update(s).digest('hex').slice(0, 16);

let bad = 0;
for (const [fam, sign, p, q] of [['w6g', 'neg', 1338397n, 1020548n], ['w6j', 'neg', 2992580n, 1533781n]]) {
  const D = branchD(sign, p, q);
  console.log(`\n${fam}: pair-generation vs base-publication sets (cycles #7..#10)`);
  const sets = {}, pairSets = {};
  for (let k = 7; k <= 10; k++) {
    sets[k] = fs.readFileSync(`${DATA}${fam}-S${k}.txt`, 'utf8');
    pairSets[k] = fs.readFileSync(`${DATA}${fam}-pair-S${k}.txt`, 'utf8');
    const same = sha(sets[k].split('\n').sort().join('\n')) === sha(pairSets[k].split('\n').sort().join('\n'));
    console.log(`  #${k}: base ${sets[k].split('\n').filter(Boolean).length} states (sha ${sha(sets[k])}), pair ${pairSets[k].split('\n').filter(Boolean).length} states (sha ${sha(pairSets[k])}), set-identical: ${same ? 'YES' : 'NO'}`);
    if (!same) bad++;
  }
  const img = new Map();
  for (let k = 7; k <= 10; k++) for (const st of pairSets[k].split('\n').filter(Boolean)) {
    const [P, Q] = parseState(st);
    const im = sigma(D, P, Q);
    img.set(st, im ? key(im) : null);
  }
  console.log('  pair-generation witness counts:');
  for (let k = 7; k <= 10; k++) {
    const S = new Set(pairSets[k].split('\n').filter(Boolean));
    let n = 0;
    for (const st of S) if (img.get(st) && S.has(img.get(st))) n++;
    console.log(`    #${k} intra: ${n}`);
  }
  const S8 = new Set(pairSets[8].split('\n').filter(Boolean)), S9 = new Set(pairSets[9].split('\n').filter(Boolean));
  const c89 = [...S8].filter(st => img.get(st) && S9.has(img.get(st))).length;
  const c98 = [...S9].filter(st => img.get(st) && S8.has(img.get(st))).length;
  console.log(`    #8->#9: ${c89}, #9->#8: ${c98}`);
  // expected from base publication V2 + amendment intra results
  const exp = fam === 'w6j' ? { intra7: 0, c89: 6, c98: 6 } : { intra7: 2, c89: 1, c98: 1 };
  const got7 = (() => { const S = new Set(pairSets[7].split('\n').filter(Boolean)); let n = 0; for (const st of S) if (img.get(st) && S.has(img.get(st))) n++; return n; })();
  const ok = got7 === exp.intra7 && c89 === exp.c89 && c98 === exp.c98;
  console.log(`  reproduction vs expected (intra7=${exp.intra7}, 8->9=${exp.c89}, 9->8=${exp.c98}): ${ok ? 'EXACT MATCH' : 'MISMATCH'}`);
  if (!ok) bad++;
}
console.log(`\nSIGMA_PAIR_BAD=${bad}`);
process.exit(bad ? 1 : 0);
