# rsa-observed-k2205-k2206-thirdparty-xcheck-1650z-20261212 — K2205・K2206 RSA観測キットの第三者検証

1600zセッションが出版した RSA ジャミング観測キット2本

- `research/experiments/parabola-zerosum-20261212/`（K2205・放物線盤）
- `research/experiments/eisenstein-rsa-20261212/`（K2206・Eisenstein菱形盤）

に対する第三者検証（検証者: 1400z長期レーン・出版セッションと独立）。
両itemとも `status: observed`（固定シード20261212の統計観測）であり、
本キットは**決定性と byte-exact 再現性の確認と基盤述語の独立実装確認**であって、
定理証明ではない。

## 軸と結果（XCHECK_RSA OK=5 BAD=0）

| 軸 | 対象 | 内容 | 結果 |
|---|---|---|---|
| X1 | 両キット入力5ファイル | 出版版と git blob SHA1 で byte-exact 照合 | **PASS 5/5** |
| X2a | K2205 | `rsa_parabola.py` 再実行 → `output/rsa.json` sha256 が出版 pin と一致 | **PASS byte-exact** |
| X2b | K2206 | `rsa_eis.py` 再実行 → `output/rsa.json` sha256 が出版 pin と一致 | **PASS byte-exact** |
| X3a | K2205 | `test_geom.py`（零和述語 vs 独立円行列式述語の全四点組一致 n=3..6 + 手計算4例） | **PASS 2 tests** |
| X3b | K2206 | 独立実装による禁止四点数再計算（整数Bareiss・geom.py非依存） | **PASS 5/5** |

## X1 入力 pin（git blob SHA1・全て出版版と一致）

```
54fb503ab86c45311e461308f9dea1827d698291  parabola-zerosum-20261212/geom.py
112f38fec6506527cbaa18b49002624f4cbc1284  parabola-zerosum-20261212/rsa_parabola.py
ee3ee75abd43f63c76b703db2a6a54d587e382bc  parabola-zerosum-20261212/test_geom.py
f6f9c55aac1d6462494ce6f8ab0ae30ce8f7154b  eisenstein-rsa-20261212/rsa_eis.py
fa0530a4fc0f35d7ac0bb44be9439a5b994c713b  eisenstein-lattice-20261212/geom.py
```

## X2 再実行（出版 output と sha256 一致）

```
a6e2c66d72851315d8c13c4447cb1a1dc99fd301a7e5f2f7520f958ae5dd3088  K2205 output/rsa.json（再実行 = 出版 pin）
1c9c89ae6714bdc7d48577a365fe52a90834799d8d09e791ce96a24fa46fe31c  K2206 output/rsa.json（再実行 = 出版 pin）
```

統計値も全て出版 README・item 本文と一致
（K2205: mean 7.70→18.54・sd 0.96→4.80、K2206: mean 6.60→12.38・sd 0.52→0.91・max 7→16）。

## X3b 独立禁止四点カウンタ

`scripts/count_forbidden_indep.py` は `geom.py` に依存しない全整数実装
（スケール行 `[2i+j, j, i²+ij+j², 1]` の Bareiss 4×4 行列式。
x=i+j/2, y=(√3/2)j の埋め込みで cocircular 行列式は (√3/4)·det M となり
消失は det M=0 と同値。共線は3点組の √3 係数消失で判定）。

```
n=4 forbidden=142 (collinear=10 cocircular=132)
n=5 forbidden=642 (collinear=64 cocircular=578)
n=6 forbidden=2250 (collinear=234 cocircular=2016)
n=7 forbidden=6317 (collinear=660 cocircular=5657)
n=8 forbidden=14066 (collinear=1524 cocircular=12542)
```

5盤面すべて `rsa_eis.py` が使用した禁止四点数と完全一致。

## ファイル

- `scripts/count_forbidden_indep.py` — 独立禁止四点カウンタ（X3b）
- `output/xcheck_transcript.json` — 全軸の機械可読transcript
- `output/indep_count.txt` — X3b 実行生ログ

## 再現

```
python3 scripts/count_forbidden_indep.py 4 8
```

（X2は出版キット側のスクリプトを出版入力に対して実行する。

```
sha256  ee292aaae1f35f89d4ac93de5a9ddafe291f9b680b564b89e9a969c095e96bdf  scripts/count_forbidden_indep.py
sha256  3e078620dc5008e37665fc9c4430cfd63626425d600b28857a7c04763f82987a  output/xcheck_transcript.json
sha256  07df3193434095da1890600a1bbf7e9fc6ed9bb4ff94be8037a73f2066e2557c  output/indep_count.txt
```

## エピステミック状態

- 11×11 空盤: **UNKNOWN**（本キットは観測の再現性確認のみ）。
- K2205/K2206 は observed のまま（検証により定理化されない）。
