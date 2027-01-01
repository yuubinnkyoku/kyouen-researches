# misere-exception-signature-quotient-xcheck-20270101 (K8479 third-party xcheck)

K8479（169例外型のmisère直和・有限商帰納法、キット
misere-exception-signature-quotient-20270101、commit 74d4c6c9）
の third-party xcheck。高速レーン 2027-01-01（2030z セッション、
第2成果物）。

## 検証内容（5層・すべてPASS）

1. **入力完全性**: 源データ game_structure_20261003_complexes.json
   を取得し SHA-256 がキットの pin
   0f80e0af49da7f2fba3792e8a3109fce0f89bf4ff80f0c1dc047262bec19c47e
   と完全一致。
2. **behavior_table の独立再生成**: build_behavior_table.py を
   取得した源データから再実行 → 再生成 behavior_table.json が
   出版物とバイト完全一致 (md5 6a8c01fc8ee4cb569b125e40e615f099)。
   169クラスの safe_mask 再構成・下方閉性・4,775安全局面の
   (g,h)・15 behavior 分類がすべて独立に再現された。
3. **verify_quotient.py 再実行**（再生成テーブルに対して）:
   exit 0・all_pass・132,840商コンテキスト×2 witness 系
   (primary 132,840 + alternative 132,840)・不一致 0・
   出力 quotient_verification.json が出版物とバイト完全一致。
4. **verify_abstract_dp.py 再実行**: exit 0・全10ケース計数一致
   (15/120/680/3060/11628/38760/116280/319770/817190/1961256・
   総3,268,759状態)・mismatch 0。raw_sha256 の差は CRLF/LF 行末
   のみで、lf-canonical SHA-256 が一致。
5. **abstract DP の言語横断独立再実装（本xcheckの新規要素）**:
   xcheck環境にC++コンパイラがないため、出版された
   abstract_dp.cpp のアルゴリズムを Python で独立再実装
   （scripts/abstract_dp_replica.py・~28秒）し、k=1..10 の
   事前登録済み状態数を全て再現・総状態数 3,268,759・
   商公式との mismatch 0（output/abstract_dp_python_replica.json）。
   これは出版キット自身の検証（C++出力を事前登録計数と比較する
   もの）より強い、異言語での再導出です。

## 限界（正直な記録）

- abstract_dp.cpp そのものは再コンパイルしていない
  （環境にコンパイラなし）。Python replica は出版ソースから
  アルゴリズムを読んでの再実装であり、C++ の実行自体の再現では
  ない。
- abstract_dp.txt は verify_abstract_dp.py 経由の検証
  （lf-canonical hash 一致）であり再実行ではない。

## 再現手順

```sh
# 源データ (pin済みSHA-256) を所定位置に置く:
#   research/experiments/game-structure/output/
#     game_structure_20261003_complexes.json
python3 <published>/scripts/build_behavior_table.py   # 再生成 → 一致
python3 <published>/scripts/verify_quotient.py          # exit 0
python3 <published>/scripts/verify_abstract_dp.py       # exit 0
python3 scripts/abstract_dp_replica.py                  # 全計数再現・exit 0
```

## 結論

K8479 のキットは新環境で完全に再現され、抽象DPの計数は言語横断
でも再現された。出版された商公式 F の有限帰納法検証
（132,840コンテキスト×2 witness・不一致0）は独立に確認済み。
