---
id: K3224
title: "直和の cyclic 分類定理 (proved): E_{n_1} ⊕ … ⊕ E_{n_j} (n_i ≥ 2・長さ N=Σn_i・dim=Σ(n_i−1)) が cyclic 符号と置換同型になるのは n_1 = … = n_j のとき、そのときに限る。(⟸) は K3221 の剰余類 relabel (生成多項式 x^j+1)。(⟹) は重量 2 語 = ブロック内ペアちょうど → ブロック = 重量 2 グラフの連結成分 → Aut はブロック分割を保存 → full N-cycle の誘導ブロック置換は推移的 → 全ブロック同サイズ。computed 検証: 異サイズ 4 例 (E_3⊕E_5・E_2⊕E_4・E_2⊕E_3・E_2⊕E_2⊕E_4) は Aut 完全列挙で full N-cycle 0 個・|Aut| はサイズ類ごとの (n!)^mult × mult! 予測と完全一致。同サイズ 2 例は正の制御 (K3221 relabel で shift 不変)"
kind: proposition
status: proved
topics: oddq, code, cyclic-code, direct-sum, automorphism, weight-2-graph, block-structure, classification
aliases: [direct sum cyclic iff equal blocks, unequal blocks not cyclic, weight-2 graph components, block-orbit argument, residue-class relabel convention]
relations:
  - type: extends
    target: K3221
    note: "K3221 ((E_n)^k は剰余類 relabel で cyclic・生成 x^k+1) の逆側 (「のみ」) を閉じて iff 分類に昇格。剰余類 relabel の表記を明確化: t = k·o + p (p = ブロック番号・o = ブロック内オフセット・ブロック = t mod k)"
  - type: related
    target: K3223
    note: "直和系 (K3221+K3224: 同サイズ ⟺ cyclic) と積系 (K3222/K3223: pairwise coprime 奇数 ⟹ cyclic・E_3×E_3 は否・E_2×E_n は x^n+1) を合わせると「どのグリッド構造が cyclic か」の分類がほぼ完成"
  - type: related
    target: K3215
    note: "影例外 31 個の K_atom の直和型は (E_3)²・(E_5)³ のみでいずれも同サイズ → cyclic 同値と整合。将来異サイズ直和が出現すれば cyclic 同型予想の反例候補"
artifacts:
  - path: research/experiments/oddq-direct-sum-cyclic-classification-2255z-20261224/scripts/direct_sum_cyclic.py
    role: verifier
    note: "直和の第一原理構成 → 重量 2 グラフ成分復元 (==ブロック分割) → Aut 全置換列挙 → full N-cycle 計数 → |Aut| とサイズ類別予測の照合 → 同サイズケースで K3221 relabel の shift 不変を正の制御として直接確認"
  - path: research/experiments/oddq-direct-sum-cyclic-classification-2255z-20261224/outputs/direct_sum_cyclic.json
    role: data
    note: "6 ケースの検証結果"
  - path: research/experiments/oddq-direct-sum-cyclic-classification-2255z-20261224/README.md
    role: log
    note: "証明・検証表・K_atom 分類との接続"
date: 2026-12-24
---

# 直和の cyclic 分類定理

## 主張 (proved・全称)

**n_1, …, n_j ≥ 2 とする。直和符号 E_{n_1} ⊕ … ⊕ E_{n_j}
(長さ N = Σn_i・dim = Σ(n_i−1)) が cyclic 符号と置換同型であるための
必要十分条件は n_1 = … = n_j である。**

同サイズのときの実現は K3221: 剰余類 relabel t = k·o + p
(p = ブロック番号・o = ブロック内オフセット・ブロック p =
{t : t mod k = p}) でシフト t ↦ t+1 はブロック p をブロック p+1
として集合を写し、E_n はブロック内の全座標置換で不変なので
shift 不変。生成多項式 x^j+1。

## 証明 (⟹ 方向)

1. **重量 2 語の特徴づけ**: 直和の語は (a^1, …, a^j) (a^r ∈ E_{n_r})。
   重量 2 語は各ブロックの重量の和が 2 のもの。横断ペア
   (ブロック r に 1 点・ブロック s ≠ r に 1 点) は各ブロック語が
   重量 1 (奇) で E_n に非所属のため存在しない。よって重量 2 語は
   ブロック内ペア e_i + e_{i'} (同一ブロック) ちょうど。
2. **ブロックの復元**: 点 i, i' が同じブロックに属する ⟺ 重量 2 語
   e_i + e_{i'} が符号に属する。よってブロック分割は重量 2 グラフ
   (点 = 座標・辺 = 重量 2 語のサポート) の連結成分として復元できる
   (n_i ≥ 2 なので各ブロックは連結)。
3. **Aut のブロック保存**: 置換同型写像は重量を保存するので重量 2
   語集合を保存し、グラフの連結成分 (のサイズ分割) を保存する。
   したがって Aut ⊆ Π_{サイズ類} (S_{n} ≀ S_{mult})。
4. **full cycle の帰結**: π ∈ Aut が full N-cycle なら、π はブロック
   系をブロック系に写すので誘導置換 π̄ が定まる。π̄ が非推移なら
   π̄-軌道のブロックの和集合は π-不変な真部分集合 → π は非推移
   (N 点上で)・矛盾。よって π̄ は推移的 → 全ブロックが一つの軌道
   → π はブロック間を全単射で写すので全ブロック同サイズ。∎

## 検証 (computed・有限・完全)

| ケース | N | dim | 成分==ブロック | Aut | full N-cycle | 判定 |
|--------|---|-----|---------------|-----|-------------|------|
| E_3⊕E_5 | 8 | 6 | ✓ | 720 = S_3×S_5 (予測一致) | 0 | 非 cyclic |
| E_2⊕E_4 | 6 | 4 | ✓ | 48 = S_2×S_4 ✓ | 0 | 非 cyclic |
| E_2⊕E_3 | 5 | 3 | ✓ | 12 = S_2×S_3 ✓ | 0 | 非 cyclic |
| E_2⊕E_2⊕E_4 | 8 | 5 | ✓ | 192 = (S_2×S_2)⋊S_2 × S_4 ✓ | 0 | 非 cyclic |
| E_3⊕E_3 | 6 | 4 | ✓ | 72 ✓ | 12 | cyclic (K3221 shift ✓) |
| E_2⊕E_2 | 4 | 2 | ✓ | 8 ✓ | 2 | cyclic (K3221 shift ✓) |

- Aut は全置換列挙 (N ≤ 8) で完全に決定。異サイズ 4 例の |Aut| が
  「サイズ類ごと (n!)^mult × mult!」の予測と完全一致することは
  ステップ 3 の数値的裏付け。
- 同サイズ 2 例は正の制御: 剰余類 relabel で shift 不変を直接確認。
- 重量 2 グラフの成分がブロック分割と一致することを全ケースで確認
  (ステップ 2 の computed 検証)。

## K_atom 分類との接続

影例外 31 個 (3 ≤ q ≤ 547) の K_atom のうち直和型は (E_3)² (5 個)・
(E_5)³ (269) のみで、いずれも同サイズ ブロック。
K3221 の「今後の影例外でも K_atom は cyclic 同型」予想
(conjectured) に対し、本定理は「異サイズ直和が出れば反例になる」
という検証可能な予測に落とす。

## エピステミック状態

定理は全称証明 (量化範囲: n_i ≥ 2)。検証は有限完全列挙
(Aut 全置換・N ≤ 8) による裏付け。K_atom への適用は既知分類
(K3215) との整合確認で、新規の数値主張なし。
