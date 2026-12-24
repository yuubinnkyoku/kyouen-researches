# oddq-census-ext-402-500-2210z-20261224

奇素数 q の 1 次元円周配置 (共円ゲームの固定幅版) の影次元センサスを
q=402-500 に延長した実験キット (2210z 高速レーン・2026-12-24)。

## 位置づけ

2100z キット oddq-light-census-2100z-20261224 (q ≤ 250) と 2150z 並走
キット oddq-census-ext-251-401-20261224 (251 ≤ q ≤ 401) の直接の続き。
本キットは **402-500 のデルタ** のみを出版する (並走との重複回避)。
重複範囲はクロスセッション検証に回した
(outputs/cross_session_check.txt)。

## 結果 (computed・402-500)

- 新影例外 5 個: {419, 443, 449, 467, 491}。
  - 419/443/449/467: dim 2 (k=1)・E_3。
  - 491: dim 4 (k=2)・(E_3)^2・gap 6 (131 に次ぐ 2 番目の gap-6。
    両 gap-6 例外とも k=2)。
- 累計 q ≤ 500: 94 素数中 30 例外 (31.9%)。
- U1 (det E ≠ 0): 94/94。dim-0 ⟹ v2(det C)=0: 94/94。
- 順方向 mod-24 (陽性 ⟹ dim>0): 24/24 (生存)。
- ANOMALY-EQUIVALENCE (1_M∈ker ⟺ q≡11,17 mod 24・例外上):
  30/30 (24 真真・6 偽偽・不一致 0)。
- P1 (3|h): 36/36。G3: 36/36。dim=2k: 30/30。
  UNIFORM-ATOM LAW: 30/30。
- P2′ 違反: 14 (+443, 449)。gap 違反: 5 (+491)。
  P3・E3K 3k|h・逆方向 mod-24 は違反増えず。

## 内容

- `scripts/atom_structure_2145z.py` — 原子分割・縮約コード・重量分布
  抽出器 (本キット唯一の新規スクリプト)。出版 16 例外のうち 7 例外で
  既知分類を完全再現して検証。
- `outputs/census_401_500.json` — 17 素数のセンサス本体 (401 は並走
  出版との交叉チェック用エントリ)。
- `outputs/census_401_500_verify.json` — V1-V9 検証バッテリ (6 例外
  ALL PASS)。
- `outputs/atom_structure_401_500.json` — 6 例外の原子・縮約コード
  (自作抽出器)。
- `outputs/katom_weights_402_500.json` — 並走出版ツール
  katom_weights.py による新例外 5 個の分類出力 (交叉検証)。
- `outputs/cross_session_check.txt` — クロスセッション検証 5 項目。
- `outputs/summary_402_500.json` — 機械可読サマリ。
- `outputs/census_251_401_parallel.json` — 並走出版データの byte-exact
  取得コピー (検証の参照基準)。
- `notes/notes-2210z.md` — 手法・結果・経験則の変遷・lessons。

## 依存

`MANIFEST-dependencies.txt` を参照 (2100z・2150z キットのスクリプト
とデータを sha256 固定で使用・変更なし)。

## 再現

```bash
# 依存キットから scripts/ と census_3_250.json を取得後
python3 census_light.py 401 500 > outputs/census_401_500.json
python3 verify_census.py outputs/census_401_500.json
python3 atom_structure_2145z.py 401 500 > outputs/atom_structure_401_500.json
```

(time 欄は壁時計。再現性検証は time 欄を除いた計算フィールド比較で
行うこと。)

## Epistemic status

- センサス本体・検証バッテリ: **computed** (有限完全列挙・決定的
  アルゴリズム・V1-V9 独立検証)。
- 経験則 (mod-24・P1・G3・ANOMALY-EQUIVALENCE・実現則など):
  **conjectured** (有限支持・反例の増減のみ追跡)。
- dim ≤ v2(det C): **proved** (既存定理の再確認 94/94)。
