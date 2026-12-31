// census_v3.js — exact root-sieve census for the comp2 canonical equation,
// porting factor_mult.js (K8269 kit) beyond the 2^53 wall.
//
//   n = s^2 + 8.  mult(s) = 0  iff some prime q = 3 (mod 8) divides n to an
//   odd exponent (inert-even filter).  Otherwise mult(s) = (D - S) / 2 where
//   D = prod_{p = 1 (mod 8), p^e || n} (e + 1)  and  S = 1 if all those e are
//   even, else 0  (K8269 universal closed form; the leftover prime > B is a
//   split prime of exponent 1, or an inert prime killing the filter).
//
// Engine: root sieve, identical in structure to factor_mult.js, but n is held
// exactly as 3 limbs of 20 bits (base 2^20) in Uint32Arrays, so all mod/div
// strip arithmetic is exact for Smax <= 1073741800 (s^2+8 < 2^60).
// Sieve bound B = Smax + 4 >= sqrt(Smax^2+8)+3: after stripping every prime
// p = 1,3 (mod 8) up to B, the leftover is 1 or a single prime > B
// (two factors > B would exceed B^2 > Smax^2+8 >= n).
//
// Theorem A accumulators (0520z lane): H(S) = sum_{s<=S} h(s^2+8) with
// h = Dv * filter, and P(S) = Pell spans (s = 4y, w^2 - 2y^2 = 1).
// The identity T(S) = (H(S) - P(S))/2 is checked EXACTLY AFTER EVERY s
// (identFails counts violations; must be 0).
//
// Rebuild note: the 0520z session's census_v2.js was lost to a sandbox
// environment reset; census_v3.js is an independent rewrite of the same
// mathematical spec, re-verified against (i) factor_mult.js per-s at 1e5 and
// (ii) the published census checkpoints 1e6/1e7/3e7/9e7.
//
// Modes:
//   node census_v3.js <Smax> [json]   -> census report on stdout,
//                                        progress on stderr, optional JSON line
//   node census_v3.js dump <Smax>     -> JSON [[s, mult], ...] for 3<=s<=Smax
'use strict';

// Exact modular multiplication for m < 2^37: the naive (a*b) % m loses
// precision once (m-1)^2 exceeds 2^53, i.e. m > 94906265.6 = sqrt(2^53).
// Root tables for Smax >= ~9.5e7 have primes past that wall, so split the
// product into 15-bit high/low halves (each < 2^45, exactly representable).
function mulmod(a, b, m) {
  const a1 = Math.floor(a / 32768), a0 = a - a1 * 32768;
  return (((a1 * b) % m) * 32768 + (a0 * b)) % m;
}
function powmod(b, e, m) {
  b %= m; let r = 1;
  while (e > 0) { if (e & 1) r = mulmod(r, b, m); b = mulmod(b, b, m); e = Math.floor(e / 2); }
  return r;
}
function sqrtModP(a, p) {
  a = ((a % p) + p) % p;
  if (a === 0) return 0;
  if (powmod(a, (p - 1) / 2, p) !== 1) return null;
  if (p % 4 === 3) return powmod(a, (p + 1) / 4, p);
  let q = p - 1, s = 0;
  while (q % 2 === 0) { q /= 2; s++; }
  let z = 2;
  while (powmod(z, (p - 1) / 2, p) !== p - 1) z++;
  let m = s, c = powmod(z, q, p), t = powmod(a, q, p), r = powmod(a, (q + 1) / 2, p);
  while (t !== 1) {
    let i = 0, tt = t;
    while (tt !== 1) { tt = mulmod(tt, tt, p); i++; }
    const b = powmod(c, 1 << (m - i - 1), p);
    m = i; c = mulmod(b, b, p); t = mulmod(t, c, p); r = mulmod(r, b, p);
  }
  return r;
}

// Segmented sieve up to B; root table as parallel Uint32Arrays:
// pA = prime, rA = root of x^2 = -8 mod p, wA = 2^20 mod p.
function buildRootTable(B) {
  const t0 = Date.now();
  const sq = Math.ceil(Math.sqrt(B)) + 1;
  const comp = new Uint8Array(sq + 1);
  const base = [];
  for (let i = 2; i <= sq; i++) {
    if (!comp[i]) { base.push(i); for (let j = i * i; j <= sq; j += i) comp[j] = 1; }
  }
  const cap = Math.ceil(B / Math.log(B) * 0.62) + 100;
  const pA = new Uint32Array(cap), rA = new Uint32Array(cap), wA = new Uint32Array(cap);
  let cnt = 0;
  const SEG = 1 << 24;
  const seg = new Uint8Array(SEG);
  for (let lo = 3; lo <= B; lo += SEG) {
    const hi = Math.min(lo + SEG, B + 1);
    seg.fill(0);
    for (let j = lo + 1; j < hi; j += 2) seg[j - lo] = 1; // lo is odd
    for (let qi = 1; qi < base.length; qi++) {
      const q = base[qi];
      let start = Math.max(q * q, Math.ceil(lo / q) * q);
      if ((start & 1) === 0) start += q;
      for (let j = start; j < hi; j += 2 * q) seg[j - lo] = 1;
    }
    if (lo > 3) process.stderr.write("rootseg " + lo + "\n");
    for (let p = lo; p < hi; p += 2) {
      if (seg[p - lo]) continue;
      const m8 = p & 7;
      if (m8 !== 1 && m8 !== 3) continue;
      const r = sqrtModP(-8, p);
      if (r === null) throw new Error("root fail p=" + p);
      pA[cnt] = p; rA[cnt] = r; wA[cnt] = 1048576 % p; cnt++;
      if (cnt >= cap) throw new Error("root table capacity exceeded cap=" + cap);
    }
  }
  return { pA, rA, wA, cnt, ms: Date.now() - t0, B };
}

// Pell spans s = 4y with w^2 - 2y^2 = 1, s <= Smax (Theorem 3 / th3 check).
function pellSpans(Smax) {
  const out = [];
  let w = 3, y = 2; // 3^2 - 2*2^2 = 1, s = 8
  while (4 * y <= Smax) {
    out.push(4 * y);
    const w2 = 3 * w + 4 * y, y2 = 2 * w + 3 * y;
    w = w2; y = y2;
  }
  return out;
}

function census(Smax, opts) {
  opts = opts || {};
  if (Smax > 1073741800) throw new Error("Smax too large for 3-limb arithmetic");
  const B = Smax >= 4 ? Smax + 4 : 12; // B >= sqrt(Smax^2+8)+3 for Smax>=4
  const rt = buildRootTable(B);
  process.stderr.write("root table: " + rt.cnt + " primes <= B=" + rt.B + " in " + rt.ms + " ms\n");
  const t0 = Date.now();
  const W = 1 << 24;
  const n0 = new Uint32Array(W), n1 = new Uint32Array(W), n2 = new Uint32Array(W);
  const Dv = new Uint32Array(W), aEv = new Uint8Array(W), iOd = new Uint8Array(W);
  const pellSet = new Set(pellSpans(Smax));
  const firstOcc = new Map(), multCount = new Map();
  let T = 0, N = 0, Hsum = 0, P = 0, maxMult = 0;
  let identFails = 0, pellMiss = 0, pellExtra = 0, stripVisits = 0;
  const cps = [...new Set([1e6, 1e7, 3e7, 9e7, 1e8, 3e8, 1e9, Smax].filter(v => v <= Smax))].sort((a, b) => a - b);
  const cp = [];
  let nextCp = 0;
  const dump = opts.dump ? [] : null;
  const { pA, rA, wA, cnt } = rt;

  for (let s0 = 3; s0 <= Smax; s0 += W) {
    const s1 = Math.min(s0 + W, Smax + 1);
    const len = s1 - s0;
    // ---- fill oddPart(s^2+8) as 3 limbs base 2^20 ----
    for (let i = 0; i < len; i++) {
      const s = s0 + i;
      const a = s >>> 15, b = s & 32767;
      const t2 = a * a, t1 = 2 * a * b, t0 = b * b; // < 2^30, 2^31, 2^30
      let v = t1 * 32768 + t0;                      // < 2^47, exact
      const x0 = v & 1048575; v = (v - x0) / 1048576;
      const mid = t2 * 1024 + v;                    // < 2^40, exact
      const x1 = mid % 1048576; const x2 = Math.floor(mid / 1048576); // mid < 2^41: >>> would wrap at 2^32
      let y0 = x0 + 8, y1 = x1, y2 = x2;
      if (y0 >= 1048576) { y0 -= 1048576; y1++; if (y1 >= 1048576) { y1 -= 1048576; y2++; } }
      const m4 = s & 3;
      if (m4 === 2) { // v2 = 2
        const t = y2 & 3; y2 >>>= 2;
        const u = y1 & 3; y1 = (y1 >>> 2) | (t << 18);
        y0 = (y0 >>> 2) | (u << 18);
      } else if (m4 === 0) { // v2 = 3
        const t = y2 & 7; y2 >>>= 3;
        const u = y1 & 7; y1 = (y1 >>> 3) | (t << 17);
        y0 = (y0 >>> 3) | (u << 17);
      }
      n0[i] = y0; n1[i] = y1; n2[i] = y2;
      Dv[i] = 1; aEv[i] = 1; iOd[i] = 0;
    }
    // ---- root sieve: strip every prime p = 1,3 (mod 8) along root classes ----
    for (let pi = 0; pi < cnt; pi++) {
      const p = pA[pi], w = wA[pi];
      const isSplit = (p & 7) === 1;
      const r1 = rA[pi], r2 = p - r1;
      for (let rr = 0; rr < 2; rr++) {
        const rt2 = rr === 0 ? r1 : r2;
        let s = rt2 + p * Math.ceil((s0 - rt2) / p);
        if (s < s0) s += p;
        for (; s < s1; s += p) {
          const i = s - s0;
          let e = 0;
          for (;;) {
            // exact division by p (guaranteed: p | n on entry and on re-entry)
            let rem = 0, cur, q;
            cur = rem * 1048576 + n2[i]; q = (cur / p) | 0; rem = cur - q * p;
            const z2 = q;
            cur = rem * 1048576 + n1[i]; q = (cur / p) | 0; rem = cur - q * p;
            const z1 = q;
            cur = rem * 1048576 + n0[i]; q = (cur / p) | 0; rem = cur - q * p;
            const z0 = q;
            if (rem !== 0) throw new Error("inexact division s=" + s + " p=" + p);
            n0[i] = z0; n1[i] = z1; n2[i] = z2;
            e++;
            // exact mod test for the next power
            if ((((n2[i] * w + n1[i]) % p) * 1048576 + n0[i]) % p !== 0) break;
          }
          stripVisits++;
          if (isSplit) { Dv[i] *= (e + 1); if (e & 1) aEv[i] = 0; }
          else { if (e & 1) iOd[i] = 1; }
        }
      }
    }
    // ---- leftover classification + accumulation ----
    for (let i = 0; i < len; i++) {
      const s = s0 + i;
      let dv = Dv[i], ae = aEv[i], io = iOd[i];
      const hasLeft = (n0[i] > 1 || n1[i] > 0 || n2[i] > 0); // leftover L > 1 (n == 1 means fully stripped)
      if (hasLeft) {
        const m8 = n0[i] & 7; // 2^20 = 0 mod 8, so n mod 8 = limb0 mod 8
        if (m8 === 1) { dv *= 2; ae = 0; }
        else if (m8 === 3) { io = 1; }
        else throw new Error("leftover residue impossible s=" + s);
      }
      const m = io ? 0 : (dv - ae) / 2;
      if (!io) Hsum += dv;
      const isPell = (!io && ae === 1 && !hasLeft);
      if (isPell) P++;
      if (pellSet.has(s)) { if (!isPell) pellMiss++; }
      else if (isPell) pellExtra++;
      if (m > 0) {
        T += m; N++;
        if (m > maxMult) maxMult = m;
        if (!firstOcc.has(m)) firstOcc.set(m, s);
        multCount.set(m, (multCount.get(m) || 0) + 1);
      }
      if (dump) dump.push([s, m]);
      // Theorem A per-s identity: 2T = Hsum - P
      if (2 * T !== Hsum - P) identFails++;
      while (nextCp < cps.length && s >= cps[nextCp]) {
        const Scp = cps[nextCp];
        cp.push({ S: Scp, T, N, Hsum, P, mu_rho: T / Scp, lr: N * Math.sqrt(Math.log(Scp)) / Scp });
        nextCp++;
      }
    }
    process.stderr.write("block done s1=" + s1 + " T=" + T + " N=" + N + " (" + (Date.now() - t0) + " ms)\n");
  }
  return {
    Smax, T, N, Hsum, P, maxMult, firstOcc, multCount, cp,
    checks: { identFails, pellMiss, pellExtra, th3Viol: pellMiss + pellExtra, stripVisits, rootPrimes: cnt, B },
    timings: { rootTableMs: rt.ms, totalMs: Date.now() - t0 },
    dump
  };
}

if (require.main === module) {
  const mode = process.argv[2] || "census";
  if (mode === "dump") {
    const Smax = Number(process.argv[3] || 100000);
    const r = census(Smax, { dump: true });
    console.log(JSON.stringify(r.dump));
  } else {
    const Smax = Number(mode);
    const r = census(Smax, {});
    const fo = [...r.firstOcc.entries()].sort((a, b) => a[0] - b[0]);
    const mc = [...r.multCount.entries()].sort((a, b) => a[0] - b[0]);
    console.log("Smax=" + Smax + " T=" + r.T + " N=" + r.N + " Hsum=" + r.Hsum + " P=" + r.P + " maxMult=" + r.maxMult);
    console.log("TheoremA: Hsum == 2T+P: " + (r.Hsum === 2 * r.T + r.P) + " (identFails=" + r.checks.identFails + " th3Viol=" + r.checks.th3Viol + " pellMiss=" + r.checks.pellMiss + " pellExtra=" + r.checks.pellExtra + ")");
    console.log("checkpoints: " + r.cp.map(c => c.S + ": T=" + c.T + " N=" + c.N + " H=" + c.Hsum + " P=" + c.P + " mu=" + c.mu_rho.toFixed(6) + " lr=" + c.lr.toFixed(4)).join(" | "));
    console.log("firstOccurrence: " + fo.map(([m, s]) => m + "@" + s).join(" "));
    console.log("multCounts: " + mc.map(([m, c]) => m + ":" + c).join(" "));
    console.log("timings: " + JSON.stringify(r.timings) + " rootPrimes=" + r.checks.rootPrimes + " B=" + r.checks.B + " stripVisits=" + r.checks.stripVisits);
    if (process.argv[3] === "json") {
      console.log("JSON " + JSON.stringify({
        Smax: r.Smax, T: r.T, N: r.N, Hsum: r.Hsum, P: r.P, maxMult: r.maxMult,
        checks: r.checks, cp: r.cp, firstOcc: Object.fromEntries(fo), multCount: Object.fromEntries(mc)
      }));
    }
  }
}

module.exports = { census, buildRootTable, pellSpans, sqrtModP, powmod };
