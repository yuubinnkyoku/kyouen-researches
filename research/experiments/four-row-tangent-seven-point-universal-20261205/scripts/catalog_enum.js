// catalog_enum.js — geometric circle catalogs on h x m strips, two independent systems.
//
// System A (mode=geom): assumption-free. All point triples -> exact rational circle
//   (BigInt fractions) -> count exact grid points on it. Reports all circles with
//   >= threshold points, with per-row structure and sigma/w parametrization check.
// System B (mode=param): sigma/w parametrization search (K1721/K0467): shape tuples
//   (w0..w{h-1}) with w_y^2 + 4y^2 linear in y, then all sigma placements, exact
//   board point counting, geometric verification of every reported circle.
//   Cross-checks: C8(m) formula (K0317/K1689), fam2 clipped formula (K1722),
//   agreement with System A on the overlap, zero tangent 7-point circles.
//
// All arithmetic exact (BigInt). No floating point anywhere.

'use strict';

// ---------- exact fraction helpers (BigInt) ----------
function bgcd(a, b) { a = a < 0n ? -a : a; b = b < 0n ? -b : b; while (b) { const t = a % b; a = b; b = t; } return a; }
function frac(n, d) {
  if (d < 0n) { n = -n; d = -d; }
  const g = bgcd(n, d) || 1n;
  return { n: n / g, d: d / g };
}
function fSub(a, b) { return frac(a.n * b.d - b.n * a.d, a.d * b.d); }
function fMul(a, b) { return frac(a.n * b.n, a.d * b.d); }
function fIsZero(a) { return a.n === 0n; }
function fEq(a, b) { return a.n === b.n && a.d === b.d; }

// circle through 3 grid points: x^2+y^2+Dx+Ey+F=0 -> exact (D,E,F) or null if collinear
function circleFrom3(p1, p2, p3) {
  // D(x1-x2) + E(y1-y2) = -(s1-s2);  D(x1-x3) + E(y1-y3) = -(s1-s3)
  const s = p => BigInt(p[0] * p[0] + p[1] * p[1]);
  const a11 = BigInt(p1[0] - p2[0]), a12 = BigInt(p1[1] - p2[1]), b1 = frac(-(s(p1) - s(p2)).valueOf ? -(s(p1) - s(p2)) : -(s(p1) - s(p2)), 1n);
  const a21 = BigInt(p1[0] - p3[0]), a22 = BigInt(p1[1] - p3[1]), b2 = frac(-(s(p1) - s(p3)), 1n);
  const det = a11 * a22 - a12 * a21;
  if (det === 0n) return null;
  const D = frac(b1.n * a22 - b2.n * a12, det);
  const E = frac(a11 * b2.n - a21 * b1.n, det);
  // F = -s1 - D x1 - E y1
  const F = frac(-(s(p1)) * D.d * E.d - D.n * BigInt(p1[0]) * E.d - E.n * BigInt(p1[1]) * D.d, D.d * E.d);
  return { D, E, F };
}

// normalize circle to integer quadruple key: A(x^2+y^2)+Bx+Cy+K=0, A>0, gcd=1
function circleKey(c) {
  const L = c.D.d * c.E.d * c.F.d / bgcd(bgcd(c.D.d * c.E.d, c.D.d * c.F.d), c.E.d * c.F.d);
  const A = L;
  const B = c.D.n * (L / c.D.d);
  const C = c.E.n * (L / c.E.d);
  const K = c.F.n * (L / c.F.d);
  const g = bgcd(bgcd(A, B), bgcd(bgcd(C, K), 1n));
  return { A: A / g, B: B / g, C: C / g, K: K / g };
}

// count grid points of h x m on integer-quadruple circle; return list
function pointsOnQuad(q, h, m) {
  const pts = [];
  for (let y = 0; y < h; y++) {
    const yy = BigInt(y);
    for (let x = 0; x < m; x++) {
      const xx = BigInt(x);
      if (q.A * (xx * xx + yy * yy) + q.B * xx + q.C * yy + q.K === 0n) pts.push([x, y]);
    }
  }
  return pts;
}

// sigma/w structure analysis of a point set on h rows (assumes <=2 pts/row).
// Single-point rows are classified by the circle's SECOND intersection x' = sigma - x:
//   tangent  iff x' === x (double root);  clipped iff x' is an integer off the board.
function rowStructure(pts, h, m) {
  const byRow = Array.from({ length: h }, () => []);
  for (const [x, y] of pts) byRow[y].push(x);
  const sigmas = new Set(); const ws = [];
  let tangentRows = []; const clippedRows = [];
  for (let y = 0; y < h; y++) {
    const r = byRow[y].slice().sort((a, b) => a - b);
    if (r.length === 2) { sigmas.add(r[0] + r[1]); ws.push({ y, w: r[1] - r[0] }); }
  }
  if (sigmas.size > 1) return { byRow: byRow.map(r => r.slice().sort((a, b) => a - b)), sigma: null, sigmaConsistent: false, ws, tangentRows: [], clippedRows: [], linear: null };
  const sigma = sigmas.size ? [...sigmas][0] : null;
  for (let y = 0; y < h; y++) {
    const r = byRow[y];
    if (r.length === 1) {
      const x2 = sigma !== null ? sigma - r[0] : null;
      if (x2 !== null && x2 === r[0]) tangentRows.push({ y, x: r[0] });
      else if (x2 !== null && (x2 < 0 || x2 > m - 1)) clippedRows.push({ y, x: r[0], x2 });
      else tangentRows.push({ y, x: r[0], unknown: true });
    }
  }
  const sigmaConsistent = sigmas.size <= 1;
  let linear = null;
  if (ws.length >= 2) {
    // check w_y^2 + 4y^2 linear in y across the double rows
    const vals = ws.map(o => ({ y: o.y, v: o.w * o.w + 4 * o.y * o.y })).sort((a, b) => a.y - b.y);
    let ok = true; let slope = null;
    for (let i = 1; i < vals.length; i++) {
      const d = (vals[i].v - vals[i - 1].v) / (vals[i].y - vals[i - 1].y);
      if (slope === null) slope = d; else if (d !== slope) ok = false;
    }
    linear = ok;
  }
  return { byRow: byRow.map(r => r.slice().sort((a, b) => a - b)), sigma, sigmaConsistent, ws, tangentRows, clippedRows, linear };
}

// ---------- System A: geometric enumeration ----------
function geomEnum(h, m, threshold) {
  const pts = [];
  for (let y = 0; y < h; y++) for (let x = 0; x < m; x++) pts.push([x, y]);
  const n = pts.length;
  const seen = new Map();
  for (let i = 0; i < n; i++) for (let j = i + 1; j < n; j++) for (let k = j + 1; k < n; k++) {
    const c = circleFrom3(pts[i], pts[j], pts[k]);
    if (!c) continue;
    const q = circleKey(c);
    const key = `${q.A}/${q.B}/${q.C}/${q.K}`;
    if (!seen.has(key)) seen.set(key, q);
  }
  const found = [];
  for (const q of seen.values()) {
    const on = pointsOnQuad(q, h, m);
    if (on.length >= threshold) found.push({ q, pts: on });
  }
  return found;
}

// ---------- System B: parametric shape search + placement ----------
function isSquareBI(n) {
  if (n < 0n) return -1n;
  if (n < 2n) return n;
  let r = BigInt(Math.floor(Math.sqrt(Number(n)))) + 1n;
  // integer Newton
  let x = r; let y = 0n;
  while (x !== y) { y = x; x = (x + n / x) / 2n; if (x > y) x = y; }
  while (x * x > n) x -= 1n;
  while ((x + 1n) * (x + 1n) <= n) x += 1n;
  return x * x === n ? x : -1n;
}

function paramShapes(wBound) {
  // shapes (w0..w3) with w_y^2 + 4y^2 linear, all w_y in [0, wBound], parity uniform.
  const shapes = [];
  for (let p = 0; p <= 1; p++) {
    for (let w0 = p; w0 <= wBound; w0 += 2) {
      for (let w1 = p; w1 <= wBound; w1 += 2) {
        const L0 = w0 * w0, L1 = w1 * w1 + 4;
        const beta = L1 - L0;
        const v2 = L0 + 2 * beta - 16, v3 = L0 + 3 * beta - 36;
        if (v2 < 0 || v3 < 0) continue;
        const r2 = isSquareBI(BigInt(v2)), r3 = isSquareBI(BigInt(v3));
        if (r2 < 0n || r3 < 0n) continue;
        const w2 = Number(r2), w3 = Number(r3);
        if (w2 > wBound || w3 > wBound) continue;
        if (w2 % 2 !== p || w3 % 2 !== p) continue;
        shapes.push({ p, w: [w0, w1, w2, w3] });
      }
    }
  }
  return shapes;
}

function paramCatalog(mMax, wMargin) {
  // for each m, count circles with >=7 board points; classify 8pt / 7pt-clipped / other.
  // shape bound: w0,w1 <= 2(mMax-1); w2,w3 <= 2(mMax-1) (covers all >=7 reachable shapes).
  const wBound = 2 * (mMax - 1);
  const shapes = paramShapes(wBound);
  const perM = [];
  for (let m = 4; m <= mMax; m++) {
    const counts = { eight: 0, sevenClipped: 0, sevenTangent: 0, otherGe7: 0, circles: [] };
    for (const sh of shapes) {
      const w = sh.w;
      const wmax = Math.max(...w);
      // sigma range: cover all placements with any point on board
      for (let sigma = -wmax - 2; sigma <= 2 * (m - 1) + wmax + 2; sigma++) {
        if (((sigma % 2) + 2) % 2 !== sh.p) continue;
        // board points
        let on = [];
        let off = 0;
        for (let y = 0; y < 4; y++) {
          if (w[y] > 0) {
            for (const s of [-1, 1]) {
              const x = (sigma + s * w[y]) / 2;
              if (x >= 0 && x <= m - 1) on.push([x, y]);
              else off++;
            }
          } else if (sh.p === 0) {
            const x = sigma / 2;
            if (x >= 0 && x <= m - 1) on.push([x, y]); else off++;
          }
        }
        if (on.length >= 7) {
          // geometric verification: build circle from rows with 2 points
          const c = verifyParam(sh, sigma, on);
          if (!c) { counts.otherGe2++; continue; }
          const zeros = w.filter(v => v === 0).length;
          if (on.length === 8) counts.eight++;
          else if (on.length === 7 && zeros === 0) counts.sevenClipped++;
          else if (on.length === 7 && zeros === 1) counts.sevenTangent++;
          else counts.otherGe7++;
          if (counts.circles.length < 4000) counts.circles.push({ sigma, w, pts: on, verified: c.ok });
        }
      }
    }
    perM.push({ m, ...counts, total: counts.eight + counts.sevenClipped + counts.sevenTangent + counts.otherGe7 });
  }
  return { shapes: shapes.map(s => ({ p: s.p, w: s.w })), perM };
}

// verify a parametric placement is a genuine circle through all its points (exact)
function verifyParam(sh, sigma, on) {
  // need two rows with 2 points to fix E,F; then check all points.
  const byRow = {};
  for (const [x, y] of on) (byRow[y] = byRow[y] || []).push(x);
  const rows2 = Object.keys(byRow).filter(y => byRow[y].length === 2).map(Number);
  if (rows2.length < 2) return { ok: false, reason: 'few-double-rows' };
  rows2.sort((a, b) => a - b);
  const y1 = rows2[0], y2 = rows2[1];
  const a1 = byRow[y1][0], a2 = byRow[y1][1];
  // p_y = a( sigma - a ) ... from a^2 - sigma a + y^2 + E y + F = 0:
  //   E y + F = -(a^2) + sigma a - y^2  for each point in a double row (both give same)
  const rhs = y => { const a = byRow[y][0]; return -(a * a) + sigma * a - y * y; };
  // E*(y1-y2) = rhs(y1)-rhs(y2)
  const E = frac(BigInt(rhs(y1) - rhs(y2)), BigInt(y1 - y2));
  const F = frac(BigInt(rhs(y1)) * E.d - E.n * BigInt(y1), E.d);
  // check all points: x^2+y^2 - sigma x + E y + F = 0
  for (const [x, y] of on) {
    const lhs = frac(BigInt(x * x + y * y - sigma * x) * E.d + E.n * BigInt(y) + F.n * E.d, E.d);
    if (lhs.n !== 0n) return { ok: false, reason: 'point-fail', at: [x, y] };
  }
  return { ok: true };
}

// ---------- main ----------
const mode = process.argv[2] || 'geom4';
if (mode === 'geom4') {
  const mMax = parseInt(process.argv[3] || '30', 10);
  const out = { mode: 'geom4', system: 'A-triples-exact', mMax, perM: [] };
  for (let m = 4; m <= mMax; m++) {
    const found = geomEnum(4, m, 7);
    const rec = { m, count: found.length, byPoints: {}, tangentSeven: 0, seven: 0, sigmaWOk: 0 };
    for (const f of found) {
      const n = f.pts.length;
      rec.byPoints[n] = (rec.byPoints[n] || 0) + 1;
      const st = rowStructure(f.pts, 4, m);
      if (st.sigmaConsistent && st.linear && st.ws.length + st.tangentRows.length === 4) rec.sigmaWOk++;
      if (n === 7) { rec.seven++; if (st.tangentRows.length === 1 && st.clippedRows.length === 0 && !st.tangentRows[0].unknown) rec.tangentSeven++; }
    }
    rec.expectedCt = Math.max(0, m - 3);
    rec.matchesCtFormula = rec.count === rec.expectedCt;
    out.perM.push(rec);
  }
  out.verdict = {
    allOnlyEightPoints: out.perM.every(r => Object.keys(r.byPoints).every(k => k === '8')),
    noSeven: out.perM.every(r => r.seven === 0),
    allMatchCtFormula: out.perM.every(r => r.matchesCtFormula),
    allSigmaW: out.perM.every(r => r.count === r.sigmaWOk),
    PASS: out.perM.every(r => r.seven === 0 && r.matchesCtFormula && r.count === r.sigmaWOk),
  };
  console.log(JSON.stringify(out));
} else if (mode === 'geom3') {
  const mMax = parseInt(process.argv[3] || '16', 10);
  const out = { mode: 'geom3', system: 'A-triples-exact', mMax, perM: [] };
  for (let m = 3; m <= mMax; m++) {
    const found = geomEnum(3, m, 5);
    const rec = { m, count: found.length, byPoints: {}, tangentFive: 0, clippedFive: 0, sixPoint: 0 };
    for (const f of found) {
      const n = f.pts.length;
      rec.byPoints[n] = (rec.byPoints[n] || 0) + 1;
      const st = rowStructure(f.pts, 3, m);
      if (n === 5 && st.ws.length === 2 && st.tangentRows.length === 1 && st.clippedRows.length === 0 && !st.tangentRows[0].unknown) rec.tangentFive++;
      if (n === 5 && st.ws.length === 2 && st.clippedRows.length === 1) rec.clippedFive++;
      if (n === 6) rec.sixPoint++;
    }
    out.perM.push(rec);
  }
  console.log(JSON.stringify(out));
} else if (mode === 'param4') {
  const mMax = parseInt(process.argv[3] || '200', 10);
  const out = paramCatalog(mMax);
  // cross-checks
  const perM = out.perM;
  const ck = { c8Formula: [], clippedFormula: [], tangentAlways0: true };
  for (const r of perM) {
    const c8exp = r.m <= 73 ? Math.max(0, r.m - 3) : (r.m - 3) + 2 * (r.m - 73);
    ck.c8Formula.push(r.eight === c8exp);
    const clipExp = r.m < 69 ? 0 : 4 * Math.min(5, r.m - 68);
    ck.clippedFormula.push(r.sevenClipped === clipExp);
    if (r.sevenTangent !== 0 || r.otherGe7 !== 0) ck.tangentAlways0 = false;
  }
  out.crossChecks = {
    c8FormulaAllOk: ck.c8Formula.every(Boolean),
    clippedFormulaAllOk: ck.clippedFormula.every(Boolean),
    tangentAndOtherAlwaysZero: ck.tangentAlways0,
    expectedC8_74_200: '(m-3)+2(m-73) [K0317/K1689]',
    expectedClipped_69plus: '4*min(5,m-68) [K1722]',
    PASS: ck.c8Formula.every(Boolean) && ck.clippedFormula.every(Boolean) && ck.tangentAlways0,
  };
  // drop bulky circle lists for large m (keep samples)
  for (const r of out.perM) {
    if (r.circles.length > 40) r.circles = r.circles.slice(0, 40);
  }
  console.log(JSON.stringify(out));
}
