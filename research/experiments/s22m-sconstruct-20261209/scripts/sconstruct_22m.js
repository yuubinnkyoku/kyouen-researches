// sconstruct_22m.js — B(2,2,m) のプロファイル完全構成探索による極大安全集合の
// 決定的列挙（指定Σ・全ラベリング）と s(2,2,m) の決定。
//
// 評価述語は K1930 の禁止組3型分類定理（全称・m=2..13機械検証済み・本スクリプト
// のキャリブレーションで追加検証）に基づく O(1) 判定で、boxlib.js の汎用幾何
// 述語とは独立な第2実装として機能する:
//   (a) 4同列（共線）: k_i ≤ 3 なら不発生。k_i = 3 の列の空点は自動ブロック。
//   (b) 2列2+2対和一致（共円）: 列iの高さ対 {a,t} と列jの対 {b,c} で a+t=b+c。
//   (c) 水平矩形（共円）: 対向スライス内の平行な水平単位辺の対
//       y辺対 {(0,·,t1),(1,·,t2)} 型 / x辺対 {(·,0,t1),(·,1,t2)} 型。
//
// 安全性: (b) 全列対で pairSums が互いに素 / (c) 対向スライスの同時辺存在禁止。
// 極大性: k_i ≤ 2 の各列 i の空点 t は
//   (c1) t ∈ H[p1] かつ対向xスライスにy辺 または
//   (c2) t ∈ H[p2] かつ対向yスライスにx辺 または
//   (b)  ∃a∈H[i], ∃j≠i, ∃{b,c}⊆H[j]: a+t = b+c
//   でブロックされなければならない。k_i = 3 は (a) で自己完結。
//
// 探索は列0..3の順で高さ部分集合をDFS。枝刈り:
//   (b)途中違反（used pair-sum 集合との衝突で即刈り）
//   予算上界枝刈り（K1931補題の上半身版: 列iのブロック可能高さ数の上界は
//   k_i·Σ_j C(k_j,2) + k_{p1} + k_{p2}（残列は目標石数満杯とみなす）で、
//   m − k_i がこれを超えたら刈る。上界刈りなので健全）。
//
// 使用法:
//   node sconstruct_22m.js search <m> <sigma> [--budget-only] [--dump] [--out f.json]
//   node sconstruct_22m.js calib <mmax>        // m=2..mmax でサイズ別個数を報告
//   node sconstruct_22m.js verify <m> <file>   // 証人JSONをboxlib幾何述語で検証
'use strict';
const fs = require('fs');

// ---------- 型述語コア ----------
// 列 c: c>>1 = x, c&1 = y。p1（同x・y反転）= c^1、p2（同y・x反転）= c^2。
// H[c]: 高さビットマスク（bit z = 高さzに石）。

function maskHeights(H) {
  const hs = [];
  let h = H;
  while (h) { hs.push(31 - Math.clz32(h & -h)); h &= h - 1; }
  return hs;
}

function pairSumsOf(H) {
  const hs = maskHeights(H);
  const out = [];
  for (let i = 0; i < hs.length; i++)
    for (let j = i + 1; j < hs.length; j++) out.push(hs[i] + hs[j]);
  return out;
}

function isMaximalType(H, m, PS) {
  // PS[c] = pairSumsOf(H[c])（呼び出し側で計算済み）
  const full = (1 << m) - 1;
  const Ey0 = H[0] & H[1], Ey1 = H[2] & H[3]; // x=0/1スライスのy辺
  const Ex0 = H[0] & H[2], Ex1 = H[1] & H[3]; // y=0/1スライスのx辺
  for (let i = 0; i < 4; i++) {
    if (maskHeights(H[i]).length === 3) continue; // (a) 自己完結
    // 型(b): D = ∪_{j≠i} {s − a : s ∈ PS[j], a ∈ H[i]}
    let D = 0;
    const hs = maskHeights(H[i]);
    for (let j = 0; j < 4; j++) {
      if (j === i) continue;
      const Sj = PS[j];
      for (let e = 0; e < Sj.length; e++) {
        const s = Sj[e];
        for (let q = 0; q < hs.length; q++) {
          const t = s - hs[q];
          if (t >= 0 && t < m) D |= 1 << t;
        }
      }
    }
    let B = D;
    if (i >> 1 === 0 ? Ey1 !== 0 : Ey0 !== 0) B |= H[i ^ 1]; // c1: 対向xにy辺
    if ((i & 1) === 0 ? Ex1 !== 0 : Ex0 !== 0) B |= H[i ^ 2]; // c2: 対向yにx辺
    if ((full & ~H[i] & ~B) !== 0) return false;
  }
  return true;
}

// ---------- 探索 ----------
function searchProfile(m, profile, opts) {
  // opts: { budgetPrune, dump, limit }
  const t0 = Date.now();
  const H = [0, 0, 0, 0];
  const PS = [null, null, null, null];
  const used = new Set();
  const results = { leaves: 0, safe: 0, maximal: 0, witnesses: [], dump: [] };
  const limit = opts.limit !== undefined ? opts.limit : 3;
  const C2 = (k) => (k * (k - 1)) / 2;
  const full = (1 << m) - 1;

  // 予算枝刈り: col まで確定時点で、列 i ≤ col（k_i ≤ 2）のブロック上界検査。
  // 残列 j > col は目標石数 profile[j] 満杯とみなす（上界）。
  function budgetOK(col) {
    for (let i = 0; i <= col; i++) {
      const ki = profile[i];
      if (ki === 3) continue;
      let pairSum = 0, p1 = 0, p2 = 0;
      for (let j = 0; j < 4; j++) {
        if (j === i) continue;
        pairSum += C2(profile[j]);
        if (j === (i ^ 1)) p1 = profile[j];
        if (j === (i ^ 2)) p2 = profile[j];
      }
      const boundB = ki === 0 ? (p1 + p2) : ki * pairSum + p1 + p2;
      if (m - ki > boundB) return false;
    }
    return true;
  }

  function leaf() {
    results.leaves++;
    // (c)安全性（(b)はused衝突チェックで保証済み）
    if ((H[0] & H[1]) !== 0 && (H[2] & H[3]) !== 0) return;
    if ((H[0] & H[2]) !== 0 && (H[1] & H[3]) !== 0) return;
    results.safe++;
    if (!isMaximalType(H, m, PS)) return;
    results.maximal++;
    const w = [H[0], H[1], H[2], H[3]];
    if (results.witnesses.length < limit) results.witnesses.push(w);
    if (opts.dump) results.dump.push(w);
  }

  function dfsCol(c) {
    if (c === 4) { leaf(); return; }
    if (opts.maxStop && results.maximal >= opts.maxStop) return;
    const k = profile[c];
    if (k === 0) {
      H[c] = 0; PS[c] = [];
      if (c === 3 || !opts.budgetPrune || budgetOK(c)) dfsCol(c + 1);
      PS[c] = null;
      return;
    }
    const cur = [];
    function rec(start, need) {
      if (need === 0) {
        let mask = 0;
        for (let q = 0; q < cur.length; q++) mask |= 1 << cur[q];
        const ps = pairSumsOf(mask);
        let clash = false;
        for (let e = 0; e < ps.length; e++) if (used.has(ps[e])) { clash = true; break; }
        if (!clash) {
          H[c] = mask; PS[c] = ps;
          for (let e = 0; e < ps.length; e++) used.add(ps[e]);
          if (c === 3 || !opts.budgetPrune || budgetOK(c)) dfsCol(c + 1);
          for (let e = 0; e < ps.length; e++) used.delete(ps[e]);
          H[c] = 0; PS[c] = null;
        }
        return;
      }
      for (let idx = start; idx <= m - need; idx++) {
        cur.push(idx);
        rec(idx + 1, need - 1);
        cur.pop();
        if (opts.maxStop && results.maximal >= opts.maxStop) return;
      }
    }
    rec(0, k);
  }
  dfsCol(0);
  results.runtime_s = (Date.now() - t0) / 1000;
  return results;
}

function profilesWithSigma(sigma) {
  const out = [];
  for (let a = 0; a <= 3; a++) for (let b = 0; b <= 3; b++)
    for (let c = 0; c <= 3; c++) for (let d = 0; d <= 3; d++)
      if (a + b + c + d === sigma) out.push([a, b, c, d]);
  return out;
}

function configMaxM(profile) {
  const C2 = (k) => (k * (k - 1)) / 2;
  let bound = Infinity;
  for (let i = 0; i < 4; i++) {
    const k = profile[i];
    if (k === 3) continue;
    let pairSum = 0, p1 = 0, p2 = 0;
    for (let j = 0; j < 4; j++) {
      if (j === i) continue;
      pairSum += C2(profile[j]);
      if (j === (i ^ 1)) p1 = profile[j];
      if (j === (i ^ 2)) p2 = profile[j];
    }
    const Bi = k === 0 ? p1 + p2 : k * pairSum + p1 + p2;
    bound = Math.min(bound, k + Bi);
  }
  return bound;
}

function maskToPoints(H) {
  const pts = [];
  for (let c = 0; c < 4; c++) {
    let h = H[c];
    while (h) {
      const z = 31 - Math.clz32(h & -h);
      h &= h - 1;
      pts.push([c >> 1, c & 1, z]);
    }
  }
  return pts;
}

// ---------- boxlib 幾何検証（独立経路） ----------
function verifyWitnessGeom(m, H) {
  const { points, enumerateQuads, forbidden } = require('./boxlib.js');
  const pts = points(2, 2, m);
  const n = pts.length;
  const Sidx = new Set();
  for (const p of maskToPoints(H)) Sidx.add(p[0] * 2 * m + p[1] * m + p[2]);
  const quads = enumerateQuads(pts);
  const arr = [...Sidx];
  for (let i = 0; i < arr.length; i++)
    for (let j = i + 1; j < arr.length; j++)
      for (let k = j + 1; k < arr.length; k++)
        for (let l = k + 1; l < arr.length; l++)
          if (forbidden(pts[arr[i]], pts[arr[j]], pts[arr[k]], pts[arr[l]]))
            return { ok: false, why: 'unsafe' };
  for (let p = 0; p < n; p++) {
    if (Sidx.has(p)) continue;
    let blocked = false;
    for (const Q of quads) {
      if (Q[0] !== p && Q[1] !== p && Q[2] !== p && Q[3] !== p) continue;
      let cnt = 0;
      for (let e = 0; e < 4; e++) if (Q[e] !== p && Sidx.has(Q[e])) cnt++;
      if (cnt === 3) { blocked = true; break; }
    }
    if (!blocked) return { ok: false, why: 'unblocked:' + JSON.stringify(pts[p]) };
  }
  return { ok: true, quads: quads.length };
}

// ---------- メイン ----------
const mode = process.argv[2];
if (mode === 'search') {
  const m = parseInt(process.argv[3]);
  const sigma = parseInt(process.argv[4]);
  const budgetOnly = process.argv.includes('--budget-only');
  const dump = process.argv.includes('--dump');
  let profs = profilesWithSigma(sigma);
  const pi = process.argv.indexOf('--profile');
  if (pi >= 0) profs = [process.argv[pi + 1].split(',').map(Number)];
  const fullNoPrune = process.argv.includes('--full'); // 予算枝刈り無効（補題非依存の確認走査）
  const firstOnly = process.argv.includes('--first');   // 最初の証人で打ち切り（存在証明用）
  const out = { m, sigma, generated: new Date().toISOString(), profiles: [], total_maximal: 0, total_leaves: 0, total_safe: 0 };
  for (const prof of profs) {
    const bnd = configMaxM(prof);
    if (budgetOnly && bnd < m) { out.profiles.push({ profile: prof, budget_bound: bnd, skipped: 'budget' }); continue; }
    const r = searchProfile(m, prof, { budgetPrune: !fullNoPrune, dump, limit: 3, maxStop: firstOnly ? 1 : undefined });
    const entry = {
      profile: prof, budget_bound: bnd, leaves: r.leaves, safe: r.safe,
      maximal: r.maximal, witnesses: r.witnesses, runtime_s: r.runtime_s,
    };
    if (dump) entry.dump = r.dump;
    out.profiles.push(entry);
    out.total_maximal += r.maximal;
    out.total_leaves += r.leaves;
    out.total_safe += r.safe;
  }
  const summary = { m, sigma, total_maximal: out.total_maximal, total_leaves: out.total_leaves,
    per_profile: out.profiles.map(p => ({ p: p.profile, max: p.maximal || 0, skipped: p.skipped || false })) };
  console.log(JSON.stringify(summary));
  const oi = process.argv.indexOf('--out');
  if (oi >= 0) fs.writeFileSync(process.argv[oi + 1], JSON.stringify(out));
} else if (mode === 'calib') {
  const mMax = parseInt(process.argv[3]);
  for (let m = 2; m <= mMax; m++) {
    const hist = {};
    let total = 0, leaves = 0;
    for (let sigma = 1; sigma <= 12; sigma++) {
      for (const prof of profilesWithSigma(sigma)) {
        const r = searchProfile(m, prof, { budgetPrune: true, limit: 0 });
        if (r.maximal > 0) { hist[sigma] = (hist[sigma] || 0) + r.maximal; total += r.maximal; }
        leaves += r.leaves;
      }
    }
    console.log('m=' + m + ': maximal_total=' + total + ' size_hist={' +
      Object.entries(hist).map(([k, v]) => k + ':' + v).join(' ') + '} leaves=' + leaves);
  }
} else if (mode === 'verify') {
  const m = parseInt(process.argv[3]);
  const file = process.argv[4]);
  const data = JSON.parse(fs.readFileSync(file, 'utf8'));
  let ok = 0, bad = 0;
  const wit = [];
  for (const p of data.profiles) {
    if (!p.witnesses) continue;
    for (const w of p.witnesses) {
      const v = verifyWitnessGeom(m, w);
      if (v.ok) ok++; else { bad++; console.log('BAD', JSON.stringify(p.profile), v.why); }
      wit.push({ profile: p.profile, H: w, points: maskToPoints(w), verified: v.ok });
    }
  }
  console.log('VERIFY: ok=' + ok + ' bad=' + bad);
  fs.writeFileSync(file.replace(/\.json$/, '') + '-geomverified.json', JSON.stringify({ m, witnesses: wit, ok, bad }));
} else {
  console.log('modes: search <m> <sigma> [--budget-only] [--dump] [--out f] | calib <mmax> | verify <m> <file>');
}