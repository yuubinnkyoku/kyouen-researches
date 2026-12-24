---
id: K3214
title: "dim ker B(E_q) センサスを 251 ≤ q ≤ 401 に拡大 (26 奇素数・computed): 新影例外 9 個 {251,257,269,281,347,353,373,389,401} を発見し影例外集合を 25 個 (3 ≤ q ≤ 401 の 78 素数中 32.1%) に拡大。q=269 は初の dim 12 (k=6)・q=373 は 3∤h の dim 8。U1 有限証明書 (det E_q ≠ 0) を 78/78 に拡大。mod-24 順方向 (q ≡ 11,17 mod 24 ⟹ dim>0) は 19/19 で生存、逆方向違反 +3 (269,373,389)。P2′ 違反 +6 (計 12)・P3 違反 +2 (計 4)・E3K 3k|h 違反 +3 (計 7)・gap 違反 +2 (257,281 は dim=2 で gap=4・gap=4 の dim=2 は初)。ANOMALY-EQUIVALENCE: mod-24 逆方向違反集合 = 1_M ∉ ker 集合 = {109,149,167,269,373,389} (6/6 完全一致)"
kind: computation
status: computed
topics: oddq, cprime, shadow, kernel, census, dim-ker-b, u1, exceptions, mod24, anomaly-equivalence
aliases: [dim ker B census q401, new shadow exceptions 251-401, U1 certificate q401, anomaly equivalence, q269 dim 12, q373 QR]
relations:
  - type: extends
    target: K3211
    note: "q ≤ 250 センサス (52 素数・16 例外) を 251 ≤ q ≤ 401 (26 素数) に拡大。影例外 25 個・U1 78/78。census_light.py は同一スクリプト"
  - type: depends_on
    target: K3210
    note: "O(q²) 軽量抽出器が q=401 までの計算を可能にした (1 素数 0.9-3.1s・det C Bareiss 込み)"
  - type: refutes
    target: K3207
    note: "P2′ (f(S)=0 ⟺ h/3 が奇素数) の違反 +6 件 (251,257,281,317,359,389・計 12 件)。q=353 (h/3=59 奇素数・f(S)=0) と q=359 (h/3=60・f(S)=0) は成立側の新データで、両方向の反例が出揃った"
  - type: related
    target: K3209
    note: "E3K 3k|h 違反 +3 (269: 18∤135・373: 12∤187・389: 6∤195・計 7 件)。q=269 は k=6 の初実現で CRT k-structure の新データ点"
  - type: extends
    target: K3201
    note: "SECTOR-IND 例外側 (影例外 ⟹ 1_M ∈ ker) の違反 +3 件 (269,373,389・計 6 件)。違反集合が mod-24 逆方向違反集合と exactly 一致 (ANOMALY-EQUIVALENCE・6/6)"
artifacts:
  - path: research/experiments/oddq-census-ext-251-401-20261224/outputs/census_251_401.json
    role: data
    note: "26 素数の完全なセンサス表 (決定的・2 回実行で数値フィールド全一致・time 欄のみ相違)"
  - path: research/experiments/oddq-census-ext-251-401-20261224/outputs/census_251_401_verify.json
    role: data
    note: "独立検証バッテリ V1-V9 新例外 9 個 ALL PASS (第 2 消去実装・Bv=0 直接検証・det E の GF(p) 3 素数交叉検証ほか)"
  - path: research/experiments/oddq-census-ext-251-401-20261224/outputs/census_251_401_rerun.json
    role: data
    note: "再実行 (決定性確認用)"
  - path: research/experiments/oddq-census-ext-251-401-20261224/scripts/census_light.py
    role: verifier
    note: "センサス本体 (K3210 キットと byte-exact)"
  - path: research/experiments/oddq-census-ext-251-401-20261224/notes/notes-2150z.md
    role: log
    note: "新例外 9 個の完全表・法則の更新・ANOMALY-EQUIVALENCE の定式化"
date: 2026-12-24
---

# dim ker B センサス 251 ≤ q ≤ 401

## 主結果 (computed)

- **新影例外 9 個** {251, 257, 269, 281, 347, 353, 373, 389, 401}。
  影例外は 3 ≤ q ≤ 401 で 25 個 (78 奇素数中 32.1%)。
- **q=269: dim=12 (k=6)** 初の k=6。**q=373: dim=8 (k=4)・3∤h**
  (3∤h の例外は 109, 373 の 2 個)。
- **U1 (det E ≠ 0) 78/78**。
- **mod-24 順方向 19/19**: q ≡ 11, 17 (mod 24) ⟹ dim > 0
  (conjectured・反例なし)。逆方向違反 6 個 {109,149,167,269,373,389}。
- **ANOMALY-EQUIVALENCE (6/6・観察)**: mod-24 逆方向違反 ⟺
  1_M ∉ ker。違反集合はどちらも {109,149,167,269,373,389}。
  さらにこの異常集合の K_atom ブロック長はすべて 3 と互いに素
  ({5},{5},{7},{5,5,5},{17})、正常 19 例外はすべて 3 の倍数
  (3, 3+3, 9, 15)。
- P2′ 違反 12 件・P3 違反 4 件 (149,167,269,389)・E3K 3k|h 違反
  7 件・gap 違反 4 件 (109:4, 131:6, 257:4, 281:4・257/281 は
  dim=2 で gap=4 が初)。
- dim = 2k (偶数) 25/25・dim ≤ v2(det C) (proved) 25/25・
  dim=0 ⟹ v2=0 は 53/53。

## エピステミック状態

数値は computed (決定的・有限)。mod-24 順方向・ANOMALY-
EQUIVALENCE は conjectured (観察的一致・全称未証明)。U1 は有限
証明書で全称ではない。11×11 空盤 UNKNOWN 不変・verdicts 不消費。
