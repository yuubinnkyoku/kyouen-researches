// kc2_count.js: per-key counts N_key(1,0,2)(s), N_key(1,1,2)(s) for the
// (2,3,3) family via direct column combinatorics.
//
// Justification (K2106): by the activity theorem (kA+kB>=1 and kC>=2 =>
// active) every class with profile (1,0,2)/(0,1,2)/(1,1,2) is active, and
// the per-key count is independent of which row hosts the 2-row (pure
// column-data relabeling; normalization acts on columns only). Hence for
// one key ('2,3,3'):
//   N_key(1,0,2)(s) = # { ({u,v}, A, B) : A,B 3-subsets of [0,s],
//       |P(A) cap P(B)| = 2, u+v in P(A) \ P(B), union min 0 max s }
//   N_key(1,1,2)(s) = same with u+v in P(A) cap P(B)
//   N_key(0,1,2)(s) = same with u+v in P(B) \ P(A)   (mirror cross-check)
// and the published aggregates are 3x these (b233_taxonomy_4_15.log).
//
// With theorem QP233 (K2106 amend 2) the (1,1,3) per-key count is the closed
// form N_key(1,1,3)(s) = 8k^2-8k+3 (s=2k) / 8k^2+2k (s=2k+1), and by lemma
// L233 the only contributing profiles are (1,0,2),(0,1,2),(1,1,2),(1,1,3)
// with C3 = 1/1/3/8, so
//   B_comp3(s) = 6*n102 + 9*n112 + 24*n113
// is computed here for s=2..SMAX and cross-checked against the published
// B_comp3 column s=2..14 (K2104 amend 4 / K2106 amend 1: 72/504/1164/3060/
// 5160/9984/13932/23196/29760/44604/54744/76452/90468), extending it.
//
// Note |P(A) cap P(B)| = 2 leaves exactly one sum in each of P(A)\P(B)
// and P(B)\P(A), and two common sums. Pair-sum sets are injective
// (K233/L233), so A = B would give intersection 3 (excluded).

'use strict';

function main() {
  const SMAX = parseInt(process.env.SMAX || '24', 10);
  const PUB102 = { 3: 24, 4: 84, 5: 216, 6: 456, 7: 852, 8: 1332, 9: 2136, 10: 2970, 11: 4302, 12: 5610, 13: 7590, 14: 9432 };
  const PUB112 = { 3: 72, 4: 180, 5: 588, 6: 1008, 7: 2136, 8: 2964, 9: 5220, 10: 6636, 11: 10320, 12: 12564, 13: 18024, 14: 21156 };
  const PUBB3 = { 2: 72, 3: 504, 4: 1164, 5: 3060, 6: 5160, 7: 9984, 8: 13932, 9: 23196, 10: 29760, 11: 44604, 12: 54744, 13: 76452, 14: 90468 };
  const n113 = (s) => (s % 2 === 0 ? 8 * (s / 2) * (s / 2) - 8 * (s / 2) + 3 : 8 * ((s - 1) / 2) * ((s - 1) / 2) + 2 * ((s - 1) / 2));
  const rows = [];
  let viol = 0;
  for (let s = 2; s <= SMAX; s++) {
    // enumerate 3-subsets of [0,s] with their pair-sum sets
    const subs = [], P = [];
    for (let a = 0; a <= s; a++) for (let b = a + 1; b <= s; b++) for (let c = b + 1; c <= s; c++) {
      subs.push([a, b, c]);
      P.push([a + b, a + c, b + c]);
    }
    let n102 = 0, n112 = 0, n012 = 0;
    for (let i = 0; i < subs.length; i++) {
      const A = subs[i], PA = P[i];
      const mnA = A[0], mxA = A[2];
      for (let j = 0; j < subs.length; j++) {
        const B = subs[j], PB = P[j];
        // |PA cap PB| = 2 ?
        let common = 0; const com = [0, 0];
        for (let x = 0; x < 3; x++) {
          if (PB[0] === PA[x] || PB[1] === PA[x] || PB[2] === PA[x]) { if (common < 2) com[common] = PA[x]; common++; }
        }
        if (common !== 2) continue;
        const mnAB = Math.min(mnA, B[0]), mxAB = Math.max(mxA, B[2]);
        // count 2-rows by required sum
        const cnt2 = (sum) => {
          let c = 0;
          const umax = Math.min(Math.floor((sum - 1) / 2), s);
          for (let u = Math.max(0, sum - s); u <= umax; u++) {
            const v = sum - u;
            if (v > s || v <= u) continue;
            if (Math.min(mnAB, u) === 0 && Math.max(mxAB, v) === s) c++;
          }
          return c;
        };
        let tA = 0, tB = 0, nA = 0, nB = 0;
        for (let x = 0; x < 3; x++) {
          const px = PA[x];
          if (!(PB[0] === px || PB[1] === px || PB[2] === px)) { tA = px; nA++; }
          const qx = PB[x];
          if (!(PA[0] === qx || PA[1] === qx || PA[2] === qx)) { tB = qx; nB++; }
        }
        if (nA !== 1 || nB !== 1) { console.error('BAD split s=' + s); process.exit(1); }
        n112 += cnt2(com[0]) + cnt2(com[1]);
        n102 += cnt2(tA);
        n012 += cnt2(tB);
      }
    }
    let ok = true;
    if (PUB102[s] !== undefined && 3 * n102 !== PUB102[s]) { ok = false; viol++; }
    if (PUB112[s] !== undefined && 3 * n112 !== PUB112[s]) { ok = false; viol++; }
    if (n102 !== n012) { ok = false; viol++; }
    const b3 = 6 * n102 + 9 * n112 + 24 * n113(s);
    if (PUBB3[s] !== undefined && b3 !== PUBB3[s]) { ok = false; viol++; }
    rows.push({ s, k102: n102, k112: n112, k012: n012, ok });
    console.log('s=' + s + ' key(1,0,2)=' + n102 + ' (3x=' + 3 * n102 + ')' + (PUB102[s] !== undefined ? ' pub=' + PUB102[s] : '') +
      ' key(1,1,2)=' + n112 + ' (3x=' + 3 * n112 + ')' + (PUB112[s] !== undefined ? ' pub=' + PUB112[s] : '') +
      ' key(0,1,2)=' + n012 + ' B_comp3=' + b3 + (PUBB3[s] !== undefined ? ' (pub=' + PUBB3[s] + ')' : '') + (ok ? ' OK' : ' VIOL'));
  }
  // difference tables per parity for quasi-polynomial hunting
  for (const key of ['k102', 'k112']) {
    for (const par of [0, 1]) {
      const seq = rows.filter(r => r.s % 2 === par).map(r => r[key]);
      const tbl = [seq];
      while (tbl[tbl.length - 1].length > 2) {
        const prev = tbl[tbl.length - 1], d = [];
        for (let i = 0; i + 1 < prev.length; i++) d.push(prev[i + 1] - prev[i]);
        tbl.push(d);
      }
      console.log('# diff table ' + key + ' parity=' + par + ':');
      for (const t of tbl) console.log('#   ' + t.join(' '));
    }
  }
  console.log(viol === 0 ? 'KC2 COUNT ALL PASS (3x pub match s=3..14, mirror ok, s=2..' + SMAX + ')' : 'VIOL ' + viol);
}

main();
