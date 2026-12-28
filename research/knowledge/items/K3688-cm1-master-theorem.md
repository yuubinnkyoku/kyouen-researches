---
id: K3688
title: "c=j−1 MASTER THEOREM — (m,b,1^j) on c=j−1 の全 b≥1 サンドイッチ z*=b+2−m の証明 (GU を b=1 インスタンスとして含む)"
kind: theorem
status: proved
topics: [grundy, residual-games]
aliases: [c=j-1 master theorem, GU generalization, (m,b,1^j) c=j-1 line, T2c theorem]
relations:
- type: extends
  target: K3686
  note: "**b=1 インスタンスが GU 全称定理と厳密一致**: (m,1^{j+1}) on c=j−1 = c=k−2 (k=j+1) は z*=3−m=b+2−m、σ=(m+j+1) mod 2=(m+j+2−b) mod 2。本定理の帰納法の基底でもある"
- type: related
  target: K3687
  note: "c=j master theorem (z*=m−b−1−2j) と対をなす c=j−1 master theorem (z*=b+2−m)。c=j−1 では z* の j 依存が消滅し m 係数が反転 (GU w* 構造の b 一般化)。2 ラインで (m,b,1^j) 族の b≥1 全般が完全記述された"
- type: extends
  target: K3679
  note: "GU rider 観察の b 一般化。K3686 が b=1、本定理が全 b≥1 をカバー"
- type: related
  target: K3683
  note: "CK3 (c=k−3) は (m,1^k) の c=j−2 ライン (j=k−1) で本定理のスコープ外。c=j−2 ラインの b 一般化 (CK3 は k=1 に 3 例外) が次課題"
artifacts:
- path: research/experiments/cm1-theorem-1930z-20261228/NOTES-cm1thm.md
  role: proof
  note: b に関する単一帰納法 (b=1 基底 = GU) + b 非依存ケース表 + 境界行 (j=0, m=b) の補題体系和証明。外部境界族が一切不要 (j=0 行も族内で閉じる)
- path: research/experiments/cm1-theorem-1930z-20261228/check_cminus1_algebra.py
  role: verifier
  note: ghat (b=1 基底 GU 主張式の claim のみ再帰) と master 主張式が engine と b∈[1,6] 17,901 セル、b∈[7,10] 1,386 セル、b=2 ワイド 6,384 セル、b=3 ワイド 6,048 セルで完全一致 (合計 31,719 セル BAD=0)
- path: research/experiments/cm1-theorem-1930z-20261228/probe_cminus1.py
  role: probe
  note: pairs (m,2) on c=−1 (sandwich z*=4−m, m mod 2)、(m,2,1^j)/(m,3,1^j) on c=j−1 の表とスパイク位置 (z*=4−m/5−m、j 非依存) の確認
- path: research/experiments/cm1-theorem-1930z-20261228/engine.py
  role: code
  note: pin 447f639d (全キット共通 blob)
- path: research/experiments/cm1-theorem-1930z-20261228/output/check_cminus1_algebra.txt
  role: output
  note: master check 全結果 (ALL PASS)
- path: research/experiments/cm1-theorem-1930z-20261228/output/probe_cminus1.txt
  role: output
  note: probe 全結果 (表・スパイク位置)
date: 2026-12-28
scope: "engine 再帰 H (pin 447f639d) で定義される Grundy 値関数。族 (m,b,1^j) on c=j−1 の全 b≥1, m≥b (m=b は double-b), j≥0, z≥0 (d=j−1+z, R=m+b+2j+z−1)"
evidence: "閉包: 着手は A (m−1 行、z*+1)・D ((b−1) 族同行、z*−1)・B (j−1 行、z* 同一・z* は m のみ依存)・C のみ。b=1 基底 = GU 定理 (K3686)。一般行のケース表は b 非依存、境界行 j=0 (B なし) と m=b (A=D が G_{b−1}(b,j,z)、z*=2 のスパイク) を個別に閉じる。外部境界族不要。数値検証 31,719 セル ALL PASS"
---

# c=j−1 MASTER THEOREM: (m,b,1^j) on c=j−1

## 主定理

∀ b≥1, m≥b, j≥0, z≥0:

G_b(m,j,z) := H(m+b+2j+z−1, (m,b,1^j), z)  (対角線 c=d−z=j−1、m=b は (b,b,1^j))

**G_b(m,j,z) = sandwich(z; b+2−m, (m+j+2−b) mod 2)**  — 例外ゼロ。

- z* = b+2−m は **m と b のみに依存し j 非依存** (GU の z*=3−m=w* 構造の
  b 一般化)。m が大きいほど z* は小さくなる (c=j ラインの z*=m−b−1−2j と
  反対の向き)。
- σ = (m+j+2−b) mod 2。

## インスタンス

| b | 組成 | z* | σ | 既知定理 |
|---|---|---|---|---|
| 1 | (m,1^{j+1}) on c=j−1 | 3−m | (m+j+1) mod 2 | **GU (K3686)** 厳密一致 |
| 2 | (m,2,1^j) on c=j−1 | 4−m | (m+j) mod 2 | 新規 (probe) |
| 3 | (m,3,1^j) on c=j−1 | 5−m | (m+j−1) mod 2 | 新規 (probe) |
| ≥4 | (m,b,1^j) on c=j−1 | b+2−m | (m+j+2−b) mod 2 | 新規 |

## 証明の骨子 (b に関する単一帰納法)

1. **閉包**: A (m−1 行、z*+1 スパイク)・D (b→b−1 で (b−1) 族の同行、
   z*−1 スパイク)・B (j−1 行、**z* 同一**・σ 反転)・C。
   engine の着手は x→x−1 のみ。
2. **基底 b=1**: GU 全称定理 (K3686)。
3. **一般行 (m≥b+1, j≥1)**: 4 子のケース表は b 非依存。
4. **境界行 j=0** ((m,b) on c=−1): B なしの 3 子で閉じる。**外部境界族が
   一切不要** (GU の singles c=−2 に対応する外部族がこのラインでは
   出ない)。
5. **境界行 m=b**: A=D が G_{b−1}(b,j,z) に一致、主張 z*=2 のスパイク。

## 数値検証

- ghat (claim のみ再帰、b=1 基底 GU 式) vs engine: 17,901 + 1,386 セル BAD=0。
- master 主張式 vs engine: 同範囲 + b=2 ワイド 6,384 + b=3 ワイド 6,048 セル BAD=0。
- **合計 31,719 セル ALL PASS**。

## 2 つの master theorem による統一

| ライン | z* | σ | b=1 | b=2 |
|---|---|---|---|---|
| c=j (K3687) | m−b−1−2j | (m+j+b) mod 2 | BMK (K3684) | TT (K3685) |
| c=j−1 (K3688) | b+2−m | (m+j+2−b) mod 2 | GU (K3686) | 新規 |

(m,b,1^j) 族の 2 ラインが b≥1 全般で単一法則により完全記述された。
CK3 (K3683) は c=j−2 ライン (j=k−1) で、b 一般化は次課題。

## エピステミック定型文

11×11 は範囲外。verdicts は消費しない、全 row は adoption-pending scratch、
WIN/LOSS 判定は chain-owner 専権、check.py / build.py は未実行 (PC 到達不可、
scheduled task)。本定理の検証は engine 再帰 H (pin 447f639d) の数値照合と
補題体系和証明のみ。
