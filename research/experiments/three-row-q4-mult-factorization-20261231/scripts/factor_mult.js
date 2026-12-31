// Formula census for the comp2 canonical equation mult(s), based on the
// Z[sqrt2] orbit theorem (K8269 kit):
//   n = s^2 + 8.  mult(s) = 0  iff some prime q = 3 (mod 8) divides n to an
//   odd exponent.  Otherwise mult(s) = (D - S) / 2 where
//   D = prod_{p = 1 (mod 8), p^e || n} (e + 1)   and
//   S = 1 if all those e are even, else 0.
// (p = 5, 7 (mod 8) never divide s^2+8; the 2-part does not enter.)
//
// Engine: root sieve.  For each odd prime p = 1, 3 (mod 8), p <= B where
// B >= sqrt(Smax^2 + 8), compute the two roots of x^2 = -8 (mod p)
// (Tonelli-Shanks), then strip all p-powers from n[s] = s^2+8 along the
// progressions s = r (mod p).  After the sieve the leftover is 1 or a
// single prime > B, whose residue mod 8 finishes the factorization.
// All arithmetic in Number (exact: p <= 3e7 < 2^53, n <= 9e14 < 2^53).
//
// Modes:
//   node factor_mult.js census <Smax>      -> census report on stdout
//   node factor_mult.js dump <Smax>       -> JSON factorization dump for
//                                            3 <= s <= Smax (stdout)
//   node factor_mult.js census <Smax> json -> report + "JSON " line
'use strict';

function powmod(b, e, m) {
  b %= m; let r = 1;
  while (e > 0) { if (e & 1) r = (r * b) % m; b = (b * b) % m; e = Math.floor(e / 2); }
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
    while (tt !== 1) { tt = (tt * tt) % p; i++; }
    const b = powmod(c, 1 << (m - i - 1), p);
    m = i; c = (b * b) % p; t = (t * c) % p; r = (r * b) % p;
  }
  return r;
}

// primes up to B with roots of x^2 = -8 (mod p), for p = 1, 3 (mod 8)
function rootTable(B) {
  const t0 = Date.now();
  const comp = new Uint8Array(B + 1);
  const primes = [];
  for (let i = 2; i <= B; i++) {
    if (!comp[i]) { primes.push(i); for (let j = i * i; j <= B; j += i) comp[j] = 1; }
  }
  const rt = []; // [p, r1, r2]
  for (const p of primes) {
    if (p === 2) continue;
    const m8 = p % 8;
    if (m8 !== 1 && m8 !== 3) continue;
    const r = sqrtModP(-8, p);
    if (r === null) throw new Error("root fail p=" + p);
    rt.push([p, r, p - r]);
  }
  return { rt, ms: Date.now() - t0, nPrimes: primes.length };
}

function census(Smax, opts) {
  opts = opts || {};
  const B = Math.ceil(Math.sqrt(Smax * Smax + 8)) + 3;
  const { rt, ms: rms, nPrimes } = rootTable(B);
  const t0 = Date.now();
  const BLOCK = 2_000_000;
  const firstOcc = new Map();   // mult value -> first s
  const multCount = new Map();  // mult value -> count
  let T = 0, N = 0, maxMult = 0;
  const checkpoints = opts.checkpoints || [2000, 10000, 50000, 100000, 1000000, 3000000, 10000000, 30000000];
  const cp = [];
  let nextCp = 0;
  let stripVisits = 0;
  const dump = opts.dump ? new Map() : null;

  for (let s0 = 3; s0 <= Smax; s0 += BLOCK) {
    const s1 = Math.min(s0 + BLOCK, Smax + 1);
    const len = s1 - s0;
    const nArr = new Float64Array(len);
    for (let i = 0; i < len; i++) { const s = s0 + i; let n = s * s + 8; while (n % 2 === 0) n /= 2; nArr[i] = n; }
    const Dv = new Uint32Array(len).fill(1);
    const allEven = new Uint8Array(len).fill(1);
    const inertOdd = new Uint8Array(len);
    const fac = dump ? new Map() : null; // i -> [[p,e],...]

    for (const [p, r1, r2] of rt) {
      for (const r of [r1, r2]) {
        // first s >= s0 with s = r (mod p)
        let s = r + p * Math.ceil((s0 - r) / p);
        if (s < s0) s += p;
        for (; s < s1; s += p) {
          const i = s - s0;
          let e = 0;
          while (nArr[i] % p === 0) { nArr[i] /= p; e++; }
          stripVisits++;
          if (e > 0) {
            if (p % 8 === 1) { Dv[i] *= (e + 1); if (e & 1) allEven[i] = 0; }
            else { if (e & 1) inertOdd[i] = 1; }
            if (fac) { let a = fac.get(i); if (!a) { a = []; fac.set(i, a); } a.push([p, e]); }
          }
        }
      }
    }
    // leftovers: 1 or a single prime > B
    for (let i = 0; i < len; i++) {
      const L = nArr[i];
      if (L > 1) {
        // assert prime (all factors <= B stripped; two factors > B impossible)
        const m8 = L % 8;
        if (m8 === 1) { Dv[i] *= 2; allEven[i] = 0; }
        else if (m8 === 3) { inertOdd[i] = 1; }
        else { throw new Error("leftover residue impossible s=" + (s0 + i) + " L=" + L); }
        if (fac) { let a = fac.get(i); if (!a) { a = []; fac.set(i, a); } a.push([L, 1]); }
      }
      const s = s0 + i;
      const m = inertOdd[i] ? 0 : (Dv[i] - allEven[i]) / 2;
      if (dump) {
        // include 2-part for the constructive system
        let n2 = s * s + 8, a2 = 0;
        while (n2 % 2 === 0) { n2 /= 2; a2++; }
        const list = (fac.get(i) || []).slice();
        list.unshift([2, a2]);
        dump.set(s, { n: s * s + 8, f: list, mult: m });
      }
      if (m > 0) {
        T += m; N++;
        if (m > maxMult) maxMult = m;
        if (!firstOcc.has(m)) firstOcc.set(m, s);
        multCount.set(m, (multCount.get(m) || 0) + 1);
      }
      while (nextCp < checkpoints.length && s >= checkpoints[nextCp]) {
        cp.push({ S: checkpoints[nextCp], T, N, mu_rho: T / checkpoints[nextCp] });
        nextCp++;
      }
    }
  }
  return {
    Smax, T, N, maxMult, firstOcc, multCount, cp,
    timings: { rootTableMs: rms, totalMs: Date.now() - t0, stripVisits, nPrimes, B },
    dump
  };
}

if (require.main === module) {
  const mode = process.argv[2] || "census";
  const Smax = Number(process.argv[3] || 100000);
  if (mode === "census") {
    const r = census(Smax, { checkpoints: [2000, 10000, 50000, 100000, 1000000, 3000000, 10000000, 30000000, Smax].filter((v, i, a) => v <= Smax && a.indexOf(v) === i).sort((x, y) => x - y) });
    console.log("Smax=" + Smax + " T=" + r.T + " N=" + r.N + " maxMult=" + r.maxMult);
    console.log("mu_rho(S) checkpoints: " + r.cp.map(c => c.S + ":" + c.T + "/" + (c.N) + "=" + c.mu_rho.toFixed(5)).join(" "));
    const fo = [...r.firstOcc.entries()].sort((a, b) => a[0] - b[0]);
    console.log("firstOccurrence: " + fo.map(([m, s]) => m + "@" + s).join(" "));
    const mc = [...r.multCount.entries()].sort((a, b) => a[0] - b[0]);
    console.log("multCounts: " + mc.map(([m, c]) => m + ":" + c).join(" "));
    console.log("timings: " + JSON.stringify(r.timings));
    if (process.argv[4] === "json") {
      console.log("JSON " + JSON.stringify({ Smax: r.Smax, T: r.T, N: r.N, maxMult: r.maxMult, firstOcc: Object.fromEntries(fo), multCount: Object.fromEntries(mc), cp: r.cp }));
    }
  } else if (mode === "dump") {
    const r = census(Smax, { dump: true });
    const out = [];
    for (const [s, d] of r.dump) out.push([s, d.n, d.f, d.mult]);
    console.log(JSON.stringify(out));
  } else {
    throw new Error("unknown mode " + mode);
  }
}

module.exports = { census, rootTable, sqrtModP, powmod };
