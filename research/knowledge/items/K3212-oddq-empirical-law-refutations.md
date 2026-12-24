---
id: K3212
title: "q ≤ 250 センサスによる経験則の集中反証 (computed・有限確定): (1) mod-24 ヒューリスティックの逆方向 (dim>0 ⟹ q ≡ 11,17 mod 24) が q=109 (≡13)・149 (≡5)・167 (≡23) で反証 (順方向 q≡11,17 ⟹ dim>0 は 13/13 で生存)、(2) P2′ 則 (K3207) が 6 件反証 (101,113,131,179,227,233・すべて予測の反対の値)・旧 P2 も 7 件反証 (K3207 の q=149 判別予測は P2′ 側が的中)、(3) P3 dim 反転が 149・167 で反証 (初の f(S)≠f(M) の例外)、(4) E3K 整除 6k | q+1 が 109・149・233 (k=4!) で反証 (K3209 補題 A の dim=8 排除予測も 233 ≡ 17 で崩壊)、(5) gap ∈ {0,2} が 109 (gap 4)・131 (gap 6) で反証、(6) SECTOR-IND の例外側 (影例外 ⟹ 1_M ∈ ker) が 149・167 で反証"
kind: proposition
status: computed
topics: oddq, cprime, shadow, mod-24, p2prime, p3, e3k, sector-ind, gap, refutation
aliases: [mod-24 converse refuted, P2prime refuted, P3 refuted, E3K divisibility refuted, gap law refuted, SECTOR-IND exception side refuted]
relations:
  - type: refutes
    target: K3207
    note: "P2′ 則 (f(S) = 0 ⟺ h/3 奇素数) の反例 6 件: q=101 (h/3=17 奇素数・f(S)=1)・113 (h/3=19・f(S)=1)・131 (h/3=22・f(S)=0)・179 (h/3=30・f(S)=0)・227 (h/3=38・f(S)=0)・233 (h/3=39 奇合成・f(S)=0)。6 件すべて P2′ 予測のちょうど反対。旧 P2 の反例は 7 件 (101,113,131,149,179,197,227)。q=149 の判別実験 (P2′: f(S)=1 vs 旧 P2: 0) は P2′ 側が的中"
  - type: refutes
    target: K3163
    note: "E3K の必要条件 6k | q+1 (3k | h) の反例 3 件: q=109 (k=2・6∤55)・149 (k=2・6∤75)・233 (k=4・12∤117)。特に q=233 は dim 8 で k=4 が初実現し、E3K 整除が反証。q ≤ 89 の 6 例外では 6/6 で成立していた"
  - type: refutes
    target: K3201
    note: "SECTOR-IND の例外側 (影例外 ⟹ 1_M ∈ ker2 B) の反例 2 件: q=149・167 (3|h の例外なのに 1_M ∉ ker・直接 Bv=0 検証で確定)。逆側 (1_M ∈ ker ⟹ dim>0) は ker ≠ 0 より自明に成立。修正後の実測: 1_M ∈ ker は 16 例外中 13 (109, 149, 167 を除く)"
  - type: refutes
    target: K3202
    note: "P3 (f_M(M-class) − f_M(S-class) ≡ [dim ker B = 0] mod 2) の反例 2 件: q=149 (f(S)=1, f(M)=0, dim 4)・167 (f(S)=1, f(M)=0, dim 6)。q ≤ 89 では 12/12 で成立していた。初の f(S) ≠ f(M) の例外で、単一 M-tau 行の f_M 偶奇による「最安 dim 証明書」(P2′ + P3) は P2′ (K3212 (1)) と合わせて両側から使用不能"
  - type: refutes
    target: K3209
    note: "mod-24 ヒューリスティックの逆方向 (dim>0 ⟺ q ≡ 11,17 mod 24) の反例 3 件: q=109 (≡13, dim 4)・149 (≡5, dim 4)・167 (≡23, dim 6)。また補題 A (k ≡ 0 mod 4 ⟹ q ≡ 23 mod 24・dim=8,16,… は起きない) の前提 6k | q+1 が q=233 (k=4・233 ≡ 17 mod 24・dim 8) で反証され、dim = 8 が陽性クラスで初実現。q=149 の mod-24 陰性 (dim 0 予測) も外れ (実測 dim 4)。順方向 (q ≡ 11,17 ⟹ dim>0) は 13/13 で生存し一方向の法則として昇格候補"
  - type: related
    target: K3162
    note: "gap = v2(det C) − dim ker B ∈ {0,2} 予想の反例: q=109 (gap 4)・131 (gap 6)。観測 gap 集合は {0,2,4,6} (16 例外)。CR3 等式 dim = v2 は dim-0 側 (v2=0) は 52 素数で生存、dim>0 側は 16 例外中 0 (すべて gap ≥ 2)"
  - type: depends_on
    target: K3211
    note: "q ≤ 250 センサス (52 素数・決定的) からの反例。新例外 10 個 + q=101 は V1-V9 独立検証バッテリ ALL PASS"
  - type: depends_on
    target: K3210
    note: "軽量抽出器 (出版データと完全一致検証済み) が反例の計算基盤"
artifacts:
  - path: research/experiments/oddq-light-census-2100z-20261224/outputs/census_3_250.json
    role: data
    note: "反例の全数値 (f_S/f_M/P2prime_ok/oldP2_ok/mod24_ok/E3K/gap_v2_dim/oneM_in_ker フィールド)"
  - path: research/experiments/oddq-light-census-2100z-20261224/outputs/census_3_250_verify.json
    role: data
    note: "反例素数 11 個の独立検証バッテリ V1-V9 ALL PASS"
  - path: research/experiments/oddq-light-census-2100z-20261224/notes/notes-2100z.md
    role: log
    note: "反例の詳細表・P2′/旧 P2 の素点別の的中/外れ一覧"
date: 2026-12-24
---

# 経験則の集中反証 (q ≤ 250 センサス)

## 総覧

q ≤ 89 のデータで 12/12・6/6 など高い一致率を示していた経験則が、
q ≥ 97 の 30 素数の追加で次々と反証された (すべて computed・有限
確定・V1-V9 検証済み)。

## (1) mod-24 ヒューリスティック

- **逆方向 (dim>0 ⟹ q ≡ 11,17 mod 24): 反証**。q=109 (≡13,
  dim 4)・q=149 (≡5, dim 4)・q=167 (≡23, dim 6)。
- **順方向 (q ≡ 11,17 mod 24 ⟹ dim>0): 生存 13/13** (11,17,41,59,
  83,89,107,113,131,137,179,227,233)。conjectured のまま一方向の
  法則として昇格候補。
- q=149 は K3209 の「mod-24 陰性 ⟹ dim 0 予測」の反例 (実測 4)。

## (2) P2′ / 旧 P2 (f(S) のピン止め)

3|h の 24 素数での判定 (q ≤ 89 は 12/12 で両法則とも成立):

- **P2′ 反例 6 件**: 101, 113, 131, 179, 227, 233 — すべて
  予測のちょうど反対の値を取る (h/3 奇素数側から 2 件・偶数/奇合成
  側から 4 件)。
- **旧 P2 反例 7 件**: 101, 113, 131, 149, 179, 197, 227。
- q=149 の判別実験 (K3207 予測: P2′ は 1・旧 P2 は 0) は
  **P2′ 側が的中** (f(S)=1)。q=101 の予測 (両法則とも 0) は
  両方とも外れ (実測 1)。
- 両法則とも q ≥ 97 では的中率 7/13・6/13 で、f(S) の単純な
  ピン止め則はもはや予測力を持たない。

## (3) P3 (dim 反転)

q=149・167 (f(S)=1, f(M)=0, dim>0) で反証。q ≤ 89 では 12/12。
**初の f(S) ≠ f(M) の例外**。P1 (f_M の typ 分解) と G3 恒等式は
3|h 全 24 素数で生存 (24/24)。

## (4) E3K 整除 (6k | q+1)

q=109 (k=2, 6∤55)・149 (k=2, 6∤75)・233 (k=4, 12∤117) で反証。
q=233 は **dim 8 = 2k (k=4) の初実現** で、K3209 補題 A の前提が
崩れ「dim = 8, 16, 24, … は起きない」の排除予測も反証
(233 ≡ 17 mod 24 は陽性クラス)。k=4 の最初の候補として挙げられ
ていた q=107 は実測 k=2 (12 | 108 ✓ 整合)。

## (5) gap ∈ {0,2}

q=109 (gap 4)・131 (gap 6) で反証。観測 gap 集合 {0,2,4,6}。
dim>0 側で gap = 0 となる例外が 6 個 (17,41,137,149,167,227) 
観測され、CR3 等式 (dim = v2) の dim>0 側は 16 例外中 0/16。

## (6) SECTOR-IND の例外側

q=149・167 で 1_M ∉ ker (直接 Bv=0 検証)。「影例外 ⟹
1_M ∈ ker2 B」は反証。1_M ∈ ker となる例外は 16 個中 13。
(109 は 3∤h で M-sector の構造が異なるため適用外扱い。)

## 生存則のまとめ (q ≤ 250)

- P1 (f_M の typ(tau) 分解): 3|h 24/24
- G3 恒等式 (A_j = |M| − 2f_M(j) mod 4): 全行 24/24
- dim ker B = 2k (偶数): 16/16
- dim-0 ⟹ v2(det C) = 0: 36/36
- dim ≤ v2(det C) (proved): 52/52
- 順方向 mod-24: 13/13
- UNIFORM-ATOM LAW (K3213): 16/16

## エピステミック状態

すべて computed (有限反例・決定的)。反証された法則の q ≤ 89 での
実績は変わらず、単に適用範囲の外で破れたことを意味する。順方向
mod-24・P1・G3・UNIFORM-ATOM LAW は conjectured として継続。
全称主張なし。11×11 空盤 UNKNOWN 不変・verdicts 不消費・
check.py/build.py 未実施 (repo checkout なし・慣例開示)。
