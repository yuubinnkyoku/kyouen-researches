// probe_k1439.js — K1439: unified threshold for u(S)=|H∩ℓ∞| over hyperoval sections
//
// Setting: PG(2,q), q even. Hyperoval H (q+2-arc, every line meets H in 0 or 2 points).
// Chart line ℓ∞ with hinf = |H∩ℓ∞| ∈ {0,2}. S ⊆ H∖ℓ∞ (|S| = t).
// u(S) = #{d ∈ ℓ∞ : d does not lie on any secant line of S}.
// T6: u(S) = hinf for all t ≥ (q+2−hinf)/2 + 1. T7: sharp at t₀ = (q+2−hinf)/2.
//
// Fully deterministic. No randomness. SEED=73003 recorded for convention continuity (unused).

'use strict';
const fs = require('fs');

// ---------- GF(2^h) arithmetic ----------
function makeGF(h, mod) {
  const q = 1 << h;
  const exp = new Array(2 * q), log = new Array(q).fill(-1);
  let x = 1;
  for (let i = 0; i < q - 1; i++) { exp[i] = x; log[x] = i; x <<= 1; if (x & q) x ^= mod; }
  for (let i = q - 1; i < 2 * q; i++) exp[i] = exp[i - (q - 1)];
  const mul = (a, b) => (a === 0 || b === 0) ? 0 : exp[log[a] + log[b]];
  const inv = (a) => { if (a === 0) throw new Error('inv 0'); return exp[(q - 1 - log[a]) % (q - 1)]; };
  const add = (a, b) => a ^ b;
  return { h, q, mul, add, inv, exp, log,
    pow: (a, e) => { // a^e, e >= 0
      if (a === 0) return e === 0 ? 1 : 0;
      let r = 1, base = a, ee = e;
      while (ee > 0) { if (ee & 1) r = mul(r, base); base = mul(base, base); ee >>= 1; }
      return r; } };
}

// ---------- PG(2,q) points / lines ----------
// Point: [x,y,z] normalized so that the first nonzero coordinate is 1.
function normPoint(F, x, y, z) {
  const [a, b, c] = [x, y, z];
  if (a !== 0) { const i = F.inv(a); return [1, F.mul(b, i), F.mul(c, i)]; }
  if (b !== 0) { const i = F.inv(b); return [0, 1, F.mul(c, i)]; }
  if (c !== 0) return [0, 0, 1];
  throw new Error('zero point');
}
function pointKey(p) { return p[0] + ',' + p[1] + ',' + p[2]; }
function allPoints(F) {
  const q = F.q, pts = [], map = new Map();
  for (let x = 0; x < q; x++) for (let y = 0; y < q; y++) for (let z = 0; z < q; z++) {
    if (x === 0 && y === 0 && z === 0) continue;
    const p = normPoint(F, x, y, z), k = pointKey(p);
    if (!map.has(k)) { map.set(k, pts.length); pts.push(p); }
  }
  return { pts, map };
}
// Line through two points: cross product (in char 2, minus == plus).
function lineThrough(F, p1, p2) {
  return [
    F.add(F.mul(p1[1], p2[2]), F.mul(p1[2], p2[1])),
    F.add(F.mul(p1[2], p2[0]), F.mul(p1[0], p2[2])),
    F.add(F.mul(p1[0], p2[1]), F.mul(p1[1], p2[0])),
  ];
}
function linePointIncident(F, l, p) {
  return F.add(F.add(F.mul(l[0], p[0]), F.mul(l[1], p[1])), F.mul(l[2], p[2])) === 0;
}
function lineKey(l) { return l[0] + ',' + l[1] + ',' + l[2]; }
function normLineKey(F, l) {
  const [a, b, c] = l;
  if (a !== 0) { const i = F.inv(a); return '1,' + F.mul(b, i) + ',' + F.mul(c, i); }
  if (b !== 0) { const i = F.inv(b); return '0,1,' + F.mul(c, i); }
  return '0,0,1';
}
function allLines(F, pt) {
  // All lines as normalized triples over point-space? Lines are dual triples; enumerate
  // all nonzero (a,b,c) up to scalar, canonicalize with first-nonzero = 1.
  const q = F.q, lines = [], map = new Map();
  for (let a = 0; a < q; a++) for (let b = 0; b < q; b++) for (let c = 0; c < q; c++) {
    if (a === 0 && b === 0 && c === 0) continue;
    let key;
    if (a !== 0) { const i = F.inv(a); key = '1,' + F.mul(b, i) + ',' + F.mul(c, i); }
    else if (b !== 0) { const i = F.inv(b); key = '0,1,' + F.mul(c, i); }
    else key = '0,0,1';
    if (!map.has(key)) { map.set(key, lines.length); lines.push(key.split(',').map(Number)); }
  }
  return { lines, map };
}

// ---------- hyperovals ----------
function regularHyperoval(F) {
  const q = F.q, H = [];
  for (let t = 0; t < q; t++) H.push(normPoint(F, F.mul(t, t), t, 1));
  H.push([1, 0, 0]); // conic point at infinity
  H.push([0, 1, 0]); // nucleus
  return H;
}
function monomialHyperoval(F, sigma) {
  // {(t^sigma, t, 1)} ∪ {(1,0,0), (0,1,0)}; hyperoval-ness machine-verified by the caller.
  // Valid iff sigma = 2^i with gcd(i, h) = 1 (sigma=4 at h=4 machine-refuted).
  const q = F.q, H = [];
  for (let t = 0; t < q; t++) H.push(normPoint(F, F.pow(t, sigma), t, 1));
  H.push([1, 0, 0]);
  H.push([0, 1, 0]);
  return H;
}
function lunelliSceHyperoval(F) {
  // Lunelli-Sce (PG(2,16) irregular hyperoval), Brown's intensive-course form:
  // L = D(f), f(x) = x^12 + x^10 + eta^11 x^8 + x^6 + eta^2 x^4 + eta^9 x^2,
  // eta primitive with eta^4 = eta + 1 (modulus 0x13). Curve: {(t, f(t), 1)} plus
  // extras (1,0,0),(0,1,0) — the exact D(f) convention machine-resolved among
  // 12 candidate forms (only this one is an 18-point hyperoval; disclosed).
  const q = F.q, eta = 2, H = [];
  const f = (t) => F.pow(t, 12) ^ F.pow(t, 10) ^ F.mul(F.pow(eta, 11), F.pow(t, 8)) ^
    F.pow(t, 6) ^ F.mul(F.pow(eta, 2), F.pow(t, 4)) ^ F.mul(F.pow(eta, 9), F.mul(t, t));
  for (let t = 0; t < q; t++) H.push(normPoint(F, t, f(t), 1));
  H.push([1, 0, 0]);
  H.push([0, 1, 0]);
  return H;
}
// Irregularity certificate: max incidence of a conic with H (regular ⟺ 17).
function conicMaxIncidence(F, pt, H) {
  const quad = (p) => [F.mul(p[0], p[0]), F.mul(p[1], p[1]), F.mul(p[2], p[2]),
    F.mul(p[0], p[1]), F.mul(p[0], p[2]), F.mul(p[1], p[2])];
  const nullspace = (rows) => {
    const m = rows.map(r => r.slice());
    const piv = []; let R = 0;
    for (let c = 0; c < 6 && R < rows.length; c++) {
      let pr = -1;
      for (let r = R; r < rows.length; r++) if (m[r][c] !== 0) { pr = r; break; }
      if (pr < 0) continue;
      [m[R], m[pr]] = [m[pr], m[R]];
      const iv = F.inv(m[R][c]);
      for (let cc = 0; cc < 6; cc++) m[R][cc] = F.mul(m[R][cc], iv);
      for (let r = 0; r < rows.length; r++) if (r !== R && m[r][c] !== 0) {
        const fc = m[r][c];
        for (let cc = 0; cc < 6; cc++) m[r][cc] ^= F.mul(fc, m[R][cc]);
      }
      piv.push(c); R++;
    }
    if (R !== rows.length) return null;
    const free = [0, 1, 2, 3, 4, 5].filter(c => !piv.includes(c));
    if (free.length !== 1) return null;
    const sol = new Array(6).fill(0);
    sol[free[0]] = 1;
    for (let r = R - 1; r >= 0; r--) {
      let s = 0;
      for (let cc = piv[r] + 1; cc < 6; cc++) if (!piv.includes(cc)) s ^= F.mul(m[r][cc], sol[cc]);
      sol[piv[r]] = s;
    }
    return sol;
  };
  const n = H.length;
  let best = 0;
  for (let i0 = 0; i0 < n && best < n - 1; i0++) {
    const rest = []; for (let i = 0; i < n; i++) if (i !== i0) rest.push(i);
    for (let a = 0; a < rest.length - 4 && best < n - 1; a++)
    for (let b = a + 1; b < rest.length - 3 && best < n - 1; b++)
    for (let c = b + 1; c < rest.length - 2 && best < n - 1; c++)
    for (let d = c + 1; d < rest.length - 1 && best < n - 1; d++)
    for (let e = d + 1; e < rest.length && best < n - 1; e++) {
      const five = [rest[a], rest[b], rest[c], rest[d], rest[e]];
      const sol = nullspace(five.map(i => quad(H[i])));
      if (!sol) continue;
      let cnt = 0;
      for (const p of H) {
        const r = quad(p); let v = 0;
        for (let k = 0; k < 6; k++) v ^= F.mul(sol[k], r[k]);
        if (v === 0) cnt++;
      }
      if (cnt > best) best = cnt;
    }
  }
  return best;
}
function verifyHyperoval(F, H, lines) {
  const counts = [];
  for (const l of lines) {
    let c = 0;
    for (const p of H) if (linePointIncident(F, l, p)) c++;
    counts.push(c);
  }
  const bad = counts.filter(c => c !== 0 && c !== 2).length;
  const hDist = {};
  for (const c of counts) hDist[c] = (hDist[c] || 0) + 1;
  return { ok: bad === 0, hDist, nLines: lines.length };
}

// ---------- chart + u(S) machinery ----------
// For a given hyperoval H and chart line ℓ∞ (index into lines), the affine points are
// H∖ℓ∞; directions are the q+1 points of ℓ∞. pairDir[i][j] = index of direction
// (line through affine points i,j meets ℓ∞).
function buildPart(F, pt, H, chartLine, chartKind) {
  const q = F.q;
  const hinfPts = H.filter(p => linePointIncident(F, chartLine, p));
  const hinf = hinfPts.length;
  if (hinf !== 0 && hinf !== 2) throw new Error('bad hinf ' + hinf);
  const dirPts = pt.pts.filter(p => linePointIncident(F, chartLine, p));
  if (dirPts.length !== q + 1) throw new Error('bad #directions');
  const dirIdx = new Map(dirPts.map((p, i) => [pointKey(p), i]));
  const affine = H.filter(p => !linePointIncident(F, chartLine, p));
  const n = affine.length;
  if (n !== q + 2 - hinf) throw new Error('bad n');
  const pairDir = [];
  for (let i = 0; i < n; i++) { pairDir.push(new Array(n).fill(-1)); }
  for (let i = 0; i < n; i++) for (let j = i + 1; j < n; j++) {
    const l = lineThrough(F, affine[i], affine[j]);
    const isect = dirPts.findIndex(d => linePointIncident(F, l, d));
    if (isect < 0) throw new Error('parallel?');
    pairDir[i][j] = pairDir[j][i] = isect;
  }
  return { F, q, hinf, hinfPts, dirPts, affine, n, pairDir, chartLine, chartKind };
}

function uOf(part, mask) {
  // covered directions via secants of S (bitmask over affine indices)
  const bits = [];
  for (let i = 0; i < part.n; i++) if (mask & (1 << i)) bits.push(i);
  const covered = new Set();
  const { pairDir } = part;
  for (let a = 0; a < bits.length; a++) for (let b = a + 1; b < bits.length; b++) {
    covered.add(pairDir[bits[a]][bits[b]]);
  }
  return part.q + 1 - covered.size;
}

// Exhaustive sweep over ALL nonempty subsets of the affine H-points.
function sweep(part) {
  const { n, q, hinf } = part;
  const hist = {};      // t -> {u -> count}
  const viol = {};      // t -> count of u > hinf
  const maxu = {};      // t -> max u
  let firstViolAtT0 = -1; // mask of first subset with u > hinf at t0 (witness)
  const t0 = (q + 2 - hinf) / 2;         // sharpness construction size
  const thr = t0 + 1;                    // T6 threshold
  for (let mask = 1; mask < (1 << n); mask++) {
    const t = popcount(mask), u = uOf(part, mask);
    const h = (hist[t] = hist[t] || {});
    h[u] = (h[u] || 0) + 1;
    maxu[t] = Math.max(maxu[t] || -1, u);
    if (u > hinf) { viol[t] = (viol[t] || 0) + 1; }
    if (t === t0 && u > hinf && firstViolAtT0 < 0) firstViolAtT0 = mask;
  }
  // T6 check: every subset with t >= thr has u == hinf.
  let t6ok = true, t6bad = 0, t6total = 0;
  for (const t of Object.keys(hist).map(Number).filter(t => t >= thr)) {
    for (const u of Object.keys(hist[t]).map(Number)) {
      t6total += hist[t][u];
      if (u !== hinf) { t6ok = false; t6bad += hist[t][u]; }
    }
  }
  return { hist, viol, maxu, t0, thr, t6ok, t6bad, t6total, firstViolAtT0 };
}

function popcount(m) { let c = 0; while (m) { m &= m - 1; c++; } return c; }

// ---------- T7 / T5 deterministic witness ----------
function sharpnessWitness(part) {
  const { F, q, hinf, dirPts, affine, pairDir } = part;
  // pick d* = first direction point not in H∩ℓ∞
  const hinfKeys = new Set(part.hinfPts.map(pointKey));
  let dStar = null;
  for (const d of dirPts) if (!hinfKeys.has(pointKey(d))) { dStar = d; break; }
  if (!dStar) throw new Error('no d*');
  // affine secants of H in direction d*: lines through d* meeting >=2 affine H points
  const lines = [];
  for (let i = 0; i < affine.length; i++) {
    const l = lineThrough(F, dStar, affine[i]);
    lines.push(l);
  }
  // group affine H-points by the line through d*
  // group affine H-points by the line through d* (normalized keys: raw triples are
  // only defined up to scalar)
  const lineKeyOf = affine.map(p => normLineKey(F, lineThrough(F, dStar, p)));
  const groups = new Map();
  affine.forEach((p, i) => {
    const k = lineKeyOf[i];
    if (!groups.has(k)) groups.set(k, []);
    groups.get(k).push(i);
  });
  const secants = [...groups.values()].filter(g => g.length === 2); // affine H pairs through d*
  const nonsecant = [...groups.values()].filter(g => g.length !== 1);
  // every affine H point is on a secant through d* (2 per secant)
  const covered = secants.reduce((a, g) => a + g.length, 0);
  const witnessIdx = secants.map(g => Math.min(g[0], g[1]));
  const mask = witnessIdx.reduce((a, i) => a | (1 << i), 0);
  const u = uOf(part, mask);
  return { dStar, nSecantLines: secants.length, nNonsecantGroupsErr: nonsecant.length,
    coveredAffine: covered, mask, size: witnessIdx.length, u, wantU: hinf + 1, ok: u >= hinf + 1,
    witnessPoints: witnessIdx.map(i => affine[i].join(',')) };
}

// ---------- run ----------
function runPart(F, pt, lines, H, hname, chartLine, chartKind, tag) {
  const v = verifyHyperoval(F, H, lines.lines);
  if (!v.ok) throw new Error('not a hyperoval: ' + tag);
  const part = buildPart(F, pt, H, chartLine, chartKind);
  const res = sweep(part);
  const wit = sharpnessWitness(part);
  const cmi = conicMaxIncidence(F, pt, H);
  return {
    tag, hyperoval: hname, chart: chartKind, q: F.q, hinf: part.hinf,
    nAffine: part.n, hyperovalCheck: { ok: v.ok, hDist: v.hDist, nLines: v.nLines },
    conicMaxIncidence: cmi, regular: cmi >= H.length - 1,
    affinePoints: part.affine.map(p => p.join(',')),
    chartLine: chartLine.join(','),
    t0: res.t0, threshold: res.thr,
    t6Check: { ok: res.t6ok, bad: res.t6bad, total: res.t6total },
    sharpness: { ok: res.viol[res.t0] > 0, violCountAtT0: res.viol[res.t0] || 0, firstViolMask: res.firstViolAtT0 },
    witness: wit,
    histBySize: res.hist, violBySize: res.viol, maxUBySize: res.maxu,
  };
}

function main() {
  const out = { meta: { title: 'K1439 probe: unified threshold u(S)=hinf, hinf=2 improvement, sharpness', date: '2026-11-29', deterministic: true, SEED: 73003, seedUsed: false }, parts: [] };

  // q = 8, regular hyperoval only (all hyperovals of PG(2,8) are regular).
  {
    const F = makeGF(3, 0xB);
    const pt = allPoints(F);
    const lines = allLines(F, pt);
    const H = regularHyperoval(F);
    const secantChart = [0, 0, 1]; // z = 0, meets H in {(1,0,0),(0,1,0)}
    out.parts.push(runPart(F, pt, lines, H, 'regular', secantChart, 'secant(hinf=2)', 'q8-regular-secant'));
    // external line: first line with 0 H-points in enumeration order
    let ext = null;
    for (const l of lines.lines) {
      let c = 0; for (const p of H) if (linePointIncident(F, l, p)) c++;
      if (c === 0) { ext = l; break; }
    }
    if (!ext) throw new Error('no external line q8');
    out.parts.push(runPart(F, pt, lines, H, 'regular', ext, 'external(hinf=0)', 'q8-regular-external'));
    // chartLine for external needs to be a line array (it is).
  }

  // q = 16: regular + monomial sigma=8 hyperovals, both charts.
  {
    const F = makeGF(4, 0x13);
    const pt = allPoints(F);
    const lines = allLines(F, pt);
    const Hr = regularHyperoval(F);
    out.parts.push(runPart(F, pt, lines, Hr, 'regular', [0, 0, 1], 'secant(hinf=2)', 'q16-regular-secant'));
    let ext = null;
    for (const l of lines.lines) {
      let c = 0; for (const p of Hr) if (linePointIncident(F, l, p)) c++;
      if (c === 0) { ext = l; break; }
    }
    if (!ext) throw new Error('no external line q16r');
    out.parts.push(runPart(F, pt, lines, Hr, 'regular', ext, 'external(hinf=0)', 'q16-regular-external'));

    const Hm = monomialHyperoval(F, 8); // sigma = 2^3, gcd(3,4)=1
    out.parts.push(runPart(F, pt, lines, Hm, 'monomial(sigma=8)', [0, 0, 1], 'secant(hinf=2)', 'q16-monomial8-secant'));
    let ext2 = null;
    for (const l of lines.lines) {
      let c = 0; for (const p of Hm) if (linePointIncident(F, l, p)) c++;
      if (c === 0) { ext2 = l; break; }
    }
    if (!ext2) throw new Error('no external line q16m');
    out.parts.push(runPart(F, pt, lines, Hm, 'monomial(sigma=8)', ext2, 'external(hinf=0)', 'q16-monomial8-external'));

    // Lunelli-Sce: the unique irregular hyperoval class of PG(2,16) — genuinely
    // non-regular (max conic incidence 8 < 17).
    const Hls = lunelliSceHyperoval(F);
    out.parts.push(runPart(F, pt, lines, Hls, 'Lunelli-Sce(irregular)', [0, 0, 1], 'secant(hinf=2)', 'q16-lunellisce-secant'));
    let ext3 = null;
    for (const l of lines.lines) {
      let c = 0; for (const p of Hls) if (linePointIncident(F, l, p)) c++;
      if (c === 0) { ext3 = l; break; }
    }
    if (!ext3) throw new Error('no external line q16ls');
    out.parts.push(runPart(F, pt, lines, Hls, 'Lunelli-Sce(irregular)', ext3, 'external(hinf=0)', 'q16-lunellisce-external'));
  }

  // summary table
  out.summary = out.parts.map(p => ({
    tag: p.tag, q: p.q, hinf: p.hinf, nAffine: p.nAffine, t0: p.t0, threshold: p.threshold,
    t6ok: p.t6Check.ok, t6bad: p.t6Check.bad, t6total: p.t6Check.total,
    sharpAtT0: p.sharpness.violCountAtT0, witnessU: p.witness.u, witnessOK: p.witness.ok,
    maxU: p.maxUBySize,
  }));

  fs.mkdirSync('out', { recursive: true });
  fs.writeFileSync('out/probe_k1439.json', JSON.stringify(out, null, 1) + '\n');
  console.log('PROBE K1439 DONE');
  for (const s of out.summary) {
    console.log(JSON.stringify(s));
  }
}

main();
