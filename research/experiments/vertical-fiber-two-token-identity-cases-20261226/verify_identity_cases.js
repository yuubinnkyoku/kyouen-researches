#!/usr/bin/env node
// verify_identity_cases.js
// fit鎖恒等式の記号ケース (深merge行・上側tail領域) の機械確認。決定性 node 移植版。
// 使い方: node verify_identity_cases.js
// 期待値は output/audit.json の実測値 (TSサンドボックス 2026-12-26)。
// 手証明 (report.md) が全パラメータをカバーするため、本スクリプトは確認用。

'use strict';

function odd(n) { return n % 2 !== 0; }
function qOdd(k) { return odd(k) ? k : k - 1; }

// merge行ボディ: S=x+y のみに依存するパターン (K3490 merge分岐)
function P(S, R) {
  if (R <= 0) return 0;
  if (odd(R) && R <= qOdd(S)) return 2;
  if (odd(S) && R >= qOdd(S) + 1) return 1;
  return 0;
}

function mex(vals) {
  const seen = [false, false, false, false, false];
  for (const v of vals) seen[v] = true;
  let m = 0; while (seen[m]) m++;
  return m;
}

// check 1: 帰着命題 (*)  mex{P_{S-1}(R-1), 1^P_S(R-1)} = P_S(R)
function checkReduced() {
  let points = 0, bad = 0;
  for (let S = 2; S <= 1000; S++) {
    for (let R = 1; R <= 2000; R++) {
      points++;
      const A = P(S - 1, R - 1);
      const C = 1 ^ P(S, R - 1);
      if (mex([A, C]) !== P(S, R)) bad++;
    }
  }
  return { points, bad };
}

// check 2: 深merge行 (x<=z-y-2) の完全恒等式。本体merge分岐値で子を評価:
// A=B=P_{S-1}(R-1) (x=y の合流子も和 S-1)、C=1^P_S(R-1)
function checkDeepMerge() {
  let points = 0, bad = 0;
  for (let y = 1; y <= 60; y++) {
    for (let z = 2 * y + 2; z <= 2 * y + 62; z++) {
      for (let x = y; x <= z - y - 2; x++) {
        const S = x + y;
        for (let R = 1; R <= S + 60; R++) {
          points++;
          const A = P(S - 1, R - 1);
          const B = P(S - 1, R - 1);
          const C = 1 ^ P(S, R - 1);
          if (mex([A, B, C]) !== P(S, R)) bad++;
        }
      }
    }
  }
  return { points, bad };
}

// check 3: 上側tail断片 (R>=x+z+y+2)。子はtail分岐のパリティ値で、すべて 1^t
function checkUpperTail() {
  let points = 0, bad = 0;
  for (let y = 1; y <= 50; y++) {
    for (let x = y; x <= y + 30; x++) {
      for (let z = 0; z <= 40; z++) {
        const t = (x + y) % 2;
        for (let R = x + z + y + 2; R <= x + z + y + 30; R++) {
          points++;
          const A = (x === y) ? 1 : (x - 1 + y) % 2;
          const B = (x + y - 1) % 2;
          const C = 1 ^ t;
          if (mex([A, B, C]) !== t) bad++;
        }
      }
    }
  }
  return { points, bad };
}

const EXPECTED = {
  reduced_lemma: { points: 1998000, bad: 0 },
  deep_merge_full: { points: 15997860, bad: 0 },
  upper_tail_fragment: { points: 1842950, bad: 0 },
};

const results = {
  reduced_lemma: checkReduced(),
  deep_merge_full: checkDeepMerge(),
  upper_tail_fragment: checkUpperTail(),
};

let ok = true;
for (const k of Object.keys(EXPECTED)) {
  const exp = EXPECTED[k], got = results[k];
  const pass = exp.points === got.points && exp.bad === got.bad && got.bad === 0;
  ok = ok && pass;
  console.log(k + ': points=' + got.points + ' bad=' + got.bad +
    ' expected(points=' + exp.points + ', bad=' + exp.bad + ') ' + (pass ? 'PASS' : 'FAIL'));
}
console.log(ok ? 'ALL PASS' : 'FAIL');
process.exit(ok ? 0 : 1);
