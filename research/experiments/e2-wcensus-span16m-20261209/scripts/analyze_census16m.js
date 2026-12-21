// analyze_census16m.js: analysis of the big w-census (span-complete to S=16,536,848).
// Reads the census point log, then:
//   A1: subset check - all K1944 census points (old box |w|<=1e6, |r|<=2e6) present.
//   A2: span spectrum <= S: complete sorted list; new spans vs the 87 published ones.
//   A3: per-point branch classification via M:N = p^2:q^2 (K1944 T2/T3), branch equation
//       verification, a+c=9b check (K1946 L1 on FRESH points, including any new branches),
//       tau computation and reconstruction-condition check (K1946 L1 linear congruences).
//   A4: T9 empirical check: |w| <= 2*span, |r| <= span for every point.
//   A5: orbit cross-check: every new point with span <= S must lie on a known branch orbit
//       (walked in branch_orbits.js); in particular span 16,536,848 must be the neg(5,4)
//       orbit(7,6) member.
// Usage: node analyze_census16m.js census.log old_census.log S
'use strict';
const fs = require('fs');
const B = BigInt;
const censusLog = process.argv[2] || 'output/e2_w_census_span16m.log';
const oldLog = process.argv[3] || 'output/e2_w_census_1m.log';
const S = B(process.argv[4] || '16536848');

function isqrtB(n) { if (n < 2n) return n; const bits = BigInt(n.toString(2).length); let x = 1n << (bits/2n + 1n); let y = (x + n/x) >> 1n; while (y < x) { x = y; y = (x + n/x) >> 1n; } return x; }
const isSquareB = n => { if (n < 0n) return null; const s = isqrtB(n); return s*s === n ? s : null; };
const absB = x => x < 0n ? -x : x;
const gcdB = (x, y) => { x = absB(x); y = absB(y); while (y) { [x, y] = [y, x % y]; } return x; };

function parsePoints(path) {
  const lines = fs.readFileSync(path, 'utf8').split('\n');
  const pts = [];
  for (const ln of lines) {
    const m = ln.match(/^\((-?\d+),(-?\d+),(-?\d+),(\d+)\)$/);
    if (m) pts.push({ d1: B(m[1]), d2: B(m[2]), r: B(m[3]), span: B(m[4]) });
  }
  return pts;
}
const pts = parsePoints(censusLog);
const oldPts = parsePoints(oldLog);
console.log(`census points: ${pts.length}; old census points: ${oldPts.length}`);

// A4 + basic recompute
let a4bad = 0, sBad = 0;
for (const p of pts) {
  const w = p.d1 - p.d2;
  p.w = w;
  if (absB(w) > 2n*p.span || absB(p.r) > p.span) { a4bad++; console.log('A4 VIOLATION', p); }
  const disc = (p.r*p.r - 9n*w*w) * (p.r*p.r - w*w + 8n);
  const s = isSquareB(disc);
  if (s === null) { sBad++; console.log('disc not square!', p); continue; }
  p.s = s;
}
console.log(`A4 (|w|<=2span, |r|<=span): BAD=${a4bad}; disc-square: BAD=${sBad}`);

// A1 subset
const key = p => `${p.d1},${p.d2},${p.r}`;
const have = new Set(pts.map(key));
let missing = 0;
for (const p of oldPts) if (!have.has(key(p))) { missing++; console.log('MISSING old point', key(p)); }
console.log(`A1 subset check: ${oldPts.length - missing}/${oldPts.length} old points present, missing=${missing}`);

// A3 branch classification.
// Ratio sign handling: M,N share sign (MN = 16c0^2 > 0). Classify by |M|:|N| and sign.
for (const p of pts) {
  const w = p.w, r = p.r;
  const c0 = w*w + 1n;
  let M = r*r - 5n*w*w + 4n - p.s;
  let Nn = r*r - 5n*w*w + 4n + p.s;
  const sgn = M < 0n ? -1 : 1; // sign of (M,N) pair (MN = 16c0^2 > 0)
  const aM = absB(M), aN = absB(Nn);
  if (aM < aN) { [M, Nn] = [Nn, M]; } // now |M| >= |N| ... careful: we want M as the LARGER in abs
  const g = gcdB(aM, aN) || 1n;
  const Mr = aM / g, Nr = aN / g;
  const pm = isSquareB(Mr), qn = isSquareB(Nr);
  p.ratio = { sgn, p: pm, q: qn, Mr, Nr };
}
let nonSquare = 0;
for (const p of pts) if (!p.ratio.p || !p.ratio.q) nonSquare++;
console.log(`A3 M:N reduced ratio square check: non-square-ratio points = ${nonSquare} (K1944 observed 0)`);

// branch equation from (p,q): pos: (9pq+2(p-q)^2)w^2 - pq r^2 = -2(p-q)^2
//                                            neg: (9pq-2(p+q)^2)w^2 - pq r^2 = +2(p+q)^2
// sgn>0 (M,N>0) -> pos type; sgn<0 -> neg type.
function branchFor(P, Q, sgn) {
  if (sgn > 0) { const a = 9n*P*Q + 2n*(P-Q)*(P-Q), b = P*Q, c = -2n*(P-Q)*(P-Q); return [a, b, c]; }
  const a = 9n*P*Q - 2n*(P+Q)*(P+Q), b = P*Q, c = 2n*(P+Q)*(P+Q); return [a, b, c];
}
function reduceBranch(a, b, c) { const g = gcdB(gcdB(a, b), c) || 1n; return [a/g, b/g, c/g]; }
const branchCount = new Map();
let branchEqBad = 0, l1bad = 0, tauBad = 0;
for (const p of pts) {
  const { sgn, p: pm, q: qn } = p.ratio;
  if (!pm || !qn) { console.log('non-square ratio point', p); continue; }
  let [a, b, c] = reduceBranch(...branchFor(pm, qn, sgn));
  const w = p.w, r = p.r;
  if (a*w*w - b*r*r !== c) { branchEqBad++; console.log('branch eq FAIL', p, [a,b,c]); continue; }
  if (a + c !== 9n*b) { l1bad++; console.log('L1 a+c=9b FAIL', p, [a,b,c]); }
  const bk = `${sgn > 0 ? 'pos' : 'neg'}(${pm},${qn})`;
  if (!branchCount.has(bk)) branchCount.set(bk, 0);
  branchCount.set(bk, 1 + branchCount.get(bk));
  p.branch = bk;
  // tau and linear reconstruction check (K1946 L1)
  const mu = (a - 9n*b) / b; // exact? a-9b may not be divisible by b... use fraction
  // sigma0 = 2(p^2-q^2)/(pq); tau = |sigma0|/mu as exact fraction
  function frac(n, d) { if (d < 0n) { n = -n; d = -d; } const g = gcdB(n, d) || 1n; return [n/g, d/g]; }
  const sig = frac(2n*(pm*pm - qn*qn), pm*qn);
  const muF = frac(a - 9n*b, b);
  const tau = frac(sig[0] * muF[1], sig[1] * muF[0]); // |sigma0|/mu with |.| on numerator
  const tNum = tau[0] * (r + 3n*w), tDen = tau[1];
  p.tau = tau;
  if (tNum % tDen !== 0n) { tauBad++; console.log('tau(r+3w) not integer FAIL', p, bk, tau); }
  else {
    const t = tNum / tDen;
    p.tVal = t;
    if (((r - w - t) % 2n) !== 0n) { tauBad++; console.log('parity FAIL', p, bk); }
    else p.tauOk = true;
  }
}
console.log(`A3 branch equation: BAD=${branchEqBad}; L1 a+c=9b: BAD=${l1bad}; L1 linear reconstruction: BAD=${tauBad}`);
console.log(`branches seen: ${branchCount.size}`);
const branchList = [...branchCount.entries()].sort((x, y) => y[1] - x[1]);
console.log(branchList.map(([k, v]) => `${k}:${v}`).join(' '));

// A3b: full point reconstruction check d1=(r+w+-t)/2, d2=(r-w+-t)/2 with t=tau(r+3w)
let reconBad = 0;
for (const p of pts) {
  if (!p.tauOk) continue;
  const { w, r } = p, t = p.tVal;
  const ok = (2n*p.d1 === r + w + t && 2n*p.d2 === r - w + t) ||
             (2n*p.d1 === r + w - t && 2n*p.d2 === r - w - t);
  if (!ok) { reconBad++; console.log('A3b reconstruction FAIL', p, 't=', t); }
}
console.log(`A3b full (d1,d2) reconstruction from (w,r,t): BAD=${reconBad}`);

// A6: r-flip dichotomy (K1946 L4): does (w,-r) also satisfy the 2 linear conditions?
const flipStat = new Map();
for (const p of pts) {
  if (!p.tau) continue;
  const { w, r } = p;
  const B = r + 3n*w, A = r - 3n*w;
  const den = p.tau[1];
  const selfOk = (B % den === 0n);
  const flipOk = ((-B) % den === 0n); // (w,-r): B->-B... careful: A and B swap roles
  // For (w,-r): r'=-r so B'=r'+3w=-(r-3w)=-A, and the parity condition uses r'-w-t'
  // L4: judgment is den(tau) | B vs den(tau) | A (plus parity). Check both:
  const divB = (B % den === 0n), divA = (A % den === 0n);
  // parity for flip: t' = tau*B' = -tau*A; need (r'-w-t') even = (-r-w-t') even
  let flipRecon = false;
  if (divA) {
    const t2num = -p.tau[0] * A, t2den = den;
    if (t2num % t2den === 0n) {
      const t2 = t2num / t2den;
      if (((-r - w - t2) % 2n) === 0n) flipRecon = true;
    }
  }
  const bk = p.branch || '?';
  if (!flipStat.has(bk)) flipStat.set(bk, { n: 0, both: 0 });
  const st = flipStat.get(bk);
  st.n++;
  if (flipRecon) st.both++;
}
console.log(`A6 r-flip dichotomy by branch (n points, both-sides-reconstruct count):`);
for (const [bk, st] of [...flipStat.entries()].sort()) console.log(`  ${bk}: n=${st.n} bothSides=${st.both}`);

// A2 span spectrum <= S
const spansLE = new Set();
for (const p of pts) if (p.span <= S) spansLE.add(p.span);
const spanSorted = [...spansLE].sort((x, y) => x < y ? -1 : x > y ? 1 : 0);
console.log(`\nA2 complete span spectrum <= ${S}: ${spanSorted.length} spans`);
const oldSpans = new Set(oldPts.map(p => p.span));
const newSpans = spanSorted.filter(s => !oldSpans.has(s));
console.log(`new spans (not in old census): ${newSpans.length}`);
for (const s of newSpans) {
  const owners = pts.filter(p => p.span === s);
  console.log(`  NEW span=${s} points=${owners.length} branches=${[...new Set(owners.map(p => p.branch || '?'))].join(',')}`);
}
// expected: 16,536,848 on neg(5,4)
console.log(`\nexpected span 16536848 present: ${spansLE.has(16536848n)}`);
// points with span in (3723242, S]
const midPts = pts.filter(p => p.span > 3723242n && p.span <= S);
console.log(`points with 3723242 < span <= S: ${midPts.length}`);
for (const p of midPts) console.log(`  span=${p.span} (d1,d2,r)=(${p.d1},${p.d2},${p.r}) w=${p.w} branch=${p.branch || '?'} inOldBox=${absB(p.w) <= 1000000n && absB(p.r) <= 2000000n}`);

// A5: expected orbit member for span 16536848: neg(5,4) orbit(7,6) m4 = (13853287, 13142382)
{
  const wm = 13853287n, rm = 13142382n;
  const eq = 9n*wm*wm - 10n*rm*rm;
  console.log(`\nA5 expected member check: 9*13853287^2 - 10*13142382^2 = ${eq} (expect 81)`);
  const owners = pts.filter(p => p.span === 16536848n);
  console.log(`census points with span=16536848: ${owners.length}`);
  for (const p of owners) {
    const match = absB(p.w) === wm && absB(p.r) === rm;
    console.log(`  (d1,d2,r)=(${p.d1},${p.d2},${p.r}) w=${p.w} |w|,|r| match expected member: ${match} branch=${p.branch || '?'}`);
  }
  // bonus: in-box new spans beyond S (orbit theory predicts 29021678, 39480499 in-box)
  const beyond = [...new Set(pts.filter(p => p.span > S).map(p => p.span))].sort((x, y) => x < y ? -1 : 1);
  console.log(`in-box spans beyond S (no completeness claim): ${beyond.join(', ')}`);
  for (const s of beyond) {
    const owners2 = pts.filter(p => p.span === s);
    console.log(`  span=${s}: ${owners2.length} pts, branches=${[...new Set(owners2.map(p => p.branch || '?'))].join(',')}`);
  }
}
