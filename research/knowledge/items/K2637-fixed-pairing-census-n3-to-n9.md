---
id: K2637
title: 標準盤B_n（n≤9）で勝つ固定ペア応答戦略は3×3の中央初手の6通りだけで、他の全ての盤・初手には存在しない
kind: proposition
status: computed
topics:
- rules
- first-moves
- verification
aliases:
- fixed pairing census
- 固定ペア全数センサス
- zero-danger matching census
relations:
- type: depends_on
  target: K2636
  note: 各マッチングの勝敗は静的危険条件（危険なし ⟺ 勝利）で判定した
- type: verifies
  target: K0013
  note: 3×3は中央初手の後に固定の相方で応じるだけで先手必勝。6通りのマッチングが存在し、それぞれ危険なし（補題K2636より勝利）。対局木によらない別経路の確認
- type: related
  target: K0181
  note: 4×4 (S0=∅) の後手の固定ペアが存在しないことを、Pペア制限なしの任意の対合について全数探索で再確認（0通り）
- type: related
  target: K0016
  note: 6×6は先手必勝なので後手の固定ペアは存在し得ない。全数探索も0通りで整合
- type: related
  target: K0017
  note: 7×7は後手必勝なので先手の固定ペアは存在し得ない。全7軌道とも0通りで整合
- type: related
  target: K0021
  note: 9×9は81初手すべて先手勝ちだが、どの初手にも固定ペア応答戦略は存在しない。勝利戦略は本質的に適応的
- type: related
  target: K0004
  note: 副産物の5×5初手理論（1石局面のPは9/25、Pペアグラフの最大マッチング）と整合
artifacts:
- path: research/experiments/fixed-pairing-strategy-census-20261219/README.md
  role: source
  note: 問い・実装表・検証・結果表・3×3の6通り・5×5初手理論・再現コマンド
- path: research/experiments/fixed-pairing-strategy-census-20261219/scripts/pair_ref.cpp
  role: verifier
  note: 参照実装。枝刈り全数探索（全盤）と静的判定対逐次判定の自己検証
- path: research/experiments/fixed-pairing-strategy-census-20261219/scripts/pairing_census_muse.cpp
  role: verifier
  note: 独立C++実装（n≤5）。逆順探索・行列式直計算
- path: research/experiments/fixed-pairing-strategy-census-20261219/scripts/py/run_all.py
  role: verifier
  note: 独立Python実装（n≤5）
- path: research/experiments/fixed-pairing-strategy-census-20261219/output/ref_small_boards.log
  role: data
  note: 3×3全945マッチングの静的判定対逐次判定（945/945一致）と3×3〜7×7の全数探索ログ
- path: research/experiments/fixed-pairing-strategy-census-20261219/output/ref_boards_labeled.log
  role: data
  note: 初手を明示した3×3・5×5・7×7の全数探索ログ
- path: research/experiments/fixed-pairing-strategy-census-20261219/output/ref_big_boards.log
  role: data
  note: 8×8 (S0=∅) と9×9全15軌道の全数探索ログ。すべて0通り
- path: research/experiments/fixed-pairing-strategy-census-20261219/output/xcheck_energy.log
  role: data
  note: 参照C++と独立Pythonの危険数の交叉チェック。n=6,7,8,9,11の乱数マッチング22件すべて一致
- path: research/experiments/fixed-pairing-strategy-census-20261219/output/results_muse_cpp.json
  role: data
  note: 独立C++実装の結果（n≤5）
- path: research/experiments/fixed-pairing-strategy-census-20261219/output/results_deepseek_py.json
  role: data
  note: 独立Python実装の結果（n≤5）
- path: research/experiments/fixed-pairing-strategy-census-20261219/MANIFEST-sha256.txt
  role: manifest
  note: 実験ディレクトリ内の全ファイルのsha256（自己エントリなし）
scope: 標準q=4・通常プレイの正方形盤B_n（n≤9）。初手cの後の先手の固定ペア（n奇数・根石{c}）と、空盤からの後手の固定ペア（n偶数・根石なし）。固定ペアは自由点上の任意の固定点なし対合
evidence: 有限計算。n≤5は3実装が個数で一致（3×3中央のみ6通り、他は0）。n=6..9は参照実装の枝刈り全数探索で0通り。危険数の計算機構は独立Python実装と22/22で一致。11×11は未決定
---

# 勝つ固定ペア応答戦略は3×3の中央初手にだけ存在する（n≤9）

## 命題

標準盤 B_n (n ≤ 9) について、「初手 c を打った後、相手の手 x に毎回固定の相方 M(x) で応じる」
先手の戦略、および「空盤から相手の手 x に固定の相方 M(x) で応じる」後手の戦略のうち、勝利戦略に
なるものは **3×3 の中央初手の6通りのマッチングだけ**。それ以外の全ての (盤, 初手) には存在しない。

相手の手に1手で応じる固定ペアは、根の外の自由点の個数が偶数のときだけ定義できる。よって
先手の固定ペアは n が奇数で初手を打った後 (n²−1 個)、後手の固定ペアは n が偶数で空盤 (n² 個)
でのみ可能であり、他の組合せは自明に存在しない。

| 盤 | 根石 S0 | ペアを打つ側 | ゼロ危険マッチング数 | 備考 |
|---|---|---|---:|---|
| 3×3 | 中央 (1,1) | 先手 | **6** | K0013 の別証明 |
| 3×3 | 他の8初手 | 先手 | 0 | |
| 4×4 | ∅ | 後手 | 0 | K0181 と整合 |
| 5×5 | 全6軌道 | 先手 | 0 | |
| 6×6 | ∅ | 後手 | 0 | 先手必勝 (K0016) と整合 |
| 7×7 | 中央 + 全6軌道 | 先手 | 0 | 後手必勝 (K0017) と整合 |
| 8×8 | ∅ | 後手 | 0 | 後手必勝 (K0018) だが固定ペアではない後手戦略が必要 |
| 9×9 | 全15軌道 | 先手 | 0 | 全81初手先手勝ち (K0021) でも固定ペアはない |
| 11×11 | – | – | 未決定 | 全数探索は完了せず |

9×9 の15軌道それぞれの探索ノード数は 6,106,003 (初手 (1,0)) 〜 30,991,158 (初手 (4,3))
（`output/ref_big_boards.log`）。

## 根拠

- 各マッチングの勝敗は補題 K2636 の静的危険条件で判定した（危険な (禁止組, 応答点) がない ⟺ 勝利）。
- **判定機構の自己検証**: 3×3 の全9初手 × 105マッチング = 945件で、静的判定と「全ての M 対称安全
  部分集合を列挙する逐次判定」が完全一致 (3実装とも)。4×4 (S0=∅) と 5×5 (S0=中央, S0=隅) の
  乱数標本 各300件でも完全一致。
- **実装間の一致**: n≤5 では参照C++（禁止組テーブル+bitset、最小未マッチ点から昇順）、独立C++
  （行列式直計算、最大未マッチ点から降順）、独立Python の3実装が個数と3×3の6通りの一覧で一致。
- **危険数の交叉チェック** (`output/xcheck_energy.log`): n = 6, 7, 8, 9, 11 の乱数の完全マッチング
  22件について、参照C++ の危険数を独立Python（禁止組の独立列挙 + 4点部分集合の全検査）で再計算し、
  22/22 で厳密に一致（例: 11×11・中央初手で 158,926 / 164,539）。
- **既知の勝敗との整合**: 勝てない側の固定ペアは存在し得ない。6×6 (先手必勝) の後手、7×7 (後手必勝)
  の先手、4×4 (後手必勝) の後手の固定ペアはいずれも 0 で、既知の勝敗と矛盾しない。

## 副産物: 5×5 の初手理論（K0004 と整合）

初手 c の後、手番側が負ける c（先手の勝ち初手）は (2,0)・(1,1)・(2,2) の3軌道で、1石局面の P は
9/25。Pペアグラフ（辺 {x,y} ⟺ {c,x,y} が P）の辺数/最大マッチングは
(0,0) 38/9、(1,0) 66/11、(2,0) 58/11、(1,1) 106/12、(2,1) 52/10、(2,2) 106/12。
必要条件（完全マッチング）を満たすのは (1,1) と (2,2) だけで、いずれも静的危険で全滅する。
3×3 は9初手すべてが 28/4 で完全マッチングを持つが、ゼロ危険になるのは中央だけ。

## 限界

- n = 6..9 の全数探索は参照実装1つで、独立実装による全数の再計算はしていない（独立実装は n≤5 で
  全数一致、n≥6 は危険数の標本交叉チェックのみ）。
- 11×11 は未決定。21並列で各初手を約8分探索して完了せず、中断した。
- この結果は「固定ペア応答」という戦略クラスの非存在であって、勝敗そのものではない。
