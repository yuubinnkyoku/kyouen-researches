'use strict';
// prescan12.js — s=12 (k=7) q0 rank prescan (fast lane s11, 0720z task 8)
// Windows (K2685 QG pin, all even s [PROVED]):
//   ep-: phi in (pi/25, pi/24), t = A/B in (cot(pi/24), cot(pi/25)), box_q0 = +g2+g14
//   ep+: phi in (pi/24, pi/23), t = A/B in (cot(pi/23), cot(pi/24)), box_q0 = +f14+g14 = 2Im(z^14)
// At each rational spot: full C(30,5)=142,506 subset enumeration (BigInt exact),
// classify achieved box5 values vs box_q0, identify values as support<=2 atom-linear
// forms (K2701 corollary universe), aggregate always/conditional/never-below.
const { model_points, cipow } = require('./model.js');
const K = 7;
function atoms(A, B) {
  const N = BigInt(A * A + B * B);
  const names = [], vals = [];
  for (let r = 1; r <= K; r++) {
    const [re, im] = cipow([BigInt(A), BigInt(B)], 2 * r);
    let np = 1n; for (let i = 0; i < K - r; i++) np *= N;
    names.push('f' + (2 * r)); vals.push(np * (im - re));
    names.push('g' + (2 * r)); vals.push(np * (im + re));
  }
  let nk = 1n; for (let i = 0; i < K; i++) nk *= N;
  names.push('1'); vals.push(nk);
  return { names, vals };
}
// universe of support<=2 forms: si*a_i + sj*a_j (i<=j), excluding zero-form
function universe() {
  const forms = [];
  const n = 15;
  for (let i = 0; i < n; i++) for (let j = i; j < n; j++) {
    for (const [si, sj] of [[1, 1], [1, -1], [-1, 1], [-1, -1]]) {
      if (i === j && si === -sj) continue; // zero form
      if (i === j && si === -1 && sj === -1) continue; // -2a_i: keep? include for completeness
      forms.push({ i, j, si, sj });
    }
  }
  return forms;
}
function formName(f, names) {
  const part = (s, idx) => (s > 0 ? '+' : '-') + names[idx];
  let nm = part(f.si, f.i) + part(f.sj, f.j);
  // canonical display: i===j same sign -> +2fX
  if (f.i === f.j && f.si === f.sj) nm = (f.si > 0 ? '+' : '-') + '2' + names[f.i];
  return nm;
}
function spotScan(A, B, boxq0Form) {
  const pts = model_points(K, A, B);
  const at = atoms(A, B);
  const U = pts.map(p => p[0] - p[1]);
  const V = pts.map(p => p[0] + p[1]);
  const boxq0 = at.vals[boxq0Form.i] * BigInt(boxq0Form.si) + at.vals[boxq0Form.j] * BigInt(boxq0Form.sj);
  // universe value map
  const forms = universe();
  const vmap = new Map();
  for (const f of forms) {
    const val = at.vals[f.i] * BigInt(f.si) + at.vals[f.j] * BigInt(f.sj);
    const nm = formName(f, at.names);
    if (!vmap.has(val)) vmap.set(val, []);
    vmap.get(val).push(nm);
  }
  // enumerate C(30,5)
  const n = 4 * K + 2;
  const counts = new Map(); // value -> subset count
  let universeMiss = 0;
  const missSample = [];
  const u = U, v = V;
  for (let a = 0; a < n - 4; a++) {
    const ua0 = u[a], va0 = v[a];
    for (let b = a + 1; b < n - 3; b++) {
      const ub = u[b], vb = v[b];
      let ulo1 = ua0 < ub ? ua0 : ub, uhi1 = ua0 > ub ? ua0 : ub;
      let vlo1 = va0 < vb ? va0 : vb, vhi1 = va0 > vb ? va0 : vb;
      for (let c = b + 1; c < n - 2; c++) {
        const uc = u[c], vc = v[c];
        let ulo = ulo1 < uc ? ulo1 : uc, uhi = uhi1 > uc ? uhi1 : uc;
        let vlo = vlo1 < vc ? vlo1 : vc, vhi = vhi1 > vc ? vhi1 : vc;
        for (let d = c + 1; d < n - 1; d++) {
          const ud = u[d], vd = v[d];
          let ul2 = ulo < ud ? ulo : ud, uh2 = uhi > ud ? uhi : ud;
          let vl2 = vlo < vd ? vlo : vd, vh2 = vhi > vd ? vhi : vd;
          for (let e = d + 1; e < n; e++) {
            const ue = u[e], ve = v[e];
            const ul = ul2 < ue ? ul2 : ue, uh = uh2 > ue ? uh2 : ue;
            const vl = vl2 < ve ? vl2 : ve, vh = vh2 > ve ? vh2 : ve;
            const us = uh - ul, vs = vh - vl;
            const box = us > vs ? us : vs;
            const cnt = counts.get(box) || 0;
            counts.set(box, cnt + 1);
          }
        }
      }
    }
  }
  // classify
  let q0count = 0, belowVals = [], aboveEq = [];
  for (const [val, cnt] of counts) {
    if (val === boxq0) q0count = cnt;
    else if (val < boxq0) belowVals.push([val, cnt]);
    else aboveEq.push(val);
  }
  // identify forms
  const identify = (val) => {
    const fs = vmap.get(val);
    if (!fs) { universeMiss++; if (missSample.length < 5) missSample.push(val.toString()); return null; }
    return fs;
  };
  const belowForms = new Map(); // formName -> {values: [valStr], spots: cnt}
  for (const [val, cnt] of belowVals) {
    const fs = identify(val);
    if (fs) for (const nm of fs) {
      if (!belowForms.has(nm)) belowForms.set(nm, { val: val.toString(), cnt });
    }
  }
  const achievedForms = new Set();
  for (const val of counts.keys()) {
    const fs = vmap.get(val);
    if (fs) for (const nm of fs) achievedForms.add(nm);
    else { universeMiss++; if (missSample.length < 5) missSample.push(val.toString()); }
  }
  return {
    achievedForms: [...achievedForms].sort(),
    A, B, t: (A / B),
    q0count, distinctValues: counts.size,
    belowDistinct: belowVals.length,
    rank: belowVals.length + 1,
    belowForms: [...belowForms.keys()].sort(),
    achievedFormCount: achievedForms.size,
    universeMiss, missSample,
  };
}
function pickSpots(lo, hi, maxSpots) {
  const spots = [];
  for (let B = 1; B <= 20; B++) {
    for (let A = Math.floor(lo * B) + 1; A <= Math.ceil(hi * B) - 1; A++) {
      const t = A / B;
      if (t <= lo + 1e-9 || t >= hi - 1e-9) continue;
      let g = A, h = B; while (h) { const t2 = g % h; g = h; h = t2; }
      if (g !== 1) continue;
      spots.push([A, B]);
    }
  }
  spots.sort((p, q) => p[0] / p[1] - q[0] / q[1]);
  if (spots.length <= maxSpots) return spots;
  const out = [];
  for (let i = 0; i < maxSpots; i++) out.push(spots[Math.round(i * (spots.length - 1) / (maxSpots - 1))]);
  return out;
}
function main() {
  const pi = Math.PI;
  const cot = (x) => 1 / Math.tan(x);
  const W = {
    epminus: { lo: cot(pi / 24), hi: cot(pi / 25), boxq0: { i: 1, j: 13, si: 1, sj: 1 } }, // +g2+g14: g2=idx1, g14=idx13
    epplus: { lo: cot(pi / 23), hi: cot(pi / 24), boxq0: { i: 12, j: 13, si: 1, sj: 1 } }, // +f14+g14: f14=idx12, g14=idx13
  };
  // atom index check: names = [f2,g2,f4,g4,f6,g6,f8,g8,f10,g10,f12,g12,f14,g14,1]
  // g2 = idx 1, f14 = idx 12, g14 = idx 13. OK.
  const out = { generated: new Date().toISOString(), script: 'prescan12.js', k: K, s: 12, windows: {}, allOK: true };
  const nSpots = parseInt(process.env.NSPOTS || '12', 10);
  for (const wname of ['epminus', 'epplus']) {
    const w = W[wname];
    const spots = pickSpots(w.lo, w.hi, nSpots);
    console.error(wname + ' window t in (' + w.lo + ', ' + w.hi + '), spots: ' + JSON.stringify(spots));
    const per = [];
    for (const [A, B] of spots) {
      const t0 = Date.now();
      const r = spotScan(A, B, w.boxq0);
      r.elapsedMs = Date.now() - t0;
      per.push(r);
      console.error('  spot ' + A + '/' + B + ': rank=' + r.rank + ' q0count=' + r.q0count + ' below=' + r.belowDistinct + ' distinct=' + r.distinctValues + ' forms=' + r.achievedFormCount + ' miss=' + r.universeMiss + ' (' + r.elapsedMs + 'ms)');
      if (r.universeMiss > 0 || r.q0count === 0) out.allOK = false;
    }
    // aggregate
    const belowCount = new Map();
    for (const r of per) for (const f of r.belowForms) belowCount.set(f, (belowCount.get(f) || 0) + 1);
    const always = [...belowCount.entries()].filter(([f, c]) => c === per.length).map(([f]) => f).sort();
    const conditional = [...belowCount.entries()].filter(([f, c]) => c < per.length).map(([f, c]) => ({ form: f, belowAt: c, aboveAt: per.length - c })).sort((a, b) => b.belowAt - a.belowAt);
    // achieved-set invariance check + neverBelow aggregation
    const achSets = per.map(r => new Set(r.achievedForms));
    const achInvariant = achSets.every(s => s.size === achSets[0].size && [...s].every(f => achSets[0].has(f)));
    const achUnion = new Set(); for (const s of achSets) for (const f of s) achUnion.add(f);
    const neverBelow = [...achUnion].filter(f => !belowCount.has(f)).sort();
    const q0counts = [...new Set(per.map(r => r.q0count))];
    const ranks = per.map(r => r.t).map((t, i) => ({ t, rank: per[i].rank }));
    out.windows[wname] = {
      tRange: [w.lo, w.hi], boxq0: wname === 'epminus' ? '+g2+g14' : '+f14+g14',
      spots: spots.length, perSpot: per, alwaysBelow: always, conditionalCandidates: conditional,
      neverBelowAchieved: neverBelow, achievedInvariant: achInvariant,
      achievedUnionCount: achUnion.size, q0countValues: q0counts,
      rankByT: ranks,
    };
    if (!achInvariant || q0counts.length !== 1) out.allOK = false;
  }
  console.log(JSON.stringify(out));
}
main();
