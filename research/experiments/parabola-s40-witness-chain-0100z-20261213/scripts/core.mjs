// core.mjs — shared predicates for the parabola zero-sum board.
// Semantics match research/experiments/parabola-s34-39-witness-chain-2254z-20261212/scripts/verify_witnesses_s3439.py
//   [V1] safe(t): no 4-subset sums to 0
//   [V2] covers(t,n): every p in [-n,n]\t has -p as a triple sum of t
//   [V3] maxSat(t): largest n with safe && covers (t must be safe and cover own board)
// Board values are small (|v| <= 64), sums of 3 elements of a 10-set lie in [-192,192].

export const OFF = 200;          // stamp index offset
export const W = 400;            // stamp width (sums in [-200,199])

export function safe(t) {
  const L = t.length;
  for (let a = 0; a < L - 3; a++) {
    const sa = t[a];
    for (let b = a + 1; b < L - 2; b++) {
      const sab = sa + t[b];
      for (let c = b + 1; c < L - 1; c++) {
        const sabc = sab + t[c];
        for (let d = c + 1; d < L; d++) if (sabc + t[d] === 0) return false;
      }
    }
  }
  return true;
}

export function tripleSums(t) {
  const s = new Set();
  const L = t.length;
  for (let a = 0; a < L - 2; a++)
    for (let b = a + 1; b < L - 1; b++)
      for (let c = b + 1; c < L; c++) s.add(t[a] + t[b] + t[c]);
  return s;
}

export function covers(t, n) {
  const S = tripleSums(t);
  for (let p = -n; p <= n; p++) {
    if (t.includes(p)) continue;
    if (!S.has(-p)) return false;
  }
  return true;
}

export function maxSat(t) {
  if (!safe(t)) return null;
  let n = Math.max(...t.map(Math.abs));
  if (!covers(t, n)) return null;
  while (covers(t, n + 1)) n++;
  return n;
}

// uncovered(t,n): sorted list of exterior points of board(n) not blocked
export function uncovered(t, n) {
  const S = tripleSums(t);
  const out = [];
  for (let p = -n; p <= n; p++) {
    if (t.includes(p)) continue;
    if (!S.has(-p)) out.push(p);
  }
  return out;
}

// numUncovered with a typed-array stamp (fast)
export function numUncovered(t, n) {
  const stamp = new Int32Array(W);
  const L = t.length;
  for (let a = 0; a < L - 2; a++) {
    const sa = t[a];
    for (let b = a + 1; b < L - 1; b++) {
      const sab = sa + t[b];
      for (let c = b + 1; c < L; c++) stamp[sab + t[c] + OFF] = 1;
    }
  }
  let miss = 0;
  for (let p = -n; p <= n; p++) {
    if (t.includes(p)) continue;
    if (stamp[-p + OFF] === 0) miss++;
  }
  return miss;
}
