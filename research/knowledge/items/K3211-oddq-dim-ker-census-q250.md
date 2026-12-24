---
id: K3211
title: "dim ker B(E_q) センサス q ≤ 250 (全 52 奇素数・computed・軽量抽出器で一括計算): 新影例外 10 個 {107,109,113,131,137,149,167,179,227,233} を発見し影例外集合を 16 個 {11,17,41,59,83,89,107,109,113,131,137,149,167,179,227,233} に拡大 (52 素数中 30.8%)。q=233 は初の dim 8 (k=4)。U1 有限証明書 (det E_q ≠ 0) を q ≤ 250 に拡大 (52/52)。dim ker B = 2k (偶数) は 16/16。dim-0 素数はすべて v2(det C) = 0。例外の atom・f(S)/f(M)・1_M ∈ ker・v2・gap の完全表を添付"
kind: computation
status: computed
topics: oddq, cprime, shadow, kernel, census, dim-ker-b, u1, exceptions
aliases: [dim ker B census q250, new shadow exceptions, U1 certificate q250, exception set 16]
relations:
  - type: depends_on
    target: K3210
    note: "O(q²) 軽量抽出器 (出版 14 素数と完全一致検証済み) が q ≥ 97 の計算を可能にした。旧 26-bit pack では q ≥ 97 が到達不能だった"
  - type: extends
    target: K3162
    note: "影例外表と U1 有限証明書 (q ≤ 89 の 23 素数) を q ≤ 250 の 52 素数に拡大。det C 値は 23 素数で出版値と完全一致、29 素数が新規"
  - type: verifies
    target: K3207
    note: "3|h の 12 素数の GF(2) 表 (f(S)/f(M)/dim) を完全再現した上で 3|h の新素数 12 個を追加 (計 24)"
  - type: related
    target: K3114
    note: "影例外 (ker B ≠ 0) の定義を q ≤ 250 で確定。旧集合 {11,17,41,59} からの拡大系列の最新状態"
artifacts:
  - path: research/experiments/oddq-light-census-2100z-20261224/scripts/census_light.py
    role: verifier
    note: "センサス本体: dim ker B・atoms・f(S)/f(M)・g(S)/g(M)・P1/P3/G3・P2′・旧 P2・mod-24・E3K 整除・1_M ∈ ker・det E (Bareiss)・det C・v2・gap・奇数部平方"
  - path: research/experiments/oddq-light-census-2100z-20261224/outputs/census_3_250.json
    role: data
    note: "52 素数の完全なセンサス表 (決定的・2 回実行 byte-identical)"
  - path: research/experiments/oddq-light-census-2100z-20261224/outputs/census_3_250.log
    role: data
    note: "実行ログ (人間可読)"
  - path: research/experiments/oddq-light-census-2100z-20261224/outputs/census_3_250_verify.json
    role: data
    note: "独立検証バッテリ V1-V9 (第 2 消去実装・Bv=0 直接検証・行符号安定・f 再計算・det のモジュラー交叉検証 3 素数・CR1 整除・dim ≤ v2) 11 素数 ALL PASS"
  - path: research/experiments/oddq-light-census-2100z-20261224/scripts/verify_census.py
    role: verifier
    note: "V1-V9 バッテリ実装"
date: 2026-12-24
---

# dim ker B センサス q ≤ 250

## 主結果 (computed)

q ≤ 250 の全 52 奇素数で dim ker B(E_q) を計算 (軽量抽出器・
決定的・2 回実行 byte-identical・新例外 10 個は V1-V9 独立検証
バッテリ ALL PASS)。

### 影例外 (dim ker B > 0) の完全リスト q ≤ 250

| q | dim | h | h/3 | f(S) | f(M) | 1_M∈ker | v2(detC) | gap |
|---|----|----|-----|------|------|---------|----------|-----|
| 11 | 2 | 6 | 2 | 1 | 1 | T | 2 | 0 |
| 17 | 2 | 9 | 3 | 0 | 0 | T | 2 | 0 |
| 41 | 2 | 21 | 7 | 0 | 0 | T | 2 | 0 |
| 59 | 4 | 30 | 10 | 1 | 1 | T | 6 | 2 |
| 83 | 2 | 42 | 14 | 1 | 1 | T | 2 | 2 |
| 89 | 6 | 45 | 15 | 1 | 1 | T | 8 | 2 |
| 107 | 4 | 54 | 18 | 1 | 1 | T | 6 | 2 |
| 109 | 4 | 55 | – | – | – | F | 8 | 4 |
| 113 | 2 | 57 | 19 | 1 | 1 | T | 4 | 2 |
| 131 | 4 | 66 | 22 | 0 | 0 | T | 10 | 6 |
| 137 | 2 | 69 | 23 | 0 | 0 | T | 2 | 0 |
| 149 | 4 | 75 | 25 | 1 | 0 | F | 4 | 0 |
| 167 | 6 | 84 | 28 | 1 | 0 | F | 6 | 0 |
| 179 | 4 | 90 | 30 | 0 | 0 | T | 6 | 2 |
| 227 | 2 | 114 | 38 | 0 | 0 | T | 2 | 0 |
| 233 | 8 | 117 | 39 | 0 | 0 | T | 10 | 2 |

- **新影例外 10 個 (q ≥ 97)**: {107, 109, 113, 131, 137, 149, 167,
  179, 227, 233}。旧集合 {11,17,41,59,83,89} から 16 個に拡大。
  52 素数中 16 (30.8%)。q ≥ 97 では 30 素数中 10 (33%) で、例外密度
  は q ≤ 89 (23 素数中 6 = 26%) と同程度以上。
- **q=233 は初の dim 8 (k=4)**。dim ker B = 2k (偶数) は 16/16。
- **q=109 は初の 3∤h の例外** (h=55)。q ≤ 89 の例外はすべて
  3|h (q ≡ 5 mod 6) だった。

### U1 有限証明書の拡大

det E_q ≠ 0 が q ≤ 250 の全 52 素数で成立 (Bareiss + 3 素数の
モジュラー交叉検証)。q ≤ 89 の 23 素数から 29 素数追加。det E = 0
は 0 件。dim-0 素数はすべて v2(det C) = 0 (CR3 の dim-0 側は
52 素数で生存)。

## 検証

- 出版データとの一致: d・pairs・rows・sec・E±・dim ker B・atoms
  14/14、det C (|det E|/2^(h−1)) 23 素数で出版値と完全一致、
  K3207 の GF(2) 12 素数表を完全再現。
- 新例外 10 個 + q=101 (P2′ 反例の dim-0 素数) は V1-V9 で独立検証:
  第 2 GF(2) 消去実装での dim 一致・基底ベクトルの Bv=0 直接検証・
  行符号反転 (4 マスク) での dim 安定・f(S)/f(M) 再計算一致・
  det E の GF(p) 消去 (3 大素数) との一致・CR1 整除・
  dim ≤ v2(det C) (proved 不等式)・第 2 実装での原子分割一致。
  11/11 ALL PASS。

## エピステミック状態

computed (有限・決定的)。影例外リストは q ≤ 250 の完全列挙。
dim ker B = 2k の偶数性・dim-0 ⟹ v2=0 は 52 素数の観測で全称
主張ではない。11×11 空盤 UNKNOWN 不変・verdicts 不消費・
check.py/build.py 未実施 (repo checkout なし・慣例開示)。
