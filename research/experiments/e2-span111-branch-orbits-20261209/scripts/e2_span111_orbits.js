// e2_span111_orbits.js: complete orbit analysis of the span-111 branch neg(52,29):
//   450 w^2 - 1508 r^2 = 13122  <=>  225 w^2 - 754 r^2 = 6561
// Automorphs of the form [225,0,-754]: for each (u,v) with u^2 - 169650 v^2 = 1,
//   (w,r) -> (u*w + 754*v*r, 225*v*w + u*r)  preserves 225w^2-754r^2 AND integrality.
// Fundamental unit (CF): u = 836977699, v = 2032062  (eps ~ 8.37e8).
// Census (|w| <= 1e6) found 3 solutions: (99,+-54), (91889,+-50196), (132803,+-72546).
// This script: seed from ALL sign combos, walk +-eps^k, reconstruct points (K1944 master
// equation, BigInt), classify orbits, cross-check the involution companion structure,
// and report all verified points incl. NEW ones beyond the census range.
const DN = 169650n;
function isqrtB(n) {
  if (n < 2n) return n;
  let x = 1n << (BigInt(n.toString().length) / 2n + 1n);
  while (x * x > n) x /= 2n;
  while (x * x <= n) x *= 2n;
  let y = (x + n / x) / 2n;
  while (y < x) { x = y; y = (x + n / x) / 2n; }
  return x;
}
const isSquareB = n => { if (n < 0n) return null; const s = isqrtB(n); return s * s === n ? s : null; };
function fundamentalUnit(D) {
  const a0 = isqrtB(D);
  let m = 0n, d = 1n, a = a0;
  let p2 = 0n, p1 = 1n, q2 = 1n, q1 = 0n;
  for (let i = 0; i < 100000; i++) {
    const p = a * p1 + p2, q = a * q1 + q2;
    p2 = p1; p1 = p; q2 = q1; q1 = q;
    const m2 = d * a - m, d2 = (D - m2 * m2) / d, a2 = (a0 + m2) / d2;
    m = m2; d = d2; a = a2;
    if (d === 1n && p * p - D * q * q === 1n) return [p, q];
  }
  throw new Error('fundamental unit not found');
}
const [U, V] = fundamentalUnit(DN);
console.log(`# fundamental unit of u^2 - 169650 v^2 = 1: u = ${U}, v = ${V}`);
if (U * U - DN * V * V !== 1n) throw new Error('unit check failed');

const Dfun = (a, b, c) => (a * a + 1n) * (2n * c - 3n * b) + (b * b + 4n) * (3n * a - c) + (c * c + 9n) * (b - 2n * a);
function reconstruct(w, r) {
  const pts = [];
  const disc = (r * r - 9n * w * w) * (r * r - w * w + 8n);
  const s = isSquareB(disc);
  if (s === null) return { ok: false, why: 'disc not square' };
  const A = r - 3n * w;
  const tryd2 = (d2) => {
    const d1 = d2 + w;
    if (d1 === d2 && r === 0n) return;
    if (d2 === 2n * d1 && r === 3n * d1) return;
    if (Dfun(d1, d2, r) === 0n) pts.push([d1, d2, r]);
  };
  if (A === 0n) {
    const Bq = 4n * w * r - 3n * w * w - r * r, Cq = 2n * (r * w * w - w * r * r - 3n * w - r);
    if (Bq === 0n) return { ok: false, why: 'linear degenerate' };
    if (Cq % Bq !== 0n) return { ok: false, why: 'linear non-integral' };
    tryd2(-Cq / Bq);
  } else {
    for (const ss of [s, -s]) {
      const num = (r - w) * A + ss;
      if (num % (2n * A) !== 0n) continue;
      tryd2(num / (2n * A));
    }
  }
  if (!pts.length) return { ok: false, why: 'no integral d2 with D=0' };
  return { ok: true, pts, s };
}
const spanOf = (d1, d2, r) => {
  let mx = 0n, mn = 0n;
  for (const v of [d1, d2, r]) { if (v > mx) mx = v; if (v < mn) mn = v; }
  return mx - mn; // BigInt exact
};
const act = (w, r, sgn) => sgn > 0
  ? [U * w + 754n * V * r, 225n * V * w + U * r]
  : [U * w - 754n * V * r, U * r - 225n * V * w];

// --- seeds: all sign combos of the 3 census solutions ---
const bases = [[99n, 54n], [91889n, 50196n], [132803n, 72546n]];
const seeds = [];
for (const [w0, r0] of bases) for (const sw of [1n, -1n]) for (const sr of [1n, -1n]) seeds.push([sw * w0, sr * r0]);

// --- walk each seed +-eps^k ---
const NSTEPS = 6;
const pts = new Map(); // key (w,r) -> {w,r,points:[...],spans:[...]}
let nReconstruct = 0, nFail = 0;
for (const [w0, r0] of seeds) {
  const rec0 = reconstruct(w0, r0);
  if (rec0.ok) { pts.set(`${w0},${r0}`, { w: w0, r: r0, pts: rec0.pts }); nReconstruct++; } else nFail++;
  for (const sgn of [1, -1]) {
    let [w, r] = [w0, r0];
    for (let k = 1; k <= NSTEPS; k++) {
      [w, r] = act(w, r, sgn);
      if (225n * w * w - 754n * r * r !== 6561n) throw new Error(`pell violation at seed ${w0},${r0} step ${sgn * k}`);
      const key = `${w},${r}`;
      if (pts.has(key)) continue;
      const rec = reconstruct(w, r);
      if (rec.ok) { pts.set(key, { w, r, pts: rec.pts }); nReconstruct++; } else nFail++;
    }
  }
}
console.log(`# walked ${seeds.length} seeds x ${2 * NSTEPS + 1} positions: ${nReconstruct} reconstruct OK, ${nFail} fail`);

// --- involution companion cross-check: for each (w,r), the two points must be
//     companions: (d1,d2) -> (r-d2, r-d1) maps one to the other (or self-companion) ---
let companionOK = 0, companionSelf = 0, companionBAD = 0;
for (const e of pts.values()) {
  if (e.pts.length === 2) {
    const [p, q] = e.pts;
    const isComp = (a, b) => (a[0] === q[0] - 0n) ; // placeholder
    // check p -> companion(p) equals q (as unordered pair check both directions)
    const cp = [e.r - p[1], e.r - p[0]]; // companion of p: (r-d2, r-d1)
    if ((cp[0] === q[0] && cp[1] === q[1]) || (cp[0] === p[0] && cp[1] === p[1] && p[0] === q[0] && p[1] === q[1])) { companionOK++; }
    else if (cp[0] === p[0] && cp[1] === p[1]) { companionSelf++; } // p self-companion; q must also be
    else {
      const cq = [e.r - q[1], e.r - q[0]];
      if (cq[0] === q[0] && cq[1] === q[1] && cp[0] === p[0] && cp[1] === p[1]) companionSelf++;
      else companionBAD++;
    }
  } else if (e.pts.length === 1) {
    const p = e.pts[0];
    const cp = [e.r - p[1], e.r - p[0]];
    if (cp[0] === p[0] && cp[1] === p[1]) companionSelf++; else companionBAD++;
  }
}
console.log(`# involution companion cross-check: pairs-consistent=${companionOK} self-companion=${companionSelf} BAD=${companionBAD}`);

// --- orbit classification (solution-space orbits; (w,r) and (-w,-r) are distinct orbits) ---
function orbitId(w, r) {
  let best = [w, r];
  const norm = p => (p[0] < 0n ? -p[0] : p[0]) + (p[1] < 0n ? -p[1] : p[1]);
  for (const sgn of [1, -1]) {
    let cur = [w, r];
    for (let k = 0; k < 100; k++) {
      const nxt = act(cur[0], cur[1], sgn);
      if (norm(nxt) >= norm(cur)) break;
      cur = nxt;
      if (norm(cur) < norm(best)) best = cur;
    }
  }
  return `${best[0]},${best[1]}`;
}
const orbits = new Map();
for (const e of pts.values()) {
  const oid = orbitId(e.w, e.r);
  if (!orbits.has(oid)) orbits.set(oid, []);
  orbits.get(oid).push(e);
}
console.log(`# orbit classification of RECONSTRUCTING solutions: ${orbits.size} solution-space orbits`);
for (const [oid, es] of [...orbits.entries()].sort((a, b) => { const x = a[1][0].w, y = b[1][0].w; return (x < y ? -1 : x > y ? 1 : 0); })) {
  const spans = [];
  for (const e of es) for (const p of e.pts) spans.push(spanOf(p[0], p[1], p[2]));
  spans.sort((a, b) => (a < b ? -1 : a > b ? 1 : 0));
  console.log(`#   orbit rep (${oid}): ${es.length} solutions, spans: ${spans.map(String).join(',')}`);
}
// --- full sorted list of new points (span > 1e6 => beyond census) ---
const all = [];
for (const e of pts.values()) for (const p of e.pts) all.push({ w: e.w, r: e.r, p, sp: spanOf(p[0], p[1], p[2]) });
all.sort((a, b) => (a.sp < b.sp ? -1 : a.sp > b.sp ? 1 : 0));
console.log('# === all verified branch points sorted by span (exact) ===');
for (const e of all) console.log(`#   span=${e.sp} (w,r)=(${e.w},${e.r}) point=(${e.p[0]},${e.p[1]},${e.p[2]})`);
const news = all.filter(e => e.sp > 1000000n);
console.log(`# NEW points beyond census |w|<=1e6 / span<=60000: ${news.length}`);
for (const e of news) console.log(`#   NEW span=${e.sp} (w,r)=(${e.w},${e.r}) point=(${e.p[0]},${e.p[1]},${e.p[2]})`);
