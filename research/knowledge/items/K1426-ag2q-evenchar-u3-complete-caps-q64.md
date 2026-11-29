---
id: K1426
title: "AG(2,64) に u=3 の完全 cap が存在する (K1425 予想C1' の反例)"
kind: proposition
status: proved
topics: [grundy, geometry]
aliases:
- complete caps with u=3 exist in AG(2,64) (3 witnesses independently verified), refuting the conjecture C1-prime that complete caps of AG(2,2^h) have u<=2
- q=64 greedy sample 1,055,000 restarts: u-hist {0:1034693, 1:20145, 2:146, 3:3}, u>=4 zero samples
relations:
- type: refutes
  target: K1425
  note: K1425 予想C1' (完全 cap ⟹ u≤2) を h=6 で反例により閉じる。極大⟺完全の初等同値と K1425 witness は無傷。
- type: related
  target: K1424
  note: 定理A/B (u=0/2 ⟺ PG 完全 arc 対応) は無傷。u≥3 型は対応の外の経路。
- type: related
  target: K1416
  note: q=64 完全 cap 境界 13..23 との整合 (greedy 最小到達 23)。
artifacts:
- path: research/experiments/ag2q-evenchar-u3-complete-caps-q64-20261129/PROOF.md
  role: proof
  note: 主張・帰結・統計・較正 (sha f44473b6)
- path: research/experiments/ag2q-evenchar-u3-complete-caps-q64-20261129/out/witness_u3.json
  role: data
  note: u=3 完全 cap witness 3件 (サイズ27/26/25)
- path: research/experiments/ag2q-evenchar-u3-complete-caps-q64-20261129/out/verify_u3_out.json
  role: data
  note: 独立検証 3/3 PASS (cap・完全・u=3)
- path: research/experiments/ag2q-evenchar-u3-complete-caps-q64-20261129/out/out_q64b.json
  role: data
  note: "[HEURISTIC] greedy 50000 restarts (seed 65) を含む q64 標本群"
scope: AG(2,64) の構成的存在。統計は標本であり全称主張ではない。
evidence: witness 3件の独立実装検証 (3/3 PASS) + engine 較正 (q16/q32 出版値と完全一致)。fetch-back 21/21 byte-exact。
---

# u=3 完全 cap の存在 (K1425 C1' 反例)

## 主張 [VERIFIED-WITNESS・構成的]

AG(2,64) = GF(2^6) (modulus 0x43) に u=3 の完全 cap が存在する:
サイズ27 (seed 65)・サイズ26 (seed 65)・サイズ25 (seed 67) の3 witness。
いずれも独立検証器 (全ペア secant 列挙・生成器とコード共有なし) で
cap 性・完全性・u=3 が PASS。

## 帰結

- **K1425 予想C1'「AG(2,2^h) の完全 cap は u≤2」は反例で閉じる (h=6)**。
- q=4,8 全数観測 (u∈{0,2})・q16/32 標本 (u≤2) は有限事実として有効。
- K1424 定理A/B は無傷。未決定方向に明らかなパターンなし
  (witness: {∞,19,23}, {42,60,63}, {5,52,53})。

## [HEURISTIC] q=64 greedy 標本

計1,055,000 restarts (seed 64/65/66/67, 決定的 Node 移植 engine)。
u-hist {0:1034693, 1:20145, 2:146, 3:3}, u≥4 ゼロ標本 (非存在主張ではない)。
u=3 出現率 ≈ 2.8e-6/restart。完全 cap サイズ 23..31。

## 較正

engine は K1425 greedy_u.py の忠実移植 (CPython MT19937 + shuffle bit-exact)。
q16/q32 の u-hist・size_u が出版 out_greedy_u.json と完全一致。
fresh_run.sh FRESH-RUN OK。

## 残る開放

u_max(h) の挙動 (h≤3: 2, h=4,5: ≤2 標本, h=6: ≥3 witness)、u≥4 の存在、
q=128 探索、u 型別 (u=1/2/3) 完全 cap の分類・計数。

標準 11×11 空盤・19 roots・二石root・第三手・S2・全closure class は全時点
UNKNOWN・verdict 不消費 (本成果は有限幾何 bookkeeping)。
