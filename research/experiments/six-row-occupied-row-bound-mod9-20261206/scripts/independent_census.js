#!/usr/bin/env node
'use strict';
/*
 * Independent census check of the mod-9 window theorem's consequences (K1728).
 *
 * For m = MMIN..MMAX this script enumerates, independently of the published
 * census.js, all circles (R, b, s) on the 6 x m board that can carry >= 7
 * points, and verifies:
 *   (C1) no circle has >= 9 board points (mod-9 theorem corollary),
 *   (C2) no enumerated circle has >= 5 integer-chord rows,
 *   (C3) every 7-point circle has exactly 4 chord rows, pattern 2221
 *        (three 2-point rows + one 1-point row: tangent or clipped),
 *   (C4) every 8-point circle has exactly 4 chord rows, pattern 2222,
 *   (C5) tangent 7-point count == 2(m-10) (K1724),
 *   (C6) non-tangent 7-point count == NT(m) from the 96 published
 *        families (K1726), read from families-t25000.tsv.
 *
 * Enumeration completeness for >= 7-point circles (no theorem assumed):
 *  - a circle with >= 7 board points has a row with 2 points, hence
 *    s = x1 + x2 in [0, 2(m-1)]  (P1-style),
 *  - with s in [0, 2(m-1)] every chord of the circle is <= 2(m-1)
 *    (2-point rows: t = 2|x1-x2|; left clip: t <= 2(m-1)-s; right clip: t <= s),
 *  - the circle has >= 4 chord rows (pigeonhole), so it is reconstructed
 *    from at least one seed (y1, y2, t1, t2) with t1, t2 <= 2(m-1) via
 *    d1 = (t1^2 - t2^2 - 4D^2) / (4D), b = 2y1 - d1, R = t1^2 + d1^2.
 * The seed loop covers every (y1<y2, t1, t2 <= 2(m-1)) with integral d1,
 * then loops s in [0, 2(m-1)] and dedupes (R, b, s).
 */
const fs = require('fs');
const path = require('path');

const MMIN = parseInt(process.argv[2] || '11', 10);
const MMAX = parseInt(process.argv[3] || '30', 10);
const TSV = process.argv[4] || path.join(__dirname, 'families-t25000.tsv');

// --- published family table (K1726, families-t25000.tsv) ---
const famLines = fs.readFileSync(TSV, 'utf8').trim().split('\n').slice(1);
const fams = famLines.map(l => {
  const c = l.split('\t');
  return { R: BigInt(c[0]), b: BigInt(c[1]), w: parseInt(c[4], 10), m0: parseInt(c[5], 10) };
});
if (fams.length !== 96) { console.error('family table must have 96 rows, got ' + fams.length); process.exit(1); }
function NT(m) {
  let s = 0;
  for (const f of fams) if (m >= f.m0) s += 2 * Math.min(f.w, m - f.m0 + 1);
  return s;
}

// --- integer sqrt (exact) ---
function isqrt(n) { // n >= 0n BigInt
  if (n < 0n) throw new Error('neg');
  let x = BigInt(Math.floor(Math.sqrt(Number(n)))) + 1n;
  while (x * x > n) x -= 1n;
  while ((x + 1n) * (x + 1n) <= n) x += 1n;
  return x;
}

function censusForM(m) {
  const T = 2 * (m - 1); // max chord
  const rbSet = new Set(); // "R,b"
  const rbList = [];
  // seeds over row pairs and chords
  for (let y1 = 0; y1 < 5; y1++) {
    for (let y2 = y1 + 1; y2 <= 5; y2++) {
      const D = y2 - y1;
      const d2base = 4n * BigInt(D) * BigInt(D);
      const denom = 4n * BigInt(D);
      for (let t1 = 0; t1 <= T; t1++) {
        const t1sq = BigInt(t1) * BigInt(t1);
        for (let t2 = 0; t2 <= T; t2++) {
          const num = t1sq - BigInt(t2) * BigInt(t2) - d2base;
          if (num % denom !== 0n) continue;
          const d1 = num / denom;
          const b = BigInt(2 * y1) - d1;
          const R = t1sq + d1 * d1;
          const key = R.toString() + ',' + b.toString();
          if (!rbSet.has(key)) { rbSet.add(key); rbList.push([R, b]); }
        }
      }
    }
  }
  // point counting per (R, b, s)
  const stats = {
    maxPoints: 0, maxChordRows: 0,
    circles7: 0, circles7tangent: 0, circles8: 0,
    badPattern: [], chordRowViolation: [], pointViolation: [],
  };
  for (const [R, b] of rbList) {
    const chords = []; // {y, t}
    for (let y = 0; y <= 5; y++) {
      const d = BigInt(2 * y) - b;
      const rem = R - d * d;
      if (rem < 0n) continue;
      const t = isqrt(rem);
      if (t * t === rem) chords.push({ y, t });
    }
    if (chords.length > stats.maxChordRows) stats.maxChordRows = chords.length;
    if (chords.length >= 5) stats.chordRowViolation.push([R, b, chords.length]);
    for (let s = 0; s <= T; s++) {
      const sPar = ((s % 2) + 2) % 2;
      let pts = 0; let tangentPt = false;
      const perRow = [];
      for (const { y, t } of chords) {
        if (t === 0n) {
          if (s % 2 === 0) {
            const x = s / 2;
            if (x >= 0 && x <= m - 1) { pts += 1; tangentPt = true; perRow.push(1); }
          }
          continue;
        }
        if ((Number(t) % 2) !== sPar) continue; // no lattice points in this row
        const x1 = (s - Number(t)) / 2, x2 = (s + Number(t)) / 2;
        let c = 0;
        if (x1 >= 0 && x1 <= m - 1) c++;
        if (x2 >= 0 && x2 <= m - 1) c++;
        pts += c; if (c > 0) perRow.push(c);
      }
      if (pts > stats.maxPoints) stats.maxPoints = pts;
      if (pts >= 9) stats.pointViolation.push([R, b, s, pts]);
      if (pts === 7) {
        stats.circles7++;
        if (tangentPt) stats.circles7tangent++;
        const sorted = perRow.slice().sort((a, b2) => a - b2).join('');
        if (sorted !== '1222') stats.badPattern.push([R, b, s, perRow.join('')]);
        if (chords.length !== 4) stats.badPattern.push([R, b, s, 'chordRows=' + chords.length]);
      }
      if (pts === 8) {
        stats.circles8++;
        const sorted = perRow.slice().sort((a, b2) => a - b2).join('');
        if (sorted !== '2222') stats.badPattern.push([R, b, s, 'eight:' + perRow.join('')]);
        if (chords.length !== 4) stats.badPattern.push([R, b, s, 'eight:chordRows=' + chords.length]);
      }
    }
  }
  return stats;
}

function main() {
  let allOk = true;
  console.log(`m\t7pt\ttangent\tnontgt\tformula_NT\t2(m-10)\t8pt\tmaxPts\tmaxChordRows`);
  for (let m = MMIN; m <= MMAX; m++) {
    const st = censusForM(m);
    const fNT = NT(m);
    const fT = 2 * (m - 10);
    const ok = st.circles7tangent === fT && (st.circles7 - st.circles7tangent) === fNT &&
      st.maxPoints <= 8 && st.maxChordRows <= 4 &&
      st.badPattern.length === 0 && st.chordRowViolation.length === 0 && st.pointViolation.length === 0;
    if (!ok) allOk = false;
    const vj = JSON.stringify({ bad: st.badPattern.slice(0, 3), cr: st.chordRowViolation.slice(0, 3), pv: st.pointViolation.slice(0, 3) },
      (k, v) => typeof v === 'bigint' ? v.toString() : v);
    console.log(`${m}\t${st.circles7}\t${st.circles7tangent}\t${st.circles7 - st.circles7tangent}\t${fNT}\t${fT}\t${st.circles8}\t${st.maxPoints}\t${st.maxChordRows}${ok ? '' : '\tVIOLATIONS: ' + vj}`);
  }
  console.log(allOk ? 'CENSUS CHECK: ALL PASS (C1-C6)' : 'CENSUS CHECK: VIOLATIONS FOUND');
  process.exit(allOk ? 0 : 1);
}
main();
