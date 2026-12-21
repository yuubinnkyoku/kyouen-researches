---
id: K1425
title: "AG(2,16)/AG(2,32) に u=1 の完全 cap が存在する (K1424 予想C1 の反例) — 極大cap⟺完全cap"
kind: proposition
status: proved
topics: [grundy, geometry]
aliases:
- maximal cap iff complete cap (elementary equivalence)
- complete caps with u=1 exist in AG(2,16) and AG(2,32) (witnesses verified), refuting the conjecture that complete caps always have u in {0,2}
- new open conjecture C1-prime: complete caps of AG(2,2^h) have u<=2
relations:
- type: refutes
  target: K1424
  note: K1424 予想C1 (完全 cap ⟹ u∈{0,2}) を h=4,5 で反例により閉じる。K1424 定理A/B は無傷。
- type: related
  target: K1410
  note: q=16 最小完全サイズ 9 の再現較正。
- type: related
  target: K1419
  note: q=16 サイズ18 (q+2) 完全 cap 全部 u=0 (hyperoval 外部切断) の再現較正。
- type: refuted-by
  target: K1426
  note: 予想C1' は K1426 (AG(2,64) の u=3 完全 cap witness 3件・独立検証) で反例により閉じる。
artifacts:
- path: research/experiments/ag2q-evenchar-u1-complete-caps-20261129/PROOF.md
  role: proof
  note: 極大⟺完全の証明・主張・帰結・C1' (sha e2d180c3)
- path: research/experiments/ag2q-evenchar-u1-complete-caps-20261129/out/witnesses_u1.json
  role: data
  note: witness 3件 (q16 size10 ×2, q32 size16)
- path: research/experiments/ag2q-evenchar-u1-complete-caps-20261129/out/verify_witness_u1.json
  role: data
  note: 独立検証 3/3 PASS (全ペア secant 列挙・別構造実装)
- path: research/experiments/ag2q-evenchar-u1-complete-caps-20261129/out/out_greedy_u.json
  role: data
  note: [HEURISTIC] greedy 統計 q16 20000 / q32 4000 restarts
scope: AG(2,16), AG(2,32) の構成的存在 (全称否定は C1 のみ)。統計は標本。
evidence: 極大性⟺完全性の初等同値 + witness の独立実装検証 (cap・完全・u=1)。fetch-back 9/9 byte-exact。
---

# u=1 完全 cap の存在 (K1424 C1 反例)

## 極大 cap ⟺ 完全 cap [PROVEN・全称]

p∉S が加可能 ⟺ p を通る全直線が S と ≤1 点 ⟺ p がどの secant 上にもない。
ゆえ「全ての外部点が secant 上」(完全) ⟺「加可能点なし」(極大)。

## 主張 [PROVEN・構成的]

- AG(2,16): サイズ10・u=1 の完全 cap が存在 (witness: witnesses_u1.json)。
- AG(2,32): サイズ16・u=1 の完全 cap が存在。
- いずれも独立実装 (全ペア secant 列挙) で cap 性・完全性・u=1 を検証 PASS。

## 帰結

- **K1424 予想C1 (AG(2,2^h) 完全 cap ⟹ u∈{0,2}) は反例で閉じる** (h=4,5)。
  q=4,8 の全数観測は有限事実として有効だが一般化しない。
- K1424 定理A/B (u=0/2 ⟺ PG 完全 arc 対応) は無傷。u=1 型は対応の外の
  第3の経路として実在が確定。

## 予想C1' [REFUTED by K1426]

AG(2,2^h) の完全 cap は u≤2、と予想した。q=4,8 全数で u∈{0,2}・q=16 標本
u∈{0,1,2}・q=32 標本 u∈{0,1} であったが、**K1426 が AG(2,64) の u=3 完全 cap
(witness 3件・独立検証) を発見し反例で閉じた**。残る開放は u_max(h) の挙動と u≥4。

## [HEURISTIC] 統計・較正

q16: u-hist {0:18651, 1:515, 2:834}・サイズ 9..13,16,18。u=1 はサイズ10/11/12。
q32: {0:3906, 1:94}・サイズ15..22。較正: 最小完全サイズ9 = K1410・
サイズ16 (q) 全部 u=2 = K1421/K1423偶数版二分法・サイズ18 (q+2) 全部 u=0
= K1419 hyperoval 外部切断。標準 11×11 空盤は全時点 UNKNOWN・verdict 不消費。
