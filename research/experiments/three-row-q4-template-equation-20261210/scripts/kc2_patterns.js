// kc2_patterns.js: census of (A,B) 3-set pairs with |P(A) cap P(B)| = 2,
// classified by the position pattern of the two common pair sums.
//   PA = (p1<p2<p3) pair sums of A, PB = (q1<q2<q3) pair sums of B.
//   The two common values x<y sit at positions (i1<i2) in PA and (j1<j2)
//   in PB; the pattern is (i1,i2;j1,j2) -- 9 possibilities.
// For each pattern we count (A,B) pairs (A,B 3-subsets of [0,s], no
// normalization here -- this isolates the pair structure from the span
// bookkeeping) and print the parity-split difference tables to see which
// patterns carry the arithmetic irregularity observed in kc2_count.js.

'use strict';

function main() {
  const SMAX = parseInt(process.env.SMAX || '22', 10);
  const patCounts = {};
  for (let s = 2; s <= SMAX; s++) {
    const subs = [], P = [];
    for (let a = 0; a <= s; a++) for (let b = a + 1; b <= s; b++) for (let c = b + 1; c <= s; c++) {
      subs.push([a, b, c]);
      P.push([a + b, a + c, b + c]);
    }
    const cnt = {};
    for (let i = 0; i < subs.length; i++) {
      const PA = P[i];
      for (let j = 0; j < subs.length; j++) {
        if (i === j) continue;
        const PB = P[j];
        // common values
        const com = [];
        for (const x of PA) if (PB.indexOf(x) >= 0) com.push(x);
        if (com.length !== 2) continue;
        const i1 = PA.indexOf(com[0]) + 1, i2 = PA.indexOf(com[1]) + 1;
        const j1 = PB.indexOf(com[0]) + 1, j2 = PB.indexOf(com[1]) + 1;
        const key = i1 + '' + i2 + ';' + j1 + '' + j2;
        cnt[key] = (cnt[key] || 0) + 1;
      }
    }
    const keys = Object.keys(cnt).sort();
    console.log('s=' + s + ' ' + keys.map(k => k + '=' + cnt[k]).join(' ') + ' total=' + keys.reduce((a, k) => a + cnt[k], 0));
    for (const k of keys) (patCounts[k] = patCounts[k] || [])[s] = cnt[k];
  }
  // difference tables per pattern per parity (only patterns with >= 6 points)
  console.log('# diff tables (parity 0 = even s, parity 1 = odd s), 3rd differences:');
  for (const k of Object.keys(patCounts).sort()) {
    for (const par of [0, 1]) {
      const seq = [];
      for (let s = 2; s <= SMAX; s++) if (s % 2 === par && patCounts[k][s] !== undefined) seq.push(patCounts[k][s]);
      if (seq.length < 6) continue;
      const d1 = [], d2 = [], d3 = [];
      for (let i = 0; i + 1 < seq.length; i++) d1.push(seq[i + 1] - seq[i]);
      for (let i = 0; i + 1 < d1.length; i++) d2.push(d1[i + 1] - d1[i]);
      for (let i = 0; i + 1 < d2.length; i++) d3.push(d2[i + 1] - d2[i]);
      console.log('# pattern ' + k + ' par=' + par + ' n=' + seq.length + ' d3=' + d3.join(' '));
    }
  }
}

main();
