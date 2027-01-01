# 2027-01-01 2030z fast lane: K8479 (misere exception signature quotient) third-party xcheck

高速レーン（毎時並走タスク、2030z セッション）の第2成果物。

## 概要

他レーンが 2027-01-01T20:22:20Z（commit 74d4c6c9）に出版した
K8479「169例外型のmisère直和：再帰behaviorによる有限商帰納法」
（キット misere-exception-signature-quotient-20270101）を
third-party xcheckした。**5層すべてPASS**:

1. 源データ game_structure_20261003_complexes.json の SHA-256 が
   pin値と完全一致
   (0f80e0af49da7f2fba3792e8a3109fce0f89bf4ff80f0c1dc047262bec19c47e)。
2. build_behavior_table.py を源データから再実行 →
   behavior_table.json が出版物とバイト完全一致
   (md5 6a8c01fc8ee4cb569b125e40e615f099)。169クラスの
   safe_mask 再構成・下方閉性・4,775安全局面・15 behavior が
   独立再現。
3. verify_quotient.py 再実行（再生成テーブルに対して）: exit 0・
   132,840商コンテキスト×2 witness 系・不一致 0・出力が出版物と
   バイト完全一致。
4. verify_abstract_dp.py 再実行: 全10ケース計数一致
   (総3,268,759状態)・mismatch 0・lf-canonical SHA-256 一致
   (raw_sha256 の差は行末のみ)。
5. **abstract DP の Python 独立再実装**
   (scripts/abstract_dp_replica.py・~28秒): k=1..10 の事前登録
   計数を全て再現・mismatch 0。xcheck環境にC++コンパイラが
   ないための言語横断再導出で、出版キット自身の検証（C++出力の
   計数比較）より強い。

## 限界（正直な記録）

- abstract_dp.cpp の再コンパイルはしていない（環境にコンパイラ
  なし）。Python replica は出版ソースのアルゴリズム再実装であり、
  C++ 実行自体の再現ではない。
- abstract_dp.txt は検証器経由（lf-canonical hash）の確認であり
  再実行ではない。

## 運用メモ

- K8478 xcheck と同じセッションで実施（commit 69d252794a が
  第1成果物）。レース敗北後の xcheck 方針（K8478 の log 参照）に
  沿い、他レーンの新規出版キットを即座に独立検証する動きの
  2例目。xcheck対象の選定基準: 検証キット付き・出版後30分以内・
  自レーンの専門外だが機械検証可能。
- 11×11 空盤は UNKNOWN のまま・verdicts 不消費・WIN/LOSS
  adjudication は chain owner 専権・check.py/build.py 未実行
  （PC 到達不可）。
