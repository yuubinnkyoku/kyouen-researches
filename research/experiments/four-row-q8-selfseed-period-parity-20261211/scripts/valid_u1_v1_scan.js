#!/usr/bin/env node
// valid_u1_v1_scan.js — 補題V3 の有限全称確認（u=1 または v=1 の有効候補の完全列挙）
//
// K2146/K2148 掃引と同一の有効性条件（gcd(u,v)=1・B>0・gcd(A',B)=1・A=3A'>3B・
// D''=P/8 非平方・有効性区間 valid1/2/3）を u=1（v=1..UV）・v=1（u=1..UV）に適用し、
// 有効候補がちょうど {(1,1,2), (1,3,1)}（w ∈ {1,3}）であることを確認する。
// （case2 u=1 は v>=2 で valid1 不成立・case1 u=1 は v=3 のみ・v=1 は (1,1) のみ）
// w=3 は 3 ≢ 1 (mod 4) なので localOK 不成立 ⟹ 補題V3:
//   localOK ∧ w>1 ⟹ u,v >= 2 ⟹（原始性より）w は2つ以上の相異なる素因数を持つ。
//
// 出力: 結果 JSON（stdout）+ exit code（0 = 期待どおり）
'use strict';
function gcdN(a, b) { while (b) { const t = a % b; a = b; b = t; } return a; }
function isqrtBig(n) { if (n < 0n) throw new Error('neg'); let x = n, y = (n + 1n) / 2n; while (y < x) { x = y; y = (y + n / y) / 2n; } return x; }

const UV = parseInt(process.env.UV || '2000', 10);
const valid = [];
let tested = 0;
for (let u = 1; u <= UV; u++) {
  for (let v = 1; v <= UV; v++) {
    if (u !== 1 && v !== 1) continue; // u=1 または v=1 のみ
    tested++;
    for (const cs of [1, 2]) {
      let Ap, Bb;
      if (cs === 1) { Ap = 2 * u * u + v * v; Bb = v * v - 2 * u * u; }
      else { Ap = u * u + 2 * v * v; Bb = 2 * v * v - u * u; }
      if (Bb <= 0) continue;
      if (gcdN(u, v) !== 1) continue;
      if (gcdN(Ap, Bb) !== 1) continue;
      const A = 3 * Ap, B = Bb;
      if (A <= 3 * B) continue;
      const Q = Ap * Ap - Bb * Bb, P = A * A - B * B;
      if (Q !== 8 * u * u * v * v) { console.error('param check failed'); process.exit(2); }
      if (P % 8 !== 0) { console.error('P%8 failed'); process.exit(2); }
      const Dpp = P / 8;
      const sq = isqrtBig(BigInt(Dpp));
      if (sq * sq === BigInt(Dpp)) continue;
      const Ab = BigInt(A), Bg = BigInt(B), Pb = BigInt(P), Qb = BigInt(Q);
      const valid1 = Pb * Bg * Bg < Qb * Ab * Ab;
      const valid2 = Pb * (Ab - 3n * Bg) * (Ab - 3n * Bg) < 9n * Qb * (Ab - Bg) * (Ab - Bg);
      const valid3 = 9n * Qb * (Ab + Bg) * (Ab + Bg) < Pb * (Ab + 3n * Bg) * (Ab + 3n * Bg);
      if (!(valid1 && valid2 && valid3)) continue;
      valid.push({ u, v, cs, w: u * v, A, B, Dpp });
    }
  }
}
const expect = JSON.stringify([{ u: 1, v: 1, cs: 2 }, { u: 1, v: 3, cs: 1 }]);
const got = JSON.stringify(valid.map((c) => ({ u: c.u, v: c.v, cs: c.cs })));
const ok = got === expect;
console.log(JSON.stringify({ UV, testedCandidates: tested, valid: valid.map((c) => ({ u: c.u, v: c.v, cs: c.cs, w: c.w })), expectExactly: JSON.parse(expect), ok }, null, 1));
process.exit(ok ? 0 : 1);
