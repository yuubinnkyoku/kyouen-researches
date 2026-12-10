// Battery verification for fm.js z-root complete-class scan.
// b1: generated slopes (case3 A in [28,250], B%9==0, 3B<A, 3%A!=0, gcd==1;
//     case2 A%27==0, A<=250, 9%B!=0, 3B<A, gcd==1) + 4 explicit cal slopes.
//     Two-sided agreement: scan classes with L<=LMAX must appear in BF list;
//     every BF solution must greedily eps-reduce to a scan class.
//     Scan-0 slopes: BF must be empty (battery4, stronger: LMAX=3e6 > 1e6).
// b3: 3 calibration slopes, L<=1e8, same two-sided check.
// Checkpointed: appends one JSON line per slope to the output ndjson; resume by key.
const { solveSlopeComplete, bruteForce, fundUnit } = require('./fm.js');
const fs = require('fs');

function gcd2(a, b) { return b ? gcd2(b, a % b) : a; }

function genSlopes() {
  const slopes = [];
  for (let A = 28; A <= 250; A++) {
    if (A % 3 === 0) continue;
    for (let B = 9; 3 * B < A; B += 9) {
      if (gcd2(A, B) !== 1) continue;
      slopes.push({ A, B, cs: 3 });
    }
  }
  for (let A = 27; A <= 250; A += 27) {
    for (let B = 1; 3 * B < A; B++) {
      if (B % 9 === 0) continue;
      if (gcd2(A, B) !== 1) continue;
      slopes.push({ A, B, cs: 2 });
    }
  }
  for (const s of [{ A: 9, B: 1, cs: 2 }, { A: 47, B: 6, cs: 3 }, { A: 53, B: 12, cs: 3 }, { A: 83, B: 18, cs: 3 }]) {
    if (!slopes.some(t => t.A === s.A && t.B === s.B && t.cs === s.cs)) slopes.push(s);
  }
  return slopes;
}

// greedy eps-reduction of (M,L) on the orbit Q M^2 - P L^2 = 8
function reduceML(M, L, P, Q, eps) {
  const Pb = BigInt(P), Qb = BigInt(Q);
  let Mr = BigInt(M), Lr = BigInt(L), guard = 0;
  while (guard++ < 300000) {
    const M2 = Mr * eps.U - Pb * Lr * eps.V;
    const L2 = Lr * eps.U - Qb * Mr * eps.V;
    if (L2 <= 0n || M2 <= 0n || L2 >= Lr) break;
    Mr = M2; Lr = L2;
  }
  return [Mr, Lr];
}
// walk forward to first chord-valid element (validity is a suffix per orbit; A/B > 2+sqrt5 assumed)
function firstValid(Mr, Lr, P, Q, A, B, cs, eps) {
  const Abi = BigInt(A), Bbi = BigInt(B), Pb = BigInt(P), Qb = BigInt(Q);
  const aOf = cs === 3 ? (M, L) => Abi * L - 3n * Bbi * M : (M, L) => Abi * L - Bbi * M;
  let M = Mr, L = Lr, guard = 0;
  while (aOf(M, L) <= 0n && guard++ < 200000) {
    const M2 = M * eps.U + Pb * L * eps.V;
    const L2 = L * eps.U + Qb * M * eps.V;
    M = M2; L = L2;
  }
  return [M, L];
}

function checkSlope(A, B, cs, LMAX) {
  const P = A * A - B * B, Q = cs === 3 ? A * A - 9 * B * B : (A * A - 9 * B * B) / 9;
  const D = P * Q;
  const eps = fundUnit(D);
  const realizable = A * A * A * A - 18 * A * A * B * B + 9 * B * B * B * B > 0;
  const scan = solveSlopeComplete(A, B, cs);
  if (scan.cappedScans > 0) return { key: `${A}/${B}/${cs}`, ok: false, err: 'capped=' + scan.cappedScans };
  const scanSet = new Map(); // "M/L" -> L (BigInt)
  for (const c of scan.classes) scanSet.set(c.M.toString() + '/' + c.L.toString(), c.L);
  const bf = bruteForce(A, B, cs, LMAX);
  const fails = [];
  // side 1: every BF solution reduces to orbit-minimal then forward to first-valid, landing in scanSet
  for (const s of bf) {
    const [Mr, Lr] = reduceML(s.M, s.L, P, Q, eps);
    let [Mf, Lf] = [Mr, Lr];
    if (BigInt(A) * Lf <= (cs === 3 ? 3n * BigInt(B) : 1n * BigInt(B)) * Mf) {
      if (!realizable) { fails.push('BF valid solution on unrealizable slope ' + s.M + '/' + s.L); continue; }
      [Mf, Lf] = firstValid(Mr, Lr, P, Q, A, B, cs, eps);
    }
    const k = Mf.toString() + '/' + Lf.toString();
    if (!scanSet.has(k)) fails.push('BF ' + s.M + '/' + s.L + ' -> firstvalid ' + k + ' not in scan');
  }
  // side 2: every scan class with L <= LMAX appears in BF exactly
  const bfExact = new Set(bf.map(s => s.M.toString() + '/' + s.L.toString()));
  const LMAXb = BigInt(LMAX);
  for (const c of scan.classes) {
    if (c.L <= LMAXb) {
      const k = c.M.toString() + '/' + c.L.toString();
      if (!bfExact.has(k)) fails.push('scan class ' + k + ' (L<=' + LMAX + ') not in BF');
    }
  }
  // battery4: scan-0 slope must have empty BF (up to LMAX)
  if (scan.classes.length === 0 && bf.length > 0) fails.push('scan-0 but BF has ' + bf.length);
  return {
    key: `${A}/${B}/${cs}`, ok: fails.length === 0, nscan: scan.classes.length, nbf: bf.length,
    fail: fails.slice(0, 3).join(' | ') || undefined
  };
}

const mode = process.argv[2] || 'b1';
const OUT = mode === 'b3' ? 'battery3.ndjson' : 'battery1.ndjson';
const LMAX = mode === 'b3' ? 100000000 : 3000000;

const done = new Set();
if (fs.existsSync(OUT)) for (const line of fs.readFileSync(OUT, 'utf8').split('\n')) {
  if (!line.trim()) continue;
  try { done.add(JSON.parse(line).key); } catch (e) { }
}

const slopes = mode === 'b3'
  ? [{ A: 9, B: 1, cs: 2 }, { A: 47, B: 6, cs: 3 }, { A: 53, B: 12, cs: 3 }]
  : genSlopes();

let nRun = 0, nFail = 0;
const t0 = Date.now();
for (const s of slopes) {
  const key = `${s.A}/${s.B}/${s.cs}`;
  if (done.has(key)) continue;
  let rec;
  try { rec = checkSlope(s.A, s.B, s.cs, LMAX); }
  catch (e) { rec = { key, ok: false, err: String(e.message || e) }; }
  fs.appendFileSync(OUT, JSON.stringify(rec) + '\n');
  nRun++;
  if (!rec.ok) { nFail++; console.log('FAIL ' + key + ': ' + (rec.err || rec.fail)); }
  if (Date.now() - t0 > 250000) { console.log('time budget reached, resume next chunk'); break; }
}
// summarize all
let tot = 0, ok = 0, fail = 0, scan0 = 0;
if (fs.existsSync(OUT)) for (const line of fs.readFileSync(OUT, 'utf8').split('\n')) {
  if (!line.trim()) continue;
  try { const r = JSON.parse(line); tot++; if (r.ok) ok++; else fail++; if (r.nscan === 0) scan0++; } catch (e) { }
}
console.log(`[${mode}] chunk ran ${nRun}, total ${tot} done, ok=${ok} fail=${fail}, scan0-slopes=${scan0}, of ${slopes.length} slopes`);
