---
id: K3218
title: "dim ker B センサス q≤550 完成 (computed): 501-550 デルタで新影例外は q=521 のみ (dim 8・E_9・233 に次ぐ 2 例目の dim-8)。累計 100 素数中 31 例外・U1 100/100・mod-24 順方向 25/25・ANOMALY-EQUIVALENCE 31/31・UNIFORM-ATOM LAW/m|h/dim=2k 31/31。観察: E3K 3k|h 違反 8 個 = (1_M∉ker 集合 {109,149,167,269,373,389}) ⊔ (E_9 集合 {233,521})"
kind: proposition
status: computed
topics: oddq, cprime, shadow, kernel, atoms, census, e9-code, anomaly-equivalence, cross-session
aliases: [oddq census 501-550, q521 second E9 exception, U1 100/100, E3K violation union structure]
relations:
  - type: extends
    target: K3217
    note: "2210z 並走キット (402-500) の直接の続き。q≤550 の素数カバーを分割出版で完成させた (501-550 は本アイテム)"
  - type: extends
    target: K3214
    note: "2150z センサス (251-401) と同じパイプライン・同じ検証バッテリ"
  - type: strengthens
    target: K3213
    note: "UNIFORM-ATOM LAW の支持を 31/31 に更新 (521: m=9・uniform サイズ 29)"
  - type: related
    target: K3212
    note: "ANOMALY-EQUIVALENCE 31/31。E3K 3k|h 違反集合が (1_M∉ker) ⊔ (E_9) の合併構造という新観察を追加"
artifacts:
  - path: research/experiments/oddq-census-ext-501-550-20261224/outputs/census_501_550.json
    role: data
    note: "6 素数 {503,509,521,523,541,547} のセンサス本体・決定的・rerun 一致"
  - path: research/experiments/oddq-census-ext-501-550-20261224/outputs/census_501_550_verify.json
    role: verifier
    note: "521 の V1-V9 独立検証バッテリ ALL PASS (v2(det C)=8=dim で等号)"
  - path: research/experiments/oddq-census-ext-501-550-20261224/outputs/cross_session_check.txt
    role: data
    note: "2210z 並走出版との 16 共有素数 + 401 相互エントリの完全一致・q≤550 累計法則集計"
  - path: research/experiments/oddq-census-ext-501-550-20261224/outputs/katom_weights_501_550.json
    role: data
    note: "521 の K_atom 重量分布 {0:1,2:36,4:126,6:84,8:9} = E_9 (C(9,2j) と完全一致)"
  - path: research/experiments/oddq-census-ext-501-550-20261224/notes/notes-2300z.md
    role: log
    note: "E_9 ペア {233,521} の h=9p (p≡1 mod 4) 観察・89 反例 (h 形は K_atom 型を決定しない)・次期検証候補 q=953, 1097"
date: 2026-12-24
---

# dim ker B センサス q≤550 完成 (501-550 デルタ)

## 主張 (computed)

501 ≤ q ≤ 550 の 6 奇素数 {503, 509, 521, 523, 541, 547} について:

1. **新影例外は q=521 のみ**: dim ker B = 8 (k=4)・h=261・
   m=9 atom (uniform サイズ 29=261/9)・K_atom = E_9
   (重量分布 {0:1, 2:36, 4:126, 6:84, 8:9} = C(9,2j))・
   gap 0・v2(det C)=8=dim・1_M∈ker・q≡17 (mod 24)。
   **233 に次ぐ 2 例目の E_9/dim-8 例外**。V1-V9 ALL PASS。
2. 残り 5 素数は dim 0。509 は dim-0 の P2′ 違反
   (dim-0 P2′ 違反は {101, 317, 359} に次ぐ 4 例目)。
3. **累計 q≤550 (4 キット分割カバーのマージ)**: 100 素数中
   31 例外 (31.0%)。U1 (det E≠0) **100/100**・mod-24 順方向
   25/25・ANOMALY-EQUIVALENCE 31/31・UNIFORM-ATOM LAW・m|h・
   dim=2k 31/31。
4. **クロスセッション検証**: 2210z 並走出版 census_401_500.json
   との 16 共有素数 (409-499) と 401 相互エントリが全計算
   フィールドで一致 (独立 2 セッション・決定的パイプライン)。

## 観察 (conjectured・有限支持)

- **E3K 3k|h 違反の合併構造**: 違反 8 個 {109,149,167,233,269,
  373,389,521} = (1_M∉ker 集合 = mod-24 逆方向違反) ⊔ (E_9 集合
  {233,521})。8/8・反例 0。
- **E_9 ペア {233, 521}**: ともに h=9p・p≡1 (mod 4) 素数・
  atom サイズ p・q=18p−1・q≡17 (mod 24)・1_M∈ker。
  しかし q=89 (h=45=9·5) は K_atom が [15,6,6] で E_9 ではない。
  **h の素因数形は K_atom 型を決定しない** (89 が反例)。
- 次期帯の検証候補: q=953 ((q+1)/18=53), q=1097 (61) は
  q≡17 (mod 24) かつ (q+1)/18 素数だが、E_9 / [15,6,6] 系 /
  dim 0 のいずれになるかは未予測。

## エピステミック状態

数値は computed (決定的・有限・V1-V9・2 セッション相互検証)。
合併構造・E_9 ペアの h 形などは conjectured (全称未証明)。
