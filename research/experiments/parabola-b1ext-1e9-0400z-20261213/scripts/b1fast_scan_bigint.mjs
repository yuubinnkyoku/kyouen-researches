// b1fast_scan_bigint.mjs — BigInt-D extension of b1fast_scan.mjs for
// k > 94,906,268 (0400z long-term lane session, 2026-12-13).
//
// The published b1fast_scan.mjs (0315z kit, sha256 bc816e72...) requires
// D = k^2-5k+8 <= 2^53-1 (JS Number exactness), capping the sweep at
// KMAX = 94,906,268. This extension keeps the identical mathematical
// content (K2226 budget-1 moment lemma; quadratic congruence
// 2A*S^2 = -N (mod D) solved directly, no factorization) but carries
// D, c, D' and the isqrt in BigInt, so any k is admissible.
//
// Differences vs the published scanner (all disclosed, none mathematical):
//   1. Budget-0 skip: `k % 4 === 1` instead of computing C(k,3)+k-1 parity
//      from BigInt C3. Equivalence: C(k,3) is odd iff k = 3 (mod 4)
//      (Kummer/Lucas: v2(C(k,3)) = number of carries k-3+3 in binary...;
//      verified mechanically over k=4..10^7 by calib_skip mode against the
//      published C3-based test: disagreements 0).
//   2. N is computed mod D only (N ~ 2n^3/3 exceeds 2^256 at k ~ 10^9);
//      3 is invertible mod D for every k (D mod 3 in {1,2}: k=0,2 -> 2,
//      k=1 -> 1), so N mod D = (2*(n mod D)*((n+1) mod D)*((2n+1) mod D)
//      mod D) * inv3(D) mod D with inv3(D) = (2D+1)/3 if D=1 (mod 3),
//      else (D+1)/3. The full N is computed lazily only for survivor
//      candidates (for the sum(t^2) record). The g | N test uses
//      (N mod D) mod g == 0, equivalent to g | N because g | D.
//   3. Checkpoint/resume: atomic tmp+rename ckpt every ckptSec seconds
//      (default 30), storing kcur/counts/hist; survivors go to stdout
//      (JSONL) immediately, so a resumed run appends without duplicates.
//
// Usage: node b1fast_scan_bigint.mjs <kmin> <kmax> [mode] [ckptFile] [ckptSec]
//   mode=surv  : print survivors only (default)
//   mode=all   : print every budget-1 board verdict
//   mode=calib_skip: verify the k%4===1 fast skip against the published
//                    C3-based budget-0 test over kmin..kmax, then exit.
// Output: JSONL on stdout; summary on stderr.
'use strict';

import { writeFileSync, renameSync, existsSync, readFileSync } from 'node:fs';

function gcdBig(a, b) { while (b) { const t = a % b; a = b; b = t; } return a; }

function modInv(a, m) { // gcd(a,m)=1, 0<a<m
  let [old_r, r] = [m, a % m];
  let [old_s, s] = [0n, 1n];
  while (r !== 0n) {
    const q = old_r / r;
    const t1 = old_r - q * r; old_r = r; r = t1;
    const t2 = old_s - q * s; old_s = s; s = t2;
  }
  return ((old_s % m) + m) % m;
}

function isqrtBig(T) { // exact integer sqrt, T >= 0
  if (T < 2n) return T;
  // float seed: Number(T) abs error <= T/2^53; for T <= 1e30 the sqrt seed
  // is within a few units of the true root; fixpoint loops below close it.
  let x = BigInt(Math.floor(Math.sqrt(Number(T))));
  if (x < 1n) x = 1n;
  while (x * x > T) x--;
  let y = x + 1n;
  while (y * y <= T) { x = y; y = y + 1n; }
  return x;
}

function analyze(k) {
  const K = BigInt(k);
  const k1 = BigInt(k - 1), k2 = BigInt(k - 2), k3 = BigInt(k - 3);
  const C3 = (K * k1 * k2) / 6n;
  if (((C3 + K - 1n) & 1n) === 0n) return null; // budget-0 board (k=1 mod 4): K2223
  const nb = (C3 + K - 2n) / 2n;                // board n (variable named nb: the
                                               // published code's BigInt-literal
                                               // suffix `n` vs variable `n` trap)
  const D = K * K - 5n * K + 8n;
  const A2 = (K * K * k3 * k3) / 2n - 2n * k2;  // 2A (exact: k^2(k-3)^2 always even)
  const SmaxB = (6n * nb) / (K * k3);           // floor(6n/(k(k-3)))
  const Smax = Number(SmaxB);
  const base = { k, n: nb.toString(), D: D.toString(), Smax };
  // N mod D (see header note 2)
  const inv3 = (D % 3n === 1n) ? (2n * D + 1n) / 3n : (D + 1n) / 3n;
  const nD = nb % D;
  const n1D = (nD + 1n) % D;
  const tD = (2n * nD + 1n) % D;
  let NmodD = (2n * nD) % D;
  NmodD = (NmodD * n1D) % D;
  NmodD = (NmodD * tD) % D;
  NmodD = (NmodD * inv3) % D;
  const A2modD = A2 % D;
  const g = gcdBig(A2modD, D);
  base.g = g.toString(); // string: g can exceed 2^53 in principle
  if (NmodD % g !== 0n) return { ...base, verdict: 'kill', why: 'g_not_div_N' };
  const Dp = D / g;
  base.Dp = Dp.toString();
  let Nfull = null; // lazy: full N = 2n(n+1)(2n+1)/3 as BigInt
  const getN = () => {
    if (Nfull === null) Nfull = (2n * nb * (nb + 1n) * (2n * nb + 1n)) / 3n;
    return Nfull;
  };
  if (Dp === 1n) {
    // D | 2A and D | N: every integer S is integral.
    const N = getN();
    const p0 = Number((N / D) % 2n), p1 = Number((A2 / D) % 2n);
    const ok0 = p0 === 0;
    const ok1 = ((p0 + p1) % 2) === 1;
    if (!ok0 && !ok1) return { ...base, verdict: 'kill', why: 'parity_Dp1' };
    const surs = [];
    for (let S = 0n; S <= SmaxB; S++) {
      const Spar = Number(S & 1n);
      if (((p0 + p1 * Spar) % 2) !== Spar) continue;
      const sumsq = (N + A2 * S * S) / D;
      surs.push({ S: Number(S), sumsq: sumsq.toString() });
      if (surs.length > 4096) break; // guard; report truncated
    }
    if (surs.length === 0) return { ...base, verdict: 'kill', why: 'parity_Dp1' };
    return { ...base, verdict: 'survive', why: 'Dp1_all_integral', survivors: surs,
             note: `sumsq(S) = ${(N / D).toString()} + ${(A2 / D).toString()}*S^2` };
  }
  const ap = (A2 / g) % Dp;
  const inv = modInv(ap, Dp);
  const Ng = NmodD / g;                          // exact: g | (N mod D) since g | N, g | D
  const cm = (Dp - (Ng % Dp)) % Dp;              // (-N/g) mod D'
  const c = (cm * inv) % Dp;
  base.c = c.toString();
  const SmaxSq = SmaxB * SmaxB;
  if (c > SmaxSq) return { ...base, verdict: 'kill', why: 'no_inrange_root' };
  const J = (SmaxSq - c) / Dp;
  if (J > 100000n) base.note = `large_J_${J.toString()}`;
  const cands = [];
  for (let j = 0n; j <= J; j++) {
    const T = c + j * Dp;
    const S = isqrtBig(T);
    if (S * S === T && S <= SmaxB) cands.push(S);
  }
  if (cands.length === 0) return { ...base, verdict: 'kill', why: 'no_inrange_root' };
  const N = getN();
  const survivors = [];
  for (const SB of cands) {
    const sumsq = (N + A2 * SB * SB) / D;
    if ((sumsq & 1n) === (SB & 1n)) survivors.push({ S: Number(SB), sumsq: sumsq.toString() });
  }
  if (survivors.length === 0) return { ...base, verdict: 'kill', why: 'parity', cands: cands.map(String) };
  return { ...base, verdict: 'survive', survivors };
}

// --- calib_skip mode: verify k%4===1 <=> published C3-based budget-0 test ---
function calibSkip(kmin, kmax) {
  let bad = 0, checked = 0;
  for (let k = Math.max(4, kmin); k <= kmax; k++) {
    const K = BigInt(k);
    const C3 = (K * BigInt(k - 1) * BigInt(k - 2)) / 6n;
    const pubSkip = ((C3 + K - 1n) & 1n) === 0n;
    const fastSkip = (k % 4) === 1;
    checked++;
    if (pubSkip !== fastSkip) { bad++; if (bad <= 10) console.error(`MISMATCH k=${k} pub=${pubSkip} fast=${fastSkip}`); }
  }
  console.error(`# calib_skip: k=${kmin}..${kmax}: checked=${checked} mismatches=${bad}`);
  return bad;
}

const [kminS, kmaxS, modeS, ckptFileS, ckptSecS] = process.argv.slice(2);
const kmin = parseInt(kminS || '4', 10);
const kmax = parseInt(kmaxS || '100', 10);
const mode = modeS || 'surv';
const ckptFile = ckptFileS || '';
const ckptSec = ckptSecS ? parseInt(ckptSecS, 10) : 30;

if (mode === 'calib_skip') { process.exit(calibSkip(kmin, kmax) === 0 ? 0 : 1); }

let kcur = kmin, kills = 0, surv = 0, skipped = 0;
const hist = {};
if (ckptFile && existsSync(ckptFile)) {
  try {
    const st = JSON.parse(readFileSync(ckptFile, 'utf8'));
    if (st.kmin === kmin && st.kmax === kmax) {
      kcur = st.kcur; kills = st.kills; surv = st.surv; skipped = st.skipped;
      Object.assign(hist, st.hist || {});
      console.error(`# resumed from ckpt: kcur=${kcur} kills=${kills} surv=${surv} skipped=${skipped}`);
    } else {
      console.error(`# ckpt range mismatch (kmin=${st.kmin}..${st.kmax}), ignoring`);
    }
  } catch (e) { console.error(`# ckpt unread (${e.message}), fresh start`); }
}

function saveCkpt() {
  if (!ckptFile) return;
  const tmp = ckptFile + '.tmp';
  try {
    writeFileSync(tmp, JSON.stringify({ kmin, kmax, kcur, kills, surv, skipped, hist, ts: Date.now() }));
    renameSync(tmp, ckptFile);
  } catch (e) { console.error(`# ckpt save error: ${e.message}`); }
}

const t0 = Date.now();
let lastCkpt = Date.now();
for (let k = kcur; k <= kmax; k++) {
  if (k % 4 === 1) { skipped++; continue; } // budget-0 (K2223); see header note 1
  const r = analyze(k);
  if (r === null) { skipped++; continue; } // unreachable given the fast skip; kept for parity with published code
  if (r.verdict === 'kill') {
    kills++;
    hist[r.why] = (hist[r.why] || 0) + 1;
    if (mode === 'all') process.stdout.write(JSON.stringify(r) + '\n');
  } else {
    surv++;
    process.stdout.write(JSON.stringify(r) + '\n');
  }
  const now = Date.now();
  if (ckptFile && now - lastCkpt >= ckptSec * 1000) {
    kcur = k + 1; saveCkpt(); lastCkpt = now;
  }
}
kcur = kmax + 1; saveCkpt();
console.error(`# b1fast_scan_bigint: k=${kmin}..${kmax}: budget-1 boards scanned=${kills + surv} skipped(budget-0)=${skipped} kills=${kills} survivors=${surv} [${((Date.now() - t0) / 1000).toFixed(1)}s]`);
console.error(`# kill reasons: ${JSON.stringify(hist)}`);
