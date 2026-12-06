// h10win_kill.js — kill-witness search + independent re-verification for the
// windowed survivor sets of the {1,2,5} Pell crossing H=10 structure (145th host).
//
// Input: a scan output JSON (h10win_scan.js / h10win_scanw.js) with `survivors`
// (decimal strings) and side/order/kmax/W/Lam.
//
// Modes:
//   kill    SIDE KILLMAX SCANJSON OUTJSON
//     For every survivor r >= 2 find the smallest modulus M in [KMAX+1, KILLMAX]
//     with x_r mod M not in imG_M (n-side) / g_r mod M not in imX_M (m-side).
//     Also machine-checks the obstacle lemma up to KILLMAX: class rep 1 passes
//     every M in [2, KILLMAX] on the given side.
//   verify  SIDE SCANJSON KILLJSON OUTJSON
//     (a) every survivor passes ALL M in [2,300] via the period path (r mod A_M);
//     (b) every kill (r, M) is re-verified by direct binary exponentiation of
//         the recurrence from r itself (independent of the period table);
//     (c) class rep 1 passes all M in [2, KILLMAX].
//
// The kill step is sound for the reduction because a solution n with n <= W
// satisfies n = n mod Lam (Lam > W), so n must equal one of the survivor reps;
// killing a rep r as a NUMBER (x_r mod M not in imG_M) excludes n = r, while
// n = r + k*Lam with k >= 1 gives n > Lam > W anyway.
'use strict';
const fs = require('fs');

const MODE = process.argv[2];
const SIDE = process.argv[3] || 'n';
const isN = SIDE === 'n';

function bgcd(a, b) { while (b) { const t = a % b; a = b; b = t; } return a; }

function periodNum(u0, u1, c, M) {
  let p = u0 % M, q = u1 % M;
  const p0 = p, q0 = q;
  let t = 0;
  const CAP = 20000000;
  do {
    let r = (c * q - p) % M; if (r < 0) r += M;
    p = q; q = r; t++;
    if (t > CAP) throw new Error('period cap exceeded for M=' + M);
  } while (!(p === p0 && q === q0));
  return t;
}
function residuesNum(u0, u1, c, M, T) {
  const out = new Array(T);
  let p = u0 % M, q = u1 % M;
  for (let t = 0; t < T; t++) { out[t] = p; let r = (c * q - p) % M; if (r < 0) r += M; p = q; q = r; }
  return out;
}
// per-modulus filter data for one side
function filterData(M) {
  const A = periodNum(1, 3, 6, M); // period of x_n mod M
  const B = periodNum(2, 3, 3, M); // period of g_m mod M
  const X = residuesNum(1, 3, 6, M, A);
  const G = residuesNum(2, 3, 3, M, B);
  const imG = new Set(G);
  const imX = new Set(X);
  const okX = new Uint8Array(A);
  for (let a = 0; a < A; a++) if (imG.has(X[a])) okX[a] = 1;
  const okG = new Uint8Array(B);
  for (let b = 0; b < B; b++) if (imX.has(G[b])) okG[b] = 1;
  return { M, A, B, X, G, imG, imX, okX, okG };
}

// direct x_r mod M by binary exponentiation in Z[sqrt2]: (x+v*sqrt2) = alpha^r
function xModM(r, M) {
  // alpha = 3+2*sqrt2: multiply (x,v) by alpha: x' = 3x+4v, v' = 2x+3v (mod M)
  let x = 1 % M, v = 0; // alpha^0
  let k = r; // BigInt
  const bits = k.toString(2);
  for (let i = 0; i < bits.length; i++) {
    // square: (x+v s)^2 = x^2+2v^2 + 2xv s
    const x2 = (x * x + 2 * v * v) % M;
    const v2 = (2 * x * v) % M;
    x = x2; v = v2;
    if (bits[i] === '1') {
      const xn = (3 * x + 4 * v) % M;
      const vn = (2 * x + 3 * v) % M;
      x = xn; v = vn;
    }
  }
  return x;
}
// direct g_r mod M by 2x2 matrix power: (g_m, g_{m+1}) = C^m (2,3), C=[[0,1],[-1,3]]
function gModM(r, M) {
  let a = 1 % M, b = 0, c = 0, d = 1 % M; // identity
  const bits = r.toString(2);
  for (let i = 0; i < bits.length; i++) {
    // square matrix [[a,b],[c,d]]
    const a2 = (a * a + b * c) % M;
    const b2 = (a * b + b * d) % M;
    const c2 = (c * a + d * c) % M;
    const d2 = (c * b + d * d) % M;
    a = a2; b = b2; c = c2; d = d2;
    if (bits[i] === '1') {
      // multiply by C = [[0,1],[-1,3]]
      const na = (0 * a + 1 * c) % M;
      const nb = (0 * b + 1 * d) % M;
      const nc = ((M - 1) * a + 3 * c) % M;
      const nd = ((M - 1) * b + 3 * d) % M;
      a = na; b = nb; c = nc; d = nd;
    }
  }
  // (g_r, g_{r+1}) = a*(2,3) + b*(g_{-1}?) ... C^m applied to (g_0,g_1)=(2,3):
  // g_m = a*2 + b*3? No: [g_m; g_{m+1}] = C^m [2; 3] = [[a,b],[c,d]] [2;3]
  const gm = (a * 2 + b * 3) % M;
  return gm;
}

function main() {
  const t0 = Date.now();
  if (MODE === 'kill') {
    const KILLMAX = parseInt(process.argv[4], 10);
    const scan = JSON.parse(fs.readFileSync(process.argv[5], 'utf8'));
    const survivors = scan.survivors.map(BigInt);
    const KBASE = scan.kmax;
    // remaining survivors to kill (skip rep 1: the poison class)
    let remaining = survivors.filter((r) => r >= 2n);
    const kills = new Map(); // r -> M
    const hist = new Map();
    let M = KBASE + 1;
    for (; M <= KILLMAX && remaining.length > 0; M++) {
      const fd = filterData(M);
      const per = isN ? fd.A : fd.B;
      const ok = isN ? fd.okX : fd.okG;
      const perB = BigInt(per);
      const next = [];
      for (const r of remaining) {
        if (ok[Number(r % perB)]) next.push(r);
        else { kills.set(r, M); hist.set(M, (hist.get(M) || 0) + 1); }
      }
      remaining = next;
      if (process.env.H10WIN_PROGRESS && M % 50 === 0) console.error(`M=${M} remaining=${remaining.length}`);
    }
    // obstacle-lemma machine check: rep 1 passes every M in [2, KILLMAX]
    let poisonPass = true;
    for (let MM = 2; MM <= KILLMAX; MM++) {
      const fd = filterData(MM);
      const per = isN ? fd.A : fd.B;
      const ok = isN ? fd.okX : fd.okG;
      if (!ok[1 % per]) { poisonPass = false; break; }
    }
    const out = {
      mode: 'kill', side: SIDE, killmax_searched: M - 1,
      w: scan.W, lam: scan.Lam, kbase: KBASE,
      survivor_count: scan.survivor_count,
      killed_count: kills.size,
      unkilled_count: remaining.length,
      unkilled_sample: remaining.slice(0, 20).map(String),
      poison_class_1_passes_all_M_le_killmax: poisonPass,
      kill_histogram: Array.from(hist.entries()).sort((a, b) => a[0] - b[0]),
      // compact aligned kill table: survivors sorted ascending (as strings) with kill M
      kill_table: scan.survivors.filter((s) => BigInt(s) >= 2n).map((s) => {
        return { r: s, M: kills.get(BigInt(s)) };
      }),
      elapsed_ms: Date.now() - t0,
      generated_by: 'h10win_kill.js',
    };
    fs.writeFileSync(process.argv[6], JSON.stringify(out));
    console.error(`kill: side=${SIDE} killed=${kills.size} unkilled=${remaining.length} killmax_searched=${M - 1} poisonPass=${poisonPass} elapsed=${out.elapsed_ms}ms`);
  } else if (MODE === 'verify') {
    const scan = JSON.parse(fs.readFileSync(process.argv[4], 'utf8'));
    const kill = JSON.parse(fs.readFileSync(process.argv[5], 'utf8'));
    const survivors = scan.survivors.map(BigInt);
    const KBASE = scan.kmax;
    // (a) every survivor passes all M in [2, KBASE] via the period path
    let passAll = true;
    const bad = [];
    for (let M = 2; M <= KBASE; M++) {
      const fd = filterData(M);
      const per = isN ? fd.A : fd.B;
      const ok = isN ? fd.okX : fd.okG;
      const perB = BigInt(per);
      for (const r of survivors) {
        if (!ok[Number(r % perB)]) { passAll = false; if (bad.length < 10) bad.push({ M, r: r.toString() }); break; }
      }
      if (!passAll) break;
    }
    // (b) re-verify every kill by direct exponentiation from r
    let killsOk = true, killChecked = 0;
    const killBad = [];
    for (const entry of kill.kill_table) {
      const r = BigInt(entry.r);
      const M = entry.M;
      if (M === undefined) { killsOk = false; killBad.push({ r: entry.r, M: null }); break; }
      const fd = filterData(M);
      const img = isN ? fd.imG : fd.imX;
      const val = isN ? xModM(r, M) : gModM(r, M);
      killChecked++;
      if (img.has(val)) { killsOk = false; if (killBad.length < 10) killBad.push({ r: entry.r, M, val }); }
    }
    // (c) rep 1 passes all M in [2, kill.killmax_searched] via direct exponentiation
    let poisonDirect = true;
    for (let M = 2; M <= kill.killmax_searched; M++) {
      const fd = filterData(M);
      const img = isN ? fd.imG : fd.imX;
      const val = isN ? xModM(1n, M) : gModM(1n, M);
      if (!img.has(val)) { poisonDirect = false; break; }
    }
    const out = {
      mode: 'verify', side: SIDE,
      survivors_pass_all_base_moduli: passAll, survivors_pass_violations: bad,
      kills_reverified_by_direct_exponentiation: killsOk, kills_checked: killChecked,
      kill_violations: killBad,
      poison_class_1_direct_pass_all: poisonDirect,
      elapsed_ms: Date.now() - t0,
      generated_by: 'h10win_kill.js',
    };
    fs.writeFileSync(process.argv[6], JSON.stringify(out));
    console.error(`verify: side=${SIDE} passAll=${passAll} killsOk=${killsOk} (${killChecked} checked) poisonDirect=${poisonDirect} elapsed=${out.elapsed_ms}ms`);
  } else {
    throw new Error('unknown mode');
  }
}
main();
