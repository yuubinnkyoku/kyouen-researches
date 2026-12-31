// Fast solution census for the comp2 canonical equation via column root classes.
//   odd columns:  u odd, u | a2^2+4, a2 odd in root classes of x^2 = -4 mod u
//                (u valid <=> all odd prime factors of u are 1 mod 4)
//   even columns: a2 = 2k, u = 2d, d | k^2+1, k in root classes of x^2 = -1 mod (odd part of d)
//                (d valid <=> all odd prime factors of d are 1 mod 4, 2-part <= 1)
// Per-column exact model count: 2^w(umax-thr)_+/(2u) resp. 2^w(kmax-thr)_+/d.
//
// Outputs: T(S), N(S) trend, per-column model sum T_model(S), lambda trajectory,
// mult census for spans <= Smax.

'use strict';

function isqrt(n) { // n >= 0, BigInt-safe via double for n < 2^52
  if (n < 0) return -1;
  let r = Math.floor(Math.sqrt(n));
  while (r * r > n) r--;
  while ((r + 1) * (r + 1) <= n) r++;
  return r;
}

// Tonelli-Shanks for x^2 = a mod p (p odd prime), a QR.
function sqrtModP(a, p) {
  a = ((a % p) + p) % p;
  if (a === 0) return 0;
  if (p === 2) return a % 2;
  if (powmod(a, (p - 1) / 2, p) !== 1) return null;
  if (p % 4 === 3) return powmod(a, (p + 1) / 4, p);
  // Tonelli-Shanks
  let q = p - 1, s = 0;
  while (q % 2 === 0) { q /= 2; s++; }
  let z = 2;
  while (powmod(z, (p - 1) / 2, p) !== p - 1) z++;
  let m = s, c = powmod(z, q, p), t = powmod(a, q, p), r = powmod(a, (q + 1) / 2, p);
  while (t !== 1) {
    let i = 0, tt = t;
    while (tt !== 1) { tt = (tt * tt) % p; i++; }
    const b = powmod(c, 1 << (m - i - 1), p);
    m = i; c = (b * b) % p; t = (t * c) % p; r = (r * b) % p;
  }
  return r;
}
function powmod(b, e, m) {
  b %= m; let r = 1;
  while (e > 0) { if (e & 1) r = (r * b) % m; b = (b * b) % m; e = Math.floor(e / 2); }
  return r;
}

// roots of x^2 = a mod p^e (p odd, gcd(a,p)=1, a QR mod p) -> [r1, r2]
function sqrtModPrimePower(a, p, e) {
  let r = sqrtModP(a, p);
  if (r === null) return [];
  let pe = 1, pi = 1;
  for (let i = 2; i <= e; i++) {
    // Hensel: r_new = r + t*p^(i-1), t = ((a-r^2)/p^(i-1)) * inv(2r) mod p
    pi = p ** (i - 1);
    const corr = (((a - r * r) / pi) % p + p) % p;
    const inv = powmod(2 * r % p, p - 2, p);
    r = r + (((corr * inv) % p) * pi);
    pe = p ** i;
    r = ((r % pe) + pe) % pe;
  }
  return [r, (p ** e) - r];
}

// CRT single: find x mod m where x = a1 mod n1, x = a2 mod n2 (gcd(n1,n2)=1)
function crt2(a1, n1, a2, n2) {
  // x = a1 + n1*t, n1*t = a2-a1 mod n2
  const d = ((a2 - a1) % n2 + n2) % n2;
  const inv = invMod(n1 % n2, n2);
  const t = (d * inv) % n2;
  return { x: a1 + n1 * t, m: n1 * n2 };
}
function invMod(a, m) {
  let [old_r, r] = [m, ((a % m) + m) % m], [old_s, s] = [0, 1];
  while (r !== 0) { const q = Math.floor(old_r / r); [old_r, r] = [r, old_r - q * r]; [old_s, s] = [s, old_s - q * s]; }
  return ((old_s % m) + m) % m;
}

// SPF sieve
function spfSieve(n) {
  const spf = new Int32Array(n + 1);
  for (let i = 2; i <= n; i++) {
    if (spf[i] === 0) { for (let j = i; j <= n; j += i) if (spf[j] === 0) spf[j] = i; }
  }
  return spf;
}

function factorize(n, spf, limit) {
  const fs = [];
  let m = n;
  while (m > 1 && spf[m] !== 0 && spf[m] !== undefined) {
    const p = spf[m]; let e = 0;
    while (m % p === 0) { m /= p; e++; }
    fs.push([p, e]);
    if (m > limit) break; // residual > limit: trial divide below
  }
  if (m > 1) {
    // trial division for residual (m <= n could be large prime)
    for (let p = 2; p * p <= m; p++) {
      if (m % p === 0) { let e = 0; while (m % p === 0) { m /= p; e++; } fs.push([p, e]); }
    }
    if (m > 1) fs.push([m, 1]);
  }
  return fs;
}

function enumerate(Smax, opts) {
  const t0 = Date.now();
  const Umax = Math.floor(0.4 * Smax) + 100;
  const spf = spfSieve(Umax);
  const solutions = [];   // {s, a1, a2, u}
  const colStats = [];    // per-column {u, count, model}
  let lambdaSum = 0;      // running sum 2^w(u) over valid odd u (trajectory)
  const lambdaCheck = [];
  let colId = 0;

  // ---------- odd columns ----------
  for (let u = 1; u <= Umax; u += 2) {
    // validity: all prime factors 1 mod 4
    const fs = factorize(u, spf, Umax);
    let valid = true, w = 0;
    for (const [p, ] of fs) { if (p % 4 !== 1) { valid = false; break; } w++; }
    if (!valid) continue;
    lambdaSum += 2 ** w;
    if (u === 317 || u === 1009 || u === 3163 || u === 10007 || u === 31623 || u === 100003 || u === 316229) {
      lambdaCheck.push({ X: u, lambdaSum });
    }
    // a2max: largest a2 with s <= Smax:  a2 <= -u + sqrt(2u^2 + 2u*Smax - 4)
    const D = 2 * u * u + 2 * u * Smax - 4;
    const a2max = isqrt(D) - u;
    // thr: smallest a2 with v > 2a2+u  <=> (a2-u)^2 > 2u^2 - 4
    const T2 = 2 * u * u - 4;
    const thr = (T2 < 0) ? u : u + isqrt(T2) + 1; // a2 > u + sqrt(2u^2-4) if that is real, else a2 >= u (a1 >= 0)
    if (a2max < thr) continue;
    const model = (2 ** w) * (a2max - thr + 1) / (2 * u);
    // roots of x^2 = -4 mod u
    let rootsMod = [0], mod = 1;
    if (u > 1) {
      rootsMod = [0]; mod = 1;
      for (const [p, e] of fs) {
        const rs = sqrtModPrimePower(((-4 % (p ** e)) + (p ** e)) % (p ** e), p, e);
        if (rs.length !== 2) { rootsMod = null; break; }
        const next = [];
        for (const r0 of rootsMod) for (const r of rs) {
          const c = crt2(r0 % mod, mod, r % (p ** e), p ** e);
          next.push(c.x % (mod * (p ** e)));
        }
        mod = mod * (p ** e);
        rootsMod = next;
      }
      if (!rootsMod) continue;
    } else { rootsMod = [0]; mod = 1; }
    // odd lift: classes mod 2u
    let cnt = 0;
    for (const r of rootsMod) {
      const R = (r % 2 === 1) ? r : r + u; // odd representative (u odd)
      // smallest class member >= thr
      let a2 = R; if (a2 < thr) { a2 = R + 2 * u * Math.ceil((thr - R) / (2 * u)); }
      for (; a2 <= a2max; a2 += 2 * u) {
        const n = a2 * a2 + 4;
        if (n % u !== 0) throw new Error("root class violation u=" + u + " a2=" + a2);
        const v = n / u;
        if (v <= 2 * a2 + u) throw new Error("threshold violation u=" + u + " a2=" + a2);
        const s = a2 + (v - u) / 2;
        if (s > Smax) throw new Error("amax violation u=" + u + " a2=" + a2);
        solutions.push({ s, a1: (a2 - u) / 2, a2, u });
        cnt++;
      }
    }
    colStats.push({ u, w: 2 ** w, cnt, model });
    colId++;
  }

  // ---------- even columns ----------
  const evenStats = [];
  for (let d = 1; d <= Umax; d++) {
    const fs = factorize(d, spf, Umax);
    let valid = true, oddPart = 1, w = 0;
    for (const [p, e] of fs) {
      if (p === 2) { if (e > 1) { valid = false; break; } continue; }
      if (p % 4 !== 1) { valid = false; break; }
      w++; oddPart *= p ** e;
    }
    if (!valid) continue;
    // k_max: s = 2k + (k^2+1)/d - d <= Smax <=> k <= -d + sqrt(d*Smax + 2d^2 - 1)
    const kmax = isqrt(d * Smax + 2 * d * d - 1) - d;
    // thr: k^2+1 > 2kd + d^2 <=> k > d + sqrt(2d^2-1)
    const thr = d + isqrt(2 * d * d - 1) + 1;
    if (kmax < thr) continue;
    let model;
    let rootsMod, mod;
    if (oddPart > 1) {
      rootsMod = [0]; mod = 1;
      for (const [p, e] of fs) {
        if (p === 2) continue;
        const pe = p ** e;
        const rs = sqrtModPrimePower(((-1 % pe) + pe) % pe, p, e);
        if (rs.length !== 2) { rootsMod = null; break; }
        const next = [];
        for (const r0 of rootsMod) for (const r of rs) {
          const c = crt2(r0 % mod, mod, r % pe, pe);
          next.push(c.x % (mod * pe));
        }
        mod *= pe; rootsMod = next;
      }
      if (!rootsMod) continue;
    } else { rootsMod = [0]; mod = 1; }
    let cnt = 0;
    if (d % 2 === 1) {
      // k any parity, classes mod d
      model = (2 ** w) * (kmax - thr + 1) / d;
      for (const r of rootsMod) {
        let k = Math.max(r % d, thr);
        if (k < thr) k = thr;
        k = r % d + d * Math.ceil((thr - (r % d)) / d);
        if (k < (r % d)) k = r % d;
        // simpler: iterate
        k = (r % d);
        while (k < thr) k += d;
        for (; k <= kmax; k += d) {
          const m = k * k + 1;
          if (m % d !== 0) throw new Error("even root class violation d=" + d + " k=" + k);
          const e = m / d;
          if (e <= 2 * k + d) throw new Error("even threshold violation d=" + d);
          const s = 2 * k + e - d;
          if (s > Smax) throw new Error("even kmax violation d=" + d);
          solutions.push({ s, a1: k - d, a2: 2 * k, u: 2 * d });
          cnt++;
        }
      }
    } else {
      // d even: k odd, k = r mod oddPart -> classes mod 2*oddPart
      model = (2 ** w) * (kmax - thr + 1) / (2 * oddPart);
      for (const r of rootsMod) {
        let R = r % mod; if (R % 2 === 0) R += mod;
        let k = R;
        while (k < thr) k += 2 * mod;
        for (; k <= kmax; k += 2 * mod) {
          const m = k * k + 1;
          if (m % d !== 0) throw new Error("even2 root class violation d=" + d + " k=" + k);
          const e = m / d;
          if (e <= 2 * k + d) throw new Error("even2 threshold violation d=" + d);
          const s = 2 * k + e - d;
          if (s > Smax) throw new Error("even2 kmax violation d=" + d);
          solutions.push({ s, a1: k - d, a2: 2 * k, u: 2 * d });
          cnt++;
        }
      }
    }
    evenStats.push({ d, w: 2 ** w, cnt, model });
  }

  // ---------- aggregate ----------
  const mult = new Map();
  for (const r of solutions) mult.set(r.s, (mult.get(r.s) || 0) + 1);
  return { solutions, mult, colStats, evenStats, lambdaCheck, ms: Date.now() - t0 };
}

function trend(solutions, checkpoints) {
  const out = [];
  const sorted = solutions.map(r => r.s).sort((a, b) => a - b);
  for (const S of checkpoints) {
    // count solutions with s <= S and spans <= S
    let T = 0;
    for (const s of sorted) { if (s <= S) T++; else break; }
    const spans = new Set(); for (const s of sorted) { if (s > S) break; spans.add(s); }
    out.push({ S, T, N: spans.size, mu_rho: T / S });
  }
  return out;
}

function modelSum(colStats, evenStats, S) {
  let mo = 0, me = 0;
  const Umax = Math.floor(0.4 * S) + 100;
  for (const c of colStats) {
    if (c.u > 0.17 * S + 10) continue; // recompute model at this S
  }
  return null; // placeholder, model computed per-S below
}

function oddPartOf(d) { while (d % 2 === 0) d /= 2; return d; }

module.exports = { enumerate, trend, isqrt, sqrtModP, sqrtModPrimePower, spfSieve, factorize };

if (require.main === module) {
  const Smax = Number(process.argv[2] || 1000000);
  console.log("enumerating Smax=" + Smax);
  const { solutions, mult, colStats, evenStats, lambdaCheck, ms } = enumerate(Smax);
  console.log("solutions=" + solutions.length + " spans=" + mult.size + " ms=" + ms);
  const tr = trend(solutions, [2000, 10000, 50000, 100000, 300000, Smax]);
  for (const t of tr) console.log("TREND S=" + t.S + " T=" + t.T + " N=" + t.N + " mu*rho=" + t.mu_rho.toFixed(5));
  // model comparison at checkpoints
  const modelAt = (S) => {
    let mo = 0, me = 0, no = 0, ne = 0;
    for (const c of colStats) {
      const D = 2 * c.u * c.u + 2 * c.u * S - 4;
      const a2max = isqrt(D) - c.u;
      const T2 = 2 * c.u * c.u - 4;
      const thr = (T2 < 0) ? c.u : c.u + isqrt(T2) + 1;
      if (a2max >= thr) { mo += c.w * (a2max - thr + 1) / (2 * c.u); no++; }
    }
    for (const c of evenStats) {
      const kmax = isqrt(c.d * S + 2 * c.d * c.d - 1) - c.d;
      const thr = c.d + isqrt(2 * c.d * c.d - 1) + 1;
      if (kmax >= thr) {
        me += c.w * (kmax - thr + 1) / ((c.d % 2 === 1) ? c.d : 2 * oddPartOf(c.d));
        ne++;
      }
    }
    return { S, modelOdd: mo, modelEven: me, modelTotal: mo + me, activeOddCols: no, activeEvenCols: ne };
  };
  // note: colStats only stores valid columns; model recompute uses stored u/d
  const wcol = colStats.map(c => c.u);
  const wev = evenStats.map(c => c.d);
  for (const S of [10000, 50000, 100000, 300000, Smax]) {
    const m = modelAt(S);
    let actual = 0; for (const r of solutions) if (r.s <= S) actual++;
    console.log("MODEL S=" + S + " model=" + m.modelTotal.toFixed(1) +
      " (odd " + m.modelOdd.toFixed(1) + " even " + m.modelEven.toFixed(1) + ")" +
      " actual=" + actual + " ratio=" + (actual / m.modelTotal).toFixed(4) +
      " cols(o/e)=" + m.activeOddCols + "/" + m.activeEvenCols);
  }
  console.log("LAMBDA " + JSON.stringify(lambdaCheck));
  // per-column top contributors at Smax
  const top = colStats.slice().sort((a, b) => b.cnt - a.cnt).slice(0, 15)
    .map(c => c.u + ":" + c.cnt).join(" ");
  console.log("TOP-ODD-COLS " + top);
  const tope = evenStats.slice().sort((a, b) => b.cnt - a.cnt).slice(0, 15)
    .map(c => c.d + ":" + c.cnt).join(" ");
  console.log("TOP-EVEN-COLS " + tope);
}
