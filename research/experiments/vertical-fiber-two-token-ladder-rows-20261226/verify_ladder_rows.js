#!/usr/bin/env node
// K3503 addendum 3 (+ addendum 4 bugfix): fit-chain identity ladder rows -y+1<=d<=y,
// descriptor-level check. Self-contained node port of the TS sandbox verifier.
// NOTE: at publication time this file has NOT been run natively (lightweight env);
// the recorded numbers in output/audit.json come from the TS sandbox run.
// addendum 4 bugfix: the diagonal zp=0 branch used off % 2 === 1, which fails for
// negative odd off in JS (negative remainder); normalized with par(). The TS sandbox
// audit numbers were computed with par() from the start and are unaffected (port-only).
// Usage: node verify_ladder_rows.js [yMax] [yMin]   (defaults yMax=60, yMin=2)

'use strict';
const yMax = parseInt(process.argv[2] || '60', 10);
const yMin = parseInt(process.argv[3] || '2', 10);

const par = (n) => ((n % 2) + 2) % 2;
const bk = (off, k) => (1 <= off && off <= 2 * k - 1 && off % 2 === 1);
const mexOf = (vals) => {
  const s = new Set(vals.filter((v) => v !== null));
  let m = 0;
  while (s.has(m)) m++;
  return m; // set semantics: mex{0,0,0}=1
};

// Unified row descriptor (diagonal / ladder / band rows of family f).
function descrFam(f, zp, d, off, x) {
  // diagonal row d = -f
  if (d === -f) {
    const cap = par(f + zp) === 1 ? f : f - 1;
    if (zp === 1) {
      if (off % 2 === 0 && (off <= 0 || (2 <= off && off <= cap))) return 2;
      const kD = par(f) === 0 ? f / 2 : (f - 1) / 2;
      const thD = par(f) === 0 ? f + 1 : f;
      if (bk(off, kD) || off >= thD) return 1;
      return 0;
    } else {
      if (par(off) === 1 && (off <= -1 || (1 <= off && off <= cap))) return 2;
      return 0;
    }
  }
  // band row d = f+1
  if (d === f + 1) {
    const Tl = (off <= zp - 1 && par(off + zp) === 1);
    if (zp === 1) {
      if (Tl || (off % 2 === 0 && 2 * f <= off && off <= x + f)) return 2;
      if (bk(off, f)) return 1;
      return 0;
    } else {
      if (Tl || (off % 2 === 1 && 2 * f + 1 <= off && off <= x + f)) return 2;
      if (bk(off, f)) return 1;
      if (off % 2 === 0 && 2 * f + 2 <= off && off <= x + f - 1) return 1;
      if (off >= x + f + 1) return 1; // tail
      return 0;
    }
  }
  // ladder rows -f+1 <= d <= f
  if (!(-f + 1 <= d && d <= f)) throw new Error('bad d');
  const m = d + 3 * f;
  // (1) T-ladder
  if (off <= zp - 1 && par(off + zp) === 1) return 2;
  // (2) pin
  if (((d - f - 2 * (1 - zp)) % 4 + 4) % 4 === 0) {
    const op = (d + 3 * f) / 2;
    if (f + 1 <= op && op <= 2 * f && off === op) return 2;
  }
  // (3) extension & k/th
  let k, th = null, ext;
  if (zp === 1) {
    ext = par(d - f) === 0;
    if (m % 4 === 0) { k = m / 4; th = 2 * k + 1; }
    else if (m % 4 === 2) {
      if (par(f) === 0) { k = (m + 2) / 4; th = 2 * k; }
      else { k = (m - 2) / 4; th = 2 * k + 1; }
    } else { k = Math.floor((m + 1) / 4); }
  } else {
    ext = par(d - f) === 1;
    if (m % 4 === 1) { k = Math.floor((m - 1) / 4); th = 2 * k + 1; }
    else if (m % 4 === 3) { k = Math.floor((m - 3) / 4); th = 2 * k + 1; }
    else { k = Math.floor((m + 1) / 4); }
  }
  // (4) body
  if (bk(off, k)) return 1;
  if (ext && th !== null && off >= th) return 1;
  return 0;
}

// children of the identity at (y, zp, d, off, x) in descriptor terms
function descrChildren(y, zp, d, off, x, z) {
  const A = (x === y)
    ? descrFam(y - 1, zp, d, off - 1, y)
    : descrFam(y, zp, d - 1, off - 1, x - 1);
  const B = descrFam(y - 1, zp, d, off - 1, x);
  const C = (z >= 1) ? (1 ^ descrFam(y, 1 - zp, d + 1, off, x)) : null;
  return [A, B, C];
}

// class label for the 15-class census
function cls(y, zp, d) {
  if (d === -y + 1) return 'bottom-zp' + zp + '-Y' + par(y);
  if (d === y) return 'top-zp' + zp;
  const m = (d + 3 * y) % 4;
  if (zp === 1 && m === 2) return 'gen-zp1-m2-' + (par(y) === 0 ? 'evenY' : 'oddY');
  return 'gen-zp' + zp + '-m' + m;
}

// main sweep (mirrors the TS sandbox run: y=yMin..yMax, all ladder d, both zp,
// z in {zmin parity-adjusted, zmin+30 parity-adjusted}, off = 1-z .. 2y+60)
const perClass = {};
let total = 0, bad = 0;
for (let y = yMin; y <= yMax; y++) {
  for (let d = -y + 1; d <= y; d++) {
    for (const zp of [0, 1]) {
      const zmin = Math.max(0, y - d);
      for (const base of [zmin, zmin + 30]) {
        let z = base;
        if (par(z) !== zp) z += 1;
        if (z < 0) continue;
        const x = z + d;
        if (x < y) continue;
        const c = cls(y, zp, d);
        for (let off = 1 - z; off <= 2 * y + 60; off++) {
          const body = descrFam(y, zp, d, off, x);
          const [A, B, C] = descrChildren(y, zp, d, off, x, z);
          const got = mexOf([A, B, C]);
          total++;
          perClass[c] = (perClass[c] || 0) + 1;
          if (got !== body) {
            bad++;
            if (bad <= 10) console.error('BAD', { y, d, zp, z, x, off, A, B, C, got, body });
          }
        }
      }
    }
  }
}

const out = {
  check: 'K3503 addendum 3 descriptor-level ladder-row identity',
  yMax, yMin,
  total, bad,
  perClass,
  notes: [
    'mex uses set semantics (mex{0,0,0}=1)',
    'par() normalizes JS negative remainder',
    'addendum 4 bugfix: diagonal zp=0 branch used off % 2 === 1 (fails for negative odd off in JS); port-only, TS audit numbers unaffected',
    'domain: y>=yMin (default 2; y=2 descriptor identity confirmed bad 0 in the addendum-4 band audit), z>=0, x>=y, R>=1; off=R-z; R=1 covered via off=1-z and R-prime-0 lemma',
    '11x11 UNKNOWN, verdicts not consumed, adoption-pending',
    'this node port was NOT run natively at publication time (lightweight env)',
  ],
};
console.log(JSON.stringify(out, null, 2));
process.exit(bad > 0 ? 1 : 0);
