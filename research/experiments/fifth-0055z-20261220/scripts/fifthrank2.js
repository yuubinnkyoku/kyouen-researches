// fifthrank2.js — 第五値構造 kit 実験系 (fifthrank.js の上に構築)。
// モード:
//   enum   : s ごとにスポット全区間 (A<=Amax) で q0 5点部分集合を cap 枝刈り付き全列挙し、
//            値ランク列 (rank1..rank(box)+2) を named 値タグ付きで確定。
//            検証: fourthLaw / fifthLaw / sixthLaw / emirror / near<far / q0rank。
//   xspots : 追加スポット (s=16,20 の大型) で同じ列挙。
//   sweep  : B<=60, A<=1200 の全スポットで BigInt 恒等式・順序・多項式符号 vs 代数的閾値を検証。
// 枝刈り原理: bbox は包含単調 (S⊆T ⇒ box(S)<=box(T))。cap = 2*max(named) とし
//   部分集合の部分 bbox が cap を超えた時点で打ち切り。cap 以下の値は全て数え切るので
//   cap 以下の値のランクは厳密 (全称、有限だが完全)。
const { model_points, cipow } = require('./model.js');
const F = require('./fifthrank.js');
const fs = require('fs');
const path = require('path');

function tagOf(f, s) {
  const m = new Map();
  m.set(f.E1, 'E1'); m.set(f.E2, 'E2'); m.set(f.near, 'near'); m.set(f.far, 'far');
  m.set(f.apex2, 'apex2'); m.set(f.box, 'box_q0');
  if (f.sr) { m.set(f.sr[1], 'sr1'); if (f.sr[2] !== undefined) m.set(f.sr[2], 'sr2'); if (f.sr[3] !== undefined) m.set(f.sr[3], 'sr3'); }
  if (s >= 8) { m.set(f.cross, 'cross'); m.set(f.crossF, 'crossF'); }
  return m;
}

// cap 枝刈り付き 5-subset 列挙。counts: value -> multiplicity。
function enumerateCapped(pts, cap) {
  const n = pts.length;
  const U = new Array(n), V = new Array(n);
  for (let i = 0; i < n; i++) { U[i] = pts[i][0] - pts[i][1]; V[i] = pts[i][0] + pts[i][1]; }
  const counts = new Map();
  let visited = 0n;
  for (let a = 0; a < n - 4; a++) {
    const ua = U[a], va = V[a];
    for (let b = a + 1; b < n - 3; b++) {
      const ub = U[b], vb = V[b];
      let ulo = ua < ub ? ua : ub, uhi = ua > ub ? ua : ub;
      let vlo = va < vb ? va : vb, vhi = va > vb ? va : vb;
      if ((uhi - ulo > cap ? uhi - ulo : vhi - vlo) > cap) continue;
      for (let c = b + 1; c < n - 2; c++) {
        const uc = U[c], vc = V[c];
        let l = ulo < uc ? ulo : uc, h = uhi > uc ? uhi : uc;
        let l2 = vlo < vc ? vlo : vc, h2 = vhi > vc ? vhi : vc;
        if ((h - l > cap ? h - l : h2 - l2) > cap) continue;
        ulo = l; uhi = h; vlo = l2; vhi = h2;
        for (let d = c + 1; d < n - 1; d++) {
          const ud = U[d], vd = V[d];
          let l3 = ulo < ud ? ulo : ud, h3 = uhi > ud ? uhi : ud;
          let l4 = vlo < vd ? vlo : vd, h4 = vhi > vd ? vhi : vd;
          if ((h3 - l3 > cap ? h3 - l3 : h4 - l4) > cap) continue;
          for (let e = d + 1; e < n; e++) {
            const ue = U[e], ve = V[e];
            let l5 = l3 < ue ? l3 : ue, h5 = h3 > ue ? h3 : ue;
            let l6 = l4 < ve ? l4 : ve, h6 = h4 > ve ? h4 : ve;
            const us = h5 - l5, vs = h6 - l6;
            const bx = us > vs ? us : vs;
            if (bx > cap) continue;
            visited++;
            counts.set(bx, (counts.get(bx) || 0n) + 1n);
          }
        }
        // restore (ループ c のたびに ulo.. を更新してしまっているので戻す)
        ulo = ua < ub ? ua : ub; uhi = ua > ub ? ua : ub;
        vlo = va < vb ? va : vb; vhi = va > vb ? va : vb;
      }
    }
  }
  return { counts, visited };
}

function rankChain(A, B, s) {
  const k = s / 2 + 1, f = F.fifthForms(A, B, s, k);
  const named = [f.E1, f.E2, f.apex2, f.box, f.near, f.far];
  if (f.sr) { named.push(f.sr[1]); if (f.sr[2] !== undefined) named.push(f.sr[2]); if (f.sr[3] !== undefined) named.push(f.sr[3]); }
  if (s >= 8) { named.push(f.cross, f.crossF); }
  let cap = 0n;
  for (const v of named) if (v > cap) cap = v;
  cap *= 2n;
  const pts = model_points(k, A, B);
  const { counts, visited } = enumerateCapped(pts, cap);
  const vals = [...counts.keys()].sort((x, y) => x < y ? -1 : x > y ? 1 : 0);
  const tag = tagOf(f, s);
  const chain = vals.map(v => ({ v, tag: tagOf(f, s).get(v) || 'other', mult: counts.get(v) }));
  // rank of box
  let q0rank = -1;
  for (let i = 0; i < vals.length; i++) if (vals[i] === f.box) { q0rank = i + 1; break; }
  return { f, chain, q0rank, visited, cap, npts: pts.length };
}

function nth(chain, i) { return chain[i - 1] ? chain[i - 1].tag : null; } // i is 1-based

function checkSpot(A, B, s) {
  const { f, chain, q0rank, visited, npts } = rankChain(A, B, s);
  const ep = f.ep;
  const fifthExpect = s === 6 ? f.near : (f.far < f.apex2 ? f.far : f.apex2);
  const fourthExpect = s === 6 ? (ep > 0 ? f.box : f.apex2) : f.near;
  const sixth = F.sixthExpect(s, ep, f);
  const checks = {
    emirror: f.emirror,
    nearPos: f.near > 0n,
    farGTnear: f.far > f.near,
    fourth: nth(chain, 4) === 'near' || (s === 6 && ((ep > 0 && nth(chain, 4) === 'box_q0') || (ep < 0 && nth(chain, 4) === 'apex2'))),
    fifth: nth(chain, 5) === (s === 6 ? 'near' : (f.far < f.apex2 ? 'far' : 'apex2')),
    q0rankGe: q0rank >= (s === 6 ? (ep > 0 ? 4 : 7) : 7),
  };
  if (sixth !== null && sixth !== undefined) checks.sixth = nth(chain, 6) === (sixth === f.far ? 'far' : sixth === f.apex2 ? 'apex2' : sixth === f.sr[1] ? 'sr1' : sixth === f.sr[2] ? 'sr2' : sixth === f.sr[3] ? 'sr3' : sixth === f.cross ? 'cross' : sixth === f.crossF ? 'crossF' : sixth === f.near ? 'near' : '??');
  const bad = Object.entries(checks).filter(([k, v]) => v !== true).map(([k]) => k);
  return { A, B, s, ep: ep > 0 ? '+' : '-', npts, visited: visited.toString(), q0rank, checks, bad,
    chainHead: chain.slice(0, Math.max(10, q0rank + 2)).map(c => ({ tag: c.tag, mult: c.mult.toString() })) };
}

function enumRun() {
  const list = (process.env.KY_ENUMS || '6').split(',').map(Number);
  const AMAX = { 6: 150, 8: 205, 10: 160, 12: 100, 14: 60 };
  const out = {};
  for (const s of list) {
    const amax = process.env.KY_AMAX ? Number(process.env.KY_AMAX) : (AMAX[s] || 100);
    const spots = [];
    for (let A = 1; A <= amax; A++) for (let B = 1; B < A; B++) {
      if (F.gcd(A, B) !== 1) continue;
      if (F.sOf(A, B) !== s) continue;
      spots.push([A, B]);
    }
    const t0 = Date.now();
    const results = [];
    let violations = 0;
    let census4 = new Map(), census5 = new Map(), census6 = new Map(); let q0min = 1e9;
    for (const [A, B] of spots) {
      const r = checkSpot(A, B, s);
      if (r.bad.length) { violations++; if (results.filter(x => x.bad.length).length < 5) results.push(r); }
      const c4 = r.chainHead[3]; if (c4) census4.set(c4.tag, (census4.get(c4.tag) || 0) + 1);
      census5.set(r.chainHead[4] ? r.chainHead[4].tag : '?', (census5.get(r.chainHead[4] ? r.chainHead[4].tag : '?') || 0) + 1);
      const c6 = r.chainHead[5]; if (c6) census6.set(c6.tag, (census6.get(c6.tag) || 0) + 1);
      if (r.q0rank > 0) q0min = Math.min(q0min, r.q0rank);
    }
    out['s' + s] = { s, amax, nSpots: spots.length, violations, q0rankMin: q0min === 1e9 ? null : q0min,
      census4: Object.fromEntries(census4), census5: Object.fromEntries(census5), census6: Object.fromEntries(census6) };
    if (violations) out['s' + s].examples = results;
    console.log(`  s=${s} ${spots.length} spots ${(Date.now() - t0) / 1000}s`);
    fs.writeFileSync(path.join(__dirname, '..', 'outputs', `fifth-enum-s${s}.json`),
      JSON.stringify(out['s' + s], (k, v) => typeof v === 'bigint' ? v.toString() : v, 1));
    console.log(JSON.stringify(out['s' + s]));
  }
  return out;
}

function xspotsRun() {
  const spots = (process.env.KY_XSPOTS || '10,1,16;473,48,16;13,1,20;149,12,20;199,16,20').split(';').map(x => x.split(',').map(Number));
  const out = [];
  for (const [A, B, s] of spots) {
    if (F.sOf(A, B) !== s) { out.push({ A, B, s, skip: 'sOf mismatch ' + F.sOf(A, B) }); continue; }
    const t0 = Date.now();
    const r = checkSpot(A, B, s);
    out.push(r);
    console.log(`(${A},${B},s=${s}) ep=${r.ep} q0rank=${r.q0rank} bad=[${r.bad}] ${(Date.now() - t0) / 1000}s`);
  }
  fs.writeFileSync(path.join(__dirname, '..', 'outputs', 'fifth-xspots.json'),
    JSON.stringify(out, (k, v) => typeof v === 'bigint' ? v.toString() : v, 1));
  return out;
}

function sweepRun() {
  const poly = JSON.parse(fs.readFileSync(path.join(__dirname, '..', 'outputs', 'fifth-poly.json')));
  const BMAX = process.env.KY_BMAX ? Number(process.env.KY_BMAX) : 60;
  const AMAX = process.env.KY_AMAX2 ? Number(process.env.KY_AMAX2) : 1200;
  const smin = process.env.KY_SMIN ? Number(process.env.KY_SMIN) : 6;
  const smax = process.env.KY_SMAX ? Number(process.env.KY_SMAX) : 30;
  // pair-name -> named value getter
  const getter = {
    E1minusE2: f => f.E1 - f.E2, E2minusApex2: f => f.E2 - f.apex2, E1minusApex2: f => f.E1 - f.apex2,
    crossMinusE1: f => f.cross - f.E1, crossMinusE2: f => f.cross - f.E2,
    crossFMinusE1: f => f.crossF - f.E1, crossFMinusE2: f => f.crossF - f.E2,
    crossMinusApex2: f => f.cross - f.apex2,
    sr2MinusE1: f => f.sr[2] - f.E1, sr2MinusE2: f => f.sr[2] - f.E2,
    sr3MinusE1: f => f.sr[3] - f.E1, sr3MinusE2: f => f.sr[3] - f.E2,
    sr1MinusE1: f => f.sr[1] - f.E1, sr1MinusE2: f => f.sr[1] - f.E2, sr1MinusApex2: f => f.sr[1] - f.apex2,
    boxMinusE1N: f => f.box - f.E1, boxMinusE2N: f => f.box - f.E2,
    boxMinusE1P: f => f.box - f.E1, boxMinusE2P: f => f.box - f.E2,
    boxMinusSr1P: f => f.box - f.sr[1], boxMinusApex2N: f => f.box - f.apex2,
  };
  const stats = { n: 0, emirrorFail: 0, orderFail: 0, distinctFail: 0, threshFail: 0, farIs: { E1: 0, E2: 0 }, fifthIs: { far: 0, apex2: 0 }, collapse: [] };
  let minRelMargin = Infinity, minRelSpot = null;
  for (let B = 1; B <= BMAX; B++) {
    for (let A = B + 1; A <= AMAX; A++) {
      if (F.gcd(A, B) !== 1) continue;
      const s = F.sOf(A, B);
      if (s < smin || s > smax || s % 2 === 1) continue;
      const f = F.fifthForms(A, B, s, s / 2 + 1);
      const ep = f.ep;
      stats.n++;
      if (!f.emirror) stats.emirrorFail++;
      // orders: near < far, positivity, box dominance (s>=8)
      if (!(f.near > 0n && f.far > f.near)) stats.orderFail++;
      if (s >= 8) {
        if (!(f.box > f.far && f.box > f.apex2 && f.box > f.near && f.apex2 > 0n)) stats.orderFail++;
      } else {
        // s=6: ep+ box<near<K2688; ep- chain apex2<E1<sr1<E2<box
        if (ep > 0) { if (!(f.box < f.near && f.near < f.sr[1] && f.sr[1] < f.far)) stats.orderFail++; }
        else { if (!(f.apex2 < f.near && f.near < f.sr[1] && f.sr[1] < f.far && f.far < f.box)) stats.orderFail++; }
      }
      // distinctness (named pairs, s specific)
      const pairs = poly.perS['s' + s] && poly.perS['s' + s].pairs;
      if (pairs) {
        for (const [pn, rec] of Object.entries(pairs)) {
          const g = getter[pn]; if (!g) continue;
          if (pn.endsWith('N') && pn.startsWith('box') && ep > 0) continue;
          if (pn.endsWith('P') && pn.startsWith('box') && ep < 0) continue;
          const d = g(f);
          if (d === 0n) { stats.distinctFail++; continue; }
          const rel = Number(d < 0n ? -d : d) / Number(f.box < 0n ? -f.box : f.box);
          if (rel > 0 && rel < minRelMargin) { minRelMargin = rel; minRelSpot = [A, B, s, pn]; }
          // threshold sign check: sign(d) must match position of t among realRoots
          if (rec.realRoots && rec.realRoots.length) {
            // 符号(t) = sign(clead) * (-1)^{#{real roots > t}} (単純根のみ検出、偶数重根は符号不変)
            const t = A / B;
            let above = 0; for (const r of rec.realRoots) if (r > t) above++;
            const cl = BigInt(rec.coeffs[rec.coeffs.length - 1]);
            const infSign = cl > 0n ? 1 : -1;
            const want = above % 2 === 0 ? infSign : -infSign;
            const got = d > 0n ? 1 : -1;
            if (want !== got) stats.threshFail++;
          }
        }
      }
      stats.farIs[ep > 0 ? 'E1' : 'E2']++;
      if (s >= 8) stats.fifthIs[f.far < f.apex2 ? 'far' : 'apex2']++;
      if (s >= 8 && f.cross !== undefined) {
        const c5 = f.far < f.apex2 ? f.far : f.apex2;
        if (f.cross < c5) stats.collapse.push([A, B, s, 'cross']);
        else if (f.crossF < c5) stats.collapse.push([A, B, s, 'crossF']);
      }
    }
  }
  const out = { ...stats, minRelMargin, minRelSpot, params: { BMAX, AMAX, smin, smax } };
  fs.writeFileSync(path.join(__dirname, '..', 'outputs', 'fifth-sweep.json'), JSON.stringify(out, null, 1));
  console.log(JSON.stringify({ ...out, collapse: out.collapse.length + ' spots (first: ' + JSON.stringify(out.collapse.slice(0, 5)) + ')' }));
  return out;
}

if (require.main === module) {
  const mode = process.argv[2];
  if (mode === 'enum') enumRun();
  else if (mode === 'xspots') xspotsRun();
  else if (mode === 'sweep') sweepRun();
  else console.log('modes: enum | xspots | sweep (env KY_ENUMS, KY_AMAX, KY_XSPOTS, KY_BMAX, KY_AMAX2, KY_SMIN, KY_SMAX)');
}
module.exports = { enumerateCapped, rankChain, checkSpot };
