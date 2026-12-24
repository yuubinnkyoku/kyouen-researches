# oddq-light-census-2100z-20261224 — O(q²) 軽量抽出器と dim ker B センサス (q ≤ 250)

## 概要

出版抽出スタック (GF(q⁴) 完全表・O(q⁴) メモリ・q=89 で 601.5s/877MB)
を O(q²) メモリ・時間で正確に再現する軽量抽出器
`light_cprime.py` を構築し、全出版抽出データ (14 素数) と完全一致を
検証した。これにより旧 26-bit pack の限界 (q ≥ 97) を超え、
**q ≤ 250 全 52 奇素数の dim ker B(E_q) センサス** を実行した。

主結果 (すべて computed・決定的):

1. **新影例外 10 個**: {107, 109, 113, 131, 137, 149, 167, 179,
   227, 233}。影例外集合は q ≤ 250 で 16 個 (52 素数中 30.8%)。
   q=233 は初の dim 8 (k=4)。
2. **U1 有限証明書 (det E_q ≠ 0) を q ≤ 250 に拡大** (52/52)。
3. **経験則の集中反証**: mod-24 逆方向 (109, 149, 167)・P2′/旧 P2
   (101, 113, 131, 179, 227, 233)・P3 (149, 167)・E3K 整除
   (109, 149, 233)・gap ∈ {0,2} (109, 131)・SECTOR-IND 例外側
   (149, 167)。K3207 の q=149 判別予測は P2′ 側が的中。
4. **UNIFORM-ATOM LAW** (16/16): kernel は h 列を m 個の同サイズ
   原子に分割し、縮約コードは E_{2k+1} 型・(E_3)^k 型・q=89 の
   [15,6,6] 型のいずれか (重量分布で厳密同定)。

## ファイル

- `scripts/light_cprime.py` — 軽量抽出器本体 (自己完結・依存なし)
- `scripts/census_light.py` — センサス (dim ker B・f(S)/f(M)・det E
  (Bareiss)・det C・v2・gap・mod-24・P2′・E3K 整除・1_M ∈ ker)
- `scripts/atom_structure.py` — 原子パターン解析
- `scripts/validate_light.py` — 出版 14 素数との完全一致検証
- `scripts/verify_census.py` — 新主張の独立検証バッテリ (V1-V9)
- `outputs/census_3_250.json` — 52 素数の完全なセンサス表
- `outputs/census_3_250.log` — 実行ログ (決定的)
- `outputs/census_3_250_verify.json` — V1-V9 バッテリ結果
  (11 素数 ALL PASS)
- `outputs/atom_structure.json` — 16 例外の原子・縮約コード重量
  分布・型同定
- `outputs/validate_light_output.txt` — 出版データとの一致検証ログ
- `notes/notes-2100z.md` — 手法・補題 (行符号不変性・proved)・
  反例の詳細・lessons

## 再現

```sh
# 依存 (出版抽出データ 8 ファイル) を deps/ に配置
#   マッピングと sha256 は MANIFEST-dependencies.txt
python3 scripts/validate_light.py deps       # 14 素数 ALL OK (~2 min)
python3 scripts/census_light.py 3 250 out.json  # センサス (~2 min)
python3 scripts/verify_census.py out.json 101 107 109 113 131 137 \
    149 167 179 227 233                      # V1-V9 ALL PASS
```

## エピステミック状態

数値は computed (決定的・2 回実行 byte-identical)。反例は有限確定。
UNIFORM-ATOM LAW・順方向 mod-24 は conjectured (16/16・13/13 の有限
支持)。U1 は q ≤ 250 の有限証明書で全称主張ではない。11×11 空盤
UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施 (repo
checkout なし・慣例開示)。
