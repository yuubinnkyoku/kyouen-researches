#!/usr/bin/env node
'use strict';
// inv1.js — 7-pair window involution mechanism experiment (K2728 FAMDEBUT atlas follow-up).
//
// Answers K2728 open question 1: the algebraic relation between the 7 ep--only /
// ep+-only achieved-form pairs. Mechanism found: THETA0 SUBSTITUTION.
//
// Parts:
//  A: full achievement enumeration at both window midSpots with subset recording
//     (k list via INV_KS env, default 10,12); successor map = for each ep--only
//     form, which forms its own achieving 5-subsets hit at the ep+ spot (and
//     vice versa). All successor links preserve the theta0 value class.
//  B: 49-combination trig crossing matrix between ep--only and ep+-only forms
//     over the full window region, from the published famdebut achieve.json.
//  B2: successor-link theta0 checks (k-universal patterns S1..S9 + K2728
//     presentation pairs K4..K7), k=8..30: meet-at-theta0 and crossing s*.
//  C: signed-atom crossing lemma check, k=8..30: every crossing of two signed
//     atom trig curves inside the window region (pi/(4k-3), pi/(4k-5)) lies at
//     theta0 = pi/(4k-4). Count formula 4*floor((k-2)/2)+14 verified.
//
// Windows (K2685 QG): ep- theta in (pi/(4k-3), pi/(4k-4)), ep+ in
// (pi/(4k-4), pi/(4k-5)); shared boundary theta0 = pi/(4k-4).
// Atoms (trig-normalized, common N^k*sqrt(2) factored out):
//   f_{2r} = sin(2r*theta - pi/4), g_{2r} = sin(2r*theta + pi/4), '1' = 1/sqrt(2).
const fs = require('fs');
const path = require('path');
const { model_points, box5 } = require('./model.js');
const PI = Math.PI;

// ---- helpers (verbatim from famatlas.js where applicable) ----
function cipow(z, n) { let x = 1n, y = 0n; for (let i = 0; i < n; i++) { const nx = x * z[0] - y * z[1], ny = x * z[1] + y * z[0]; x = nx; y = ny; } return [x, y]; }
function atomNames(K) { const ns = []; for (let r = 1; r <= K; r++) { ns.push('f' + (2 * r), 'g' + (2 * r)); } ns.push('1'); return ns; }
function atoms(K, A, B) {
  const N = BigInt(A * A + B * B); const z = [BigInt(A), BigInt(B)]; const vals = [];
  for (let r = 1; r <= K; r++) { const w = cipow(z, 2 * r); let nk = 1n; for (let i = 0; i < K - r; i++) nk *= N; vals.push(nk * (w[1] - w[0])); vals.push(nk * (w[1] + w[0])); }
  let nk = 1n; for (let i = 0; i < K; i++) nk *= N; vals.push(nk); return vals;
}
function universeForms(NATOM) {
  const forms = [];
  for (let i = 0; i < NATOM; i++) for (const si of [1, -1]) { forms.push({ i, j: -1, si, sj: 0, coef: 1 }); forms.push({ i, j: -1, si: 2 * si, sj: 0, coef: 2 }); }
  for (let i = 0; i < NATOM; i++) for (let j = i + 1; j < NATOM; j++) for (const si of [1, -1]) for (const sj of [1, -1]) forms.push({ i, j, si, sj, coef: 1 });
  return forms;
}
function formName(f, names) { const sgn = v => v < 0 ? '-' : '+'; if (f.j < 0) { const c = f.coef === 2 ? '2' : ''; return (f.si < 0 ? '-' : '+') + c + names[f.i]; } return sgn(f.si) + names[f.i] + sgn(f.sj) + names[f.j]; }
function formValue(f, vals) { let val = vals[f.i] * BigInt(f.si); if (f.j >= 0) val += vals[f.j] * BigInt(f.sj); return val; }
function pickSpots(lo, hi, maxSpots) {
  const out = [];
  for (let B = 1; B <= 20; B++) {
    const alo = Math.floor(lo * B), ahi = Math.ceil(hi * B);
    for (let A = alo + 1; A < ahi; A++) {
      const t = A / B; if (t <= lo + 1e-9 || t >= hi - 1e-9) continue;
      let g = A, h = B; while (h) { const r = g % h; g = h; h = r; }
      if (g !== 1) continue; out.push([A, B]);
    }
  }
  out.sort((a, b) => a[0] / a[1] - b[0] / b[1]); return out.slice(0, maxSpots);
}
const cot = x => 1 / Math.tan(x);
function windowsFor(k) {
  return {
    'ep-': { lo: cot(PI / (4 * k - 4)), hi: cot(PI / (4 * k - 3)), pin: { i: 1, j: 2 * k - 1, si: 1, sj: 1 } },
    'ep+': { lo: cot(PI / (4 * k - 5)), hi: cot(PI / (4 * k - 4)), pin: { i: 2 * k - 2, j: 2 * k - 1, si: 1, sj: 1 } },
  };
}
function midSpot(k, wn) { const w = windowsFor(k)[wn]; const spots = pickSpots(w.lo, w.hi, 999); return spots[(spots.length - 1) >> 1]; }
function atomTrig(K, idx, theta) { if (idx === 2 * K) return Math.SQRT1_2; const r = (idx >> 1) + 1; const a = 2 * r; return (idx & 1) === 0 ? Math.sin(a * theta - PI / 4) : Math.sin(a * theta + PI / 4); }
function formTrig(f, K, theta) { return f.si * atomTrig(K, f.i, theta) + (f.j >= 0 ? f.sj * atomTrig(K, f.j, theta) : 0); }

// ---- achievement enumeration with subset recording ----
function achieveSubsets(K, A, B, cap) {
  const pts = model_points(K, A, B); const NP = pts.length;
  const names = atomNames(K); const forms = universeForms(2 * K + 1); const vals = atoms(K, A, B);
  const vmap = new Map();
  for (const f of forms) { const nm = formName(f, names); const v = formValue(f, vals); const arr = vmap.get(v); if (arr) arr.push(nm); else vmap.set(v, [nm]); }
  const subMap = new Map();
  const U = new Array(5), V = new Array(5); const idx = [0, 0, 0, 0, 0];
  const record = (val) => { let arr = subMap.get(val); if (!arr) { arr = []; subMap.set(val, arr); } if (arr.length < cap) arr.push(idx.slice()); };
  for (idx[0] = 0; idx[0] < NP - 4; idx[0]++) {
    U[0] = pts[idx[0]][0] - pts[idx[0]][1]; V[0] = pts[idx[0]][0] + pts[idx[0]][1];
    let ulo0 = U[0], uhi0 = U[0], vlo0 = V[0], vhi0 = V[0];
    for (idx[1] = idx[0] + 1; idx[1] < NP - 3; idx[1]++) {
      U[1] = pts[idx[1]][0] - pts[idx[1]][1]; V[1] = pts[idx[1]][0] + pts[idx[1]][1];
      let ulo = ulo0, uhi = uhi0, vlo = vlo0, vhi = vhi0;
      if (U[1] < ulo) ulo = U[1]; if (U[1] > uhi) uhi = U[1]; if (V[1] < vlo) vlo = V[1]; if (V[1] > vhi) vhi = V[1];
      const ulo1 = ulo, uhi1 = uhi, vlo1 = vlo, vhi1 = vhi;
      for (idx[2] = idx[1] + 1; idx[2] < NP - 2; idx[2]++) {
        U[2] = pts[idx[2]][0] - pts[idx[2]][1]; V[2] = pts[idx[2]][0] + pts[idx[2]][1];
        ulo = ulo1; uhi = uhi1; vlo = vlo1; vhi = vhi1;
        if (U[2] < ulo) ulo = U[2]; if (U[2] > uhi) uhi = U[2]; if (V[2] < vlo) vlo = V[2]; if (V[2] > vhi) vhi = V[2];
        const ulo2 = ulo, uhi2 = uhi, vlo2 = vlo, vhi2 = vhi;
        for (idx[3] = idx[2] + 1; idx[3] < NP - 1; idx[3]++) {
          U[3] = pts[idx[3]][0] - pts[idx[3]][1]; V[3] = pts[idx[3]][0] + pts[idx[3]][1];
          ulo = ulo2; uhi = uhi2; vlo = vlo2; vhi = vhi2;
          if (U[3] < ulo) ulo = U[3]; if (U[3] > uhi) uhi = U[3]; if (V[3] < vlo) vlo = V[3]; if (V[3] > vhi) vhi = V[3];
          const ulo3 = ulo, uhi3 = uhi, vlo3 = vlo, vhi3 = vhi;
          for (idx[4] = idx[3] + 1; idx[4] < NP; idx[4]++) {
            U[4] = pts[idx[4]][0] - pts[idx[4]][1]; V[4] = pts[idx[4]][0] + pts[idx[4]][1];
            let ulo4 = ulo3, uhi4 = uhi3, vlo4 = vlo3, vhi4 = vhi3;
            if (U[4] < ulo4) ulo4 = U[4]; if (U[4] > uhi4) uhi4 = U[4]; if (V[4] < vlo4) vlo4 = V[4]; if (V[4] > vhi4) vhi4 = V[4];
            const us = uhi4 - ulo4, vs = vhi4 - vlo4; const val = us > vs ? us : vs;
            record(val);
          }
        }
      }
    }
  }
  const achieved = [];
  for (const [v, nms] of vmap) if (subMap.has(v)) for (const nm of nms) achieved.push(nm);
  achieved.sort();
  return { pts, vmap, subMap, achieved, names, forms, spot: [A, B] };
}

// ---- successor map ----
function successor(resFrom, resTo) {
  const valByName = new Map();
  for (const [v, nms] of resFrom.vmap) for (const nm of nms) valByName.set(nm, v);
  const achievedTo = new Set(resTo.achieved);
  const onlyFrom = resFrom.achieved.filter(nm => !achievedTo.has(nm));
  const out = [];
  for (const nm of onlyFrom) {
    const v = valByName.get(nm); const subs = resFrom.subMap.get(v) || [];
    const tally = new Map();
    for (const S of subs) { const v2 = box5(resTo.pts, S); const nms2 = resTo.vmap.get(v2); const key = nms2 ? nms2.join('|') : 'MISS'; tally.set(key, (tally.get(key) || 0) + 1); }
    const t = [...tally.entries()].sort((a, b) => b[1] - a[1]);
    out.push({ form: nm, nSubs: subs.length, successors: t.slice(0, 6) });
  }
  return out;
}

// ---- crossing analysis ----
function findCrossings(K, f1, f2, lo, hi, nGrid) {
  const d = th => formTrig(f1, K, th) - formTrig(f2, K, th);
  const xs = []; let prev = d(lo), prevTh = lo; let minAbs = Math.abs(prev), minTh = lo;
  const step = (hi - lo) / nGrid;
  for (let i = 1; i <= nGrid; i++) {
    const th = lo + i * step; const cur = d(th);
    if (Math.abs(cur) < minAbs) { minAbs = Math.abs(cur); minTh = th; }
    if (prev * cur < 0) { let a = prevTh, b = th, fa = prev; for (let it = 0; it < 80; it++) { const m = (a + b) / 2; const fm = d(m); if (fa * fm <= 0) b = m; else { a = m; fa = fm; } } xs.push((a + b) / 2); }
    prev = cur; prevTh = th;
  }
  return { xs, minAbs, minTh };
}

function formByName(K) {
  const names = atomNames(K); const m = new Map();
  for (const f of universeForms(2 * K + 1)) m.set(formName(f, names), f);
  return m;
}

// ---- Part A ----
function partA(K) {
  const t0 = Date.now();
  const [Am, Bm] = midSpot(K, 'ep-'), [Ap, Bp] = midSpot(K, 'ep+');
  const resM = achieveSubsets(K, Am, Bm, 256);
  const resP = achieveSubsets(K, Ap, Bp, 256);
  const achievedM = new Set(resM.achieved), achievedP = new Set(resP.achieved);
  const onlyM = resM.achieved.filter(nm => !achievedP.has(nm));
  const onlyP = resP.achieved.filter(nm => !achievedM.has(nm));
  console.log(`\n=== Part A k=${K} spots ep-=${Am}/${Bm} ep+=${Ap}/${Bp} (${Date.now() - t0}ms) ===`);
  console.log(`achieved |ep-|=${resM.achieved.length} |ep+|=${resP.achieved.length} onlyM=${JSON.stringify(onlyM)} onlyP=${JSON.stringify(onlyP)}`);
  const succM = successor(resM, resP);
  const succP = successor(resP, resM);
  console.log('successor ep--only -> ep+ spot:');
  for (const s of succM) console.log(`  ${s.form} (nSubs=${s.nSubs}) -> ${s.successors.map(x => x[0] + ':' + x[1]).join(', ')}`);
  console.log('successor ep+-only -> ep- spot:');
  for (const s of succP) console.log(`  ${s.form} (nSubs=${s.nSubs}) -> ${s.successors.map(x => x[0] + ':' + x[1]).join(', ')}`);
  // 7x7 crossing matrix over full window region
  const lo = PI / (4 * K - 3), hi = PI / (4 * K - 5), th0 = PI / (4 * K - 4);
  const fm = formByName(K);
  const thMidM = Math.atan(Bm / Am), thMidP = Math.atan(Bp / Ap);
  console.log(`region lo=s3=${lo.toFixed(9)} th0=s4=${th0.toFixed(9)} hi=s5=${hi.toFixed(9)}; midM=${thMidM.toFixed(9)} midP=${thMidP.toFixed(9)}`);
  const crossPairs = [];
  for (const nm1 of onlyM) for (const nm2 of onlyP) {
    const r = findCrossings(K, fm.get(nm1), fm.get(nm2), lo, hi, 20001);
    if (r.xs.length) crossPairs.push({ pair: [nm1, nm2], xs: r.xs, s: r.xs.map(x => 4 * K - PI / x), minAbs: r.minAbs });
  }
  console.log(`crossing pairs among ${onlyM.length}x${onlyP.length}:`);
  for (const cp of crossPairs) console.log(`  ${cp.pair[0]} X ${cp.pair[1]}: n=${cp.xs.length} s*=${cp.s.map(v => v.toFixed(4)).join(',')} minAbs=${cp.minAbs.toExponential(2)}`);
  // theta0 meeting values for all 14 forms
  console.log('trig values at theta0 (s=4):');
  for (const nm of [...onlyM, ...onlyP]) console.log(`  ${nm}: ${formTrig(fm.get(nm), K, th0).toFixed(9)}`);
  return { k: K, spots: { epM: [Am, Bm], epP: [Ap, Bp] }, onlyM, onlyP, succM, succP, crossPairs };
}

// ---- Part B ----
function partB() {
  const achievePath = path.join(__dirname, '..', 'famdebut-atlas-1210z-20261220', 'outputs', 'achieve.json');
  const localPath = path.join(__dirname, 'outputs', 'achieve.json');
  const usePath = fs.existsSync(achievePath) ? achievePath : localPath;
  const achieve = JSON.parse(fs.readFileSync(usePath, 'utf8'));
  const out = [];
  for (let K = 8; K <= 30; K++) {
    const achievedM = new Set(achieve[String(K)]['ep-'].achieved), achievedP = new Set(achieve[String(K)]['ep+'].achieved);
    const onlyM = [...achievedM].filter(nm => !achievedP.has(nm));
    const onlyP = [...achievedP].filter(nm => !achievedM.has(nm));
    const lo = PI / (4 * K - 3), hi = PI / (4 * K - 5), th0 = PI / (4 * K - 4);
    const [Am, Bm] = midSpot(K, 'ep-'), [Ap, Bp] = midSpot(K, 'ep+');
    const thMidM = Math.atan(Bm / Am), thMidP = Math.atan(Bp / Ap);
    const fm = formByName(K);
    const cross = [], minMinAbs = 1;
    let worstTouch = null;
    for (const nm1 of onlyM) for (const nm2 of onlyP) {
      const r = findCrossings(K, fm.get(nm1), fm.get(nm2), lo, hi, 20001);
      const inMid = r.xs.filter(x => x > thMidM && x < thMidP);
      if (r.minAbs < 1e-6 && !r.xs.length && !worstTouch) worstTouch = { pair: [nm1, nm2], minAbs: r.minAbs };
      if (inMid.length || r.xs.length) cross.push({ pair: [nm1, nm2], nAll: r.xs.length, nMid: inMid.length, xs: r.xs, s: r.xs.map(x => 4 * K - PI / x), inMidS: inMid.map(x => 4 * K - PI / x) });
    }
    out.push({ k: K, onlyM, onlyP, cross, worstTouch });
    const nMidPairs = cross.filter(c => c.nMid > 0);
    console.log(`k=${K}: |onlyM|=${onlyM.length} |onlyP|=${onlyP.length} pairsWithCrossInMidRange=${nMidPairs.length} pairsWithAnyCross=${cross.length}` + (worstTouch ? ` TOUCH?${JSON.stringify(worstTouch)}` : ''));
    for (const c of cross) console.log(`   ${c.pair[0]} X ${c.pair[1]}: nAll=${c.nAll} nMid=${c.nMid} s*=${c.s.map(v => v.toFixed(4)).join(',')} inMidS=${c.inMidS.map(v => v.toFixed(4)).join(',')}`);
  }
  return out;
}

// ---- Part B2: successor-link theta0 checks (k-universal patterns) ----
function succLinks(K) {
  const X = 2 * K;
  const r = (s) => s.replace(/\{X\}/g, String(X)).replace(/\{X-2\}/g, String(X - 2)).replace(/\{X-4\}/g, String(X - 4)).replace(/\{X-6\}/g, String(X - 6)).replace(/\{X-10\}/g, String(X - 10));
  const pats = [
    ['S1', '+2g{X-2}', '+2f{X-2}'],
    ['S2', '+g{X-4}+g{X}', '+f{X-4}+f{X}'],
    ['S3', '-f{X-10}+g{X}', '-f{X-10}+f{X-4}'],
    ['S4', '-f{X-6}+g{X-2}', '-f{X-6}+f{X-2}'],
    ['S5', '-f{X-4}+f{X}', '+f{X}-g{X}'],
    ['S6', '-f{X-4}+g{X-4}', '+g{X-4}-g{X}'],
    ['S7', '-f{X-4}+g{X-4}', '+f{X}-g{X}'],
    ['S8', '+f{X-4}+g{X-4}', '+g2+f{X-4}'],
    ['S9', '+f{X}+g{X}', '+g2+g{X}'],
    // K2728 presentation pairs 4-7 (cross-class, expected NOT to meet at theta0)
    ['K4', '-f{X-10}+g{X}', '+f{X}-g{X}'],
    ['K5', '-f{X-6}+g{X-2}', '+g{X-4}-g{X}'],
    ['K6', '-f{X-4}+f{X}', '-f{X-10}+f{X-4}'],
    ['K7', '-f{X-4}+g{X-4}', '-f{X-6}+f{X-2}'],
  ];
  return pats.map(([id, a, b]) => [id, r(a), r(b)]);
}
function partB2() {
  const out = [];
  for (let K = 8; K <= 30; K++) {
    const th0 = PI / (4 * K - 4), lo = PI / (4 * K - 3), hi = PI / (4 * K - 5);
    const fm = formByName(K);
    const row = { k: K, links: [] };
    let okS = true, okK = true;
    for (const [id, a, b] of succLinks(K)) {
      const fa = fm.get(a), fb = fm.get(b);
      if (!fa || !fb) { row.links.push({ id, a, b, missing: true }); if (id[0] === 'S') okS = false; continue; }
      const va = formTrig(fa, K, th0), vb = formTrig(fb, K, th0);
      const meet = Math.abs(va - vb) < 1e-12;
      const cr = findCrossings(K, fa, fb, lo, hi, 20001);
      row.links.push({ id, a, b, va, vb, meet, nCross: cr.xs.length, s: cr.xs.map(x => 4 * K - PI / x) });
      if (id[0] === 'S' && !meet) okS = false;
      if (id[0] === 'K' && meet) okK = false;
    }
    out.push(row);
    console.log(`partB2 k=${K}: successor-links meet at theta0: ${okS} | K-pairs 4-7 do NOT meet: ${okK}`);
    for (const l of row.links) if (l.id[0] === 'K' || !l.meet || l.nCross === 0) console.log(`   ${l.id} ${l.a} X ${l.b}: meet=${l.meet} nCross=${l.nCross} s=${(l.s || []).map(v => v.toFixed(4)).join(',')}`);
  }
  return out;
}

// ---- Part C ----
function partC() {
  const out = [];
  for (let K = 8; K <= 30; K++) {
    const lo = PI / (4 * K - 3), hi = PI / (4 * K - 5), th0 = PI / (4 * K - 4);
    // signed atom curves: (idx, sign)
    const curves = [];
    for (let idx = 0; idx <= 2 * K; idx++) for (const sg of [1, -1]) curves.push({ idx, sg });
    const val = (c, th) => c.sg * atomTrig(K, c.idx, th);
    let nCross = 0; const bad = []; let maxDev = 0;
    for (let i = 0; i < curves.length; i++) for (let j = i + 1; j < curves.length; j++) {
      const c1 = curves[i], c2 = curves[j];
      if (c1.idx === c2.idx && c1.sg !== c2.sg) continue; // +x vs -x cross only at zero; handled generally
      const d = th => val(c1, th) - val(c2, th);
      let prev = d(lo), prevTh = lo;
      const step = (hi - lo) / 4001;
      for (let g = 1; g <= 4001; g++) {
        const th = lo + g * step; const cur = d(th);
        if (prev * cur < 0 || (prev === 0)) {
          let a = prevTh, b = th, fa = prev;
          for (let it = 0; it < 60; it++) { const m = (a + b) / 2; const fm2 = d(m); if (fa * fm2 <= 0) b = m; else { a = m; fa = fm2; } }
          const xs = (a + b) / 2; nCross++;
          const dev = Math.abs(xs - th0);
          if (dev > maxDev) maxDev = dev;
          if (dev > 1e-9) bad.push({ c1: [c1.sg, c1.idx], c2: [c2.sg, c2.idx], xs, dev });
        }
        prev = cur; prevTh = th;
      }
    }
    out.push({ k: K, nCross, maxDev, nBad: bad.length, bad: bad.slice(0, 5) });
    console.log(`partC k=${K}: crossings=${nCross} maxDevFromTheta0=${maxDev.toExponential(2)} bad=${bad.length}`);
  }
  return out;
}

async function main() {
  const mode = process.argv[2] || 'all';
  const result = {};
  if (mode === 'A' || mode === 'all' || mode === 'pub') {
    const ks = (process.env.INV_KS || '10,12').split(',').map(Number);
    result.A = ks.map(k => partA(k));
  }
  if (mode === 'B' || mode === 'all') { result.B = partB(); }
  if (mode === 'B2' || mode === 'all' || mode === 'pub') { result.B2 = partB2(); }
  if (mode === 'C' || mode === 'all' || mode === 'pub') { result.C = partC(); }
  fs.writeFileSync(path.join(__dirname, 'inv1-results.json'), JSON.stringify(result, null, 1));
  console.log('\nwrote inv1-results.json');
}
main().catch(e => { console.error(e); process.exit(1); });
