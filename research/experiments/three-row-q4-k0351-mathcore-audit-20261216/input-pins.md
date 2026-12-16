# input pins — 本キットが参照した出版正本（2026-12-16時点のmain）

監査は原典実装 `cpp/…/q34_support_exclusion.cpp` を読まず、以下の出版文書のみを
入力として行った。sha256 は内容sha256、blob SHA は git blob SHA（`git hash-object`相当）。

## 報告書（監査の数学的仕様の一次資料）

- `research/experiments/fixed-width/reports/q34-exact-threshold.md`
  - git blob SHA: `464a61af97789722abf3be961abc65cd288cb3b8`
  - §2（m≥69計数上界）・§3（外部二行補完補題）・§4（被覆縮約・Z生成・G辺2種・
    枝刈り2種）の記述が本キット実装の仕様。

## 出版掃引正本（照合対象）

- `research/experiments/fixed-width/output/q34_exact_threshold.json`
  - sha256: `e08c4abaee25d0edcaa957332a3f08e88959b606ddad8d8841d33df8049b1a71`
  - git blob SHA: `9cf5e1c47104d60da8514ac86b8e9e76cd424149`
  - m=24..68 の three_sets・cover_exists・candidates・witnesses。
    本キットは m=24..31 の cover_exists・candidates と照合した
    （READMEの数値表参照）。

## 出版witness 21件（witnesses モードの入力）

出典: `research/experiments/three-row-q4-frontier-20261121/output/witnesses/`。
本キットの `input/witnesses.txt` はこれらの coord フィールドの逐語抽出で、
21件すべて座標レベル一致を確認済み。ローカル取得コピーは git blob SHA で
21/21 byte-identical を確認済み:

```
be43e231d8cd6e46f163073981eb301bf4572a56  wit_3x10_4.witness.json
2abdc837ca135c2a100ca0811b52b46965286538  wit_3x11_4.witness.json
ec519eea563fb3007678171f28edcb9be8dc63e1  wit_3x12_4.witness.json
402dc6ce2295612cb8c0ba2933ae3e76351c894a  wit_3x13_4.witness.json
7bfa471ade37df1463af027c79acd9398d930fd7  wit_3x14_4.witness.json
a982c82acf7b7df83c0b03cbbf247984682ecce3  wit_3x15_4.witness.json
6d59912149c17b0e6019a9fafab1c329e2624851  wit_3x16_4.witness.json
e9b466e8b8010d121ec283e6155c8ea80eab76ac  wit_3x17_4.witness.json
fe5d6af4a381bc3b5aa5b7fbf6656a19cb0b7ed5  wit_3x18_4.witness.json
79f0293d63dc11d618aa628acc6a6a9401a7fa56  wit_3x19_4.witness.json
9d6f520302ae3f8b0de8c7b6b084505ecf1082a5  wit_3x20_4.witness.json
4211108c9c3e93a39a694ef7827a1a0680c0b290  wit_3x21_4.witness.json
e3cd32aad211bfa32cf1abfcb914c7c96e59037d  wit_3x22_4.witness.json
30e7a072ad340c88caca5a94a71b9f0dc394bb5b  wit_3x23_4.witness.json
11d6fe60b1a8407f381e69917faf79800985efc5  wit_3x23_outer_4.witness.json
b3f47252e03b46b1748090f8f103c44c90dc7b80  wit_3x4_4.witness.json
0df6ebb0ab35b14d4e4e717d3485f4d81c484439  wit_3x5_4.witness.json
9fadd021b3e308ebb9aaf5707ad98749eaa38dbd  wit_3x6_4.witness.json
9b879d5f02d4ddf08ff91adeaa7757b7f9427e0d  wit_3x7_4.witness.json
739ad8fb52bbf7cd8a1b083423be3aaaeb0554ec  wit_3x8_4.witness.json
62be362f10055bb60092ea66eed60f942fbe6d39  wit_3x9_4.witness.json
```

## 意図的に読まなかったもの

- `q34_support_exclusion.cpp`（K1203 pin: sha256 `6960331d…`）— 独立性確保のため
  未読。候補計数の L=1 2倍関係（README参照）は cpp 未読のままの観測である。
