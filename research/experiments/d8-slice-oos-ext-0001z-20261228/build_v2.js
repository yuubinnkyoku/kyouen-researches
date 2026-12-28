'use strict';
// Build claims_d8_v2.js from claims_d8.js by exact string replacements.
// Reconstructed after env reset; edits E1..E15 as executed in this session.
const fs = require('fs');
let src = fs.readFileSync('claims_d8.js', 'utf8');
const edits = [];
function edit(name, oldStr, newStr) {
  const count = src.split(oldStr).length - 1;
  if (count !== 1) { console.error('EDIT FAIL (' + name + '): occurrences=' + count); process.exit(1); }
  src = src.replace(oldStr, newStr);
  edits.push(name);
}

// E1: [3^j] structural continuation (probe j=9..15)
edit('E1-[3^j]',
`        if (j === 8 && s === 24) return (k === 1) ? 2 : ((k === 3) ? 1 : base);
        return base;
      }`,
`        if (j === 8 && s === 24) return (k === 1) ? 2 : ((k === 3) ? 1 : base);
        if (j >= 9) {                                     // v2: probe j=9..15
          if (j % 2 === 1) return k === 2 ? 2 : base;
          return (k === 1) ? 2 : ((k === 3) ? flip : base);
        }
        return base;
      }`);

// E2: live [3^j,2^n2] tail (mu===2 section, Lp/t3/f4 table). The live table is the
// flat j===7 row followed by return base and the [4^f,2^n2] branch.
edit('E2-[3^j,2^n2]',
`      if (j === 6) {
        if (n2 === 1 && s === 20) return k === 1 ? 2 : base;
        if (n2 === 2 && s === 22) return k === 1 ? 1 : base;
        if (n2 === 3 && s === 24) return k === 1 ? 2 : base;
        return base;
      }
      if (j === 7 && n2 === 1 && s === 23) return k === 2 ? 0 : base;
      return base;
    }
    if (Lp.length === 0 && t3 === 0 && f4 > 0) {         // [4^f,2^n2]`,
`      if (j === 6) {
        if (n2 === 1 && s === 20) return k === 1 ? 2 : base;
        if (n2 === 2 && s === 22) return k === 1 ? 1 : base;
        if (n2 === 3 && s === 24) return k === 1 ? 2 : base;
        if (n2 >= 4) return k === 1 ? 2 : base;          // v2: probe [3^6,2^n2] s>=26
        return base;
      }
      if (j === 7 && n2 === 1 && s === 23) return k === 2 ? 0 : base;
      if (j === 7 && n2 === 2 && s === 25) return k === 2 ? 2 : base;  // v2: probe
      if (j >= 8) {                                       // v2: structural, probe j=8..18
        if (n2 === 1) return (j % 2 === 0) ? (k === 1 ? 2 : base) : (k === 2 ? flip : base);
        if (n2 === 2) return (j % 2 === 1) ? (k === 2 ? 2 : base) : (k === 1 ? flip : base);
        return (j % 2 === 0) ? (k === 1 ? 2 : base) : base;   // n2 >= 3
      }
      return base;
    }
    if (Lp.length === 0 && t3 === 0 && f4 > 0) {         // [4^f,2^n2]`);

// E3: [3^j,1] continuation (r=1)
edit('E3-[3^j,1]',
`      if (j === 7 && s === 22) return k === 1 ? flip : base;
      return base;
    }`,
`      if (j === 7 && s === 22) return k === 1 ? flip : base;
      if (j >= 8) return (j % 2 === 1) ? (k === 1 ? flip : base) : base;  // v2: probe j=8..17
      return base;
    }`);

// E4: [3^j,1,1] continuation (r=2)
edit('E4-[3^j,1,1]',
`        if (j === 6 && s === 20) return k === 1 ? 2 : base;
        return base;
      }`,
`        if (j === 6 && s === 20) return k === 1 ? 2 : base;
        if (j >= 5) return (j % 2 === 0) ? (k === 1 ? 2 : base) : base;   // v2: probe j=5..17
        return base;
      }`);

// E5: [3^j,1^3] continuation (r=3)
edit('E5-[3^j,1^3]',
`        if (j === 6 && s === 21) return k === 1 ? 0 : base;
        return base;
      }`,
`        if (j === 6 && s === 21) return k === 1 ? 0 : base;
        if (j >= 5) return (j % 2 === 0) ? (k === 1 ? flip : base) : base;  // v2: probe j=5..16
        return base;
      }`);

// E6: [3^j,1^4] continuation (r=4)
edit('E6-[3^j,1^4]',
`        if (j === 7 && s === 25) return k === 2 ? 2 : base;
        return base;
      }`,
`        if (j === 7 && s === 25) return k === 2 ? 2 : base;
        if (j >= 8) return (j % 2 === 1) ? (k === 2 ? 2 : base) : ((k === 1 || k === 3) ? 2 : base);  // v2: probe
        return base;
      }`);

// E7: [4,3^j] corrected odd-j window (9-j falsified at j=7,9,11: actual T=4)
edit('E7-[4,3^j]',
`            const T = (j % 2 === 0) ? 3 : 9 - j;`,
`            const T = (j % 2 === 0) ? 3 : (j === 3 ? 6 : 4);   // v2: 9-j falsified at j>=7 (probe T=4)`);

// E8: [4,4,3^j] unified k0' rule (probe j=3..13)
edit('E8-[4,4,3^j]',
`          if (j === 3) return (k === 2) ? 2 : base;
          if (j === 4) return (k === 3) ? 2 : base;
          if (j === 5) return (k === 2) ? 2 : base;
          return base;`,
`          if (j >= 3) return (k === (sig === 0 ? 3 : 2)) ? 2 : base;   // v2: k0' rule, probe j=3..13
          return base;`);

// E9: [a,b,3^j] j>=3 b>=5: [5,5] k0 split + a>=10 sigma=1 T=2 + [10,5,3^3] quirk
edit('E9-[a,b,3^j]',
`          if (j >= 3 && b >= 5) {
            if (ks === '[5,5,3,3,3,3]') return k === 1 ? 2 : base;
            const T = (a >= 10) ? 3 + sig : 3;
            return (k % 2 !== sig && k <= T) ? 2 : base;
          }`,
`          if (j >= 3 && b >= 5) {
            if (a === 5 && b === 5) return (k === ((sig === 0) ? 1 : 2)) ? 2 : base;   // v2: [5,5,3^j] k0, probe j=3..12
            if (ks === '[10,5,3,3,3]') return (k % 2 !== sig && k <= 4) ? 2 : base;     // s=24 quirk (census)
            const T = (a >= 10) ? ((sig === 0) ? 3 : 2) : 3;                            // v2: a>=10 sigma=1 T=2, probe
            return (k % 2 !== sig && k <= T) ? 2 : base;
          }`);

// E10: [a,b,c,3^j] rewrite (j=2 W-law; j>=3 profile split)
edit('E10-[a,b,c,3^j]',
`        if (nR >= 3) {                                    // [a,b,c,3^j]
          const j = n3;
          if (j === 2) {
            const c = R[nR - 1];
            if (ks === '[4,4,4,4,3,3]') return (k === 1) ? 2 : base;
            if (ks === '[5,4,4,4,3,3]') return (k === 2) ? 2 : base;
            const T = 3 + sig;
            const Tq = (c >= 5 && c <= 6 && sig === 0) ? 5 : T;
            return (k % 2 !== sig && k <= Tq) ? 2 : base;
          }
          if (a === 4 && j === 3) return base;            // [4^f,3^3] residue
          if (ks === '[5,4,4,3,3,3]') return (k === 1) ? 2 : base;   // s=22 quirk: k3 clean
          const T = 3;                                    // j>=3: W=3 (census-fit)
          return (k % 2 !== sig && k <= T) ? 2 : base;
        }`,
`        if (nR >= 3) {                                    // [a,b,c,3^j]
          const j = n3;
          if (j === 2) {
            if (ks === '[4,4,4,4,3,3]') return (k === 1) ? 2 : base;   // quirk W1 (census s=22)
            if (ks === '[5,4,4,4,3,3]') return (k === 2) ? 2 : base;   // quirk W2 (census s=23)
            const c = R[nR - 1];
            const W = c - ((c % 2 === sig) ? 1 : 0);       // v2: W-law, census s=18..30 complete
            return (k % 2 !== sig && k <= W) ? 2 : base;
          }
          // j >= 3 (v2: profile split, probe-verified)
          if (R.every(x => x === 4)) {
            const f = nR;
            if (f === 3) return (sig === 0) ? ((k === 1 || k === 3) ? 2 : base) : base;
            if (f === 4) return (k === ((sig === 0) ? 1 : 2)) ? 2 : base;
            return (k % 2 !== sig && k <= 3) ? 2 : base;   // f >= 5
          }
          const n4r = R.filter(x => x === 4).length;
          const n5r = R.filter(x => x === 5).length;
          if (n5r === 1 && n4r === 2 && nR === 3) return (k === ((sig === 0) ? 1 : 2)) ? 2 : base;   // [5,4,4,3^j] k0 (nR=3 only; [6,5,4,4,3^3]@28 is T=3)
          return (k % 2 !== sig && k <= 3) ? 2 : base;    // T=3 (probe-verified)
        }`);

// E11: [R,2,1] R.length===3 c=7 sigma=1 window fix
edit('E11-[R,2,1]c7',
`      if (R.length === 3) {
        const c = R[2];
        const odd = ((c + sig) % 2 === 1);
        const T = odd ? c - 2 : 3 - sig;
        if (k % 2 !== sig && k <= T) {
          if (k === T && odd) return 2;
          return flip;
        }
        return base;
      }`,
`      if (R.length === 3) {
        const c = R[2];
        const odd = ((c + sig) % 2 === 1);
        let T = odd ? c - 2 : 3 - sig;
        if (c === 7 && sig === 1) T = 4;                   // v2: probe [8,7,7,2,1]@25, [9,8,7,2,1]@27
        if (k % 2 !== sig && k <= T) {
          if (k === T && odd) return 2;
          return flip;
        }
        return base;
      }`);

// E12: [a,a,a,3,1] a-3 window (r=1, [R,3,1] R.length===3)
edit('E12-[a^3,3,1]',
`      if (R.length === 3) {
        const c = R[2];
        const T = ((c + sig) % 2 === 1) ? c - 2 : 3 - sig;
        return (k % 2 !== sig && k <= T) ? 2 : base;
      }`,
`      if (R.length === 3) {
        if (R[0] === R[1] && R[1] === R[2]) return (k % 2 !== sig && k <= R[0] - 3) ? 2 : base;   // v2: [a,a,a,3,1] probe a=5..9
        const c = R[2];
        const T = ((c + sig) % 2 === 1) ? c - 2 : 3 - sig;
        return (k % 2 !== sig && k <= T) ? 2 : base;
      }`);

// E13: [R,3,1] R.length>=4 sigma=1 k2->2 (probe [6/8,5,5,5,3,1], [6,6,6,5,3,1])
edit('E13-[R,3,1]R4',
`      if (R.length >= 4) {
        if (sig === 0) return (k % 2 !== sig && k <= 3) ? 2 : base;
        return base;
      }
      return base;
    }
    if (n2 === 1 && n3 >= 1) {                            // [R,3^j,2,1]`,
`      if (R.length >= 4) {
        if (sig === 0) return (k % 2 !== sig && k <= 3) ? 2 : base;
        if (k === 2) return 2;                             // v2: probe sigma=1 (s>=25 only)
        return base;
      }
      return base;
    }
    if (n2 === 1 && n3 >= 1) {                            // [R,3^j,2,1]`);

// E14: [a,a,a,2,2] rule (Lp n2===2, Lp.length>=3)
edit('E14-[a^3,2,2]',
`        if (n2 === 2) {
          const c = Lp[Lp.length - 1];
          let T = 3 + sig, term2 = (c % 2 === sig);
          if (c === 6 && sig === 0) { T = 5; term2 = true; }
          if (k % 2 !== sig && k <= T) {
            if (k === T && term2) return 2;
            return flip;
          }
          return base;
        }`,
`        if (n2 === 2) {
          const c = Lp[Lp.length - 1];
          if (Lp.length === 3 && Lp[0] === Lp[1] && Lp[1] === c) {   // v2: [a,a,a,2,2] probe a=5..10
            if (k % 2 !== sig && k <= c - 3) return flip;
            if (k === c - 1) return 2;
            return base;
          }
          if (Lp.length === 3 && c >= 5) {                // v2 E16: W-law c-2 (probe s=24..34 complete)
            if (k === c - 1 && (c - 1) % 2 !== sig) return 2;
            if (k % 2 !== sig && k <= c - 2) return flip;
            return base;
          }
          let T = 3 + sig, term2 = (c % 2 === sig);
          if (c === 6 && sig === 0) { T = 5; term2 = true; }
          if (k % 2 !== sig && k <= T) {
            if (k === T && term2) return 2;
            return flip;
          }
          return base;
        }`);

// E15: [a,4,3^j] j>=3: a=6 profile is k0-only (k3 clean generalizes, probe j=3..8)
edit('E15-[a,4,3^j]',
`          if (b === 4 && j >= 3) {                        // [a,4,3^j] j>=3
            if (ks === '[6,4,3,3,3,3]') return (k === 1) ? 2 : base;   // s=22 quirk: k3 clean
            if (a >= 6) return (k % 2 !== sig && k <= 3) ? 2 : base;
            if (j % 2 === 1) return (k % 2 !== sig && k <= 3) ? 2 : base;
            return base;                                  // a=5, j even: residue
          }`,
`          if (b === 4 && j >= 3) {                        // [a,4,3^j] j>=3
            if (a === 6) return (k === (sig === 0 ? 1 : 2)) ? 2 : base;   // v2: k0 only (probe j=3..8)
            if (a >= 7) return (k % 2 !== sig && k <= 3) ? 2 : base;
            if (j % 2 === 1) return (k % 2 !== sig && k <= 3) ? 2 : base;
            return base;                                  // a=5, j even: residue
          }`);

fs.writeFileSync('claims_d8_v2.js', src);
console.log('OK edits=' + edits.length + ': ' + edits.join(', '));
