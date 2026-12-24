# oddq-census-ext-501-550-20261224

奇素数 q の 1 次元円周配置 (共円ゲームの固定幅版) の影次元センサスを
q=501-550 に延長した実験キット (2300z 高速レーン・2026-12-24)。

## 位置づけ

2100z キット oddq-light-census-2100z-20261224 (q≤250)・2150z キット
oddq-census-ext-251-401-20261224 (251≤q≤401)・2210z 並走キット
oddq-census-ext-402-500-2210z-20261224 (402≤q≤500) の直接の続き。
本キットは **501-550 のデルタ** のみを出版する (並走 2210z との
重複回避)。重複範囲はクロスセッション検証に回した
(outputs/cross_session_check.txt)。

## 結果 (computed・501-550)

- 新影例外 1 個: **q=521**。dim 8 (k=4)・h=261・m=9・E_9・
  uniform atom サイズ 29・gap 0・1_M∈ker・q≡17 (mod 24)。
  **233 に次ぐ 2 例目の E_9/dim-8 例外**。V1-V9 ALL PASS。
- 残り 5 素数 {503, 509, 523, 541, 547} は dim 0。
  509 は dim-0 の P2′ 違反 (4 例目)。
- 累計 q≤550: 100 素数中 31 例外 (31.0%)。
- U1 (det E≠0): **100/100**。mod-24 順方向: 25/25。
  ANOMALY-EQUIVALENCE・UNIFORM-ATOM LAW・m|h・dim=2k: 31/31。
- E3K 3k|h 違反は 8 個 = (1_M∉ker 集合) ⊔ (E_9 集合 {233,521})
  (観察・conjectured)。

## 内容

- `scripts/` — 依存スクリプト 5 本 (sha256 固定・変更なし。
  light_cprime.py / census_light.py / verify_census.py /
  atom_structure.py / katom_weights.py)。
- `outputs/census_501_550.json` — 6 素数のセンサス本体。
- `outputs/census_501_550_rerun.json` — 再実行 (計算フィールド一致)。
- `outputs/census_501_550.log` — 実行ログ。
- `outputs/census_501_550_verify.json` — V1-V9 検証バッテリ
  (521 ALL PASS)。
- `outputs/atom_structure_501_550.txt` — 521 の原子分割 (9 atom)。
- `outputs/katom_weights_501_550.json` — 521 の K_atom 重量分布
  (E_9 完全一致)。
- `outputs/cross_session_check.txt` — クロスセッション検証 4 項目
  (16 共有素数 + 401 相互 + 再現 + 累計法則集計)。
- `notes/notes-2300z.md` — 手法・結果・E_9 ペアの構造観察・lessons。

## 依存

`MANIFEST-dependencies.txt` を参照 (2100z・2150z・2210z キットの
スクリプトとデータを sha256 固定で使用・変更なし)。

## 再現

```bash
# 依存キットから scripts/ を取得後
python3 census_light.py 501 550 > outputs/census_501_550.json
python3 verify_census.py outputs/census_501_550.json 521
python3 atom_structure.py 521 > outputs/atom_structure_501_550.txt
python3 katom_weights.py 521
```

(time 欄は壁時計。再現性検証は time 欄を除いた計算フィールド
比較で行うこと。)

## Epistemic status

- センサス本体・検証バッテリ: **computed** (有限完全列挙・決定的
  アルゴリズム・V1-V9 独立検証・2 セッション相互検証)。
- 経験則 (mod-24・ANOMALY-EQUIVALENCE・UNIFORM-ATOM LAW・E3K
  違反の合併構造・E_9 ペアの h 形など): **conjectured** (有限支持・
  反例の増減のみ追跡)。
- dim ≤ v2(det C): **proved** (既存定理の再確認・521 で等号)。
