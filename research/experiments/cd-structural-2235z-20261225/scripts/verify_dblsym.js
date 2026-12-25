#!/usr/bin/env node
// verify_dblsym.js — machine check of LEM-DBLSYM (doubling symmetry dynamics).
//
// For symmetric classes C at level q0 (odd) with w0x+w0y odd (E-classes,
// K2563 L1), the doubling S(x,y) = ((x-y)/2, (x+y)/2) maps C onto a class
// D of 2M at level 2q0 with wpp(D) = (w0x-w0y, w0x+w0y) mod 2q0, and the
// conjugated reflection S sigma S^-1 preserves D with:
//   type c -> anti-diagonal (x,y)->(-y,-x)   [census type 'a' at level 2q0]
//   type d -> diagonal       (x,y)->(y,x)    [census type 'b']
//   type a -> horizontal half-axis (x,y)->(x,1-y)  [untyped: wpp_y = q0]
//   (type b is always O: w0x+w0y = 2w0x even; skipped here)
//
// Check per class: (i) S(C) is an integral point set; (ii) it is exactly
// the class of 2M at level 2q0 with the predicted wpp; (iii) the predicted
// reflection maps S(C) onto itself; (iv) the census typing of D matches.
'use strict';
const fs = require('fs');

const MMAXV = parseInt(process.env.MMAXV || '200000', 10);
const Q0MAXV = parseInt(process.env.Q0MAXV || '9', 10);
const OUT = __dirname + '/../outputs';

function gcd3(a, b, c) {
  function g(a, b) { a = Math.abs(a); b = Math.abs(b); while (b) { [a, b] = [b, a % b]; } return a; }
  return g(g(a, b), c);
}
function buildBuckets(mmax) {
  const xs = [], ys = [], ss = [];
  const ymax = Math.floor(Math.sqrt(mmax));
  for (let x = 0; x <= ymax; x++) {
    const x2 = x * x;
    for (let y = x; y <= ymax; y++) {
      const s = x2 + y * y;
      if (s > mmax) break;
      xs.push(x); ys.push(y); ss.push(s);
    }
  }
  const N = ss.length;
  const cnt = new Int32Array(mmax + 1);
  for (let i = 0; i < N; i++) cnt[ss[i]]++;
  const start = new Int32Array(mmax + 2);
  for (let s = 0; s <= mmax; s++) start[s + 1] = start[s] + cnt[s];
  const pos = start.slice(0, mmax + 1);
  const bx = new Int32Array(N), by = new Int32Array(N);
  for (let i = 0; i < N; i++) { const s = ss[i]; const p = pos[s]++; bx[p] = xs[i]; by[p] = ys[i]; }
  return { start, bx, by, mmax };
}
function repsOf(B, M) {
  const out = [];
  for (let i = B.start[M]; i < B.start[M + 1]; i++) {
    const x = B.bx[i], y = B.by[i];
    if (x === 0) { out.push([0, y], [0, -y], [y, 0], [-y, 0]); }
    else if (y === 0) { out.push([x, 0], [-x, 0], [0, x], [0, -x]); }
    else if (x === y) { out.push([x, x], [x, -x], [-x, x], [-x, -x]); }
    else { out.push([x, y], [x, -y], [-x, y], [-x, -y], [y, x], [y, -x], [-y, x], [-y, -x]); }
  }
  return out;
}
function classesOf(reps, q0) {
  const map = new Map();
  for (const [x, y] of reps) {
    const kx = ((x % q0) + q0) % q0, ky = ((y % q0) + q0) % q0;
    const key = kx + ',' + ky;
    if (!map.has(key)) map.set(key, { rho: [kx, ky], reps: [] });
    map.get(key).reps.push([x, y]);
  }
  const res = [];
  for (const { rho, reps: rs } of map.values()) {
    if (gcd3(rho[0], rho[1], q0) !== 1) continue;
    const wx = (q0 - rho[0]) % q0, wy = (q0 - rho[1]) % q0;
    const pts = rs.map(([x, y]) => [(x + wx) / q0, (y + wy) / q0]);
    res.push({ rho, w0: [wx, wy], pts });
  }
  return res;
}
function symTypes(w0, q0) {
  const t = [];
  if (((w0[0] + w0[1]) % q0 + q0) % q0 === 0) t.push('a');
  if (((w0[0] - w0[1]) % q0 + q0) % q0 === 0) t.push('b');
  if (w0[0] % q0 === 0) t.push('c');
  if (w0[1] % q0 === 0) t.push('d');
  return t;
}

function main() {
  const B = buildBuckets(2 * MMAXV);
  let checked = 0, fail = 0;
  const failRec = [];
  for (let q0 = 3; q0 <= Q0MAXV; q0 += 2) {
    for (let M = 5; M <= MMAXV; M += 4) {
      const reps = repsOf(B, M);
      if (reps.length < 5) continue;
      for (const cl of classesOf(reps, q0)) {
        const types = symTypes(cl.w0, q0);
        if (types.length !== 1) continue;
        const type = types[0];
        if (type === 'b') continue;                    // always O
        if ((cl.w0[0] + cl.w0[1]) % 2 === 0) continue; // O-class: coset image
        if (cl.pts.length < 5) continue;
        checked++;
        // (i) integral doubling image
        const D = cl.pts.map(([x, y]) => [(x - y) / 2, (x + y) / 2]);
        if (D.some(p => !Number.isInteger(p[0]) || !Number.isInteger(p[1]))) {
          fail++; failRec.push({ M, q0, w0: cl.w0, type, what: 'non-integral' }); continue;
        }
        // (ii) predicted wpp (exact, may be negative) and census rep
        const Q = 2 * q0, M2 = 2 * M;
        const wppPred = [cl.w0[0] - cl.w0[1], cl.w0[0] + cl.w0[1]];
        const wppC = [((wppPred[0] % Q) + Q) % Q, ((wppPred[1] % Q) + Q) % Q];
        const tau = [(wppPred[0] - wppC[0]) / Q, (wppPred[1] - wppC[1]) / Q];
        if (!Number.isInteger(tau[0]) || !Number.isInteger(tau[1])) { fail++; failRec.push({ M, q0, w0: cl.w0, type, what: 'tau-nonint' }); continue; }
        const reps2 = repsOf(B, M2);
        let target = null;
        for (const c2 of classesOf(reps2, Q)) {
          if (c2.w0[0] === wppC[0] && c2.w0[1] === wppC[1]) { target = c2; break; }
        }
        if (!target) { fail++; failRec.push({ M, q0, w0: cl.w0, type, what: 'no-class', wppC }); continue; }
        if (target.pts.length !== D.length) { fail++; failRec.push({ M, q0, w0: cl.w0, type, what: 'size-mismatch' }); continue; }
        // D must equal census class + tau
        const cset = new Set(target.pts.map(p => p.join(',')));
        if (!D.every(p => cset.has((p[0]-tau[0])+","+(p[1]-tau[1])))) { fail++; failRec.push({ M, q0, w0: cl.w0, type, what: 'not-translate' }); continue; }
        // and every point of D is a rep-image: (Q*d - wppPred) is a rep of 2M
        if (!D.every(p => { const a = Q*p[0]-wppPred[0], b = Q*p[1]-wppPred[1]; return a*a+b*b === M2; })) { fail++; failRec.push({ M, q0, w0: cl.w0, type, what: 'rep-mismatch' }); continue; }
        // (iii) conjugated reflection preserves D
        let refl;
        if (type === 'c') refl = ([x, y]) => [-y, -x];
        else if (type === 'd') refl = ([x, y]) => [y, x];
        else refl = ([x, y]) => [x, 1 - y];  // type a
        const dset = new Set(D.map(p => p.join(',')));
        if (!D.every(p => dset.has(refl(p).join(',')))) {
          fail++; failRec.push({ M, q0, w0: cl.w0, type, what: 'refl-not-closed' }); continue;
        }
        // (iv) census typing of D
        const tD = symTypes(target.w0, Q);
        const want = type === 'c' ? 'a' : type === 'd' ? 'b' : null;
        if (want) {
          if (!tD.includes(want)) { fail++; failRec.push({ M, q0, w0: cl.w0, type, what: 'typing', tD, want }); continue; }
        } else {
          // type a: D must be untyped (wpp_y = q0 not 0 mod 2q0) but refl-symmetric
          if (tD.length !== 0) { fail++; failRec.push({ M, q0, w0: cl.w0, type, what: 'typing-a', tD }); continue; }
        }
      }
    }
  }
  const res = { MMAXV, Q0MAXV, checked, fail };
  fs.writeFileSync(OUT + '/verify-dblsym.json', JSON.stringify(res, null, 1));
  if (failRec.length) fs.writeFileSync(OUT + '/verify-dblsym-fail.jsonl', failRec.slice(0, 20).map(r => JSON.stringify(r)).join('\n') + '\n');
  console.log(JSON.stringify(res));
}
main();