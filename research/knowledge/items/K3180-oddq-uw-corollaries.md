---
id: K3180
title: "UW系バンドル (奇数qノルム模型・UWからの系として全てproved・UW自体はK3179予想): UW-X同値形式 X[j][P] := E[j][P]·E[ρ(j)][P] がs-同変 (X[j][s(P)] = χ(−1)·X[j][P]、UWと±1演算で厳密同値)。q≡3 mod 4系: GRAM-ZERO (列Gram G[P][sP] = Σ_j w_j(P) = 0)、RG-ZERO (行Gram R[j][ρj] = Σ_P X[j][P] = 0)、RP-CHI2 (行積 rprod_{ρj} = χ(2)·rprod_j)、CP-CHI2 (列積 cprod_{sP} = χ(2)·cprod_P)。q≡1 mod 4系: RP-FIX (rprod_{ρj} = rprod_j·E[j][P0]·E[ρj][P0])、CP-FIX (cprod_P·cprod_{sP} = w_{j0}(P))。検証は17素数q=3..61で全0失敗 (UW-X 5372ケース・系は全件)"
kind: proposition
status: proved (UW ⟹ 系の含意は全称・初等±1演算) + computed (UW・系の検証 q=3..61) + conjectured (UW 全称・K3179)
topics: oddq, cprime, z-kill, quadratic-character, involution, gram-matrix
aliases: [UW-X, cross-row chart, GRAM-ZERO, RG-ZERO, RP-CHI2, CP-CHI2, RP-FIX, CP-FIX]
relations:
  - type: derived_from
    target: K3179
    note: "全ての系は UW (w_{ρ(j)}(P) = χ(−1)·w_j(P)) からの含意として proved。UW-X は UW と厳密同値 (X[j][P]·X[j][sP] = w_j(P)·w_{ρj}(P) と w² = 1)。系検証 0 失敗は UW の独立再確認"
  - type: related
    target: K3177
    note: "ρ/s 対合の構造 (NEG バンドル) の上に積・和レベルの帰結が乗る。q≡3 mod 4 では s・ρ とも不動点なし、q≡1 mod 4 では s 不動ペア P0・ρ 不動行 j0 がちょうど1個 (K3177 系tP=0二分法)"
  - type: related
    target: K3136
    note: "UW-X は λ レベルでは連鎖整列+整列時フリップパリティ+非整列時u補償 (K3179 λ分解) のことである。証明負担の再定式化: X の s-同変性を幾何的に示せば UW が示せる"
artifacts:
  - path: research/experiments/oddq-snf-wlaw-0930z-20261224/scripts/uw_corollaries.py
    role: verifier
    note: "UW-X・GRAM-ZERO・RG-ZERO・RP/CP-CHI2・RP/CP-FIX の一括検証 (保存抽出データのみ・17素数)"
  - path: research/experiments/oddq-snf-wlaw-0930z-20261224/outputs/uw_corollaries.json
    role: data
    note: "17素数の失敗数 (全 0): uwx 5372ケース・gram/rg/rprod/cprod 各全件"
date: 2026-12-24
---

# UW 系バンドル (proved implications + 検証)

## 主張

UW (K3179・予想): w_{ρ(j)}(P) = χ(−1)·w_j(P)、w_j(P) = E[j][P]·E[j][s(P)]。
以下は全て **UW ⟹ 系** として全称 proved (初等 ±1 演算・E は ±1 行列)。

### UW-X (UW と同値)

X[j][P] := E[j][P]·E[ρ(j)][P] とおくと
**X[j][s(P)] = χ(−1)·X[j][P]** (全 (j,P)・接線対角込み)。

同値証明: X[j][P]·X[j][sP] = (E[j][P]E[j][sP])·(E[ρj][P]E[ρj][sP]) =
w_j(P)·w_{ρj}(P)。UW は w_{ρj} = χ(−1)·w_j かつ w² = 1 なので、
X[j][P]·X[j][sP] = χ(−1) ⟺ UW。∎

UW-X は「交差行チャート」X の s-同変性: q≡3 mod 4 では s-反対称
(不動点なし)、q≡1 mod 4 では s-対称 (不動ペア P0 では
X[j][P0] = χ(−1)X[j][P0] が χ(−1)=+1 と整合)。
λ レベルでは K3179 の分解 (連鎖整列・整列時フリップパリティ・
非整列時 u 補償) がちょうど UW-X の λ-ビット読みである。

### q≡3 mod 4 の系 (s・ρ 不動点なし・χ(−1) = −1)

- **GRAM-ZERO**: 列 Gram G = E^T E について G[P][sP] = 0。
  証明: G[P][sP] = Σ_j E[j][P]E[j][sP] = Σ_j w_j(P)。ρ 不動点なし
  ゆえ行を ρ-軌道でペアにすると各軌道で w_j + w_{ρj} = (1+χ(−1))w_j
  = 0。∎
- **RG-ZERO**: 行 Gram R = E E^T について R[j][ρj] = 0。
  証明: R[j][ρj] = Σ_P X[j][P]。s 不動点なしゆえ列を s-横断集合 T
  でペアにすると X[j][P] + X[j][sP] = (1+χ(−1))X[j][P] = 0 (UW-X)。∎
- **RP-CHI2**: 行積 rprod_j = ∏_P E[j][P] について
  rprod_{ρj} = χ(2)·rprod_j。
  証明: s-横断集合 T (|T| = h/2) 上の ∏ w_j(P) は各列をちょうど1回
  含むので rprod_j。UW で ρj 側は χ(−1)^{h/2} = (−1)^{(q+1)/4} =
  χ(2) (q≡3 mod 4) 倍。∎
- **CP-CHI2**: 列積 cprod_P = ∏_j E[j][P] について
  cprod_{sP} = χ(2)·cprod_P。
  証明: cprod_P·cprod_{sP} = ∏_j w_j(P) = χ(−1)^{h/2} = χ(2)
  (ρ-軌道積)。cprod² = 1 より比も χ(2)。∎

### q≡1 mod 4 の系 (s 不動ペア P0・ρ 不動行 j0・χ(−1) = +1)

- **RP-FIX**: rprod_{ρj} = rprod_j·E[j][P0]·E[ρj][P0]。
  証明: T は P0 を含み、P0 の寄与は E[j][P0]² = 1 なので
  ∏_{P∈T} w_j(P) = rprod_j / E[j][P0]。χ(−1) = +1 の UW で
  ρj 側と等置。∎
- **CP-FIX**: cprod_P·cprod_{sP} = w_{j0}(P)。
  証明: ∏_j w_j(P) = ρ-軌道積 ∏(w_j·w_{ρj}) · w_{j0}(P) =
  χ(−1)^{(h−1)/2}·w_{j0}(P) = w_{j0}(P)。∎

## 検証 (computed・17 素数 q=3..61)

uw_corollaries.py (保存抽出データのみ): UW-X 0/5372、
q≡3 mod 4 の 9 素数で GRAM-ZERO・RG-ZERO・RP-CHI2・CP-CHI2 全件 0 失敗、
q≡1 mod 4 の 8 素数で RP-FIX・CP-FIX 全件 0 失敗 (各 132 ケース)。
系は UW からの含意として proved なので、この検証は UW 自体の
独立再確認 (導かれた帰結を通じた) を兼ねる。

## 位置づけ

- GRAM-ZERO・RG-ZERO は E の Gram 行列の零パターンという
  構造情報を UW から無料で与える (q≡3 mod 4)。
- RP-CHI2・CP-CHI2 に現れる χ(2) = (−1)^{(q+1)/4} は
  s-横断集合の濃度 h/2 と χ(−1)^{h/2} から来る (Gauss 補題と整合)。
- UW-X は UW 証明の新しいレンズ: X の s-同変性 (交差行積の
  ペア整列) をチャート模型で直接示すことが証明の本質
  (K3179 §限界のノルム因子評価と同値の負担)。
