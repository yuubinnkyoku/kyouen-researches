// density_analysis3.js: (1,2,2)/(2,2,1) family class density + analytic constant
// Model (K2070 section 11): (1,2,2) classes <-> surface solutions
//   (K,W,u): K>=0, W>=1, K=W=u (mod 2), K^2+W^2=2u^2-8; 2 classes/solution (K>=1),
//   1 class if K=0; span = (max(K,u,W)+max(u,W))/2.
//   In (x,y)=((K+W)/2,(K-W)/2): x>y, x+y>=0; x^2+y^2+4=u^2.
//   Span simplification (EXACT, by hand):
//     solution (x,y), x>y>=1  -> K=x+y>=1: 2 classes, span=(x+y+u)/2
//       (u<=x+y always since u^2-(x+y)^2=4-2xy<=0; u>x-y always)
//     solution (x,-y), x>y>=1 -> K=x-y>=0: 2 classes, span=max(x+y,u)=x+y
//       (u<=x+y always); K=0 (x=y) -> Pell family, 1 class, span=2x
//   Hence N_122(X) = 2*B1(X) + 2*D(X) + P(X) where
//     B1(X) = #{(x,y,u): x>y>=1, x^2+y^2+4=u^2, x+y+u<=2X}   [branch 1]
//     D(X)  = #{(x,y,u): x>y>=1, x^2+y^2+4=u^2, x+y<=X}       [branch 2 = K2073 D]
//     P(X)  = #{x>=1: 2x^2+4=u^2, 2x<=X}                       [Pell, O(log X)]
// Divisor parametrization (y odd: de=y^2+4, d<e odd, x=(e-d)/2, u=(e+d)/2;
//   y=2z: d'e'=z^2+1, x=e'-d', u=e'+d'):
//   branch 1 odd: e+y<=2X, e>2y+d <=> y in ( d+sqrt(2d^2-4), (-d+sqrt(d^2+8dX-16))/2 ]
//   branch 1 even: e'+z<=X, e'-d'>2z <=> z in ( d'+sqrt(2d'^2-1), (-d'+sqrt(d'^2+4d'X-4))/2 ]
//   branch 2 odd: x+y<=X <=> y in ( d+sqrt(2d^2-4), -d+sqrt(2dX+2d^2-4) ]
//   branch 2 even: <=> z in ( d'+sqrt(2d'^2-1), -d'+sqrt(d'X+2d'^2-1) ]
// Analytic constants (same Euler products as K2073/K2074):
//   C_odd=1/pi (odd moduli, y^2=-4), C_all=3/(2pi) (all moduli, z^2=-1)
//   Branch-1 window integrals (exact, by hand):
//     J_Bodd = int_0^{mu*} w_B(mu)/(2 mu) dmu = ln2/2, mu* = 3*sqrt2-4
//       w_B(mu) = (sqrt(mu^2+8mu)-(3+2sqrt2)mu)/2  [sub mu=4(sec-1): 4 int sec^3]
//     J_Beven = int_0^{nu*} w_e(nu)/nu dnu = ln2/2, nu* = (3*sqrt2-4)/2
//   beta_B = C_odd*J_Bodd + C_all*J_Beven = 5 ln2/(4 pi)   ~= 0.275796
//   beta = N/X -> 2c + 2 beta_B = 5 asinh(1)/(2 sqrt2 pi) + 5 ln2/(2 pi)
//        = (5/(2 pi)) (asinh(1)/sqrt2 + ln2)              ~= 1.047538
//   T(1,2,2)/m^2 -> 5 beta                                 ~= 5.237692
//   IE 2nd tier -> 2*5 beta + 20c + 45 ln2/(8 pi)          ~= 16.675932
'use strict';

function spfSieve(n) {
  const spf = new Int32Array(n + 1);
  for (let i = 2; i <= n; i++) {
    if (!spf[i]) { for (let j = i; j <= n; j += i) if (!spf[j]) spf[j] = i; }
  }
  return spf;
}
function powMod(b, e, m) { let r = 1; b %= m; while (e > 0) { if (e & 1) r = r * b % m; b = b * b % m; e >>= 1; } return r; }
function invMod(a, m) { let [old_r, r] = [a, m], [old_s, s] = [1, 0]; while (r) { const q = Math.floor(old_r / r); [old_r, r] = [r, old_r - q * r]; [old_s, s] = [s, old_s - q * s]; } return ((old_s % m) + m) % m; }
function sqrtModP(a, p) {
  a = ((a % p) + p) % p;
  if (a === 0) return [0];
  if (powMod(a, (p - 1) / 2, p) !== 1) return [];
  let q = p - 1, s = 0;
  while (q % 2 === 0) { q /= 2; s++; }
  let z = 2;
  while (powMod(z, (p - 1) / 2, p) !== p - 1) z++;
  let m = s, c = powMod(z, q, p), t = powMod(a, q, p), r = powMod(a, (q + 1) / 2, p);
  while (t !== 1) {
    let i = 0, t2 = t;
    while (t2 !== 1) { t2 = t2 * t2 % p; i++; }
    const b = powMod(c, 1 << (m - i - 1), p);
    m = i; c = b * b % p; t = t * c % p; r = r * b % p;
  }
  return r * r % p === a ? [r] : [];
}
function hensel(r, a, pk, p) {
  const fr = ((r * r - a) % (pk * p) + pk * p) % (pk * p);
  const inv2r = invMod((2 * r) % p, p);
  const j = ((p - ((fr / pk) * inv2r) % p) % p + p) % p;
  return (r + pk * j) % (pk * p);
}
function rootsModN(a, n, spf) { // ALL roots of t^2 = a mod n (n ODD); a = -1 or -4
  if (n === 1) return [0];
  const fac = [];
  let m = n;
  while (m > 1) { const p = spf[m]; let pk = 1; while (m % p === 0) { m /= p; pk *= p; } fac.push([p, pk]); }
  const per = [];
  for (const [p, pk] of fac) {
    if (p % 4 !== 1) return [];
    const r0 = sqrtModP(a, p);
    if (r0.length === 0) return [];
    let r = r0[0];
    let cur = p;
    while (cur < pk) { r = hensel(r, a, cur, p); cur *= p; }
    r %= pk;
    per.push(r === 0 ? [[0], pk] : [[r, pk - r], pk]);
  }
  let roots = [0];
  let mod = 1;
  for (const [rlist, pk] of per) {
    const nr = [];
    for (const c of roots) {
      for (const r of rlist) {
        const t = ((r - c) % pk + pk) % pk * invMod(mod % pk, pk) % pk;
        nr.push(c + t * mod);
      }
    }
    roots = nr;
    mod *= pk;
  }
  return roots;
}
function rootsNeg1(m, spf) { // ALL roots of t^2 = -1 mod m, ANY m >= 1
  if (m === 1) return [0];
  if (m % 4 === 0) return [];
  if (m % 2 === 0) {
    const m1 = m / 2; // m = 2*m1, m1 odd
    const r1 = rootsModN(-1, m1, spf);
    if (r1.length === 0) return [];
    return r1.map(r => (r % 2 === 1) ? r : r + m1); // odd lifts mod 2*m1
  }
  return rootsModN(-1, m, spf);
}
function isqrt(n) { // exact floor sqrt for n >= 0, n < 2^53
  if (n < 0) return -1;
  let r = Math.floor(Math.sqrt(n));
  while (r > 0 && r * r > n) r--;
  while ((r + 1) * (r + 1) <= n) r++;
  return r;
}

// yMin for the x>y condition: y > d + sqrt(2d^2-4) (odd), z > d'+sqrt(2d'^2-1) (even)
function yMinOdd(d) { return d === 1 ? 1 : d + isqrt(2 * d * d - 4) + 1; }
function zMinEven(dp) { return dp + isqrt(2 * dp * dp - 1) + 1; } // dp=1 -> 3 (correct)

// ---- exact counters for the two branches; fill span histograms, heuristic sums ----
// branch: 'B1' (window x+y+u<=2X, span (x+y+u)/2) or 'D' (window x+y<=X, span x+y)
function countBranch(X, spf, hist, branch, wantHeuristic) {
  let count = 0, H = 0;
  const half = branch === 'B1' ? 2 * X : X; // scale of the window
  // odd y: modulus d odd
  for (let d = 1; d <= (branch === 'B1' ? 2 * X : X); d += 2) {
    let yMax;
    if (branch === 'B1') {
      const rad = d * d + 8 * d * X - 16;
      if (rad < 0) break;
      yMax = Math.floor((-d + isqrt(rad)) / 2);
    } else {
      const rad = 2 * d * X + 2 * d * d - 4;
      if (rad < 0) break;
      yMax = -d + isqrt(rad);
    }
    const yMin = yMinOdd(d);
    if (yMax < yMin) continue;
    if (d === 1) {
      for (let y = (yMin % 2 === 1 ? yMin : yMin + 1); y <= yMax; y += 2) {
        count++;
        const e = y * y + 4;
        const sp = branch === 'B1' ? (e + y) / 2 : (e - 1) / 2 + y; // (e-d)/2+y with d=1
        if (hist && sp < hist.length) hist[sp]++;
      }
      H += (yMax - yMin + 1) / 2;
      continue;
    }
    const roots = rootsModN(-4, d, spf);
    if (roots.length === 0) continue;
    if (wantHeuristic) H += roots.length * (yMax - yMin + 1) / (2 * d);
    for (const r of roots) {
      let y = ((r % d) + d) % d; if (y === 0) y = d;
      if (y % 2 === 0) y += d;
      while (y < yMin) y += 2 * d;
      for (; y <= yMax; y += 2 * d) {
        count++;
        const e = (y * y + 4) / d;
        const sp = branch === 'B1' ? (e + y) / 2 : (e - d) / 2 + y;
        if (hist && sp < hist.length) hist[sp]++;
      }
    }
  }
  const cOdd = count, Hodd = H;
  // even y = 2z: modulus dp (all)
  const dpMax = branch === 'B1' ? Math.floor(X / 2) + 1 : X;
  for (let dp = 1; dp <= dpMax; dp++) {
    let zMax;
    if (branch === 'B1') {
      const rad = dp * dp + 4 * dp * X - 4;
      if (rad < 0) break;
      zMax = Math.floor((-dp + isqrt(rad)) / 2);
    } else {
      const rad = dp * X + 2 * dp * dp - 1;
      if (rad < 0) break;
      zMax = -dp + isqrt(rad);
    }
    const zMin = zMinEven(dp);
    if (zMax < zMin) continue;
    if (dp === 1) {
      for (let z = zMin; z <= zMax; z++) {
        count++;
        const ep = z * z + 1;
        const sp = branch === 'B1' ? ep + z : ep - 1 + 2 * z; // e'-d'+2z with d'=1
        if (hist && sp < hist.length) hist[sp]++;
      }
      H += (zMax - zMin + 1);
      continue;
    }
    const roots = rootsNeg1(dp, spf);
    if (roots.length === 0) continue;
    if (wantHeuristic) H += roots.length * (zMax - zMin + 1) / dp;
    for (const r of roots) {
      let z = ((r % dp) + dp) % dp; if (z === 0) z = dp;
      while (z < zMin) z += dp;
      for (; z <= zMax; z += dp) {
        count++;
        const ep = (z * z + 1) / dp;
        const sp = branch === 'B1' ? ep + z : ep - dp + 2 * z;
        if (hist && sp < hist.length) hist[sp]++;
      }
    }
  }
  return { count, H, cOdd, Hodd, cEven: count - cOdd, Heven: H - Hodd };
}

// Pell family: x>=1, 2x^2+4=u^2 <=> (u/2)^2-2(x/2)^2=1 (x,u even): span 2x
function pellSpans(X, hist) {
  let cnt = 0;
  let m = 2, n = 3; // fundamental solution (n,m)=(3,2): n^2-2m^2=1
  while (4 * m <= X) { // span = 2x = 4m
    cnt++;
    if (hist && 4 * m < hist.length) hist[4 * m]++;
    // (n + m*sqrt2) * (3 + 2*sqrt2): n' = 3n+4m, m' = 2n+3m  [(3,2)->(17,12)]
    const nm = m, nn = n;
    n = 3 * nn + 4 * nm;
    m = 2 * nn + 3 * nm;
  }
  return cnt;
}

// ===================== t-block trajectory main (this session) =====================
// Exact t-block contribution trajectory for the 3xm q=4 IE tier analysis (K2076).
// t-block = profiles (1,2,2)+(2,2,1)+(2,1,2), shared exact weight
//   P_122 = C(m-1,2)*C(m-2,1)^2 / C(m,3)^3 = 108/(m^3 (m-1)^2)
// counts: T(1,2,2)=T(2,2,1)=10*A(m), A(m)=sum_{s<=m-1} ncls[s]*(m-s);
//         T(2,1,2)=20*C(m), C(m)=2*sum_{k<=m-1} s(k)*(m-k)
// contrib*m^3 = P_122 * (2*T122 + T212) * m^3 = 2160*(A(m)+C(m))/(m-1)^2
// density-booking limit: 108*(10*beta+20*c) = 1666.9619...
'use strict';

// ---- template k-solutions (template_equation2.js logic, verbatim) ----
function solutions(K) {
  const out = [];
  for (let k = 3; k <= K; k++) {
    const umin0 = Math.ceil(Math.sqrt((k * k + 8) / 2));
    const umin = (umin0 + k) % 2 !== 0 ? umin0 + 1 : umin0;
    for (let u = umin; u <= k; u += 2) {
      const a = (k - u) / 2;
      if (a < 0) break;
      const D = 2 * u * u - k * k - 8;
      if (D < 0) continue;
      const w = Math.round(Math.sqrt(D));
      if (w * w !== D) continue;
      if ((k - w) % 2 !== 0) continue;
      const b = (k - w) / 2;
      if (b < 0 || 2 * b > k) continue;
      if (w === 0) continue;
      out.push({ k, a, b, u, w });
    }
  }
  return out;
}

const SMAX = parseInt(process.env.SMAX || '4000', 10);
const MMAX = parseInt(process.env.MMAX || '2000', 10);
const t0 = Date.now();
const spf = spfSieve(2 * SMAX + 2);
const hB1 = new Int32Array(SMAX + 2), hD = new Int32Array(SMAX + 2), hP = new Int32Array(SMAX + 2);
const rB1 = countBranch(SMAX, spf, hB1, 'B1', false);
const rD = countBranch(SMAX, spf, hD, 'D', false);
const P = pellSpans(SMAX, hP);
const ncls = new Int32Array(SMAX + 2);
for (let s = 1; s <= SMAX; s++) ncls[s] = 2 * (hB1[s] + hD[s]) + hP[s];
console.log(`# span enumeration SMAX=${SMAX}: B1=${rB1.count} D=${rD.count} P=${P} N=${2*rB1.count+2*rD.count+P} [${((Date.now()-t0)/1000).toFixed(1)}s]`);

// k-table: template span k <-> surface solution (x,y,u) with x+y=k
// (bijection, K2070 reform_check; s(k) = # solutions at span k).
// s(k) = hD[k] directly from the D-branch histogram (O(1), no O(K^2) scan).
// X1: cross-check against the direct solver when SMAX is small.
const sK = new Map();
for (let k = 3; k <= SMAX; k++) if (hD[k] > 0) sK.set(k, hD[k]);
if (SMAX <= 20000) {
  const sols = solutions(SMAX);
  const sK2 = new Map();
  for (const s of sols) sK2.set(s.k, (sK2.get(s.k) || 0) + 1);
  const tot = [...sK.values()].reduce((x, y) => x + y, 0);
  const ok = sols.length === tot && sK2.size === sK.size && [...sK2].every(([kk, v]) => sK.get(kk) === v);
  console.log(`X1 k-table cross-check (solutions() vs hD): ${ok ? 'PASS' : 'FAIL'} (${sols.length} solutions)`);
  if (!ok) process.exit(1);
}

// ---- V1: concordance vs published K2070 span table (<=99) ----
const pub = { 3:4, 8:3, 9:2, 13:2, 15:2, 17:2, 18:2, 19:2, 21:4, 24:2, 30:2, 31:2, 32:2, 33:2, 35:2, 37:2, 43:2, 46:2, 47:4, 48:3, 50:2, 51:2, 53:2, 55:4, 57:4, 63:4, 68:2, 72:2, 73:4, 75:2, 76:2, 80:2, 81:2, 83:2, 87:2, 89:2, 91:2, 93:2, 96:2, 98:2, 99:6 };
let bad = 0;
for (let s = 1; s <= 99; s++) if (ncls[s] !== (pub[s] || 0)) { bad++; console.log(`MISMATCH span ${s}: mine=${ncls[s]} pub=${pub[s]||0}`); }
console.log(`V1 span concordance <=99: ${bad === 0 ? 'PASS (41 spans)' : 'FAIL(' + bad + ')'}`);

// ---- V2: T(1,2,2)(73..100) vs published ----
const pubT = { 73:25660, 74:26400, 75:27140, 76:27900, 77:28680, 78:29460, 79:30240, 80:31020, 81:31820, 82:32640, 83:33460, 84:34300, 85:35140, 86:35980, 87:36820, 88:37680, 89:38540, 90:39420, 91:40300, 92:41200, 93:42100, 94:43020, 95:43940, 96:44860, 97:45800, 98:46740, 99:47700, 100:48720 };
let badT = 0;
for (let m = 73; m <= 100; m++) {
  let a = 0; for (let s = 1; s <= m - 1; s++) a += ncls[s] * (m - s);
  if (10 * a !== pubT[m]) { badT++; console.log(`MISMATCH T122(${m})`); }
}
console.log(`V2 T(1,2,2)(73..100): ${badT === 0 ? 'ALL PASS (28 points)' : 'FAIL(' + badT + ')'}`);

// ---- V3: C(m) m=55..100 vs published K2070 section 4 ----
const pubC = { 55:624, 56:650, 57:676, 58:704, 59:732, 60:760, 61:788, 62:816, 63:844, 64:876, 65:908, 66:940, 67:972, 68:1004, 69:1036, 70:1068, 71:1100, 72:1132, 73:1164, 74:1198, 75:1232, 76:1266, 77:1300, 78:1334, 79:1368, 80:1402, 81:1438, 82:1476, 83:1514, 84:1552, 85:1590, 86:1628, 87:1666, 88:1706, 89:1746, 90:1788, 91:1830, 92:1872, 93:1914, 94:1956, 95:1998, 96:2040, 97:2084, 98:2128, 99:2172, 100:2220 };
let badC = 0;
for (let m = 55; m <= 100; m++) {
  let c = 0; for (const [k, sk] of sK) if (k <= m - 1) c += sk * (m - k);
  if (2 * c !== pubC[m]) { badC++; console.log(`MISMATCH C(${m}): mine=${2*c} pub=${pubC[m]}`); }
}
console.log(`V3 C(m)(55..100): ${badC === 0 ? 'ALL PASS (46 points)' : 'FAIL(' + badC + ')'}`);

// ---- prefix sums ----
const Npre = new Float64Array(SMAX + 2); // sum ncls
const S1 = new Float64Array(SMAX + 2);   // sum ncls*s
for (let s = 1; s <= SMAX; s++) { Npre[s] = Npre[s-1] + ncls[s]; S1[s] = S1[s-1] + ncls[s]*s; }
const Kpre = new Float64Array(SMAX + 2);
const S1k = new Float64Array(SMAX + 2);
for (let k = 1; k <= SMAX; k++) { const sk = sK.get(k) || 0; Kpre[k] = Kpre[k-1] + sk; S1k[k] = S1k[k-1] + sk*k; }
const Aof = (m) => m * Npre[m-1] - S1[m-1];
const Cof = (m) => 2 * (m * Kpre[m-1] - S1k[m-1]);
const BETA = 2 * (5 * Math.asinh(1) / (4 * Math.SQRT2 * Math.PI)) + 2 * (5 * Math.log(2) / (4 * Math.PI));
const CCON = 5 * Math.asinh(1) / (4 * Math.SQRT2 * Math.PI);
const LIMIT = 108 * (10 * BETA + 20 * CCON);
console.log(`# density-booking limit 108*(10*beta+20*c) = ${LIMIT.toFixed(4)}  (beta=${BETA.toFixed(7)}, c=${CCON.toFixed(7)})`);

// ---- exact trajectory m=26..MMAX (26/32 anchor the published amend-5 values) ----
console.log(`# t-block contrib*m^3 = 2160*(A+C)/(m-1)^2, m=26..${MMAX}`);
console.log('m A(m) C(m) T122 T212 contrib_m3 gap_to_limit');
const STEP = MMAX > 250000 ? 2500 : (MMAX > 2500 ? 250 : 50);
let prev = null;
const jumps = [];
let jumpAll = 0;
for (let m = 26; m <= MMAX; m++) {
  const A = Aof(m), C = Cof(m);
  const cm3 = 2160 * (A + C) / ((m - 1) * (m - 1));
  if (prev !== null && cm3 > prev + 0.02) { jumpAll++; if (m <= 10000) jumps.push(m); }
  prev = cm3;
  if (m <= 100 || m % STEP === 0 || m === MMAX) {
    console.log(`${m} ${A} ${C} ${10*A} ${20*C} ${cm3.toFixed(3)} ${(LIMIT - cm3).toFixed(3)}`);
  }
}
console.log('jump points m<=10000 (contrib*m^3 rises by >0.02): ' + jumps.join(','));
console.log(`total jumps in [26,${MMAX}]: ${jumpAll}`);
// global min over 33..MMAX and value at end
let mn = Infinity, mnAt = 0;
for (let m = 26; m <= MMAX; m++) {
  const cm3 = 2160 * (Aof(m) + Cof(m)) / ((m - 1) * (m - 1));
  if (cm3 < mn) { mn = cm3; mnAt = m; }
}
console.log(`min over [26,${MMAX}] = ${mn.toFixed(3)} at m=${mnAt}`);
for (const m of [100, 200, 500, 1000, 2000, 3000, 5000, 7000, 10000, 100000, 300000, 1000000].filter(x => x <= MMAX)) {
  const A = Aof(m), C = Cof(m);
  console.log(`m=${m}: A/m^2=${(A/(m*m)).toFixed(6)} (limit beta/2=${(BETA/2).toFixed(6)})  C/m^2=${(C/(m*m)).toFixed(6)} (limit c=${CCON.toFixed(6)})  contrib*m^3=${(2160*(A+C)/((m-1)*(m-1))).toFixed(3)}`);
}
