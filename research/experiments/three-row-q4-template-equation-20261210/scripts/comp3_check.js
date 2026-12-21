// comp3_check.js: does a comp3 covering (three 220 atoms) exist for the
// (2,3,3) profile family?  Control: (2,2,3) must give comp3 = 0 (published
// paper proof).  220 = 2+2 points in two distinct rows, concyclic iff the
// two column sums are equal (template-equation fact, as used in
// counter223_indep.js).
'use strict';

function checkProfile(m, sizes) {
  // sizes: [2,3,3] row point counts, in row order (also try all perms at caller)
  const rows = [[], [], []];
  let comp3 = 0, compAny = [0, 0, 0, 0];
  const example = [];
  const cols = []; for (let c = 0; c < m; c++) cols.push(c);
  const combos = (k) => {
    const res = [];
    const rec = (start, cur) => { if (cur.length === k) { res.push(cur.slice()); return; } for (let i = start; i < m; i++) { cur.push(i); rec(i + 1, cur); cur.pop(); } };
    rec(0, []); return res;
  };
  const C2 = combos(2), C3 = combos(3);
  const pairsOf = (arr) => { const r = []; for (let i = 0; i < arr.length; i++) for (let j = i + 1; j < arr.length; j++) r.push([arr[i], arr[j]]); return r; };
  for (const r0 of (sizes[0] === 2 ? C2 : C3)) for (const r1 of (sizes[1] === 2 ? C2 : C3)) for (const r2 of (sizes[2] === 2 ? C2 : C3)) {
    rows[0] = r0; rows[1] = r1; rows[2] = r2;
    const uPts = []; for (let r = 0; r < 3; r++) for (const c of rows[r]) uPts.push(r * 4096 + c);
    const nU = uPts.length;
    // 220s inside U
    const masks = [];
    for (let i = 0; i < 3; i++) for (let j = i + 1; j < 3; j++) {
      const pi = pairsOf(rows[i]), pj = pairsOf(rows[j]);
      for (const a of pi) for (const b of pj) {
        if (a[0] + a[1] === b[0] + b[1]) {
          let mask = 0;
          for (let t = 0; t < nU; t++) { const v = uPts[t]; if (v === i * 4096 + a[0] || v === i * 4096 + a[1] || v === j * 4096 + b[0] || v === j * 4096 + b[1]) mask |= (1 << t); }
          masks.push(mask);
        }
      }
    }
    if (masks.length < 3) continue;
    const full = (1 << nU) - 1;
    for (let x = 0; x < masks.length; x++) for (let y = x + 1; y < masks.length; y++) {
      const mxy = masks[x] | masks[y];
      for (let z = y + 1; z < masks.length; z++) {
        if ((mxy | masks[z]) === full) {
          comp3++;
          if (example.length < 2) example.push(JSON.stringify([r0, r1, r2]));
        }
      }
    }
  }
  return { m, comp3, example };
}

const which = process.env.PROFILE || '233';
const mLo = parseInt(process.env.MMIN || '4', 10), mHi = parseInt(process.env.MMAX || '10', 10);
const perms = which === '233' ? [[2,3,3],[3,2,3],[3,3,2]] : [[2,2,3],[2,3,2],[3,2,2]];
for (let m = mLo; m <= mHi; m++) {
  for (const p of perms) {
    const r = checkProfile(m, p);
    if (r.comp3 > 0 || process.env.VERBOSE) console.log(JSON.stringify(r));
  }
  console.error('m=' + m + ' done');
}
console.log('PROFILE=' + which + ' scan complete m=' + mLo + '..' + mHi);
