#!/usr/bin/env node
// cube_fiber.js — w99 supplementary: cube-fiber criterion for f=3 collapse reduction.
// Self-contained (helpers copied verbatim from w98.js / w99.js). All computation exact.
//
// Lemma (set theory): pattern_3(r) = pattern_1(r^3) (Theorem F) and {r^3} = H (cube image),
// so image(pattern_3) = pattern_1(H). Hence
//     collapse_f3 = collapse_f1  <=>  pattern_1(H) = pattern_1(G)  <=>  every f=1 pattern fiber meets H.
// The script checks this for k=4..36, both sides (NPGL mod L, GSPLIT mod 2L), and for the
// 3|lambda(M) sides lists the f=1 patterns WITHOUT a cube representative (the patterns that
// die at f=3) with their fiber sizes. Cube membership is decided by the explicit image set.
'use strict';
function gcdSmall(a, b) { while (b) { const t = a % b; a = b; b = t; } return a; }
function powmod(b, e, m) { b = ((b % m) + m) % m; let r = 1; while (e > 0) { if (e & 1) r = (r * b) % m; b = (b * b) % m; e >>= 1; } return r; }
function primePowerFactors(n) { const r = []; let m = n; for (let i = 2n; i * i <= m; i++) { if (m % i === 0n) { let a = 0; while (m % i === 0n) { m /= i; a++; } r.push({ q: i, a }); } } if (m > 1n) r.push({ q: m, a: 1 }); return r; }
function carmichael(n) {
  let l = 1;
  for (const { q, a } of primePowerFactors(BigInt(n))) {
    let c;
    if (q === 2n) c = a === 1 ? 1 : a === 2 ? 2 : Math.pow(2, a - 2);
    else c = Number(q ** BigInt(a - 1) * (q - 1n));
    l = l / gcdSmall(l, c) * c;
  }
  return l;
}
function splitD(k) { const s = []; for (let d = 2; d <= k; d++) { for (let t = 1; t * d <= k; t++) { const rem = k - t * d; if (rem >= 0 && rem <= 2) { s.push(d); break; } } } return s; }
function nsDK(k) { const s = []; for (let d = 2; d <= k; d++) if (k % d === 0) s.push(d); return s; }
function lcmArr(arr) { let l = 1; for (const d of arr) l = l / gcdSmall(l, d) * d; return l; }
function coprimeClasses(M) { const r = []; for (let i = 1; i <= M; i++) if (gcdSmall(i, M) === 1) r.push(i); return r; }
function patternN(k, f, sD, nD, r) {
  const np = [];
  for (const d of sD) if (d >= 3) np.push(powmod(r, f, d) === 1 ? 1 : 0);
  for (const d of nD) if (d >= 3) np.push(powmod(r, f, d) === d - 1 ? 2 : 0);
  return np.join('');
}
function patternG(k, f, sD, nD, r) {
  const gp = [];
  for (const d of sD) gp.push(powmod(r, f, 2 * d) === 1 ? 1 : 0);
  for (const d of nD) gp.push(powmod(r, f, 2 * d) === 2 * d - 1 ? 1 : 0);
  return gp.join('');
}
const out = [];
out.push('# w99 cube_fiber: collapse_f3 = collapse_f1 (raw) <=> every f=1 pattern fiber meets the cube image H = {(Z/M)*^3}');
out.push('# k=4..36, both sides (NPGL mod L, GSPLIT mod 2L). For 3|lambda(M) sides: the f=1 patterns');
out.push('# WITHOUT a cube representative (dead at f=3) are listed with fiber sizes.');
out.push('# Lemma proof: pattern_3(r) = pattern_1(r^3) (Theorem F, K1574) and {r^3 : r in G} = H, so');
out.push('# image(pattern_3) = pattern_1(H); equality of collapse <=> pattern_1(H) = pattern_1(G).');
let ok = 0, bad = 0;
for (let k = 4; k <= 36; k++) {
  const sD = splitD(k), nD = nsDK(k), L = lcmArr([...new Set([...sD, ...nD])]);
  for (const side of ['N', 'G']) {
    const M = side === 'N' ? L : 2 * L;
    const lam = carmichael(M);
    const classes = coprimeClasses(M);
    const cubeSet = new Set(classes.map(r => powmod(r, 3, M)));
    const patf = (r) => side === 'N' ? patternN(k, 1, sD, nD, r) : patternG(k, 1, sD, nD, r);
    const pats = new Map();
    for (const r of classes) {
      const P = patf(r);
      if (!pats.has(P)) pats.set(P, { fiber: 0, cube: 0 });
      pats.get(P).fiber++;
      if (cubeSet.has(r)) pats.get(P).cube++;
    }
    const f1 = pats.size;
    const f3 = new Set([...cubeSet].map(h => patf(h))).size;
    const dead = [...pats.entries()].filter(([P, v]) => v.cube === 0);
    const allMeet = dead.length === 0;
    const eq = f1 === f3;
    if (eq === allMeet) ok++; else { bad++; out.push('CRITERION FAIL k=' + k + ' ' + side + ' f1=' + f1 + ' f3=' + f3 + ' dead=' + dead.length); }
    if (lam % 3 === 0) {
      out.push('k=' + k + ' ' + side + ' M=' + M + ' lambda=' + lam + ' collapse_f1=' + f1 + ' collapse_f3=' + f3 +
        (eq ? ' INVARIANT (all fibers meet H)' : ' REDUCED by ' + dead.length) +
        (dead.length ? ' | dead patterns: ' + dead.map(([P, v]) => P + '[' + v.fiber + ']').join(' ') : ''));
    }
  }
}
out.push('# criterion holds: ' + ok + ' OK, ' + bad + ' FAIL (k=4..36, both sides, 66 k-side pairs)');
process.stdout.write(out.join('\n') + '\n');
