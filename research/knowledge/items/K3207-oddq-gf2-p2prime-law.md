---
id: K3207
title: "P2′ 則 (conjectured・12/12): GF(2) ピン止め S 値は f(S) = 0 ⟺ h/3 = (q+1)/6 が奇素数で決まる。出版済み抽出データ q=47/53 (0630z) の GF(2)/TAU 初判定で q=53 が P2/TS1/TS3 の第 2 反例 (dim-0 側からは初) と判明し、q=5・53・89 の「異常」が h/3 ∈ {1,9,15} (奇非素数) という単一現象に統一された。TS3 は両側から反例 (q=53: dim 0 で g(M)=2 の false positive・q=89: dim 6 で g(M)=0 の false negative)。P1/P3/G3/G4 は 12 素数全部で生存 (computed)"
kind: proposition
status: conjectured
topics: oddq, cprime, shadow, gf2, sector, tau-split, linear-algebra
aliases: [P2prime law, f(S) pinned value, q53 second P2 counterexample, TS3 both-sides falsification, h-over-3 odd prime law]
relations:
  - type: related
    target: K3202
    note: "本項目は K3202 の GF(2) 定式化 (P1/P2/P3) の判定表を q ≤ 89 の 3|h 全 12 素数へ補完したもの。旧 P2 (f(S) = |S_r|−1 mod 2・q ≥ 11) は q=89 (K3206) に続き **q=53 で第 2 反例** (f(S)=1 vs pinned 8≡0・dim 0 側からは初)。P2′ は旧 P2 と h/3 が偶数または奇素数のとき一致し、h/3 が奇非素数のときのみ食い違う — その集合がちょうど旧 P2 の反例 {q=5, 53, 89}。TS1 (S 行無条件 ≡2) と TS3 (単一 M-tau 行検定) の反例集合も同じ {5, 53, 89} で、TS3 は q=53 (false positive) と q=89 (false negative) の両方向で反例"
  - type: related
    target: K3206
    note: "q=89 の P2/TS1/TS3 反例 (K3206) は本項目の法則の h/3 = 15 (奇非素数) ケース。K3206 が指摘した機構 (A_j ≡ |M| − 2c mod 4・定数は |M| mod 4 と f_M 定数 c 依存) の c 側を P2′ が固定する: c = f(S) = 1 − [h/3 は奇素数]。(|M| mod 4, c) = (2,1) ⟺ h/3 奇非素数が g = 0 クラスの完全な特徴付け"
  - type: related
    target: K3201
    note: "SECTOR-IND (1_M ∈ ker2 B ⟺ 影例外) への含意: q=17/41 では f(S) = f(M) = 0 でも 1_M ∈ ker2 B (dim 2 > 0) で陽性検定は f_M の定数性のみに依存し f(S) の値は無関係 — P2′ は SECTOR-IND と独立。G4 一意性 (1_M のみが typ(tau) で分解) は dim-0 素数 23,29,71 に 47,53 が加わり 5 例で確認"
  - type: related
    target: K3162
    note: "q=47/53 は 0630z 抽出 (det C_47 = 1649²・det C_53 = 7·22049²・両方 dim ker B = 0) 済みだが GF(2) 汎関数は今回が初判定。dim 0 の再確認 (gf2_kernel で 0) は出版値と一致"
  - type: related
    target: K3199
    note: "P2′ の h/3 = |S_r| は K3199 SECTOR-ZEROSUM のセクター分解の保存側サイズ。f(S) は S-tau 行の M 列上の −1 個数の偶奇で、|S_r| の素因数分解が偶奇を決めるという不思議な構造。機構の解明には E 行列 sec テーブル (0400z 模型) の閉形式化が必要"
artifacts:
  - path: research/experiments/oddq-gf2-p2prime-1730z-20261224/scripts/probe_gf2_functionals.py
    role: verifier
    note: "1550z 出版検証器の拡張版 (変更は load_q ファイルリストと QS の 2 行のみ)。12 素数で G0-G5。既存 8 素数は出版値を全て再現"
  - path: research/experiments/oddq-gf2-p2prime-1730z-20261224/scripts/summarize_p2prime.py
    role: verifier
    note: "P2′ 則の検証器 (L1: 法則 12/12・L2: 旧 P2 判定・L3: P1 パリティ分解・L4: P3 dim 反転・L5: G3 恒等式を全 S/M 行で)。cntS/cntM の実測値 (S 行の −1 個数はクラス内で 2 刻み) も記録"
  - path: research/experiments/oddq-gf2-p2prime-1730z-20261224/outputs/gf2_functionals.json
    role: data
    note: "12 素数版 GF(2) 汎関数表 (1550z 8 素数版の上位互換・既存値不変)"
  - path: research/experiments/oddq-gf2-p2prime-1730z-20261224/outputs/p2prime_table.json
    role: data
    note: "P2′ 検証の完全表 (per_prime: h/h/3/dim/f(S)/f(M)/g(S)/g(M)/cntS/cntM/L1-L5・ALL: 反例集合と予測)"
---

## 主張 (P2′・conjectured・有限支持 12/12)

3 | h (q ≡ 5 mod 6) の奇素数 q で GF(2) 汎関数 f_M (K3202) の
S クラス値は

    f(S) = 0  ⟺  h/3 = (q+1)/6 が奇素数

(等価: f(S) = 1 − [h/3 は奇素数]。q = 6p−1・p 奇素数のとき f(S) = 0。)

## 判定表 (q ≤ 89・3|h 全 12 素数・computed)

| q | h | h/3 | 奇素数? | dim | f(S) | f(M) | g(S) | g(M) | 旧P2 | TS1 | TS3 |
|---|---|-----|--------|-----|------|------|------|------|------|-----|-----|
| 5 | 3 | 1 | no | 0 | 1 | 0 | 0 | 2 | ✗ | ✗ | ✗ |
| 11 | 6 | 2 | no | 2 | 1 | 1 | 2 | 2 | ✓ | ✓ | ✓ |
| 17 | 9 | 3 | yes | 2 | 0 | 0 | 2 | 2 | ✓ | ✓ | ✓ |
| 23 | 12 | 4 | no | 0 | 1 | 0 | 2 | 2 | ✓ | ✓ | ✓ |
| 29 | 15 | 5 | yes | 0 | 0 | 1 | 2 | 0 | ✓ | ✓ | ✓ |
| 41 | 21 | 7 | yes | 2 | 0 | 0 | 2 | 2 | ✓ | ✓ | ✓ |
| 47 | 24 | 8 | no | 0 | 1 | 0 | 2 | 2 | ✓ | ✓ | ✓ |
| 53 | 27 | 9 | no | 0 | 1 | 0 | 0 | 2 | ✗ | ✗ | ✗ |
| 59 | 30 | 10 | no | 4 | 1 | 1 | 2 | 2 | ✓ | ✓ | ✓ |
| 71 | 36 | 12 | no | 0 | 1 | 0 | 2 | 2 | ✓ | ✓ | ✓ |
| 83 | 42 | 14 | no | 2 | 1 | 1 | 2 | 2 | ✓ | ✓ | ✓ |
| 89 | 45 | 15 | no | 6 | 1 | 1 | 0 | 0 | ✗ | ✗ | ✗ |

## 統一された構造

1. **旧 P2 の反例集合 {5, 53, 89} = h/3 ∈ {1, 9, 15} (奇非素数)**。
   q=5 の「既知の異常」は独立現象ではなく P2′ の一例。旧 P2 は
   P2′ と h/3 偶数または奇素数のとき一致する。
2. **TS1 定数の完全分類** (G3 恒等式 A_j = |M| − 2f_M(j) mod 4・
   |M| = 2h/3): g(S) = 2 ⟺ h/3 偶数または奇素数・g(S) = 0 ⟺
   h/3 奇非素数。(|M| mod 4, c) = (2,1) が g=0 クラス。
3. **TS3 は両側から反例**: q=53 は dim 0 なのに g(M) = 2 で
   単一行検定が dim > 0 と誤予測 (false positive)・q=89 は dim 6
   なのに g(M) = 0 で dim 0 と誤予測 (false negative)。q=5 も
   false positive。単一 M-tau 行の mod-4 検定は dim 証明書として
   使えないことが確定 (K3202 TS3 の全滅)。
4. **生存**: P1 (12/12)・P3 (12/12)・G3 恒等式 (12/12・全行)・
   G4 一意性 (dim-0 素数 5 例: 23,29,47,53,71 で 1_M のみ分解)・
   G5 (f_Sr 不分解・12/12)。**P2 + P3 の「最安 dim 証明書」は
   P2′ + P3 として復活できる**: f(S) は h/3 の素因数分解から
   事前決定されるので、単一 M-tau 行の f_m の偶奇だけで dim が
   決まる (純 GF(2)・mod 4 不要)。

## 予測 (次の抽出での判別実験)

- q=101 (h=51・h/3=17 奇素数): f(S) = 0 (旧 P2 pinned 16≡0 と一致)。
- q=107 (h=54・h/3=18): f(S) = 1 (pinned 17≡1 と一致)。
- **q=149 (h=75・h/3=25 奇非素数): P2′ は f(S) = 1・旧 P2 は 0 を
  予測 — P2′ 独自の判別実験**。q=197 (h/3=33) も同様。
- いずれも抽出には 26-bit pack の拡張が必要 (q ≥ 97・K3198 §5)。

## 限界

- P2′ は 12 素数の有限支持で conjectured。機構 (なぜ h/3 の素数性が
  −1 個数の偶奇を決めるか) は未解明。E 行列の sec テーブルの閉形式
  (0400z 模型構成) が入口。
- cntS の実測値はクラス内で 2 刻みの集合 (例: q=89 は {13,15,17,19})
  で、パリティのみが不変量。cntS の値そのものの分布法則は未観察。
- 全称主張なし。11×11 空盤 UNKNOWN 不変・verdicts 不消費。
