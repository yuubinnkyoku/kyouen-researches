#!/usr/bin/env node
// Shared field arithmetic for K1428 experiments.
// primeField(p): GF(p) with integer elements 0..p-1.
// gf9(): GF(9) = GF(3)[t]/(t^2+1) with element encoding 3*e0+e1 for e0+e1*t.
'use strict';

function primeField(p) {
  const inv = a => { a = ((a % p) + p) % p; if (a === 0) throw new Error('inv 0'); for (let i = 1; i < p; i++) if ((a * i) % p === 1) return i; throw new Error('no inv'); };
  return {
    q: p,
    one: 1,
    add: (a, b) => (((a % p) + (b % p)) % p),
    sub: (a, b) => (((a % p) - (b % p)) % p + p) % p,
    mul: (a, b) => ((a % p) * (b % p)) % p,
    inv,
    neg: a => ((-a) % p + p) % p,
    elems: () => Array.from({ length: p }, (_, i) => i),
    isZero: a => a % p === 0,
  };
}

function gf9() {
  // element: integer e = 3*e0 + e1 representing e0 + e1*t, t^2 = 2 (mod 3)
  const dec = e => [((e / 3) | 0) % 3, e % 3];
  const enc = p => 3 * p[0] + p[1];
  const add = (a, b) => { const [a0, a1] = dec(a), [b0, b1] = dec(b); return enc([(a0 + b0) % 3, (a1 + b1) % 3]); };
  const sub = (a, b) => { const [a0, a1] = dec(a), [b0, b1] = dec(b); return enc([(a0 - b0 + 3) % 3, (a1 - b1 + 3) % 3]); };
  const mul = (a, b) => { const [a0, a1] = dec(a), [b0, b1] = dec(b); return enc([(a0 * b0 + 2 * a1 * b1) % 3, (a0 * b1 + a1 * b0) % 3]); };
  const inv = a => {
    const [a0, a1] = dec(a);
    const den = (a0 * a0 + a1 * a1) % 3; // (a0+a1t)(a0-a1t) = a0^2 - 2a1^2 = a0^2 + a1^2 (mod 3)
    if (den === 0) throw new Error('inv 0');
    const di = den === 1 ? 1 : 2; // 1^-1=1, 2^-1=2 (mod 3)
    return enc([(di * a0) % 3, (di * ((3 - a1) % 3)) % 3]);
  };
  const neg = a => sub(0, a);
  return { q: 9, one: 3, add, sub, mul, inv, neg, elems: () => Array.from({ length: 9 }, (_, i) => i), isZero: a => a % 3 === 0 && ((a / 3) | 0) % 3 === 0 };
}

// Build all affine lines of AG(2, F): q*(q+1) lines, each a Set/point-id list of q points.
// Point id = enc(y)*q + enc(x). Returns { lines: [ [ids...] ], pairLine: Map "a,b" -> line index }
function affineLines(F) {
  const q = F.q, n = q * q;
  const lines = [];
  const seen = new Set();
  const addLine = pts => {
    const key = pts.slice().sort((a, b) => a - b).join(',');
    if (seen.has(key)) return;
    seen.add(key);
    if (pts.length !== q) throw new Error('line size ' + pts.length);
    lines.push(pts.slice().sort((a, b) => a - b));
  };
  // y = m*x + b for m,b in F; vertical x = c
  for (const m of F.elems()) for (const b of F.elems()) {
    // point id = y*q + x
    const ids = [];
    for (const x of F.elems()) { const y = F.add(F.mul(m, x), b); ids.push(y * q + x); }
    if (new Set(ids).size !== q) throw new Error('bad line');
    addLine(ids);
  }
  for (const c of F.elems()) {
    const ids = [];
    for (const y of F.elems()) ids.push(y * q + c);
    addLine(ids);
  }
  if (lines.length !== q * (q + 1)) throw new Error('line count ' + lines.length);
  // every point on q+1 lines
  for (let p = 0; p < n; p++) {
    let c = 0; for (const L of lines) if (L.includes(p)) c++;
    if (c !== q + 1) throw new Error('point ' + p + ' on ' + c + ' lines');
  }
  // pair -> line
  const pairLine = new Map();
  for (let li = 0; li < lines.length; li++) {
    const L = lines[li];
    for (let i = 0; i < L.length; i++) for (let j = i + 1; j < L.length; j++) {
      pairLine.set(L[i] + ',' + L[j], li);
      pairLine.set(L[j] + ',' + L[i], li);
    }
  }
  return { lines, pairLine };
}

module.exports = { primeField, gf9, affineLines };
