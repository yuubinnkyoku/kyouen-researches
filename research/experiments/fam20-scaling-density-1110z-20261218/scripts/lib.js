'use strict';
// Core library for fam20 scaling / density session (1110z).
// Definitions (K2572/K2615/K2616/K2617):
//   X_m := { (x,y) in Z^2 : x^2 + y^2 = m^2 }   (full circle class, q0=1, M=m^2)
//   W(X) = min over 5-subsets Q of max(range_x(Q), range_y(Q))
//   D(X) = same on rotated coords (x-y, x+y)
//   failure :<=> W = D
// All integer arithmetic stays below 2^53 in this session's ranges; where it
// might not, we use BigInt explicitly.

// ---------- number theory ----------

// sieve of Eratosthenes, odd-only, returns Uint8Array isComposite of size n+1
function sieveOdd(n) {
  const isc = new Uint8Array(n + 1);
  isc[0] = isc[1] = 1;
  if (n >= 4) isc[4] = 1;
  for (let i = 3; i * i <= n; i += 2) {
    if (!isc[i]) {
      for (let j = i * i; j <= n; j += 2 * i) isc[j] = 1;
    }
  }
  return isc;
}

function isPrimeArr(isc, n) {
  if (n < 2) return false;
  if (n === 2) return true;
  if ((n & 1) === 0) return false;
  return !isc[n];
}

// mulmod for n < 2^52 using BigInt (safe and simple)
function mulmod(a, b, m) {
  return Number((BigInt(a) * BigInt(b)) % BigInt(m));
}
function powmod(a, e, m) {
  let r = 1 % m; a %= m;
  while (e > 0) { if (e & 1) r = mulmod(r, a, m); a = mulmod(a, a, m); e >>>= 1; }
  return r;
}
// Tonelli-Shanks sqrt of n mod p (p odd prime), returns x with x^2=n mod p or -1
function sqrtMod(n, p) {
  n %= p; if (n < 0) n += p;
  if (n === 0) return 0;
  // check QR
  if (powmod(n, (p - 1) / 2, p) !== 1) return -1;
  if (p === 2) return n;
  if ((p & 3) === 3) return powmod(n, (p + 1) / 4, p);
  // Tonelli-Shanks
  let q = p - 1, s = 0;
  while ((q & 1) === 0) { q >>= 1; s++; }
  let z = 2;
  while (powmod(z, (p - 1) / 2, p) !== p - 1) z++;
  let m = s, c = powmod(z, q, p), t = powmod(n, q, p), r = powmod(n, (q + 1) / 2, p);
  while (t !== 1) {
    let i = 0, t2 = t;
    while (t2 !== 1) { t2 = mulmod(t2, t2, p); i++; }
    const b = powmod(c, 1 << (m - i - 1), p);
    m = i; c = mulmod(b, b, p); t = mulmod(t, c, p); r = mulmod(r, b, p);
  }
  return r;
}

// Cornacchia: for p prime = u^2+v^2 (p ≡ 1 mod 4), return [u,v] with u>v>0.
function cornacchia(p) {
  const r0 = sqrtMod(p - 1, p); // sqrt(-1) mod p
  if (r0 < 0) throw new Error('no sqrt -1 for ' + p);
  let r = Math.min(r0, p - r0);
  let a = p, b = r;
  while (b * b > p) { const t = a % b; a = b; b = t; }
  // b <= sqrt(p); check p - b^2 is a square
  const rem = p - b * b;
  const c = Math.round(Math.sqrt(rem));
  if (c * c !== rem) throw new Error('cornacchia fail ' + p);
  if (b <= c) throw new Error('unexpected');
  return [b, c]; // u > v
}

// ---------- circle class assembly ----------

// multiply two "gaussian" pairs (a,b)*(c,d) with exact integer arithmetic
function gmul(z, w) { return [z[0] * w[0] - z[1] * w[1], z[0] * w[1] + z[1] * w[0]]; }

// Assemble X_m for m = 2^a * (prod q_i^{f_i}, q ≡ 3 mod 4) * (prod l_j^{h_j}, l ≡ 1 mod 4)
// given: splitPairs = array of [u,v] for each split prime l = u^2+v^2 (with multiplicity by exponent),
//        and exponents: split list [{u,v,h}] with h = exponent of l in m,
//        inertScale = 2^a * prod q^f  (integer)
// Points: z = inertScale * unit * prod_j (pi_j)^e (pibar_j)^(2h_j - e), e in [0, 2h_j]
// Returns array of [x,y] with x,y integers (may be negative), no duplicates.
function assembleCircleClass(splitList, inertScale) {
  const pts = new Map(); // key "x,y" -> true
  const units = [[1, 0], [0, 1], [-1, 0], [0, -1]];
  // recursive enumeration over exponent choices
  const k = splitList.length;
  function rec(idx, cur) {
    if (idx === k) {
      for (const un of units) {
        const z = gmul(un, cur);
        const x = z[0] * inertScale, y = z[1] * inertScale;
        pts.set(x + ',' + y, [x, y]);
      }
      return;
    }
    const [u, v, h] = splitList[idx];
    const pi = [u, v], pib = [u, -v];
    // pi^e * pibar^(2h-e), e = 0..2h
    for (let e = 0; e <= 2 * h; e++) {
      let w = [1, 0];
      for (let i = 0; i < e; i++) w = gmul(w, pi);
      for (let i = 0; i < 2 * h - e; i++) w = gmul(w, pib);
      rec(idx + 1, gmul(cur, w));
    }
  }
  rec(0, [1, 0]);
  return [...pts.values()];
}

// General-M assembly: {z : |z|^2 = M}. splitListM = [[u,v,E]] where E is the
// exponent of the split prime in M itself (may be odd). inertScale absorbs
// 2^a and q^{2f} factors of M.
function assembleMClass(splitListM, inertScale) {
  const pts = new Map();
  const units = [[1, 0], [0, 1], [-1, 0], [0, -1]];
  const k = splitListM.length;
  function rec(idx, cur) {
    if (idx === k) {
      for (const un of units) {
        const z = gmul(un, cur);
        const x = z[0] * inertScale, y = z[1] * inertScale;
        pts.set(x + ',' + y, [x, y]);
      }
      return;
    }
    const [u, v, E] = splitListM[idx];
    const pi = [u, v], pib = [u, -v];
    for (let e = 0; e <= E; e++) {
      let w = [1, 0];
      for (let i = 0; i < e; i++) w = gmul(w, pi);
      for (let i = 0; i < E - e; i++) w = gmul(w, pib);
      rec(idx + 1, gmul(cur, w));
    }
  }
  rec(0, [1, 0]);
  return [...pts.values()];
}

// Independent enumeration by direct scan: all (x,y) with x^2+y^2=m^2, x>=0, y>=0... full
function scanCircleClass(m) {
  const pts = [];
  const m2 = m * m;
  pts.push([m, 0], [-m, 0]);
  for (let x = 0; x * x * 2 <= m2; x++) {
    const rem = m2 - x * x;
    const y = Math.round(Math.sqrt(rem));
    if (y * y !== rem || y < 0) continue;
    if (x === 0) {
      pts.push([0, y], [0, -y]);
    } else if (y === 0) {
      pts.push([x, 0], [-x, 0]);
    } else if (x === y) {
      pts.push([x, y], [x, -y], [-x, y], [-x, -y]);
    } else {
      pts.push([x, y], [x, -y], [-x, y], [-x, -y], [y, x], [y, -x], [-y, x], [-y, -x]);
    }
  }
  return pts;
}

// ---------- W / D ----------

// fast: min over 5-subsets of max(range_x, range_y), via candidate binary search
function minSpan5(pts) {
  const n = pts.length;
  if (n < 5) throw new Error('need >=5 points');
  const xs = pts.map(p => p[0]);
  const idx = Array.from({ length: n }, (_, i) => i).sort((a, b) => pts[a][0] - pts[b][0]);
  const cand = [];
  for (let i = 0; i < n; i++) for (let j = i + 1; j < n; j++) {
    cand.push(Math.abs(pts[i][0] - pts[j][0]), Math.abs(pts[i][1] - pts[j][1]));
  }
  cand.sort((a, b) => a - b);
  const px = i => pts[idx[i]][0];
  function ok(c) {
    for (let a = 0; a < n; a++) {
      const x0 = px(a);
      const win = [];
      let b = a;
      while (b < n && px(b) <= x0 + c) { win.push(pts[idx[b]][1]); b++; }
      if (n - a < 5 && b === n) break;
      if (win.length < 5) continue;
      win.sort((p, q) => p - q);
      let lo = 0;
      for (let hi = 0; hi < win.length; hi++) {
        while (win[hi] - win[lo] > c) lo++;
        if (hi - lo + 1 >= 5) return true;
      }
    }
    return false;
  }
  let lo = 0, hi = cand.length - 1;
  while (lo < hi) { const mid = (lo + hi) >> 1; if (ok(cand[mid])) hi = mid; else lo = mid + 1; }
  return cand[lo];
}

// brute force exact (for validation): C(n,5)
function minSpan5Brute(pts) {
  const n = pts.length;
  let best = Infinity;
  const c = [0, 0, 0, 0, 0];
  for (let a = 0; a < n - 4; a++) for (let b = a + 1; b < n - 3; b++)
    for (let d = b + 1; d < n - 2; d++) for (let e = d + 1; e < n - 1; e++)
      for (let f = e + 1; f < n; f++) {
        let minx = Infinity, maxx = -Infinity, miny = Infinity, maxy = -Infinity;
        for (const i of [a, b, d, e, f]) {
          const x = pts[i][0], y = pts[i][1];
          if (x < minx) minx = x; if (x > maxx) maxx = x;
          if (y < miny) miny = y; if (y > maxy) maxy = y;
        }
        const s = Math.max(maxx - minx, maxy - miny);
        if (s < best) best = s;
      }
  return best;
}

function WD(pts) {
  const W = minSpan5(pts);
  const rot = pts.map(p => [p[0] - p[1], p[0] + p[1]]);
  const D = minSpan5(rot);
  return { W, D, fail: W === D };
}
function WDBrute(pts) {
  const W = minSpan5Brute(pts);
  const rot = pts.map(p => [p[0] - p[1], p[0] + p[1]]);
  const D = minSpan5Brute(rot);
  return { W, D, fail: W === D };
}

// ---------- witness-window criterion (K2615) ----------
// failure <=> exists equal-y (or equal-x) pair A,C with |dx| = W(X) and
// >= 5 points of X in closed L1 ball radius W/2 around chord midpoint.
function witnessCheck(pts, W) {
  const n = pts.length;
  const half = W / 2;
  let count = 0, examples = [];
  // horizontal chords: equal y
  const byY = Array.from({ length: n }, (_, i) => i).sort((a, b) => pts[a][1] - pts[b][1] || pts[a][0] - pts[b][0]);
  let i = 0;
  while (i < n) {
    let j = i;
    while (j < n && pts[byY[j]][1] === pts[byY[i]][1]) j++;
    for (let a = i; a < j; a++) for (let b = a + 1; b < j; b++) {
      const A = pts[byY[a]], C = pts[byY[b]];
      if (Math.abs(C[0] - A[0]) !== W) continue;
      const mx = (A[0] + C[0]) / 2, my = A[1];
      let cnt = 0;
      for (const p of pts) if (Math.abs(p[0] - mx) + Math.abs(p[1] - my) <= half) cnt++;
      count++;
      if (cnt >= 5) { examples.push({ type: 'h', mid: [mx, my], pts: cnt }); return { witness: true, count, examples }; }
    }
    i = j;
  }
  // vertical chords: equal x
  const byX = Array.from({ length: n }, (_, i2) => i2).sort((a, b) => pts[a][0] - pts[b][0] || pts[a][1] - pts[b][1]);
  i = 0;
  while (i < n) {
    let j = i;
    while (j < n && pts[byX[j]][0] === pts[byX[i]][0]) j++;
    for (let a = i; a < j; a++) for (let b = a + 1; b < j; b++) {
      const A = pts[byX[a]], C = pts[byX[b]];
      if (Math.abs(C[1] - A[1]) !== W) continue;
      const my = (A[1] + C[1]) / 2, mx = A[0];
      let cnt = 0;
      for (const p of pts) if (Math.abs(p[0] - mx) + Math.abs(p[1] - my) <= half) cnt++;
      count++;
      if (cnt >= 5) { examples.push({ type: 'v', mid: [mx, my], pts: cnt }); return { witness: true, count, examples }; }
    }
    i = j;
  }
  return { witness: false, count, examples };
}

module.exports = {
  sieveOdd, isPrimeArr, sqrtMod, powmod, cornacchia, assembleMClass,
  gmul, assembleCircleClass, scanCircleClass,
  minSpan5, minSpan5Brute, WD, WDBrute, witnessCheck,
};