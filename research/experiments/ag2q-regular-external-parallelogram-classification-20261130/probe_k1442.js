// probe_k1442.js — K1442: complete classification of chart-parallelograms in the
// regular hyperoval EXTERNAL chart (hinf=0). Theorem (proved in PROOF.md):
//   Let H = {(t^2,t,1)} u {(1,0,0),(0,1,0)} (conic + nucleus), chart l_inf: Y = X + cZ
//   with Tr(c)=1 (external). Chart-parallelograms are exactly:
//     h odd : 1 (type A: {P(b),P(b+1),INF,N}, b^2+b=c+1)
//             + (q-2)/3 (type B: {P(y),P(psi(y)),P(psi^2(y)),N}, psi(y)=(b y + c)/(y+b+1))
//             = (q+1)/3 total, one per psi-orbit on PG(1,q) (fixed-point-free, order 3).
//     h even: none (type A needs Tr(1+c)=0; type B would be a psi_c-orbit in GF(q),
//             impossible because psi_c(y) in GF(q) forces y^2+y=c, unsolvable).
// Machine parts:
//   P1 brute-force 4-subset census (direct PG geometry), q = 2,4,8,16,32,64,128,
//      first external chart c (all external charts for q <= 32; two charts at 64,128).
//   P2 psi-orbit census: build psi, verify order 3 and fixed-point-freeness, count
//      orbits, produce the orbit table; cross-check P1 == orbit count for q <= 128.
//   P3 sigma-census: for each sigma, does g_sigma(x) = x^3+sigma x^2+(c+sigma)x+(c sigma+sigma+c)
//      split with 3 distinct roots? (complete enumeration; = type-B count).
//      q = 2..512 (first chart), h=10 (q=1024) and h=11 (q=2048) for the even/odd pattern.
//   P4 max_u(4) from the brute sweep (bookkeeping: conjecture-B cells at q=64,128).
// Deterministic. No randomness. SEED=73006 recorded for convention continuity (unused).
'use strict';
const fs = require('fs');

function makeGF(h, mod) {
  const q = 1 << h;
  const exp = new Array(2 * q), log = new Array(q).fill(-1);
  let x = 1;
  for (let i = 0; i < q - 1; i++) { exp[i] = x; log[x] = i; x <<= 1; if (x & q) x ^= mod; }
  for (let i = q - 1; i < 2 * q; i++) exp[i] = exp[i - (q - 1)];
  const mul = (a, b) => (a === 0 || b === 0) ? 0 : exp[log[a] + log[b]];
  const inv = (a) => { if (a === 0) throw new Error('inv0'); return exp[(q - 1 - log[a]) % (q - 1)]; };
  const add = (a, b) => a ^ b;
  const trace = (a) => { let t = 0, p = a; for (let i = 0; i < h; i++) { t ^= p; p = mul(p, p); } return t; };
  return { h, q, mul, inv, add, trace };
}
function lineThrough(F, P, R) {
  return [
    F.add(F.mul(P[1], R[2]), F.mul(P[2], R[1])),
    F.add(F.mul(P[2], R[0]), F.mul(P[0], R[2])),
    F.add(F.mul(P[0], R[1]), F.mul(P[1], R[0])),
  ];
}
function onLine(F, l, p) {
  return F.add(F.add(F.mul(l[0], p[0]), F.mul(l[1], p[1])), F.mul(l[2], p[2])) === 0;
}
function hyperoval(F) {
  const H = [];
  for (let t = 0; t < F.q; t++) H.push([F.mul(t, t), t, 1]);
  H.push([1, 0, 0]); H.push([0, 1, 0]);
  return H;
}
const MODS = { 1: 0x3, 2: 0x7, 3: 0xb, 4: 0x13, 5: 0x25, 6: 0x43, 7: 0x89, 8: 0x11d, 9: 0x211, 10: 0x409, 11: 0x805 };

// ---------- P1 brute ----------
function brute(F, c) {
  const q = F.q, H = hyperoval(F), chart = [1, 1, c];
  for (const p of H) if (onLine(F, chart, p)) throw new Error('chart meets H');
  const dirs = [];
  for (let x = 0; x < q; x++) for (let z = 0; z < q; z++) {
    if (x === 0 && z === 0) continue;
    const y = F.add(x, F.mul(c, z));
    let p;
    if (x !== 0) { const i = F.inv(x); p = [1, F.mul(y, i), F.mul(z, i)]; }
    else if (y !== 0) { const i = F.inv(y); p = [0, 1, F.mul(z, i)]; }
    else p = [0, 0, 1];
    if (!dirs.some(d => d[0] === p[0] && d[1] === p[1] && d[2] === p[2])) dirs.push(p);
  }
  if (dirs.length !== q + 1) throw new Error('dircount');
  const n = H.length;
  const pd = Array.from({ length: n }, () => new Array(n).fill(-1));
  for (let i = 0; i < n; i++) for (let j = i + 1; j < n; j++) {
    const l = lineThrough(F, H[i], H[j]);
    let hit = -1;
    for (let d = 0; d < dirs.length; d++) if (onLine(F, l, dirs[d])) { hit = d; break; }
    if (hit < 0) throw new Error('nodir');
    pd[i][j] = pd[j][i] = hit;
  }
  let count = 0, typeA = 0, typeB = 0, other = 0;
  let minDet4 = Infinity; // for P4: min determined directions over 4-subsets
  const wits = [];
  for (let a = 0; a < n; a++) for (let b = a + 1; b < n; b++)
    for (let e = b + 1; e < n; e++) for (let d = e + 1; d < n; d++) {
      const detSet = new Set();
      detSet.add(pd[a][b]); detSet.add(pd[a][e]); detSet.add(pd[a][d]);
      detSet.add(pd[b][e]); detSet.add(pd[b][d]); detSet.add(pd[e][d]);
      if (detSet.size < minDet4) minDet4 = detSet.size;
      if (pd[a][b] === pd[d][e] && pd[a][e] === pd[b][d] && pd[a][d] === pd[b][e]) {
        count++;
        const hasInf = a === q || b === q || e === q || d === q;
        const hasN = a === q + 1 || b === q + 1 || e === q + 1 || d === q + 1;
        if (hasInf && hasN) typeA++; else if (hasN) typeB++; else other++;
        if (wits.length < 4) wits.push([a, b, e, d].map(i => i < q ? i : (i === q ? 'INF' : 'N')));
      }
    }
  return { count, typeA, typeB, other, minDet4, maxU4: q + 1 - minDet4, wits };
}

// ---------- P2 psi-orbit census ----------
function psiCensus(F, c) {
  const q = F.q;
  // b: root of x^2+x = c+1 (exists iff Tr(c+1)=0)
  let b = null;
  for (let s = 0; s < q; s++) if (F.add(F.mul(s, s), s) === F.add(c, 1)) { b = s; break; }
  if (b === null) return { hOdd: false, b: null, orbits: 0, orbitSets: [] };
  // psi(y) = (b y + c)/(y + b + 1)  on PG(1,q): y = Infinity -> b, y = b+1 -> Infinity
  const psi = (y) => {
    if (y === 'INF') return b;
    if (y === b + 1) return 'INF'; // handled numerically below; kept for clarity
    throw new Error('unreachable');
  };
  const psiNum = (y) => F.mul(F.add(F.mul(b, y), c), F.inv(F.add(F.add(y, b), 1)));
  // orbit enumeration on PG(1,q): elements 0..q-1 plus INF
  const INF = -1;
  const psiP = (y) => {
    if (y === INF) return b;
    if (y === F.add(b, 1)) return INF;
    return psiNum(y);
  };
  const seen = new Set(); const orbits = [];
  let orderOK = true, fixedPts = 0;
  for (let y = 0; y < q; y++) {
    const y1 = psiP(y), y2 = psiP(y1), y3 = psiP(y2);
    if (y3 !== y) orderOK = false;
    if (y1 === y) fixedPts++;
  }
  { const y = INF; const y1 = psiP(y), y2 = psiP(y1), y3 = psiP(y2); if (y3 !== y) orderOK = false; if (y1 === y) fixedPts++; }
  for (let y = 0; y < q; y++) {
    if (seen.has(y)) continue;
    const o = [y]; let cur = y;
    for (let k = 0; k < 2; k++) { cur = psiP(cur); if (!o.includes(cur)) o.push(cur); }
    o.forEach(v => { if (v !== INF) seen.add(v); });
    orbits.push(o.slice().sort((a, b2) => (a === INF ? 999 : a) - (b2 === INF ? 999 : b2)));
  }
  const orbitSets = orbits.map(o => o.map(v => v === INF ? 'INF' : v));
  return { hOdd: true, b, orderOK, fixedPts, orbits: orbits.length, orbitSets };
}

// ---------- P3 sigma census ----------
function sigmaCensus(F, c) {
  const q = F.q;
  let nsig = 0; const sets = [];
  for (let sigma = 0; sigma < q; sigma++) {
    const roots = [];
    for (let x = 0; x < q; x++) {
      const x2 = F.mul(x, x), x3 = F.mul(x2, x);
      const val = F.add(F.add(F.add(x3, F.mul(sigma, x2)), F.mul(F.add(c, sigma), x)), F.add(F.add(F.mul(c, sigma), sigma), c));
      if (val === 0) roots.push(x);
    }
    if (roots.length === 3) { nsig++; sets.push(roots.slice().sort((a, b) => a - b).join(',')); }
    else if (roots.length > 3) throw new Error('>3 roots');
  }
  return { nsig, sets };
}

// ---------- run ----------
function main() {
  const out = { meta: { title: 'K1442 probe: regular external-chart parallelogram classification', date: '2026-11-30', deterministic: true, SEED: 73006, seedUsed: false }, parts: [], checks: {} };
  const plan = [
    { h: 1, allC: true }, { h: 2, allC: true }, { h: 3, allC: true }, { h: 4, allC: true }, { h: 5, allC: true },
    { h: 6, allC: false, nC: 3 }, { h: 7, allC: false, nC: 2 },
    { h: 8, allC: false, nC: 1, brute: false }, { h: 9, allC: false, nC: 1, brute: false },
    { h: 10, allC: false, nC: 1, brute: false }, { h: 11, allC: false, nC: 1, brute: false },
  ];
  for (const p of plan) {
    const F = makeGF(p.h, MODS[p.h]);
    const cs = [];
    for (let c = 1; c < F.q; c++) if (F.trace(c) === 1) cs.push(c);
    const list = p.allC ? cs : cs.filter((_, i) => i === 0 || (p.nC && i < p.nC));
    const doBrute = p.h <= 7;
    for (const c of list) {
      const part = { h: p.h, q: F.q, c };
      const psi = psiCensus(F, c);
      part.psi = { b: psi.b, orderOK: psi.orderOK, fixedPts: psi.fixedPts, orbits: psi.orbits };
      part.predTotal = psi.hOdd ? psi.orbits : 0;
      const sig = sigmaCensus(F, c);
      part.sigmaCount = sig.nsig;
      if (doBrute) {
        const br = brute(F, c);
        part.brute = { count: br.count, typeA: br.typeA, typeB: br.typeB, other: br.other, maxU4: br.maxU4, wits: br.wits };
        part.bruteMatchesPsi = br.count === part.predTotal;
        // cross-check: every psi orbit with no INF gives a type-B set with matching sigma-census set
        if (psi.hOdd) {
          const b = psi.b;
          const bSets = psi.orbitSets.filter(o => !o.includes('INF')).map(o => o.map(Number).sort((a, b2) => a - b2).join(',')).sort();
          part.psiBCount = bSets.length;
          part.psiSetsMatchSigma = JSON.stringify(sig.sets.slice().sort()) === JSON.stringify(bSets);
        }
      }
      out.parts.push(part);
    }
  }
  out.checks.allBruteMatchPsi = out.parts.filter(p => p.brute).every(p => p.bruteMatchesPsi);
  out.checks.allSigmaMatchPsi = out.parts.filter(p => p.psiSetsMatchSigma !== undefined).every(p => p.psiSetsMatchSigma);
  out.checks.allPsiOrder3 = out.parts.filter(p => p.psi.orderOK !== undefined).every(p => p.psi.orderOK);
  out.checks.allPsiFixedFree = out.parts.filter(p => p.psi.fixedPts !== undefined).every(p => p.psi.fixedPts === 0);
  out.checks.evenHAllZero = out.parts.filter(p => p.h % 2 === 0).every(p => p.sigmaCount === 0 && p.predTotal === 0 && (p.brute ? p.brute.count === 0 : true));
  out.checks.oddHSigmaFormula = out.parts.filter(p => p.h % 2 === 1).every(p => p.sigmaCount === (p.q - 2) / 3 && p.predTotal === (p.q + 1) / 3);
  fs.mkdirSync('out', { recursive: true });
  fs.writeFileSync('out/probe_k1442.json', JSON.stringify(out, null, 1) + '\n');
  // console summary
  for (const p of out.parts) {
    if (p.h <= 7) console.log(`h=${p.h} q=${p.q} c=${p.c} brute=${p.brute.count} (A=${p.brute.typeA},B=${p.brute.typeB},other=${p.brute.other}) psiOrbits=${p.predTotal} sigma=${p.sigmaCount} match=${p.bruteMatchesPsi} sigMatch=${p.psiSetsMatchSigma} maxU4=${p.brute.maxU4}`);
    else console.log(`h=${p.h} q=${p.q} c=${p.c} psiOrbits=${p.predTotal} sigma=${p.sigmaCount}`);
  }
  console.log(JSON.stringify(out.checks));
}
main();
