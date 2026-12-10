// gen123.js: divisor-parametrization generator for the (1,2,3) family classes
// (K2076 amend 11 candidate; independent third enumeration path).
//
// THEORY (unconditional algebra). The atom-1 quadratic in s,
//   I:   s^2 - s(x+z) + 2xz + 2 = 0
//   II:  s^2 - s(x+z) - xz + 2 = 0
//   III: 2s^2 - 2s(x+z) + xz - 2 = 0
// has discriminant w^2 = D with
//   I:   D = x^2 - 6xz + z^2 - 8,  A := x - 3z:  (A-w)(A+w) = 8(z^2+1)
//   II:  D = x^2 + 6xz + z^2 - 8,  A := x + 3z:  (A-w)(A+w) = 8(z^2+1)
//   III: D = 4(x^2 + z^2 + 4),     (w-x)(w+x) = z^2 + 4
// In I/II, A and w always have equal parity (A^2-w^2 = 8(z^2+1) is even,
// and opposite parity would make A^2-w^2 odd), so with
//   d = (A-w)/2, e = (A+w)/2   <=>   A = d+e, w = e-d,  d*e = 2(z^2+1),
// every atom-1 solution (x, s) for a given z corresponds to a SIGNED divisor
// pair (d, e) of N = 2(z^2+1) (d*e = N > 0 forces equal signs), and signed
// pairs are exactly {A0, -A0} x {+,-} from POSITIVE unordered pairs (d0<=e0):
//   I:  x in { A0+3z, -A0+3z },  II: x in { A0-3z, -A0-3z },  s = (x+zÂ±w)/2.
// In III, x = (e-d)/2, w = (d+e)/2 over positive unordered pairs of
// M = z^2+4 with d = e (mod 2), plus x -> -x.
// So per z the atom-1 solution set is FINITE and divisor-parametrized
// ("Pell-type" sharpened to a factorization condition). A class with
// span <= B has all values in [-B, B] (c = 0 is a column), so looping
// z in [-B, B] is COMPLETE for span <= B.
//
// The rest of the pipeline (t-formula, y = s+t-x, atom 2, non-degeneracy,
// span, class string) is verbatim from syscheck123.js enumerate().
//
// Modes:
//   node gen123.js --selfcheck B    compare divisor path vs discriminant path
//                                    (verbatim enumerate() inner loop) on ALL
//                                    raw solutions and classes with span <= B:
//                                    must agree exactly (two independent paths).
//   node gen123.js --cmp dump.json  compare divisor-path classes (span <=
//                                    maxSpan(dump)) with a published
//                                    classes123_*.json dump: EXACT MATCH.
//   node gen123.js --table B        complete span table <= B (per-key counts,
//                                    T(1,2,3)(B+1), per-span solutions).
//
// Epistemic: "system solution => triple-holding class" is unconditional
// algebra; "class => system solution" (2-atom ansatz) is machine-verified up
// to the dumped range (m <= 61, and m <= 100 by the brute-force counter run).
// The span table <= B is complete CONDITIONAL on the ansatz.
'use strict';
const fs = require('fs');

const KEYS = ['1,2,3', '2,1,3', '1,3,2', '3,1,2', '2,3,1', '3,2,1'];
function keyRows(key) {
  const sz = key.split(',').map(Number);
  let r3 = -1, r2 = -1, r1 = -1;
  for (let r = 0; r < 3; r++) { if (sz[r] === 3) r3 = r; else if (sz[r] === 2) r2 = r; else r1 = r; }
  return { r3, r2, r1 };
}
function sysForKey(key) {
  if (key === '2,3,1' || key === '1,3,2') return 1;
  if (key === '3,1,2' || key === '2,1,3') return 2;
  return 3;
}
function atomOK(sys, u, v, b) {
  if (sys === 1) return b * b - b * (u + v) + 2 * u * v === -2;
  if (sys === 2) return b * b - b * (u + v) - u * v === -2;
  return 2 * b * b - 2 * b * (u + v) + u * v === 2;
}
function tFrom(sys, x, z, s) {
  let den, num;
  if (sys === 1) { den = x - s + z; num = 2 * z * (x - s) - 2; }
  else if (sys === 2) { den = x - s - 2 * z; num = -(z * (x - s) + 2); }
  else { den = 2 * (x - s) - z; num = 2 + z * (x - s); }
  if (den === 0) return null;
  if (num % den !== 0) return null;
  return num / den;
}
function isqrt(n) {
  if (n < 0) return null;
  let r = Math.floor(Math.sqrt(n));
  while (r * r > n) r--;
  while ((r + 1) * (r + 1) <= n) r++;
  return r;
}
function divisors(n) { // all positive divisors, unsorted
  const d = [];
  for (let i = 1; i * i <= n; i++) if (n % i === 0) { d.push(i); if (i * i !== n) d.push(n / i); }
  return d;
}

// ---- prime-list factorization for large B (fast path) ----
let PRIMES = null, PLIM = 0;
function initPrimes(lim) {
  if (PRIMES && PLIM >= lim) return;
  PLIM = lim;
  const sieve = new Uint8Array(lim + 1);
  PRIMES = [];
  for (let i = 2; i <= lim; i++) {
    if (!sieve[i]) { PRIMES.push(i); for (let j = i * i; j <= lim; j += i) sieve[j] = 1; }
  }
}
function divisorsFast(n) {
  let m = n; const fac = [];
  for (const p of PRIMES) {
    if (p * p > m) break;
    if (m % p === 0) { let e = 0; while (m % p === 0) { m /= p; e++; } fac.push([p, e]); }
  }
  if (m > 1) fac.push([m, 1]); // m is prime (all factors <= sqrt handled; cofactor has at most one prime > sqrt... only if p*p>n loop broke: remaining m is prime or 1 PROVIDED lim >= sqrt(n))
  const divs = [1];
  for (const [p, e] of fac) {
    const cur = divs.slice(); let pk = 1;
    for (let k = 1; k <= e; k++) { pk *= p; for (const d of cur) divs.push(d * pk); }
  }
  return divs;
}

// ---- atom-1 solutions (x, s) for given (sys, z) via divisor parametrization
function atom1Div(sys, z) {
  const out = [];
  const seen = new Set();
  const push = (x, s) => { const k = x + ',' + s; if (!seen.has(k)) { seen.add(k); out.push([x, s]); } };
  const DIV = PRIMES ? divisorsFast : divisors;
  if (sys === 1 || sys === 2) {
    const N = 2 * (z * z + 1);
    for (const d of DIV(N)) {
      if (d * d > N) continue;
      const e = N / d;
      const A0 = d + e, w = e - d;
      for (const A of [A0, -A0]) {
        const x = sys === 1 ? A + 3 * z : A - 3 * z;
        for (const sg of [w, -w]) {
          if (((x + z) + sg) % 2 === 0) {
            const s = ((x + z) + sg) / 2;
            if (atomOK(sys, x, z, s)) push(x, s);
          }
        }
      }
    }
  } else {
    const M = z * z + 4;
    for (const d of DIV(M)) {
      if (d * d > M) continue;
      const e = M / d;
      if ((e - d) % 2 !== 0) continue;
      const x0 = (e - d) / 2, w = (d + e) / 2;
      for (const x of [x0, -x0]) {
        for (const sg of [w, -w]) {
          if (((x + z) + sg) % 2 === 0) {
            const s = ((x + z) + sg) / 2;
            if (atomOK(sys, x, z, s)) push(x, s);
          }
        }
      }
    }
  }
  return out;
}

// ---- atom-1 roots for given (sys, x, z) via discriminant (verbatim path) ----
function atom1Quad(sys, x, z) {
  const roots = [];
  let D;
  if (sys === 1) D = x * x - 6 * x * z + z * z - 8;
  else if (sys === 2) D = x * x + 6 * x * z + z * z - 8;
  else D = x * x + z * z + 4;
  const w = isqrt(D);
  if (w !== null && w * w === D) {
    if (((x + z) + w) % 2 === 0) roots.push(((x + z) + w) / 2);
    if (((x + z) - w) % 2 === 0 && ((x + z) - w) / 2 !== roots[0]) roots.push(((x + z) - w) / 2);
  }
  return roots; // note: w=0 double roots deduped here (the published
  // syscheck123.js enumerate() double-counts them in its informational
  // nSol; class sets are unaffected there)
}

// ---- shared pipeline from an atom-1 solution to a raw class solution ----
function finish(sys, key, x, z, s) {
  const t = tFrom(sys, x, z, s);
  if (t === null) return null;
  const y = s + t - x;
  if (!atomOK(sys, y, z, t)) return null; // defensive (auto by derivation)
  if (x === y || x === z || y === z || s === t) return null; // rows are sets
  const all = [x, y, z, s, t, 0];
  const mn = Math.min(...all), mx = Math.max(...all);
  const span = mx - mn;
  const cols3 = [x, y, z].sort((a, b) => a - b);
  const cols2 = [s, t].sort((a, b) => a - b);
  const { r3, r2, r1 } = keyRows(key);
  const rs = ['', '', ''];
  rs[r3] = cols3.map(v => v - mn).join(',');
  rs[r2] = cols2.map(v => v - mn).join(',');
  rs[r1] = String(-mn);
  return { x, y, z, s, t, span, cls: rs.join('|') };
}

// ---- enumeration via divisor path: classes with span <= collectMax ----
function enumDiv(B, collectMax) {
  const byCls = new Map(); // cls -> {span, key, sol}
  const spanSets = new Map(); // span -> Set(cls)
  let nSol = 0;
  for (const key of KEYS) {
    const sys = sysForKey(key);
    for (let z = -B; z <= B; z++) {
      for (const [x, s] of atom1Div(sys, z)) {
        const r = finish(sys, key, x, z, s);
        if (r === null) continue;
        if (r.span > collectMax) continue;
        nSol++;
        if (!spanSets.has(r.span)) spanSets.set(r.span, new Set());
        spanSets.get(r.span).add(r.cls);
        if (!byCls.has(r.cls)) byCls.set(r.cls, { span: r.span, key, sol: [r.x, r.y, r.z, r.s, r.t] });
      }
    }
  }
  return { byCls, spanSets, nSol };
}

// ---- enumeration via discriminant path (x, z in [-B, B]) ----
function enumQuad(B, collectMax) {
  const byCls = new Map();
  const spanSets = new Map();
  let nSol = 0;
  for (const key of KEYS) {
    const sys = sysForKey(key);
    for (let x = -B; x <= B; x++) for (let z = -B; z <= B; z++) {
      for (const s of atom1Quad(sys, x, z)) {
        if (!atomOK(sys, x, z, s)) continue;
        const r = finish(sys, key, x, z, s);
        if (r === null) continue;
        if (r.span > collectMax) continue;
        nSol++;
        if (!spanSets.has(r.span)) spanSets.set(r.span, new Set());
        spanSets.get(r.span).add(r.cls);
        if (!byCls.has(r.cls)) byCls.set(r.cls, { span: r.span, key, sol: [r.x, r.y, r.z, r.s, r.t] });
      }
    }
  }
  return { byCls, spanSets, nSol };
}

const args = process.argv.slice(2);
let allOk = true;

if (args[0] === '--selfcheck') {
  const B = parseInt(args[1], 10);
  const dv = enumDiv(B, B);
  const qd = enumQuad(B, B);
  const cmpMaps = () => {
    if (dv.byCls.size !== qd.byCls.size) return 'class count ' + dv.byCls.size + ' vs ' + qd.byCls.size;
    for (const [cls, v] of dv.byCls) {
      const o = qd.byCls.get(cls);
      if (!o) return 'missing in quad: ' + cls;
      if (o.span !== v.span || o.key !== v.key) return 'meta mismatch ' + cls;
    }
    return null;
  };
  const err = cmpMaps();
  console.log('SELFCHECK B=' + B + ': divisor ' + dv.byCls.size + ' cls / ' + dv.nSol + ' sol, quad ' + qd.byCls.size + ' cls / ' + qd.nSol + ' sol -> ' + (err ? 'MISMATCH: ' + err : 'EXACT MATCH (classes, spans, keys, raw solution counts)'));
  if (err || dv.nSol !== qd.nSol) allOk = false;
} else if (args[0] === '--cmp') {
  const dump = JSON.parse(fs.readFileSync(args[1], 'utf8'));
  const maxSpan = Math.max(...dump.map(r => r.span));
  const { byCls } = enumDiv(maxSpan, maxSpan);
  const dumpSet = new Set(dump.map(r => r.cls));
  let missing = 0, extra = 0, meta = 0;
  for (const rec of dump) {
    const v = byCls.get(rec.cls);
    if (!v) { missing++; console.log('MISSING-IN-DIVISOR ' + rec.cls + ' (' + rec.key + ')'); }
    else if (v.span !== rec.span || v.key !== rec.key) { meta++; console.log('META MISMATCH ' + rec.cls); }
  }
  for (const cls of byCls.keys()) if (!dumpSet.has(cls)) { extra++; console.log('EXTRA-IN-DIVISOR ' + cls + ' span ' + byCls.get(cls).span); }
  console.log('CMP vs ' + args[1] + ' (span<=' + maxSpan + '): divisor ' + byCls.size + ' cls vs dump ' + dump.length + ' -> ' + (missing === 0 && extra === 0 && meta === 0 && byCls.size === dump.length ? 'EXACT MATCH' : 'MISMATCH missing=' + missing + ' extra=' + extra + ' meta=' + meta));
  if (missing !== 0 || extra !== 0 || meta !== 0 || byCls.size !== dump.length) allOk = false;
} else if (args[0] === '--table') {
  const B = parseInt(args[1], 10);
  initPrimes(Math.ceil(Math.sqrt(2 * (B * B + 1))) + 2);
  const { byCls, spanSets, nSol } = enumDiv(B, B);
  const spans = Array.from(spanSets.keys()).sort((a, b) => a - b);
  let total = 0, T = 0;
  const perKeySpan = new Map();
  for (const [cls, v] of byCls) perKeySpan.set(v.span + ':' + v.key, (perKeySpan.get(v.span + ':' + v.key) || 0) + 1);
  console.log('# complete (1,2,3) span table <= ' + B + ' (divisor path, ansatz-conditional)');
  for (const s of spans) {
    const n = spanSets.get(s).size;
    total += n; T += n * (B + 1 - s);
    const byKey = {};
    for (const key of KEYS) if (perKeySpan.get(s + ':' + key)) byKey[key] = perKeySpan.get(s + ':' + key);
    // representative solutions (deduped across keys)
    const sols = new Map();
    for (const cls of spanSets.get(s)) { const v = byCls.get(cls); sols.set(v.sol.join(','), { sys: sysForKey(v.key), sol: v.sol }); }
    const solStr = Array.from(sols.values()).map(v => 'S' + v.sys + '(' + v.sol.join(',') + ')').sort().join(' ');
    console.log('span ' + s + ' -> ' + n + 'cls ' + JSON.stringify(byKey) + '  ' + solStr);
  }
  console.log('total classes span<=' + B + ': ' + total + '   T(1,2,3)(' + (B + 1) + ') = ' + T + '   raw solutions: ' + nSol);
  if (process.env.JSON) {
    const recs = [];
    for (const [cls, v] of byCls) recs.push({ span: v.span, key: v.key, sys: sysForKey(v.key), sol: v.sol, cls });
    recs.sort((a, b) => a.span - b.span || a.cls < b.cls ? -1 : 1);
    fs.writeFileSync(process.env.JSON, JSON.stringify(recs));
    console.log('wrote ' + recs.length + ' class records to ' + process.env.JSON);
  }
}
console.log('GEN123 ' + (allOk ? 'ALL PASS' : 'FAIL'));
