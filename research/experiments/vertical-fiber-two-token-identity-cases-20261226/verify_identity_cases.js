#!/usr/bin/env node
// verify_identity_cases.js
// fit鎖恒等式の記号ケース (深merge行・境界merge行・上側tail領域) の機械確認。決定性 node 移植版。
// 使い方: node verify_identity_cases.js
// 期待値は output/audit.json の実測値 (TSサンドボックス 2026-12-26)。
// 手証明 (report.md) が全パラメータをカバーするため、本スクリプトは確認用。
// check 4-7 はrepo実ボディ (makeOdd/makeEven, verify_all_y_census.js と同一) で子を評価する。

'use strict';

function odd(n) { return n % 2 !== 0; }
function qOdd(k) { return odd(k) ? k : k - 1; }
function bk(off, k) { return 1 <= off && off <= 2 * k - 1 && odd(off); }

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

// ---------- repo bodies (identical to verify_all_y_census.js) ----------
function makeOdd(Y) {
  function inT(z, x, R) {
    if (R <= 0) return false;
    if (x <= z - Y - 1) { const S = x + Y; return odd(R) && R <= qOdd(S); }
    const d = x - z, o = R - z;
    if (d === -Y) {
      const cap = odd(z) ? z + Y - 1 : z + Y;
      if (odd(R) && R <= (odd(z) ? z : z - 1)) return true;
      if (odd(z)) return o % 2 === 0 && 2 <= o && o <= cap - z;
      return odd(o) && 1 <= o && o <= cap - z;
    }
    if (odd(z)) {
      const ladder = odd(R) && R <= z;
      if ((d + 3 * Y) % 4 === 0) { const op = (d + 3 * Y) / 2; if (Y + 1 <= op && op <= 2 * Y && R === z + op) return true; }
      if (d === Y + 1) return ladder || (o % 2 === 0 && 2 * Y <= o && o <= x + Y);
      if (d >= Y + 2) return ladder || R === z + 2 * Y;
      return ladder;
    }
    const ladder = odd(R) && R <= z - 1;
    if ((d + 3 * Y) % 4 === 2) { const op = (d + 3 * Y) / 2; if (Y + 1 <= op && op <= 2 * Y && R === z + op) return true; }
    if (d === Y + 1) return ladder || (odd(o) && 2 * Y + 1 <= o && o <= x + Y);
    if (d >= Y + 2) return ladder || R === z + 2 * Y + 1;
    return ladder;
  }
  function inP(z, x, R) {
    if (R <= 0) return false;
    if (x <= z - Y - 1) { const S = x + Y; return odd(S) && R >= qOdd(S) + 1; }
    const d = x - z, off = R - z;
    const bY = bk(off, Y);
    const bandBase = off % 2 === 0 && 2 * Y + 2 <= off && off <= x + Y;
    const bandInt = off % 2 === 0 && 2 * Y + 2 <= off && off <= x + Y - 1;
    const tail = x % 2 === 0 && R >= x + z + Y + 1;
    if (odd(z)) {
      if (-Y <= d && d <= Y && odd(d)) { const k = Math.floor((d + 3 * Y + 1) / 4); return bk(off, k) || off >= 2 * k + 1; }
      if (d === Y + 1) return bY;
      if (d >= Y + 2) { if (d % 2 === 0) return bY || bandBase; return bY || bandInt || tail; }
      return bk(off, Math.floor((d + 3 * Y + 1) / 4));
    }
    if (d === -Y) return false;
    if (d === Y + 1) return bY || bandInt || tail;
    if (d >= Y + 2) { if (odd(d)) return bY || bandBase; return bY || bandInt || tail; }
    if (d % 2 === 0) { const k = Math.floor((d + 3 * Y - 1) / 4); return bk(off, k) || off >= 2 * k + 1; }
    return bk(off, Math.floor((d + 3 * Y + 1) / 4));
  }
  return function (z, x, R) {
    if (R <= 0) return 0;
    if (inT(z, x, R)) return 2;
    if (inP(z, x, R)) return 1;
    return 0;
  };
}

function makeEven(Y) {
  function inT(z, x, R) {
    if (R <= 0) return false;
    if (x <= z - Y - 1) { const S = x + Y; return odd(R) && R <= qOdd(S); }
    const d = x - z, o = R - z;
    if (d === -Y) {
      if (odd(R) && R <= (odd(z) ? z : z - 1)) return true;
      if (odd(z)) return o % 2 === 0 && 2 <= o && o <= Y;
      return odd(o) && 1 <= o && o <= Y - 1;
    }
    if (odd(z)) {
      const ladder = odd(R) && R <= z;
      if ((d + 3 * Y) % 4 === 0 && -Y + 4 <= d && d <= Y) { if (R === z + (d + 3 * Y) / 2) return true; }
      if (d === Y + 1) return ladder || (o % 2 === 0 && 2 * Y <= o && o <= x + Y);
      if (d >= Y + 2) return ladder || R === z + 2 * Y;
      return ladder;
    }
    const ladder = odd(R) && R <= z - 1;
    if ((d + 3 * Y) % 4 === 2 && -Y + 2 <= d && d <= Y - 2) { if (R === z + (d + 3 * Y) / 2) return true; }
    if (d === Y + 1) return ladder || (odd(o) && 2 * Y + 1 <= o && o <= x + Y);
    if (d >= Y + 2) return ladder || R === z + 2 * Y + 1;
    return ladder;
  }
  function inP(z, x, R) {
    if (R <= 0) return false;
    if (x <= z - Y - 1) { const S = x + Y; return odd(S) && R >= qOdd(S) + 1; }
    const d = x - z, off = R - z;
    const bY = bk(off, Y);
    const band = off % 2 === 0 && 2 * Y + 2 <= off && off <= x + Y;
    const tail = odd(x) && R >= x + z + Y + 1;
    if (odd(z)) {
      if (-Y <= d && d <= Y && d % 2 === 0) {
        const k = Math.floor((d + 3 * Y + 2) / 4);
        const th = 2 * k + (((d + 3 * Y) % 4 === 0) ? 1 : 0);
        return bk(off, k) || off >= th;
      }
      if (-Y + 1 <= d && d <= Y - 1 && odd(d)) return bk(off, Math.floor((d + 3 * Y + 1) / 4));
      if (d === Y + 1) return bY;
      return bY || band || tail;
    }
    if (d === -Y) return false;
    if (-Y + 1 <= d && d <= Y - 1 && odd(d)) { const k = Math.floor((d + 3 * Y - 1) / 4); return bk(off, k) || off >= 2 * k + 1; }
    if (-Y + 2 <= d && d <= Y && d % 2 === 0) return bk(off, Math.floor((d + 3 * Y + 1) / 4));
    return bY || band || tail;
  }
  return function (z, x, R) {
    if (R <= 0) return 0;
    if (inT(z, x, R)) return 2;
    if (inP(z, x, R)) return 1;
    return 0;
  };
}

function bodyFor(y) { return odd(y) ? makeOdd(y) : makeEven(y); }

// ---------- checks ----------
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

// check 4: 境界merge行 (x=z-y-1) の恒等式。実ボディで子を評価 (end-to-end)
function checkBoundaryMerge() {
  let points = 0, bad = 0;
  for (let y = 1; y <= 40; y++) {
    const body = bodyFor(y), prev = bodyFor(y - 1);
    for (let z = 2 * y + 1; z <= 2 * y + 61; z++) {
      const x = z - y - 1;
      const S = x + y;
      for (let R = 1; R <= S + 80; R++) {
        points++;
        const A = (x === y) ? prev(z, y, R - 1) : body(z, x - 1, R - 1);
        const B = prev(z, x, R - 1);
        const opts = [A, B];
        if (z >= 1) opts.push(1 ^ body(z - 1, x, R - 1));
        if (mex(opts) !== body(z, x, R)) bad++;
      }
    }
  }
  return { points, bad };
}

// check 5: 対角閉形式 D_y(S,R') (report.md定理3) の実ボディ照合
function checkDiagonalClosedForm() {
  let points = 0, bad = 0;
  for (let y = 1; y <= 40; y++) {
    const body = bodyFor(y);
    for (let S = 2 * y; S <= 2 * y + 60; S++) {
      const x = S - y;
      for (let R2 = 0; R2 <= S + 80; R2++) {
        points++;
        const o = R2 - S;
        let D;
        if (S % 2 === 0) {
          const top = odd(y) ? y : y - 1;
          const T = (odd(R2) && R2 <= S - 1) || (odd(o) && 1 <= o && o <= top);
          D = T ? 2 : 0;
        } else {
          const top = odd(y) ? y - 1 : y;
          const T = (odd(R2) && R2 <= S) || (o % 2 === 0 && 2 <= o && o <= top);
          let Pv = false;
          if (odd(y)) Pv = (odd(o) && 1 <= o && o <= y - 2) || o >= y;
          else { const th = (y % 4 === 0) ? y + 1 : y; Pv = (odd(o) && 1 <= o && o <= y - 1) || o >= th; }
          D = T ? 2 : (Pv ? 1 : 0);
        }
        if (D !== body(S, x, R2)) bad++;
      }
    }
  }
  return { points, bad };
}

// check 6: 対角行 (x=z-y) の恒等式。実ボディで子を評価 (end-to-end)
function checkDiagonalRows() {
  let points = 0, bad = 0;
  for (let y = 1; y <= 40; y++) {
    const body = bodyFor(y), prev = bodyFor(y - 1);
    for (let z = 2 * y; z <= 2 * y + 60; z++) {
      const x = z - y;
      for (let R = 1; R <= z + 80; R++) {
        points++;
        const A = (x === y) ? prev(z, y, R - 1) : body(z, x - 1, R - 1);
        const B = prev(z, x, R - 1);
        const opts = [A, B, 1 ^ body(z - 1, x, R - 1)];
        if (mex(opts) !== body(z, x, R)) bad++;
      }
    }
  }
  return { points, bad };
}

// check 7: d=-Y+1 閉形式 E_y(z',R') (report.md定理4) の実ボディ照合
function checkEClosedForm() {
  let points = 0, bad = 0;
  for (let y = 1; y <= 40; y++) {
    const body = bodyFor(y);
    for (let z2 = 2 * y - 1; z2 <= 2 * y + 60; z2++) {
      const x = z2 - y + 1;
      for (let R2 = 0; R2 <= z2 + 80; R2++) {
        points++;
        const off = R2 - z2;
        const T = odd(R2) && R2 <= z2 - (odd(z2) ? 0 : 1);
        let Pv = false;
        if (odd(y)) {
          if (odd(z2)) Pv = odd(off) && 1 <= off && off <= y;
          else Pv = (odd(off) && 1 <= off && off <= y - 2) || off >= y;
        } else {
          if (odd(z2)) Pv = odd(off) && 1 <= off && off <= y - 1;
          else Pv = (odd(off) && 1 <= off && off <= y - 1) || off >= y + 1;
        }
        const E = T ? 2 : (Pv ? 1 : 0);
        if (E !== body(z2, x, R2)) bad++;
      }
    }
  }
  return { points, bad };
}

const EXPECTED = {
  reduced_lemma: { points: 1998000, bad: 0 },
  deep_merge_full: { points: 15997860, bad: 0 },
  upper_tail_fragment: { points: 1842950, bad: 0 },
  boundary_merge_identity: { points: 368440, bad: 0 },
  diagonal_closed_form: { points: 370880, bad: 0 },
  diagonal_rows_identity: { points: 368440, bad: 0 },
  e_closed_form: { points: 375720, bad: 0 },
};

const results = {
  reduced_lemma: checkReduced(),
  deep_merge_full: checkDeepMerge(),
  upper_tail_fragment: checkUpperTail(),
  boundary_merge_identity: checkBoundaryMerge(),
  diagonal_closed_form: checkDiagonalClosedForm(),
  diagonal_rows_identity: checkDiagonalRows(),
  e_closed_form: checkEClosedForm(),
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
