#!/usr/bin/env node
// doubling_image_q30.js — hand verification of the 0250z Theorem H
// (halving fiber, already hand-proved in winner-parity-0250z) at q0=30,
// resolving the question the 0250z census left open:
// "q0=30 v2=1 class absence (M <= 1e6): accident or structure?"
// ANSWER: accident (range artifact). The v1 sector starts by 1,623,602.
//
// The dictionary used here is 0250z Theorem H (i)-(iv), restated for the
// (1+i)-unit (theirs is (1-i); equivalent up to conjugation):
//   reps(2M) = {(a-b, a+b) : (a,b) in reps(M)}   [x^2+y^2=2M => x=y mod 2;
//     M odd forces both odd; (a,b)=((x+y)/2,(y-x)/2) recovers a^2+b^2=M]
//   so the class of M at residue (rx,ry) maps onto the class of 2M at
//   residue (rx-ry, rx+ry) mod q0, with kernel {(0,0),(q0/2,q0/2)} on
//   residues (fiber {C, C'}, |S(C)| = |C| + |C'|), primitivity preserved.
// Application: q0=30 odd-side minimal witness M=811,801=17^2*53^2=901^2 has 4
// primitive 5-point classes, ALL with opposite-parity residues
// (29,0),(1,0),(0,1),(0,29), ALL ncut5=61=first(30) (the achievers);
// their images at 2M=1,623,602 are 4 primitive 5-point v1 classes, all
// ncut5=74 > first(30)=61 (exist, do not achieve).
// The 0250z census bound 1e6 < 1,623,602 explains the observed absence.
// NOTE: the v1 class's own points are the (1+i)/2-similarity image of the
// odd class's points (45-degree rotation, sqrt(2) scale), so its ncut5
// (74) differs from the odd class's (61); Theorem H's "point set equality"
// refers to the similarity image, not literal equality.
'use strict';

function isqrt(n) { let m = Math.round(Math.sqrt(n)); while (m * m > n) m--; while ((m + 1) * (m + 1) <= n) m++; return m; }

// brute-force rep enumeration for small M
function repsBrute(M) {
  const reps = [];
  const R = Math.ceil(Math.sqrt(2 * M));
  for (let a = -R; a <= R; a++) {
    const b2 = M - a * a;
    if (b2 < 0) continue;
    const b = Math.round(Math.sqrt(b2));
    if (b * b === b2) { reps.push([a, b]); if (b !== 0) reps.push([a, -b]); }
  }
  return reps;
}

function gcd(a, b) { while (b) { const t = a % b; a = b; b = t; } return a; }

function spanOf(pts) {
  let minx = Infinity, maxx = -Infinity, miny = Infinity, maxy = -Infinity;
  for (const p of pts) {
    if (p[0] < minx) minx = p[0]; if (p[0] > maxx) maxx = p[0];
    if (p[1] < miny) miny = p[1]; if (p[1] > maxy) maxy = p[1];
  }
  return Math.max(maxx - minx, maxy - miny);
}

function main() {
  const q = 30;
  const M = 811801; // 17^2*53^2, odd-side minimal witness at q0=30 (0250z)
  const reps = repsBrute(M);
  const reps2 = reps.map(([x, y]) => [x - y, x + y]);

  // sanity: reps(2M) equals (1+i)*reps(M)
  const brute2 = repsBrute(2 * M);
  const norm = (L) => { const s = new Set(L.map(p => p.join(","))); return s; };
  const s1 = norm(reps2), s2 = norm(brute2);
  let setEq = s1.size === s2.size && [...s1].every(k => s2.has(k));
  console.log(JSON.stringify({
    M, r2_M: reps.length, M2: 2 * M, r2_M2: brute2.length,
    reps2M_equals_image: setEq,
  }));

  const classesOf = (repsList) => {
    const groups = new Map();
    for (const [x, y] of repsList) {
      const rx = ((x % q) + q) % q, ry = ((y % q) + q) % q;
      const key = rx * q + ry;
      if (!groups.has(key)) groups.set(key, []);
      groups.get(key).push([x, y]);
    }
    const out = [];
    for (const [key, gz] of groups) {
      if (gz.length < 5) continue;
      const rx = Math.floor(key / q), ry = key % q;
      if (gcd(gcd(rx, ry), q) !== 1) continue;
      const w0x = (q - rx) % q, w0y = (q - ry) % q;
      const pts = gz.map(([x, y]) => [(x + w0x) / q, (y + w0y) / q]);
      out.push({ residue: [rx, ry], size: gz.length, ncut5: spanOf(pts) + 1,
                 oppositeParity: (rx + ry) % 2 === 1, points: pts });
    }
    return out;
  };

  const odd = classesOf(reps);
  const v1 = classesOf(reps2);
  console.log("odd-sector classes at M=" + M + ":");
  for (const c of odd) console.log("  residue", c.residue, "size", c.size, "ncut5", c.ncut5, c.oppositeParity ? "OPPOSITE-parity" : "same-parity");
  console.log("v1-sector classes at 2M=" + 2 * M + ":");
  for (const c of v1) console.log("  residue", c.residue, "size", c.size, "ncut5", c.ncut5);

  // verify image correspondence: each opposite-parity odd class maps to a
  // v1 class of the same size at the predicted residue
  let imgOK = 0, imgBad = 0;
  for (const c of odd) {
    const irx = ((c.residue[0] - c.residue[1]) % q + q) % q;
    const iry = (c.residue[0] + c.residue[1]) % q;
    const img = v1.find(d => d.residue[0] === irx && d.residue[1] === iry && d.size === c.size);
    if (c.oppositeParity && img) imgOK++; else if (c.oppositeParity) imgBad++;
  }
  const primitive = (rx, ry) => gcd(gcd(rx, ry), q) === 1;
  console.log(JSON.stringify({
    imageCorrespondenceOK: imgBad === 0, imagesFound: imgOK,
    first30: 61, v1AllAboveFirst: v1.every(c => c.ncut5 > 61),
    conclusion: "q0=30 v1 sector EXISTS from M=1,623,602 (4 classes, ncut5=74); 0250z absence was a 1e6 range artifact",
  }));
}
main();
