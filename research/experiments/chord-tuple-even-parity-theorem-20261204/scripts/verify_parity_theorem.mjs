// chord-tuple even-parity theorem verifier (Node, main system)
// Theorem: no length->=4 sequence of perfect squares has constant second difference -2.
// Equivalently (halving): no all-even chord tuple (K1664) exists for w >= 4.
//
// Certificates are exhaustive enumerations over residues; they are complete
// because any integer solution reduces mod M to a residue solution.

import { writeFileSync } from "node:fs";

const out = {};
const log = [];
function note(s) { log.push(s); }

// ---------- Certificate A: length-4 squares with 2nd difference -2, mod M ----------
// Enumerate all (d0,d1,d2,d3) mod M; require d0^2-2*d1^2+d2^2 === -2 and
// d1^2-2*d2^2+d3^2 === -2 (mod M). Count solutions.
function certLen4(M) {
  const sq = new Array(M);
  for (let x = 0; x < M; x++) sq[x] = (x * x) % M;
  let count = 0;
  const witnesses = [];
  const target = ((-2) % M + M) % M;
  for (let a = 0; a < M; a++)
    for (let b = 0; b < M; b++)
      for (let c = 0; c < M; c++) {
        if ((sq[a] - 2 * sq[b] + sq[c] + M * 4) % M !== target) continue;
        for (let d = 0; d < M; d++) {
          if ((sq[b] - 2 * sq[c] + sq[d] + M * 4) % M === target) {
            count++;
            if (witnesses.length < 5) witnesses.push([a, b, c, d]);
          }
        }
      }
  return { modulus: M, length: 4, solutions: count, sample: witnesses };
}

// ---------- Certificate B: length-5 squares with 2nd difference -2, mod M ----------
function certLen5(M) {
  const sq = new Array(M);
  for (let x = 0; x < M; x++) sq[x] = (x * x) % M;
  const target = ((-2) % M + M) % M;
  let count = 0;
  const sample = [];
  for (let a = 0; a < M; a++)
    for (let b = 0; b < M; b++)
      for (let c = 0; c < M; c++) {
        if ((sq[a] - 2 * sq[b] + sq[c] + M * 4) % M !== target) continue;
        for (let d = 0; d < M; d++) {
          if ((sq[b] - 2 * sq[c] + sq[d] + M * 4) % M !== target) continue;
          for (let e = 0; e < M; e++) {
            if ((sq[c] - 2 * sq[d] + sq[e] + M * 4) % M === target) {
              count++;
              if (sample.length < 5) sample.push([a, b, c, d, e]);
            }
          }
        }
      }
  return { modulus: M, length: 5, solutions: count, sample };
}

// ---------- Certificate C (control, must be NON-zero): length-3, mod M ----------
function certLen3(M) {
  const sq = new Array(M);
  for (let x = 0; x < M; x++) sq[x] = (x * x) % M;
  const target = ((-2) % M + M) % M;
  let count = 0;
  const sample = [];
  for (let a = 0; a < M; a++)
    for (let b = 0; b < M; b++)
      for (let c = 0; c < M; c++) {
        if ((sq[a] - 2 * sq[b] + sq[c] + M * 4) % M === target) {
          count++;
          if (sample.length < 5) sample.push([a, b, c]);
        }
      }
  return { modulus: M, length: 3, solutions: count, sample };
}

// ---------- Control D (must be NON-zero): length-4 with 2nd difference -8, mod 8 ----------
// (odd chord tuples exist, e.g. (1,3,3,1); the certificate machinery must see them)
function certLen4Diff8(M) {
  const sq = new Array(M);
  for (let x = 0; x < M; x++) sq[x] = (x * x) % M;
  const target = ((-8) % M + M) % M;
  let count = 0;
  const sample = [];
  for (let a = 0; a < M; a++)
    for (let b = 0; b < M; b++)
      for (let c = 0; c < M; c++) {
        if ((sq[a] - 2 * sq[b] + sq[c] + M * 8) % M !== target) continue;
        for (let d = 0; d < M; d++) {
          if ((sq[b] - 2 * sq[c] + sq[d] + M * 8) % M === target) {
            count++;
            if (sample.length < 5) sample.push([a, b, c, d]);
          }
        }
      }
  return { modulus: M, length: 4, diff: -8, solutions: count, sample };
}

// ---------- Lemma check: mod-4 alternation ----------
// For every (d0..d4) mod 4 satisfying the three -2 congruences, the parities
// must strictly alternate (E,O,E,O,E) or (O,E,O,E,O).
function lemmaAlternation() {
  const M = 4;
  const sq = [];
  for (let x = 0; x < M; x++) sq.push((x * x) % M);
  const target = ((-2) % M + M) % M;
  let total = 0, alternating = 0;
  const bad = [];
  for (let a = 0; a < M; a++)
    for (let b = 0; b < M; b++)
      for (let c = 0; c < M; c++)
        for (let d = 0; d < M; d++)
          for (let e = 0; e < M; e++) {
            const t = [a, b, c, d, e];
            let ok = true;
            for (let y = 0; y <= 2; y++) {
              if ((sq[t[y]] - 2 * sq[t[y + 1]] + sq[t[y + 2]] + 16) % M !== target) { ok = false; break; }
            }
            if (!ok) continue;
            total++;
            const par = t.map(x => x % 2);
            const alt1 = par.every((p, i) => p === i % 2);
            const alt2 = par.every((p, i) => p === 1 - (i % 2));
            if (alt1 || alt2) alternating++;
            else if (bad.length < 5) bad.push(t);
          }
  return { modulus: 4, solutions: total, alternating, nonAlternating: bad };
}

// ---------- Reduction check: even chord tuple <-> halved a=1 sequence ----------
function reductionCheck() {
  // (8,18,24): the C=24 even w=3 chord tuple from the K1665 census
  const c = [8, 18, 24];
  const d = c.map(x => x / 2);
  const recC = c[0] * c[0] - 2 * c[1] * c[1] + c[2] * c[2];
  const recD = d[0] * d[0] - 2 * d[1] * d[1] + d[2] * d[2];
  // geometry: circle of type (8,18,24) on 3x25 board, s in [24, 48-24]=[24,24] -> s=24
  // center = (s/2, (4-c0^2+c1^2)/8); points ((s -+ c_y)/2, y)
  const s = 24;
  const kx = s / 2;
  const ky = (4 - c[0] * c[0] + c[1] * c[1]) / 8;
  const pts = [];
  for (let y = 0; y < 3; y++) {
    pts.push([(s - c[y]) / 2, y], [(s + c[y]) / 2, y]);
  }
  const r2ref = (pts[0][0] - kx) ** 2 + (pts[0][1] - ky) ** 2;
  const allOn = pts.every(p => (p[0] - kx) ** 2 + (p[1] - ky) ** 2 === r2ref);
  const inBoard = pts.every(p => p[0] >= 0 && p[0] <= 24 && p[1] >= 0 && p[1] <= 2);
  return {
    chord: c, halved: d, recC, recD, center: [kx, ky], radius2: r2ref,
    points: pts, allOnCircle: allOn, inBoard, board: "3x25",
    sValues: [s], multiplicity: 25 - 24,
  };
}

// ---------- Local solubility of the ODD w=5 case ----------
// 2-adic: count (s0, delta) mod 2^k, delta === 0 (mod 4), all v_y = s0+delta*y-4y^2
// are odd squares mod 2^k (i.e. residues of odd x squared; includes x=0? NO:
// odd squares only, x odd). Report counts for k=3..14.
function oddSquaresMod2k(k) {
  const M = 2 ** k;
  const set = new Set();
  for (let x = 1; x < M; x += 2) set.add((x * x) % M);
  return set;
}
function twoAdicOddCase(kmax) {
  const res = [];
  for (let k = 3; k <= kmax; k++) {
    const M = 2 ** k;
    const osq = oddSquaresMod2k(k);
    // sanity: odd squares mod 2^k <=> === 1 mod 8 (for k>=3)
    let equiv = true;
    for (let r = 0; r < M; r++) {
      const isOddSq = osq.has(r);
      const is1mod8 = r % 8 === 1;
      if (isOddSq !== is1mod8) { equiv = false; break; }
    }
    let count = 0;
    const sample = [];
    for (let s0 = 0; s0 < M; s0++)
      for (let d4 = 0; d4 < M / 4; d4++) {
        const delta = 4 * d4;
        let ok = true;
        for (let y = 0; y <= 4 && ok; y++) {
          const v = (((s0 + delta * y - 4 * y * y) % M) + M) % M;
          if (!osq.has(v)) ok = false;
        }
        if (ok) {
          count++;
          if (sample.length < 3) sample.push([s0, delta]);
        }
      }
    res.push({ k, modulus: M, oddSquareIff1mod8: equiv, solutions: count, sample });
  }
  return res;
}

// odd primes p: count (s0, delta) mod p with all v_y quadratic residues (incl 0) mod p
function oddPrimes(limit) {
  const primes = [];
  for (let p = 3; p <= limit; p += 2) {
    let isp = true;
    for (let q = 3; q * q <= p; q += 2) if (p % q === 0) { isp = false; break; }
    if (isp) primes.push(p);
  }
  const res = [];
  for (const p of primes) {
    const qr = new Set();
    for (let x = 0; x < p; x++) qr.add((x * x) % p);
    let count = 0;
    const sample = [];
    for (let s0 = 0; s0 < p; s0++)
      for (let delta = 0; delta < p; delta++) {
        let ok = true;
        for (let y = 0; y <= 4 && ok; y++) {
          const v = (((s0 + delta * y - 4 * y * y) % p) + p) % p;
          if (!qr.has(v)) ok = false;
        }
        if (ok) {
          count++;
          if (sample.length < 2) sample.push([s0, delta]);
        }
      }
    res.push({ p, solutions: count, sample });
  }
  return res;
}

// ---------- run ----------
const certA8 = certLen4(8);
const certA16 = certLen4(16);
const certB8 = certLen5(8);
const certB16 = certLen5(16);
const ctlC8 = certLen3(8);
const ctlC16 = certLen3(16);
const ctlD8 = certLen4Diff8(8);
const lemma = lemmaAlternation();
const red = reductionCheck();
const twoAdic = twoAdicOddCase(14);
const primesRes = oddPrimes(200);

out.certificate_A_len4 = [certA8, certA16];
out.certificate_B_len5 = [certB8, certB16];
out.control_C_len3 = [ctlC8, ctlC16];
out.control_D_len4_diff8 = ctlD8;
out.lemma_mod4_alternation = lemma;
out.reduction_even_chord_tuple = red;
out.odd_case_two_adic = twoAdic;
out.odd_case_odd_primes = primesRes;

const verdict = {
  len4_mod8_zero: certA8.solutions === 0,
  len4_mod16_zero: certA16.solutions === 0,
  len5_mod8_zero: certB8.solutions === 0,
  len5_mod16_zero: certB16.solutions === 0,
  len3_mod8_nonzero: ctlC8.solutions > 0,
  len4_diff8_mod8_nonzero: ctlD8.solutions > 0,
  lemma_holds: lemma.nonAlternating.length === 0,
  reduction_ok: red.recC === -8 && red.recD === -2 && red.allOnCircle && red.inBoard,
  odd_case_2adic_soluble_all_k: twoAdic.every(r => r.solutions > 0),
  odd_case_2adic_oddSquareIff1mod8: twoAdic.every(r => r.oddSquareIff1mod8),
  odd_case_all_primes_soluble: primesRes.every(r => r.solutions > 0),
};
out.verdict = verdict;

writeFileSync("output/parity_theorem_certificate.json", JSON.stringify(out, null, 1));
console.log(JSON.stringify(verdict, null, 1));
console.log("len3 mod8 count:", ctlC8.solutions, "sample:", JSON.stringify(ctlC8.sample));
console.log("len4 diff-8 mod8 count:", ctlD8.solutions, "sample:", JSON.stringify(ctlD8.sample));
console.log("2-adic k=14 solutions:", twoAdic[twoAdic.length - 1].solutions);
console.log("min prime solutions:", Math.min(...primesRes.map(r => r.solutions)), "over", primesRes.length, "primes");
