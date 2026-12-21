// fam123.js: explicit infinite families for the (1,2,3) class spans, and
// exhaustion verification against the divisor-path enumeration (K2076 amend
// 11 candidate).
//
// DISCOVERED STRUCTURE (from the complete span tables <= 1000/10^4/3*10^4,
// gen123.js divisor path). With Fibonacci F, Lucas L (F(0)=0, F(1)=1,
// L(0)=2, L(1)=1) and Pell P, half-companion Q (P(0)=0, P(1)=1, Q(0)=1,
// Q(1)=1, both v(n)=2v(n-1)+v(n-2)):
//
//   system I (keys 1,3,2 / 2,3,1):
//     A_k (k>=0): (-F(2k+4),  F(2k),  L(2k+2), -L(2k+3),  L(2k+1))  span L(2k+4)
//     B_k (k>=0): (-L(2k),    L(2k+4), F(2k+2),  L(2k+1),  L(2k+3))  span 3L(2k+2)
//     C_k (k>=0): (-P(2k+4),  P(2k),  Q(2k+2), -(P(2k+4)+P(2k+2)),
//                                          P(2k+2)+P(2k))          span Q(2k+4)
//     D_k (k>=1): (-Q(2k+2),  Q(2k-2), -P(2k), -(P(2k+2)+P(2k)),
//                                        -(P(2k)+P(2k-2)))         span Q(2k+2)+Q(2k-2)
//   system II (keys 3,1,2 / 2,1,3):
//     E_k (k>=1): (-(P(2k+1)-P(2k-2)), P(2k+2)+P(2k-1), -P(2k),
//                 Q(2k-1), Q(2k+1))                               span Q(2k+2)+Q(2k-2)
//     F_k (k>=1): (-L(6k+2), L(6k-2), F(6k)/2, -L(6k+3)/2,
//                 -L(6k-3)/2)                                     span 3L(6k)
//   system III (keys 1,2,3 / 3,2,1):
//     G_k (k>=1): (-(2Q(2k+1)-P(2k+1)), 2P(2k)-P(2k-1), 2Q(2k),
//                 -Q(2k+1), Q(2k-1))                              span 3P(2k+1)
//     H_k (k>=0): (-2F(6k+8), 2F(6k+4), L(6k+6)/2, -L(6k+9)/2,
//                 L(6k+3)/2)                                      span 3F(6k+9)/2
//   sporadic (system I AND II, z=0): (3,-3,0,1,-1), (3,-3,0,2,-2), span 6.
//
// Notable: E spans == D spans (identical formula); F spans = 3L(6k) are the
// B-spans 3L(2k+2) with k = 3m-1; hence every system-II span coincides with a
// system-I span. Negations of solutions are solutions (all equations even).
//
// PROOF EPISTEMICS. Each family identity (system equations, chord sum,
// t-formula, span formula) is an exponential polynomial in lambda^k with at
// most 3 distinct bases (phi^{+/-2} or (3+2*sqrt2)^{+/-1} and 1), i.e. a
// linear recurrence sequence of order <= 3; vanishing at 4 consecutive k
// implies vanishing for all k. This script verifies 10+ consecutive k per
// family (well beyond the order), making the identities THEOREMS
// (machine-assisted, finitely checkable). Non-degeneracy is checked over the
// same range and is manifest asymptotically (distinct growth rates).
// EXHAUSTION (families = ALL classes) is verified exactly up to span 30000
// against the independent divisor-path enumeration; beyond that it is a
// CONJECTURE (next inflows predicted from the families).
//
// Modes:
//   node fam123.js verify           family identities, k up to safe 2^50 bound
//   node fam123.js exhaust [B]      exhaustion vs gen123 divisor path (def 30000)
'use strict';

// ---- F/L and P/Q ----
function seqFib(n) { const F = [0n, 1n]; for (let i = 2; i <= n; i++) F.push(F[i - 1] + F[i - 2]); return F; }
function seqLuc(n) { const L = [2n, 1n]; for (let i = 2; i <= n; i++) L.push(L[i - 1] + L[i - 2]); return L; }
function seqPell(n) { const P = [0n, 1n]; for (let i = 2; i <= n; i++) P.push(2n * P[i - 1] + P[i - 2]); return P; }
function seqQC(n) { const Q = [1n, 1n]; for (let i = 2; i <= n; i++) Q.push(2n * Q[i - 1] + Q[i - 2]); return Q; }

// ---- verbatim core from gen123.js (BigInt-adapted checks in verify) ----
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
function atomOKB(sys, u, v, b) { // BigInt version
  if (sys === 1) return b * b - b * (u + v) + 2n * u * v === -2n;
  if (sys === 2) return b * b - b * (u + v) - u * v === -2n;
  return 2n * b * b - 2n * b * (u + v) + u * v === 2n;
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
function tFromB(sys, x, z, s) {
  let den, num;
  if (sys === 1) { den = x - s + z; num = 2n * z * (x - s) - 2n; }
  else if (sys === 2) { den = x - s - 2n * z; num = -(z * (x - s) + 2n); }
  else { den = 2n * (x - s) - z; num = 2n + z * (x - s); }
  if (den === 0n) return null;
  if (num % den !== 0n) return null;
  return num / den;
}
function clsOf(key, sol) {
  const [x, y, z, s, t] = sol;
  const all = [x, y, z, s, t, 0];
  const mn = Math.min(...all);
  const cols3 = [x, y, z].sort((a, b) => a - b);
  const cols2 = [s, t].sort((a, b) => a - b);
  const { r3, r2, r1 } = keyRows(key);
  const rs = ['', '', ''];
  rs[r3] = cols3.map(v => v - mn).join(',');
  rs[r2] = cols2.map(v => v - mn).join(',');
  rs[r1] = String(-mn);
  return { cls: rs.join('|'), span: Math.max(...all) - mn };
}

// ---- families ----
// Each: { name, sys, kmin, kmax, sol(F,L,P,Q,k) -> [x,y,z,s,t] (BigInt), span(k) }
function buildFamilies() {
  const N = 620;
  const F = seqFib(N), L = seqLuc(N), P = seqPell(N), Q = seqQC(N);
  const b = x => BigInt(x);
  const fams = [];
  fams.push({
    name: 'A', sys: 1, kmin: 0, kmax: 100,
    sol: k => [-F[2 * k + 4], F[2 * k], L[2 * k + 2], -L[2 * k + 3], L[2 * k + 1]],
    span: k => L[2 * k + 4],
  });
  fams.push({
    name: 'B', sys: 1, kmin: 0, kmax: 100,
    sol: k => [-L[2 * k], L[2 * k + 4], F[2 * k + 2], L[2 * k + 1], L[2 * k + 3]],
    span: k => 3n * L[2 * k + 2],
  });
  fams.push({
    name: 'C', sys: 1, kmin: 0, kmax: 100,
    sol: k => [-P[2 * k + 4], P[2 * k], Q[2 * k + 2], -(P[2 * k + 4] + P[2 * k + 2]), P[2 * k + 2] + P[2 * k]],
    span: k => Q[2 * k + 4],
  });
  fams.push({
    name: 'D', sys: 1, kmin: 1, kmax: 100,
    sol: k => [-Q[2 * k + 2], Q[2 * k - 2], -P[2 * k], -(P[2 * k + 2] + P[2 * k]), -(P[2 * k] + P[2 * k - 2])],
    span: k => Q[2 * k + 2] + Q[2 * k - 2],
  });
  fams.push({
    name: 'E', sys: 2, kmin: 1, kmax: 100,
    sol: k => [-(P[2 * k + 1] - P[2 * k - 2]), P[2 * k + 2] + P[2 * k - 1], -P[2 * k], Q[2 * k - 1], Q[2 * k + 1]],
    span: k => Q[2 * k + 2] + Q[2 * k - 2],
  });
  fams.push({
    name: 'F', sys: 2, kmin: 1, kmax: 100,
    sol: k => [-L[6 * k + 2], L[6 * k - 2], F[6 * k] / 2n, -L[6 * k + 3] / 2n, -L[6 * k - 3] / 2n],
    span: k => 3n * L[6 * k],
  });
  fams.push({
    name: 'G', sys: 3, kmin: 1, kmax: 100,
    sol: k => [-(2n * Q[2 * k + 1] - P[2 * k + 1]), 2n * P[2 * k] - P[2 * k - 1], 2n * Q[2 * k], -Q[2 * k + 1], Q[2 * k - 1]],
    span: k => 3n * P[2 * k + 1],
  });
  fams.push({
    name: 'H', sys: 3, kmin: 0, kmax: 100,
    sol: k => [-2n * F[6 * k + 8], 2n * F[6 * k + 4], L[6 * k + 6] / 2n, -L[6 * k + 9] / 2n, L[6 * k + 3] / 2n],
    span: k => 3n * F[6 * k + 9] / 2n,
  });
  return fams;
}
const SPORADICS = [
  { sys: [1, 2], sol: [3, -3, 0, 1, -1] },
  { sys: [1, 2], sol: [3, -3, 0, 2, -2] },
];

// ---- verify mode (fully BigInt: intermediate products exceed 2^53 early) ----
function verify() {
  const fams = buildFamilies();
  let allOk = true;
  for (const f of fams) {
    let pass = 0, firstSpan = null, lastSpan = null;
    for (let k = f.kmin; k <= f.kmax; k++) {
      const [x, y, z, s, t] = f.sol(k);
      const ok =
        atomOKB(f.sys, x, z, s) && atomOKB(f.sys, y, z, t) &&
        x + y === s + t &&
        tFromB(f.sys, x, z, s) === t && tFromB(f.sys, y, z, t) === s &&
        !(x === y || x === z || y === z || s === t);
      const all = [x, y, z, s, t, 0n];
      const sp = all.reduce((a, v) => v > a ? v : a, all[0]) - all.reduce((a, v) => v < a ? v : a, all[0]); // BigInt max-min
      const spf = f.span(k);
      if (!ok || sp !== spf) {
        console.log('FAMILY ' + f.name + ' FAIL at k=' + k + ' (eq=' + ok + ' span ' + sp + ' vs ' + spf + ')');
        allOk = false;
      } else {
        pass++;
        if (firstSpan === null) firstSpan = sp;
        lastSpan = sp;
      }
    }
    console.log('FAMILY ' + f.name + ' (sys' + f.sys + ', k=' + f.kmin + '..' + f.kmax + '): ' + pass + '/' + (f.kmax - f.kmin + 1) + ' PASS, spans ' + firstSpan + ' .. ' + lastSpan);
  }
  console.log('SPORADICS:');
  for (const sp of SPORADICS) {
    const [x, y, z, s, t] = sp.sol;
    let ok = x + y === s + t && !(x === y || x === z || y === z || s === t);
    for (const sys of sp.sys) ok = ok && atomOK(sys, x, z, s) && atomOK(sys, y, z, t) && tFrom(sys, x, z, s) === t && tFrom(sys, y, z, t) === s;
    console.log('SPORADIC (' + sp.sol.join(',') + '): ' + (ok ? 'PASS (sys ' + sp.sys.join('+') + ')' : 'FAIL'));
    if (!ok) allOk = false;
  }
  console.log('FAM123 VERIFY ' + (allOk ? 'ALL PASS' : 'FAIL'));
}

// ---- exhaust mode: compare family-generated class set vs divisor path ----
function exhaust(B) {
  // divisor path (verbatim from gen123.js)
  const divisors = n => { const d = []; for (let i = 1; i * i <= n; i++) if (n % i === 0) { d.push(i); if (i * i !== n) d.push(n / i); } return d; };
  let PRIMES = null;
  function initPrimes(lim) {
    const sieve = new Uint8Array(lim + 1); PRIMES = [];
    for (let i = 2; i <= lim; i++) { if (!sieve[i]) { PRIMES.push(i); for (let j = i * i; j <= lim; j += i) sieve[j] = 1; } }
  }
  function divisorsFast(n) {
    let m = n; const fac = [];
    for (const p of PRIMES) { if (p * p > m) break; if (m % p === 0) { let e = 0; while (m % p === 0) { m /= p; e++; } fac.push([p, e]); } }
    if (m > 1) fac.push([m, 1]);
    const divs = [1];
    for (const [p, e] of fac) { const cur = divs.slice(); let pk = 1; for (let k = 1; k <= e; k++) { pk *= p; for (const d of cur) divs.push(d * pk); } }
    return divs;
  }
  function atom1Div(sys, z) {
    const out = []; const seen = new Set();
    const push = (x, s) => { const k = x + ',' + s; if (!seen.has(k)) { seen.add(k); out.push([x, s]); } };
    const DIV = PRIMES ? divisorsFast : divisors;
    if (sys === 1 || sys === 2) {
      const N = 2 * (z * z + 1);
      for (const d of DIV(N)) {
        if (d * d > N) continue;
        const e = N / d; const A0 = d + e, w = e - d;
        for (const A of [A0, -A0]) {
          const x = sys === 1 ? A + 3 * z : A - 3 * z;
          for (const sg of [w, -w]) if (((x + z) + sg) % 2 === 0) { const s = ((x + z) + sg) / 2; if (atomOK(sys, x, z, s)) push(x, s); }
        }
      }
    } else {
      const M = z * z + 4;
      for (const d of DIV(M)) {
        if (d * d > M) continue;
        const e = M / d;
        if ((e - d) % 2 !== 0) continue;
        const x0 = (e - d) / 2, w = (d + e) / 2;
        for (const x of [x0, -x0]) for (const sg of [w, -w]) if (((x + z) + sg) % 2 === 0) { const s = ((x + z) + sg) / 2; if (atomOK(sys, x, z, s)) push(x, s); }
      }
    }
    return out;
  }
  initPrimes(Math.ceil(Math.sqrt(2 * (B * B + 1))) + 2);
  // enumerated classes: cls -> {span, key, sol}
  const enumCls = new Map();
  for (const key of KEYS) {
    const sys = sysForKey(key);
    for (let z = -B; z <= B; z++) {
      for (const [x, s] of atom1Div(sys, z)) {
        const t = tFrom(sys, x, z, s);
        if (t === null) continue;
        const y = s + t - x;
        if (!atomOK(sys, y, z, t)) continue;
        if (x === y || x === z || y === z || s === t) continue;
        const all = [x, y, z, s, t, 0];
        if (Math.max(...all) - Math.min(...all) > B) continue;
        const { cls, span } = clsOf(key, [x, y, z, s, t]);
        if (!enumCls.has(cls)) enumCls.set(cls, { span, key, sol: [x, y, z, s, t] });
      }
    }
  }
  // family-generated classes
  const fams = buildFamilies();
  const famCls = new Map(); // cls -> {span, key, fam}
  let famCount = 0;
  for (const f of fams) {
    for (let k = f.kmin; k <= f.kmax; k++) {
      if (Number(f.span(k)) > B) break;
      const solB = f.sol(k);
      for (const sgn of [1n, -1n]) {
        const sol = solB.map(v => Number(sgn * v));
        for (const key of KEYS) {
          if (sysForKey(key) !== f.sys) continue;
          const { cls, span } = clsOf(key, sol);
          const prev = famCls.get(cls);
          if (prev && prev.span !== span) { console.log('FAM SPAN CONFLICT ' + cls); process.exitCode = 1; }
          if (!prev || !prev.keys.includes(key)) {
            const rec = prev || { span, keys: [], fam: f.name + '_' + k };
            rec.keys.push(key);
            famCls.set(cls, rec);
          }
        }
        famCount++;
      }
    }
  }
  for (const sp of SPORADICS) {
    for (const sgn of [1, -1]) {
      const sol = sp.sol.map(v => sgn * v);
      for (const key of KEYS) {
        if (!sp.sys.includes(sysForKey(key))) continue;
        const { cls, span } = clsOf(key, sol);
        const prev = famCls.get(cls);
        if (prev && prev.span !== span) { console.log('SPOR SPAN CONFLICT ' + cls); process.exitCode = 1; }
        if (!prev || !prev.keys.includes(key)) {
          const rec = prev || { span, keys: [], fam: 'sporadic' };
          rec.keys.push(key);
          famCls.set(cls, rec);
        }
      }
    }
  }
  // compare: every enumerated cls must have ALL its (key) variants in famCls and vice versa.
  // enumCls is per-(cls,key); rebuild enum as cls -> {span, keys}
  const enumAgg = new Map();
  for (const [cls, v] of enumCls) {
    const rec = enumAgg.get(cls) || { span: v.span, keys: [] };
    rec.keys.push(v.key);
    enumAgg.set(cls, rec);
  }
  let missing = 0, extra = 0, meta = 0;
  for (const [cls, rec] of enumAgg) {
    const f = famCls.get(cls);
    if (!f) { missing++; if (missing <= 10) console.log('MISSING-IN-FAMILIES ' + cls + ' span ' + rec.span + ' [' + rec.keys.join(' ') + ']'); continue; }
    if (f.span !== rec.span || f.keys.length !== rec.keys.length || !rec.keys.every(k => f.keys.includes(k))) { meta++; if (meta <= 10) console.log('META MISMATCH ' + cls + ' fam=' + f.fam + ' ' + f.keys.join('/') + ' vs enum ' + rec.keys.join('/')); }
  }
  for (const [cls, f] of famCls) {
    const e = enumAgg.get(cls);
    if (!e) { extra++; if (extra <= 10) console.log('EXTRA-IN-FAMILIES ' + cls + ' span ' + f.span + ' (' + f.fam + ')'); }
  }
  const nEnumCls = enumAgg.size, nFamCls = famCls.size;
  console.log('EXHAUST B=' + B + ': enum ' + nEnumCls + ' cls, families ' + nFamCls + ' cls -> ' +
    (missing === 0 && extra === 0 && meta === 0 ? 'EXACT MATCH (every class in span<=' + B + ' is a family member or sporadic)' : 'MISMATCH missing=' + missing + ' extra=' + extra + ' meta=' + meta));
  if (missing !== 0 || extra !== 0 || meta !== 0) process.exitCode = 1;
}

const args = process.argv.slice(2);
if (args[0] === 'verify') verify();
else if (args[0] === 'exhaust') exhaust(parseInt(args[1] || '30000', 10));
else console.log('usage: node fam123.js verify | node fam123.js exhaust [B]');
