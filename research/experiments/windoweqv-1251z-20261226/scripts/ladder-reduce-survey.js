#!/usr/bin/env node
// ladder-reduce-survey.js — LADDER-REDUCE 全量サーベイ (h≡3 mod 4, h<=HMAX)
// ladder-reduce-verify.js と同一の候補生成・同一の検証項目だが、
// 違反・失敗の全レコードを切らさず JSON 出力する。
'use strict';
const { repRoster, goodPairsFromRoster, isqrtN, whyTB } = require('./ksmall-lib.js');
const { factorBig } = require('./lib-extra.js');

function gcdBigB(a, b) { while (b) { [a, b] = [b, a % b]; } return a; }

function famBand(h) {
  const A = BigInt(h + 1);
  const Q = 2n * BigInt(h) * BigInt(h) + 2n * BigInt(h) + 1n;
  const N = A * Q;
  const fac = factorBig(N);
  const ps = [...fac.entries()];
  const divs = [];
  (function rec(i, d) {
    if (i === ps.length) { divs.push(d); return; }
    const [p, e] = ps[i];
    for (let k = 0; k <= e; k++) rec(i + 1, d * p ** BigInt(k));
  })(0, 1n);
  let v2A = 0n, aa = A;
  while (aa % 2n === 0n) { aa /= 2n; v2A++; }
  const out = [];
  for (const F of divs) {
    if (F < 2n * A) continue;
    if (F * F >= N) continue;
    let v2F = 0n, ff = F;
    while (ff % 2n === 0n) { v2F++; ff /= 2n; }
    if (v2F < 1n || v2F > v2A - 1n) continue;
    if (gcdBigB(F - 1n, BigInt(h)) !== 1n) continue;
    const G = N / F;
    const t = Number(F - A), b = Number(G - A);
    out.push({ F: F.toString(), t, b });
  }
  return out;
}

const HMAX = Number(process.argv[2] || 999);
const OUT = process.argv[3] || null;
const stats = { HMAX, bands: 0, cand: 0, wit: 0, fail: 0,
  ngpDist: {}, failModes: {}, violByKind: {},
  failures: [], ngpNeIc: [], witIc3Mismatch: 0, y3Fail: 0, orderFail: 0, a3Fail: 0, discFail: 0 };
const t0 = Date.now();

for (let h = 3; h <= HMAX; h += 4) {
  const cands = famBand(h);
  if (!cands.length) continue;
  stats.bands++;
  for (const c of cands) {
    stats.cand++;
    const { t, b } = c;
    const q0 = 2 * h;
    const P = BigInt(t) * BigInt(b);
    const A1 = P + BigInt(h * h);
    const kx = Number(A1 % BigInt(q0));
    const y2 = (b + t) / 2;
    const k = h + 1;
    const y3closed = BigInt(k) * BigInt(h) - BigInt(y2);
    const A3closed = A1 - 2n * BigInt(k) * BigInt(h * h);
    const U = BigInt(t + h) * BigInt(b + h);
    const m = P / BigInt(k);
    const n = 2n * BigInt(k) * BigInt(h * h);
    const s = (n > m) ? (n - m) : (m - n);
    const disc = U * U - 8n * BigInt(h * h) * P;
    const sq = isqrtN(disc);
    if (sq * sq !== disc || sq !== s) { stats.discFail++; stats.violByKind['disc'] = (stats.violByKind['disc']||0)+1; continue; }
    const base = P + BigInt(h * h) - BigInt(h) * BigInt(BigInt(t) + BigInt(b));
    const numP = base + s, numM = base - s;
    const intP = numP % BigInt(4 * h) === 0n;
    const intM = numM % BigInt(4 * h) === 0n;
    const y3plus = intP ? numP / BigInt(4 * h) : null;
    const y3cfm = y3plus !== null && y3plus === y3closed;
    const ordOK = (BigInt(t + b) < BigInt(k) * BigInt(h)) && (BigInt(b) < BigInt(k) * BigInt(h));
    const d = whyTB(h, t, b);
    const isWit = d.branches && d.branches.some(br => br.stage === 'WITNESS');
    const roster = repRoster(h, t, b);
    const pairs = goodPairsFromRoster(roster, h);
    const inClass = pairs.filter(([o]) => {
      const r = Number(o % BigInt(q0));
      return r === kx || r === (q0 - kx) % q0;
    });
    stats.ngpDist[pairs.length] = (stats.ngpDist[pairs.length] || 0) + 1;
    if (pairs.length !== inClass.length) {
      stats.violByKind['ngp!=inClass'] = (stats.violByKind['ngp!=inClass']||0)+1;
      stats.ngpNeIc.push({ h, t, b, ngp: pairs.length, ic: inClass.length, isWit: !!isWit });
    }
    if (!y3cfm) { stats.y3Fail++; stats.violByKind['y3-closed-form-fail'] = (stats.violByKind['y3-closed-form-fail']||0)+1; }
    if (!ordOK) { stats.orderFail++; stats.violByKind['order-not-auto'] = (stats.violByKind['order-not-auto']||0)+1; }
    if (isWit !== (inClass.length === 3)) { stats.witIc3Mismatch++; stats.violByKind['wit<->ic3'] = (stats.violByKind['wit<->ic3']||0)+1; }
    if (isWit) stats.wit++;
    else {
      stats.fail++;
      const br = d.branches && d.branches[0];
      let mode = br ? br.stage : 'no-branch';
      if (mode === 'classSize') mode += ':' + inClass.length;
      stats.failModes[mode] = (stats.failModes[mode] || 0) + 1;
      let a3ok = null;
      if (br && br.y3 !== undefined) {
        const A3v = A1 - 2n * BigInt(h) * (BigInt(y2) + BigInt(br.y3));
        a3ok = A3v === A3closed;
        if (!a3ok) { stats.a3Fail++; stats.violByKind['A3-closed-form-fail'] = (stats.violByKind['A3-closed-form-fail']||0)+1; }
      }
      stats.failures.push({ h, t, b, stage: br ? br.stage : null, ic: inClass.length, ngp: pairs.length, intP, intM, a3ok });
    }
  }
}
stats.ms = Date.now() - t0;
const out = JSON.stringify(stats, null, 1);
if (OUT) require('fs').writeFileSync(OUT, out + '\n');
else console.log(out);
