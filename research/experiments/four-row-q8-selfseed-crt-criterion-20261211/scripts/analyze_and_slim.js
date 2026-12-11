#!/usr/bin/env node
// analyze_and_slim.js — ckpt JSONL から統計と slim 出版成果物を生成
const fs = require('fs');
const path = require('path');
const crypto = require('crypto');
const OUT = path.join(__dirname, '..', 'output');

function loadCkpt(uv) {
  const file = path.join(OUT, 'ckpt_localok_' + uv + '.jsonl');
  const arr = [];
  for (const line of fs.readFileSync(file, 'utf8').split('\n')) if (line.trim()) arr.push(JSON.parse(line));
  return arr;
}
const sha = s => crypto.createHash('sha256').update(s).digest('hex').slice(0, 16);

const results = {};
for (const uv of [100, 300, 1000, 2000]) {
  const rows = loadCkpt(uv);
  const solv = rows.filter(r => r.solvable === true);
  const uns = rows.filter(r => r.solvable === false);
  const undec = rows.filter(r => r.solvable === null);
  const obs = {};
  for (const r of uns) obs[r.obstruction] = (obs[r.obstruction] || 0) + 1;
  results[uv] = { rows: rows.length, solvable: solv.length, unsolvable: uns.length, undecided: undec.length, obstructions: obs };
}
console.log(JSON.stringify(results, null, 1));

// ---- UV=2000 の詳細統計 ----
const rows2000 = loadCkpt(2000);
const solv = rows2000.filter(r => r.solvable === true);
const kmins = solv.map(r => r.kmin).sort((a, b) => a - b);
console.log('kmin: min=' + kmins[0] + ' max=' + kmins[kmins.length - 1] + ' median=' + kmins[Math.floor(kmins.length / 2)]);
// 増加表（max(u,v) 区間）
const buckets = { 100: 0, 200: 0, 300: 0, 500: 0, 1000: 0, 2000: 0 };
for (const r of solv) { const m = Math.max(r.u, r.v); for (const b of [100, 200, 300, 500, 1000, 2000]) if (m <= b) { buckets[b]++; break; } }
console.log('growth: ' + JSON.stringify(buckets));
// 厳密下界（Fibonacci）: eta = p_idx >= F_{idx+1} >= phi^idx/sqrt5, log10 >= 0.20898764*idx - 0.3495 - 1
// seed d3 = t3 = A*L + B*M >= A*L >= L >= y_kmin >= ... 安全側: digits(seed) >= kmin*(0.20898764*(T-1) - 1.35) - 1
const LOGPHI = 0.2089876402499787;
// 正しい厳密下界: p_idx >= F_{idx+2} >= phi^{idx+1} より log10(eta) >= idx*LOGPHI (idx>=T-1)。
// L = y_k >= (eta^k - eta^-k)/(2*sqrt(D2)) >= 4*eta^k/(9*sqrt(D2)) (eta>=sqrt(D2)>=sqrt(10)>3)
// d3 = A*L + B*M >= A*L >= 9*L より log10(d3) >= kmin*idx*LOGPHI - 0.36 - 0.5*log10(Dpp)
let minLB = Infinity, minLBrow = null, minEst = Infinity, minEstRow = null;
for (const r of solv) {
  if (r.u * r.v === 1) continue;
  const idx = r.T - 1; // idx >= T-1（T 奇のとき 2T-1 さらに大きい）
  const lbDigits = r.kmin * idx * LOGPHI - 0.36 - 0.5 * Math.log10(r.Dpp);
  if (lbDigits < minLB) { minLB = lbDigits; minLBrow = { u: r.u, v: r.v, cs: r.cs, kmin: r.kmin, T: r.T, lbDigits }; }
  const est = r.kmin * (r.estEtaDigits || 0);
  if (est < minEst) { minEst = est; minEstRow = { u: r.u, v: r.v, cs: r.cs, kmin: r.kmin, T: r.T, estEtaDigits: r.estEtaDigits, estSeedDigits: est }; }
}
console.log('min rigorous LB digits: ' + minLB.toFixed(1) + ' at ' + JSON.stringify(minLBrow));
console.log('min heuristic est digits: ' + minEst.toFixed(0) + ' at ' + JSON.stringify(minEstRow));
// 材料化統計
const mat = solv.filter(r => r.seedInfo && r.seedInfo.mode === 'materialized');
console.log('materialized: ' + mat.length + ' validType=true: ' + mat.filter(r => r.seedInfo.validType).length + ' validType=false: ' + mat.filter(r => !r.seedInfo.validType).length);
console.log('boundsCheck allPass: ' + solv.filter(r => r.boundsCheck && r.boundsCheck.allPass).length + ' / ' + solv.length);
const d3min = mat.filter(r => r.u * r.v > 1).map(r => r.seedInfo.d3digits).sort((a, b) => a - b);
console.log('materialized d3digits (new families): min=' + d3min[0] + ' max=' + d3min[d3min.length - 1]);

// ---- slim 出版成果物 ----
// 1. solvable slim（全可解・型文字列は sha256+桁数のみ）
const solvSlim = solv.map(r => ({
  u: r.u, v: r.v, case: r.cs, A: r.A, B: r.B, Dpp: r.Dpp, T: r.T, kmin: r.kmin,
  estEtaDigits: r.estEtaDigits,
  primes: (r.primes || []).map(p => [p.p, p.pa, p.ord]),
  seed: r.seedInfo && r.seedInfo.mode === 'materialized'
    ? { mode: 'materialized', k: r.seedInfo.k, M_digits: r.seedInfo.M.length, L_digits: r.seedInfo.L.length, d3digits: r.seedInfo.d3digits, validType: r.seedInfo.validType, type_sha256_16: sha(r.seedInfo.type.join(',')) }
    : { mode: 'bounds' },
  boundsCheck: r.boundsCheck,
}));
fs.writeFileSync(path.join(OUT, 'solvable_2000_slim.json'), JSON.stringify(solvSlim, null, 1));
// 2. unsolvable compact JSONL
const lines = [];
for (const r of rows2000) {
  if (r.solvable !== false) continue;
  const pr = (r.primes || []).map(p => p.p + '^' + p.pa + ':' + p.ord + (p.ok ? 'e' : 'o')).join('|');
  lines.push(JSON.stringify({ u: r.u, v: r.v, cs: r.cs, Dpp: r.Dpp, T: r.T, obs: r.obstruction, ords: pr }));
}
fs.writeFileSync(path.join(OUT, 'unsolvable_2000_compact.jsonl'), lines.join('\n') + '\n');
// 3. summary
const summary = {
  note: 'self-seeding slope sweep, exact solvability via CRT half-order criterion + mod-w unit orbit cross-validation',
  counts: results,
  growth_per_interval_solvable: buckets,
  growth_cumulative_solvable: (() => { let acc = 0; const o = {}; for (const k of Object.keys(buckets)) { acc += buckets[k]; o[k] = acc; } return o; })(),
  kmin_stats_2000: { min: kmins[0], max: kmins[kmins.length - 1], median: kmins[Math.floor(kmins.length / 2)] },
  min_rigorous_seed_digit_LB: minLBrow,
  min_heuristic_seed_digits: minEstRow,
  materialized_2000: { n: mat.length, validTypeTrue: mat.filter(r => r.seedInfo.validType).length },
  boundsCheckAllPass_2000: solv.filter(r => r.boundsCheck && r.boundsCheck.allPass).length + '/' + solv.length,
};
fs.writeFileSync(path.join(OUT, 'sweep_summary.json'), JSON.stringify(summary, null, 1));
console.log('slim outputs written');
console.log('sizes: ' + ['solvable_2000_slim.json', 'unsolvable_2000_compact.jsonl', 'sweep_summary.json'].map(f => f + '=' + fs.statSync(path.join(OUT, f)).size).join(' '));
