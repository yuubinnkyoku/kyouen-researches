'use strict';
// achieve12.js — s=12 (k=7) q0 rank certify, stage 3: achieve re-check (fast lane s11, 0730z)
// Re-verifies the stage-2 rank formula against direct BigInt measurement at rational spots:
//   ep-: rank(t) = 41 + [t > cross(+f12+1)] + [t > cross(+g4+f10)] in {41,42,43}, q0count = 82
//   ep+: rank(t) = 38 (constant), q0count = 2
// Spots: prescan12.js pickSpots verbatim (B<=20, 16 spots/window) + 8 NEW spots/window (21<=B<=60).
// At each spot: full C(30,5)=142,506 subset enumeration (BigInt exact, spotScan verbatim from
// prescan12.js), then:
//   (a) universeMiss === 0 (every achieved box5 value identified in the 435-form universe)
//   (b) achievedForms === stage-1 achievedList (93 forms, window-specific)
//   (c) q0count === stage-1 boxSubsetCount
//   (d) belowForms === stage-2 alwaysBelow ∪ {conditionals with t > cross}  (set equality)
//   (e) rank (= belowDistinct+1) === 41+[t>cross1]+[t>cross2] (ep-) / 38 (ep+) — this also
//       certifies no value collisions among below forms at the spot
//   (f) t>cross decided unambiguously in BigInt: A*10^15 vs {lo15,hi15}*B brackets
// Aggregates: rank monotone non-decreasing in t (ep-), constant (ep+), allOK.
const { model_points, cipow } = require('./model.js');
const fs = require('fs');
const K = 7;

// ---- verbatim from prescan12.js (s12-prescan-0720z kit) ----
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
function universe() {
  const forms = [];
  const n = 15;
  for (let i = 0; i < n; i++) for (let j = i; j < n; j++) {
    for (const [si, sj] of [[1, 1], [1, -1], [-1, 1], [-1, -1]]) {
      if (i === j && si === -sj) continue;
      if (i === j && si === -1 && sj === -1) continue;
      forms.push({ i, j, si, sj });
    }
  }
  return forms;
}
function formName(f, names) {
  const part = (s, idx) => (s > 0 ? '+' : '-') + names[idx];
  let nm = part(f.si, f.i) + part(f.sj, f.j);
  if (f.i === f.j && f.si === f.sj) nm = (f.si > 0 ? '+' : '-') + '2' + names[f.i];
  return nm;
}
function spotScan(A, B, boxq0Form) {
  const pts = model_points(K, A, B);
  const at = atoms(A, B);
  const U = pts.map(p => p[0] - p[1]);
  const V = pts.map(p => p[0] + p[1]);
  const boxq0 = at.vals[boxq0Form.i] * BigInt(boxq0Form.si) + at.vals[boxq0Form.j] * BigInt(boxq0Form.sj);
  const forms = universe();
  const vmap = new Map();
  for (const f of forms) {
    const val = at.vals[f.i] * BigInt(f.si) + at.vals[f.j] * BigInt(f.sj);
    const nm = formName(f, at.names);
    if (!vmap.has(val)) vmap.set(val, []);
    vmap.get(val).push(nm);
  }
  const n = 4 * K + 2;
  const counts = new Map();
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
  let q0count = 0, belowVals = [];
  for (const [val, cnt] of counts) {
    if (val === boxq0) q0count = cnt;
    else if (val < boxq0) belowVals.push([val, cnt]);
  }
  const identify = (val) => {
    const fs2 = vmap.get(val);
    if (!fs2) { universeMiss++; if (missSample.length < 5) missSample.push(val.toString()); return null; }
    return fs2;
  };
  const belowForms = new Map();
  for (const [val, cnt] of belowVals) {
    const fs2 = identify(val);
    if (fs2) for (const nm of fs2) {
      if (!belowForms.has(nm)) belowForms.set(nm, { val: val.toString(), cnt });
    }
  }
  const achievedForms = new Set();
  for (const val of counts.keys()) {
    const fs2 = vmap.get(val);
    if (fs2) for (const nm of fs2) achievedForms.add(nm);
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
// ---- new: extended-B spots (21<=B<=60), same filters, spread-pick 8 ----
function pickSpotsExt(lo, hi, maxSpots, Bmin, Bmax) {
  const spots = [];
  for (let B = Bmin; B <= Bmax; B++) {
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
// ---- t > cross decision in BigInt from the stage-2 1e-15 bracket ----
// cross*10^15 in (lo15, hi15). t = A/B > cross  <=>  A*10^15 > cross*10^15*B.
function tAboveCross(A, B, lo15s, hi15s) {
  const A15 = BigInt(A) * 10n ** 15n;
  const lo15 = BigInt(lo15s), hi15 = BigInt(hi15s);
  const BB = BigInt(B);
  if (A15 >= hi15 * BB) return true;
  if (A15 <= lo15 * BB) return false;
  return null; // ambiguous: spot inside the bracket (should not happen for B<=60)
}

function main() {
  const readIn = (f) => fs.readFileSync(fs.existsSync('outputs/' + f) ? 'outputs/' + f : f, 'utf8');
  const stage1 = JSON.parse(readIn('outputs_certify12_stage1.json'));
  const stage2 = JSON.parse(readIn('outputs_certify_rank12.json'));
  const pi = Math.PI;
  const cot = (x) => 1 / Math.tan(x);
  const W = {
    epminus: { lo: cot(pi / 24), hi: cot(pi / 25), boxq0: { i: 1, j: 13, si: 1, sj: 1 } },
    epplus: { lo: cot(pi / 23), hi: cot(pi / 24), boxq0: { i: 12, j: 13, si: 1, sj: 1 } },
  };
  const out = { generated: new Date().toISOString(), script: 'achieve12.js', k: K, s: 12, windows: {}, allOK: true };
  for (const wname of ['epminus', 'epplus']) {
    const w = W[wname];
    const s1 = stage1.windows[wname];
    const s2 = stage2.windows[wname];
    const achievedRef = new Set(s1.achievedList);
    const q0expected = s1.boxSubsetCount;
    const alwaysSet = new Set(s2.alwaysBelow);
    const conds = s2.conditionals.map(c => ({
      form: c.form,
      lo15: c.crossings15[0][0], hi15: c.crossings15[0][1],
    }));
    const rankBase = s2.rankBase; // 41 (ep-) / 38 (ep+)
    // spots: prescan 16 (B<=20) + 8 new (21<=B<=60)
    const spotsOld = pickSpots(w.lo, w.hi, 16);
    const spotsNew = pickSpotsExt(w.lo, w.hi, 8, 21, 60);
    const spots = [...spotsOld.map(s => ({ A: s[0], B: s[1], kind: 'prescan' })),
                   ...spotsNew.map(s => ({ A: s[0], B: s[1], kind: 'new' }))];
    console.error(wname + ': ' + spotsOld.length + ' prescan spots + ' + spotsNew.length + ' new spots');
    const per = [];
    for (const { A, B, kind } of spots) {
      const t0 = Date.now();
      const r = spotScan(A, B, w.boxq0);
      r.elapsedMs = Date.now() - t0;
      r.kind = kind;
      // (f) crossing decisions
      const above = conds.map(c => tAboveCross(A, B, c.lo15, c.hi15));
      const ambiguous = above.some(x => x === null);
      // predicted below set and rank
      const expectedBelow = new Set(alwaysSet);
      conds.forEach((c, i) => { if (above[i]) expectedBelow.add(c.form); });
      const rankPred = rankBase + above.filter(x => x === true).length;
      // checks
      const chk = {
        universeMiss0: r.universeMiss === 0,
        achievedEq: r.achievedForms.length === achievedRef.size && r.achievedForms.every(f => achievedRef.has(f)),
        q0countEq: r.q0count === q0expected,
        belowEq: r.belowForms.length === expectedBelow.size && r.belowForms.every(f => expectedBelow.has(f)),
        rankEq: r.rank === rankPred,
        crossUnambiguous: !ambiguous,
      };
      const ok = Object.values(chk).every(Boolean);
      if (!ok) out.allOK = false;
      per.push({
        A, B, t: r.t, kind, rank: r.rank, rankPred, q0count: r.q0count,
        belowCount: r.belowForms.length, distinctValues: r.distinctValues,
        universeMiss: r.universeMiss, elapsedMs: r.elapsedMs,
        aboveCross: above, checks: chk, ok,
      });
      console.error('  ' + kind + ' spot ' + A + '/' + B + ' (t=' + r.t.toFixed(9) + '): rank=' + r.rank + ' pred=' + rankPred +
        ' q0=' + r.q0count + ' below=' + r.belowForms.length + ' ok=' + ok + ' (' + r.elapsedMs + 'ms)');
    }
    // monotonicity / constancy
    const ts = per.map(p => p.t);
    let monoOK = true;
    for (let i = 1; i < per.length; i++) if (per[i].t > per[i - 1].t && per[i].rank < per[i - 1].rank) monoOK = false;
    const ranksSeen = [...new Set(per.map(p => p.rank))].sort();
    const rankByT = per.map(p => ({ t: p.t, A: p.A, B: p.B, rank: p.rank, kind: p.kind }));
    if (!monoOK) out.allOK = false;
    out.windows[wname] = {
      tRange: [w.lo, w.hi], boxq0: wname === 'epminus' ? '+g2+g14' : '+f14+g14',
      spots: per.length, prescanSpots: spotsOld.length, newSpots: spotsNew.length,
      conditionals: conds, rankBase, q0expected,
      perSpot: per, ranksSeen, rankMonotone: monoOK, rankByT,
      achievedRefCount: achievedRef.size, alwaysBelowCount: alwaysSet.size,
    };
  }
  console.log(JSON.stringify(out));
}
main();
