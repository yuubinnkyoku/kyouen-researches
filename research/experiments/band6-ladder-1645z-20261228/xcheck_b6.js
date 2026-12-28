// xcheck_b6.js - independent JS cross-check for Theorem B6: js engine
// (865b2f71 mirror, empty-fiber shortcut) + independently transcribed law port.
// Confirms the law holds in BOTH engine lineages (py raw 952fcdae / js
// shortcut 865b2f71) - in-domain cells agree.
'use strict';
const memo = new Map();
function norm(X) { return X.slice().sort((a, b) => b - a); }
function mex(s) { let g = 0; while (s.has(g)) g++; return g; }
function H(R, X, z) {
  if (R === 0) return 0;
  if (X.length === 0) return 0; // empty-fiber shortcut (865b2f71 lineage)
  const key = R + '|' + X.join(',') + '|' + z;
  const hit = memo.get(key);
  if (hit !== undefined) return hit;
  const opts = new Set();
  const seen = new Set();
  for (let i = 0; i < X.length; i++) {
    const x = X[i];
    if (seen.has(x)) continue;
    seen.add(x);
    if (x >= 2) opts.add(H(R - 1, norm(X.slice(0, i).concat([x - 1], X.slice(i + 1))), z));
    else opts.add(H(R - 1, norm(X.slice(0, i).concat(X.slice(i + 1))), z + 1));
  }
  if (z >= 1) opts.add(1 ^ H(R - 1, X, z - 1));
  const v = mex(opts);
  memo.set(key, v);
  return v;
}
function partitions(s) {
  const out = [];
  (function rec(rem, mx, cur) {
    if (rem === 0) { out.push(cur.slice()); return; }
    for (let x = Math.min(mx, rem); x >= 1; x--) { cur.push(x); rec(rem - x, x, cur); cur.pop(); }
  })(s, s, []);
  return out;
}
// ---- B5 class kind of an A-child Y (desc input; PROOF-B6.md section 1) ----
function b5kind(Y) {
  const ones = Y.filter(x => x === 1).length;
  if (ones === Y.length) return 'V1';                 // C1
  if (ones === 0) {
    if (Math.min(...Y) >= 3) return 'V1';             // C2
    if (Math.max(...Y) === 2) return 'V0';            // C3
    return 'V2';                                      // C4
  }
  if (ones === 1) {
    if (!Y.includes(2)) return 'V0';                  // C5
    if (Y.length === 3 && Y[0] === 2 && Y[1] === 2) return 'V0'; // C6
    return 'V2';                                      // C7
  }
  const body = Y.slice(0, Y.length - ones);
  if (body.length === 2 && body[0] === 2 && body[1] === 2) return 'V2'; // C8
  if (body.length === 1 && body[0] === 3) return 'V2';                   // C9
  if (body.length === 1 && body[0] === 2) return 'V1';                   // C10
  return 'V1';                                                            // C11
}
// ---- B4 class kind of B = X\1 (desc input) ----
function b4kind(B) {
  if (B.length === 0) return 'NONE';
  const ones = B.filter(x => x === 1).length;
  if (ones === 0) return B.includes(2) ? 'X' : 'E';
  if (ones === B.length) return 'X';
  if (ones === 1) return 'W1';
  if (B.every(t => t === 1 || t === 2) && B.filter(t => t === 2).length === 1) return 'W1';
  return 'X';
}
// independent law transcription (PROOF-B6.md sections 3/4)
function lawB6(R, X) {
  X = norm(X);
  if (R === 1) return 1;
  if (R === 2) return 0;
  if (R === 3) return 1;
  if (R === 4) return 0;
  const r1 = X.filter(x => x === 1).length;
  const A = [];
  for (const x of new Set(X)) {
    if (x >= 2) {
      const lst = X.slice();
      lst[lst.indexOf(x)] = x - 1;
      A.push(norm(lst));
    }
  }
  if (R === 5) {
    const opts = new Set(A.map(Y => (Math.min(...Y) === 1 && Math.max(...Y) === 1) ? 1 : 0));
    if (r1 >= 1) {
      const lst = X.slice(); lst.splice(lst.indexOf(1), 1);
      opts.add(b4kind(lst) === 'W1' ? 1 : 0);
    }
    return mex(opts);
  }
  const kinds = A.map(b5kind);
  const aV1 = kinds.every(k => k === 'V1');
  const aV0 = kinds.some(k => k === 'V0');
  const aNotV1 = kinds.some(k => k !== 'V1');
  let bW1 = false, bE = false;
  if (r1 >= 1) {
    const lst = X.slice(); lst.splice(lst.indexOf(1), 1);
    const bk = b4kind(lst);
    bW1 = bk === 'W1'; bE = bk === 'E';
  }
  if (aV1 && (r1 === 0 || bW1)) return 0;
  if (aNotV1 && (r1 === 0 || !bW1) && (aV0 || (r1 >= 1 && bE))) return 1;
  if ((aNotV1 || (r1 >= 1 && !bW1)) && !aV0 && (r1 === 0 || !bE)) return 2 * (R % 2);
  throw new Error('fall-through X=' + X);
}
const smax = parseInt(process.argv[2] || '20', 10);
let bad = 0, total = 0;
const bads = [];
for (let s = 1; s <= smax; s++) {
  for (const X of partitions(s)) {
    for (let R = 1; R <= s; R++) {
      const v = H(R, X, R - 6);
      const l = lawB6(R, X);
      total++;
      if (v !== l) { bad++; if (bads.length < 10) bads.push(`s=${s} X=[${X}] R=${R} eng=${v} law=${l}`); }
    }
  }
}
console.log(`xcheck_b6.js (js engine 865b2f71 mirror): s<=${smax}: ${total} cell-checks, bad=${bad}`);
for (const b of bads) console.log('  ' + b);
process.exit(bad === 0 ? 0 : 1);
