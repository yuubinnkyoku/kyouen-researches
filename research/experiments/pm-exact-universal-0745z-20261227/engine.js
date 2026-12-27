// Raw residual game engine H(R;X;z), kappa=1 (all-t max theorem recursion).
// X = sorted-descending tuple of tokens (multiset).
// H(0;X;z)=0; moves (R>=1, each decrements R):
//   A: token x>=2 -> x-1
//   B: token 1 -> remove, z -> z+1
//   C: z>=1 -> z-1, value XOR 1   (kappa=1)
// H = mex of child values.
'use strict';
const memo = new Map();
function norm(X) { return X.slice().sort((a,b)=>b-a); }
function mex(s) { let g = 0; while (s.has(g)) g++; return g; }
function H(R, X, z) {
  if (R === 0) return 0;
  if (X.length === 0) return 0; // empty-fiber lemma (also provable, engine uses raw recursion? keep raw: see rawH)
  const key = R + '|' + X.join(',') + '|' + z;
  const hit = memo.get(key);
  if (hit !== undefined) return hit;
  const opts = new Set();
  const seen = new Set();
  for (let i = 0; i < X.length; i++) {
    const x = X[i];
    if (seen.has(x)) continue;
    seen.add(x);
    if (x >= 2) {
      const Y = norm(X.slice(0,i).concat([x-1], X.slice(i+1)));
      opts.add(H(R-1, Y, z));
    } else {
      // x === 1: B move
      const Y = norm(X.slice(0,i).concat(X.slice(i+1)));
      opts.add(H(R-1, Y, z+1));
    }
  }
  if (z >= 1) opts.add(1 ^ H(R-1, X, z-1));
  const v = mex(opts);
  memo.set(key, v);
  return v;
}
// raw engine without the empty-fiber shortcut (uses base cases only), for cross-check
const memoRaw = new Map();
function Hraw(R, X, z) {
  if (R === 0) return 0;
  const key = R + '|' + X.join(',') + '|' + z;
  const hit = memoRaw.get(key);
  if (hit !== undefined) return hit;
  const opts = new Set();
  const seen = new Set();
  for (let i = 0; i < X.length; i++) {
    const x = X[i];
    if (seen.has(x)) continue;
    seen.add(x);
    if (x >= 2) {
      const Y = norm(X.slice(0,i).concat([x-1], X.slice(i+1)));
      opts.add(Hraw(R-1, Y, z));
    } else {
      const Y = norm(X.slice(0,i).concat(X.slice(i+1)));
      opts.add(Hraw(R-1, Y, z+1));
    }
  }
  if (z >= 1) opts.add(1 ^ Hraw(R-1, X, z-1));
  const v = mex(opts);
  memoRaw.set(key, v);
  return v;
}
module.exports = { H, Hraw, norm };
