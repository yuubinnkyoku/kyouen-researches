#!/usr/bin/env node
// ladder-census.js — LADDER-CLASS 仮説の全候補検証（Family A・j=1）:
//   h ≡ 3 (mod 4) の全帯で window+parity+A1odd+primitivity+kdiv+mn を
//   通過した全 pre-ladder 候補 (h, F) について:
//     (L1) num+ = A1 − h(t+b) + s ≡ 0 (mod 4h)（sgn+1 の y3 は常に整数）
//     (L2) num− = A1 − h(t+b) − s ≢ 0 (mod 4h)
//     (L3) verdict（verifyTB で witness）⟺ inClass = 3
//     (L4) 失敗はすべてクラス過剰（inClass > 3）で他の段階には落ちない
//   を検証し、inClass・goodPairs・失敗例の全リストを出力する。
// 使い方: node ladder-census.js HMAX
'use strict';
const L = require('/home/user/work/kit/kfam-1113z-20261226/scripts/ksmall-lib.js');
const gcd = L.gcd;

function divisors(n) {
  const ds = [];
  for (let d = 1; d * d <= n; d++) if (n % d === 0) { ds.push(d); if (d * d !== n) ds.push(n / d); }
  return ds;
}

const hmax = +process.argv[2];
let nCand = 0, nWit = 0, l1viol = 0, l2viol = 0, l3viol = 0, l4viol = 0;
const fails = [];        // verdict=FAIL の全例
const inClassDist = {};  // verdict WITNESS の inClass 分布
let witnessICnot3 = 0, failIC3 = 0, failStageOther = 0;
for (let h = 3; h <= hmax; h += 4) {
  const A = h + 1, k = A;
  const N = k * (k * k + (k - 1) * (k - 1));
  for (const F of divisors(N)) {
    const G = N / F;
    if (G <= F) continue;
    const t = F - A, b = G - A;
    if (t <= h || b <= t) continue;
    if ((t - b) % 2 !== 0) continue;
    const A1 = t * b + h * h;
    if (A1 % 2 !== 1) continue;
    const q0 = 2 * h, kx = ((A1 % q0) + q0) % q0;
    if (kx === 0 || gcd(kx, q0) !== 1) continue;
    if ((t * b) % k !== 0) continue;
    const m = (t * b) / k, n = 2 * k * h * h, U = (t + h) * (b + h);
    if (m + n !== U || m < 1) continue;
    nCand++;
    // (L1)/(L2): y3 の積分性
    const P = BigInt(t) * BigInt(b);
    const UU = BigInt(U);
    const disc = UU * UU - 8n * BigInt(h) * BigInt(h) * P;
    const s = L.isqrtN(disc);
    if (s * s !== disc) { l1viol++; console.error('disc-square viol h=' + h + ' F=' + F); continue; }
    const base = P + BigInt(h * h) - BigInt(h) * BigInt(t + b);
    const numP = base + s, numM = base - s;
    const pOK = numP % BigInt(4 * h) === 0n;
    const mOK = numM % BigInt(4 * h) === 0n;
    // inClass
    const roster = L.repRoster(h, t, b);
    const pairs = L.goodPairsFromRoster(roster, h);
    const inClass = pairs.filter(([o]) => {
      const r = Number(o % BigInt(q0));
      return r === kx || r === (q0 - kx) % q0;
    }).length;
    const res = L.verifyTB(h, t, b);
    const verdict = res.length > 0 ? 'WITNESS' : 'FAIL';
    if (verdict === 'WITNESS') nWit++;
    // L1: witness または失敗かを問わず num+ は 4h で割れるべき
    if (!pOK) { l1viol++; console.error('L1 viol h=' + h + ' F=' + F + (verdict === 'WITNESS' ? ' (WIT!)' : '')); }
    // L2: num− は割れないべき
    if (mOK) { l2viol++; console.error('L2 viol h=' + h + ' F=' + F); }
    // L3: verdict ⟺ inClass=3
    if (verdict === 'WITNESS' && inClass !== 3) { l3viol++; witnessICnot3++; console.error('L3 viol (wit ic=' + inClass + ') h=' + h + ' F=' + F); }
    if (verdict === 'FAIL' && inClass === 3) { l3viol++; failIC3++; console.error('L3 viol (fail ic=3) h=' + h + ' F=' + F); }
    if (verdict === 'FAIL') {
      fails.push({ h, F, t, b, kx, inClass, goodPairs: pairs.length, v2F: 31 - Math.clz32(F & -F) });
      // L4: 失敗が classSize 以外で落ちていないか（whyTB で確認）
      const why = L.whyTB(h, t, b);
      const st = why.branches ? why.branches.map(x => x.stage) : [why.stage];
      const okStages = st.every(x => x === 'classSize' || x === 'y3-int' || x === 'y3-order' || x === 'A3<A2' || x === 'y3<half');
      if (!okStages) { l4viol++; console.error('L4 viol stages=' + st.join('+') + ' h=' + h + ' F=' + F); }
    } else {
      inClassDist[inClass] = (inClassDist[inClass] || 0) + 1;
    }
  }
}
const summary = { hmax, nCand, nWit, nFail: fails.length, l1viol, l2viol, l3viol, l4viol, witnessICnot3, failIC3, witnessInClassDist: inClassDist, failInClassDist: fails.reduce((d, f) => { d[f.inClass] = (d[f.inClass] || 0) + 1; return d; }, {}) };
console.log(JSON.stringify(summary));
for (const f of fails) console.log(JSON.stringify(f));
