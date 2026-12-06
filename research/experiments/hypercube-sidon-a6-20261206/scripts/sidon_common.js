'use strict';
// Common machinery for Sidon (B_2) sets in the binary hypercube {0,1}^d.
// Sidon via distinct difference classes: for distinct points p,q the difference
// vector p-q in {-1,0,1}^d is taken up to sign; a set S is Sidon iff all
// C(|S|,2) pair differences lie in distinct sign-classes.
// (Equivalence: equal pair sums of disjoint pairs <-> equal difference classes;
//  two pairs sharing a point never share a class inside {0,1}^d.)

function buildCls(d) {
  const N = 1 << d;
  const pow3 = new Array(d + 1);
  for (let i = 0; i <= d; i++) pow3[i] = Math.pow(3, i);
  const clsIdMap = new Map();
  let nextId = 0;
  const cls = new Array(N);
  for (let p = 0; p < N; p++) cls[p] = new Int32Array(N).fill(-1);
  for (let p = 0; p < N; p++) {
    for (let q = 0; q < N; q++) {
      if (p === q) continue;
      let code = 0, neg = 0;
      for (let i = 0; i < d; i++) {
        const v = ((p >> i) & 1) - ((q >> i) & 1);
        code += (v + 1) * pow3[i];
        neg += (-v + 1) * pow3[i];
      }
      const c = Math.min(code, neg);
      let id = clsIdMap.get(c);
      if (id === undefined) { id = nextId++; clsIdMap.set(c, id); }
      cls[p][q] = id;
    }
  }
  return { cls, nCls: nextId, N };
}

// direct pair-sum Sidon check (independent of the class machinery)
function isSidonDirect(d, points) {
  const N = points.length;
  const seen = new Set();
  for (let i = 0; i < N; i++) {
    const p = points[i];
    for (let j = i + 1; j < N; j++) {
      const q = points[j];
      let key = '';
      const s = new Array(d);
      for (let k = 0; k < d; k++) s[k] = ((p >> k) & 1) + ((q >> k) & 1);
      key = s.join(',');
      if (seen.has(key)) return { ok: false, key };
      seen.add(key);
    }
  }
  return { ok: true, pairs: seen.size };
}

module.exports = { buildCls, isSidonDirect };
