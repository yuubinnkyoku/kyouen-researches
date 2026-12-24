---
id: K3217
title: "dim ker B センサスの 402 ≤ q ≤ 500 デルタ拡大 (computed): 新影例外 5 個 {419, 443, 449, 467, 491}。491 は 131 に次ぐ 2 番目の gap-6 例外 (両 gap-6 とも k=2・(E_3)^2)。U1 (det E ≠ 0) は 94/94、ANOMALY-EQUIVALENCE (1_M∈ker ⟺ q≡11,17 mod 24・例外上) は 30/30、UNIFORM-ATOM LAW・m|h・ブロック長 h-整除則・dim=2k は 30/30。K_atom 分類は 30/30 (E_3 17 個・(E_3)^2 5 個に増加・新ファミリーなし)。mod-24 順方向 24/24 生存・P2′ 違反 +2 (443, 449)・gap 違反 +1 (491)。並走 2150z 出版 (251-401) とのクロスセッション検証: 共有素数の全計算フィールド一致"
kind: computation
status: computed
topics: oddq, cprime, shadow, kernel, census, gap, katom, anomaly-equivalence, cross-validation
aliases: [census 402-500, second gap-6 exception, q491 E3 squared, anomaly equivalence 30, cross-session census check]
relations:
  - type: extends
    target: K3214
    note: "251-401 拡大 (並走 2150z 出版) の 402-500 デルタ。累計 30 例外/94 素数。重複範囲は本 item のクロスセッション検証でカバー (独立 2 実行の全計算フィールド一致)"
  - type: extends
    target: K3215
    note: "K_atom 分類 25/25 → 30/30。E_3 は 13→17 個・(E_3)^2 は 4→5 個。新ファミリーなし・第 4 分岐 (3k∤h かつ (2k+1)∤h) の追加サンプルなし"
  - type: related
    target: K3213
    note: "E_11 (m=11・k=5) 候補は 402-500 でも未出現 (k=5 は q≤500 で一度もなし)"
  - type: related
    target: K3216
    note: "第 4 分岐の 373 側は QR_17 構成的同型で解明済み。269 側 (m=15) は未解明のまま"
artifacts:
  - path: research/experiments/oddq-census-ext-402-500-2210z-20261224/outputs/census_401_500.json
    role: data
    note: "401-500 の 17 素数のセンサス (401 は並走出版との交叉チェック用)"
  - path: research/experiments/oddq-census-ext-402-500-2210z-20261224/outputs/census_401_500_verify.json
    role: verifier
    note: "V1-V9 独立検証バッテリ・6 例外 ALL PASS"
  - path: research/experiments/oddq-census-ext-402-500-2210z-20261224/outputs/atom_structure_401_500.json
    role: data
    note: "6 例外の原子分割・縮約コード・重量分布 (atom_structure_2145z.py)"
  - path: research/experiments/oddq-census-ext-402-500-2210z-20261224/outputs/katom_weights_402_500.json
    role: verifier
    note: "並走出版ツール katom_weights.py による新例外 5 個の分類 (交叉検証)"
  - path: research/experiments/oddq-census-ext-402-500-2210z-20261224/outputs/cross_session_check.txt
    role: verifier
    note: "クロスセッション検証 5 項目 (並走 census_251_401.json との全フィールド一致・q≤250 再現 52/52・再実行一致)"
  - path: research/experiments/oddq-census-ext-402-500-2210z-20261224/outputs/summary_402_500.json
    role: data
    note: "機械可読サマリ (法則ごとの数値・違反リスト)"
  - path: research/experiments/oddq-census-ext-402-500-2210z-20261224/notes/notes-2210z.md
    role: log
    note: "手法・完全表・経験則の変遷 (q≤401 vs q≤500)・lessons・次のタスク候補"
date: 2026-12-24
---

# センサス 402-500 デルタ (computed)

## 新影例外 5 個

| q | dim | k | h | 1_M∈ker | v2(detC) | gap | q%24 | m | family |
|---|----|---|---|---------|----------|-----|------|---|--------|
| 419 | 2 | 1 | 210 | T | 2 | 0 | 11 | 3 | E_3 |
| 443 | 2 | 1 | 222 | T | 2 | 0 | 11 | 3 | E_3 |
| 449 | 2 | 1 | 225 | T | 2 | 0 | 17 | 3 | E_3 |
| 467 | 2 | 1 | 234 | T | 2 | 0 | 11 | 3 | E_3 |
| 491 | 4 | 2 | 246 | T | 10 | 6 | 11 | 6 | (E_3)^2 |

- 402-500 は 42 素数中 5 例外 (11.9%)。累計 q ≤ 500: **30 例外/94
  素数 (31.9%)**。
- **q=491: gap 6** — 131 に次ぐ 2 番目。**両 gap-6 例外とも k=2
  (dim 4)・(E_3)^2**。gap 集合 {0,2,4,6}。
- 491 は 3k=6 | h=246 で「3k|h のみ」分岐 (107, 131 と同じ 3/3)。

## 法則の状態 (q ≤ 500・30 例外)

- **U1 (det E ≠ 0): 94/94**。dim-0 ⟹ v2(det C)=0: 94/94。
- **mod-24 順方向 (陽性 ⟹ dim>0): 24/24** (生存)。逆方向違反は
  {109,149,167,269,373,389} のまま 6 個。
- **ANOMALY-EQUIVALENCE: 30/30** (1_M∈ker ⟺ q≡11,17 mod 24・
  24 真真・6 偽偽・不一致 0)。1_M∉ker 集合 = 逆方向違反集合。
- P1 (3|h): 36/36。G3: 36/36。dim=2k: 30/30。
- UNIFORM-ATOM LAW・m|h・ブロック長 h-整除則: 30/30 (新例外は
  すべて 3|h・6|h)。
- P2′ 違反: 14 (+443, 449)。gap 違反: 5 (+491)。P3・E3K 3k|h
  違反は増えず。

## クロスセッション検証 (並走 2150z 出版との整合)

- 自セッションの独立 251-400 実行 vs 並走出版 census_251_401.json:
  共有 25 素数 + 401 の全計算フィールド一致 (異なるサンドボックス
  ホストでの独立 2 実行)。
- 出版 q ≤ 250 センサスの再現: 52/52。
- 新例外 5 個の K_atom 分類を並走ツール katom_weights.py で交叉
  検証 (同一結論)。

## 未解決

- k=5 (E_11 候補) は q ≤ 500 で一度も出現せず。
- 第 4 分岐 (3k∤h かつ (2k+1)∤h) の追加サンプルなし (269 の
  m=15 構造は未解明)。
- mod-24 順方向・ANOMALY-EQUIVALENCE の機構は conjectured のまま。
