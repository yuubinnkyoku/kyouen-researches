# 2026-12-07 planar-k2d a=9 列開設（高速レーン 10:37Z run）

## 経緯

- 10:37Z resume: 並走セッションの生存 writer を検出（k22 runner B 2P13
  ckpt 10:36:27Z・t710 10:19Z・sa_sweep_a8 10:33Z）。これらは触らず、
  (1) (8,17) k24 DFS p0 resume（ck_8x17_p0.json・07:03Z から停滞・
  21.99B nodes から再開・pack_enum2 v2.3・budget 16h）、
  (2) 新規 a=9 列開設 SA レーンを立案し driver_note に claim 記載。
- a=9 列はこれまで未開設（quads_9x19/9x20 の k27 単発 probe 2件の
  陰性ログのみ・非情報）。線形域予測 K=m+a−1 に従い (9,13) k=21 から開幕。
- quads_9x13.json 生成+verify PASS（82,541 quads）。
- SA (9,13) k=21 seed 1 が 530.5s・3,260,871 moves で witness 発見
  （best_score 0）。verify_witness.py 5985 組 0違反。
- 構成的延長探索（extend_k23.js BASES 拡張コピー・埋め込み可能全14基底・
  all/new 両モード）は完全陰性・budget 中断ゼロ（10:53Z 完走）。

## 独立検証

- 本セッションは from-scratch の Fraction 検証器
  （indep_verify_witness.py）を新規作成。初回実装で D/E 係数の連立
  方程式右辺に p² の項を落とすバグがあり、出版済み witness に
  偽 violation 9-13 件を報告 → 修正後 全 witness 0違反。
  （教訓: 独立検証器の対照実験は昇格前に必須。対照（正方形4点・水平4点）
  を先に走らせていれば初回で発火した。）
- (9,13) k21 witness・出版済み 7 witness（(8,14) k21・(7,13) k19・
  (8,11) k18・(8,12) k19・(8,10) k17・(7,10) k16・(8,9) k17）の
  第二ホスト独立再検証はすべて safe。
- (8,12) k19 witness は並走セッションが 10:34Z に発見した未出版データ。
  本 dir の shv_indep 記録は独立交叉検証記録であり、
  そちらの出版は並走セッションが担当。

## 出版

- K1800（番号は push 直前の最新 main で再照合）: K_2D(9,13) ≥ 21。
  experiment `research/experiments/planar-k2d-a9-column-20261207/`
  （README・output 11ファイル + shv_indep 9ファイル・MANIFEST-sha256）。

## 進行中（未完・非出版）

- (9,14) k=22・(9,12) k=20・(9,15) k=23・(9,11) k=19 の SA
  （a9lane2・seed 1-6×600s）。発見すれば verify→次バッチで出版。
- (8,17) k=24 DFS p0 resume 進行中（10:40Z 時点 22.8B nodes）。
  p172 は並走セッション向けに未触。

## エピステミック状態

K_2D(9,13) ≥ 21 は厳密下界（witness + 2実装 Fraction 検査）。
上界 27 は K1758。標準 11×11 空盤・19 roots・二石 root {60,27}・
第三手 {100,108}・全 closure class は全時点 UNKNOWN・verdict 不消費。
check.py/build.py 未実行（sandbox に repo 全体なし・慣例開示）。

## 追記: (9,14) k=22 witness（11:50Z・K1802）

- (9,14) k=22 SA seed 1-4 は陰性（best 2/1/1/2・各600s）、seed 5 が
  493.3s・2,377,629 moves で witness を発見。verify_witness.py と
  indep_verify_witness.py の双方で 7315 組 0違反 → **K_2D(9,14) ≥ 22**
  （線形域予測 m+8 の2連続目）。
- 構成的延長探索（全18基底・(9,13) k21〔K1800〕を含む・all/new 両モード・
  budget 中断ゼロ）は完全陰性。(9,13) witness + 1点では届かない。
- K1802 として出版（番号は push 直前に最新 main で再照合）。
- lesson: (9,14) の extension 実行は BASES に (9,13) k21 witness を
  忘れた状態で一度走ってしまい、K1800 出版 witness を追加して再実行
  （初回結果は破棄）。出版済み基底リストは新 witness 出版のたびに更新
  しないと構成的延長の主張に穴が開く。
