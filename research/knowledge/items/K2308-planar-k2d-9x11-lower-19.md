---
id: K2308
title: 平面 K_2D(9,11) ≥ 19（a=9 列の線形域予測 K=m+a−1 直撃・(9,13)・(9,14) に続く3目目）。k=19 SA witness（seed 1・443.1s・3,906,957 moves）の catalog-free Fraction 検査 C(19,4)=3876 組 0違反・第二ホスト独立実装でも 0違反・タンパーコントロール発火。witness は行・列とも K1808 スラック1形。上界は K1758 予算定理 26（K1808 予想の下では 20）
kind: proposition
status: proved
topics: [circle-4, planar-grid, capacity, column-exact, stabilization-length, sa-heuristic, lower-bound]
aliases: [k2d 9x11 lower bound 19, k2d 9x11 witness, k2d 11x9 lower bound transpose, a9 column linear regime third hit]
relations:
- type: extends
  target: K1800
  note: a=9 列開設（(9,13) ≥ 21）の系譜。本 witness で a=9 列の線形域予測 K=m+a−1 の直撃は m=13・14 に続き3目目（m=12 を挟む飛び石・m=12 は k=20 が未発見）
- type: extends
  target: K1802
  note: (9,14) ≥ 22 と同じ「seed 1 で停滞后に発見」パターンではなく seed 1 が直接発見。(9,12) k=20 の旧下界は (8,12) k19（K1801）埋め込みの 19 のまま
- type: depends_on
  target: K1758
  note: 上界 K_2D(9,11) ≤ min(3a, m+2a−3) = min(27, 26) = 26（予算定理）。値域 [19,26]
- type: related
  target: K1808
  note: (9,11) ≤ 20 は予想の帰結セル（真なら値域 [19,20]）。witness は行 2t+u=8=a+R0−1・列 2t'+u'=10=m+R0'−1 のスラック1形で、線形則値セルがスラック1をとる (7,8) k14 と同型。(9,11) k=20 は 2t+u−R0=10 > a=9 を要求し予想を反証するが、本セッションの SA 3 seed・構成的延長 19 基底はすべて陰性（非証明・K1808 支持の弱い証拠）
- type: related
  target: K1809
  note: a=9 列の系譜: (9,9) ≥ 18（奇数正方格例外）・(9,11) ≥ 19（線形域・本項目）・(9,13) ≥ 21・(9,14) ≥ 22。転置で K_2D(11,9) ≥ 19 も従う
- type: related
  target: K1799
  note: 同じ m=11 の a=8 セル (8,11) ≥ 18 と対比（a=9 では m+8=19 到達）。(9,12) k20 構成的延長の基底として (8,11) k18 ×3 を使用（全陰性）
artifacts:
- path: research/experiments/planar-k2d-a9-column-2-0355z-20261214/output/wit_9x11_k19_s1.json
  role: data
  note: k=19 witness [1,7,16,18,19,20,27,32,44,49,53,61,66,73,78,86,87,96,98]（box [9,11,1]・id=x+9y）。行 (t,u,v,R0)=(1,6,4,0)・列 (4,2,3,0)・空行・空列なし・列不足和 8=3a−k・分割 {2,2,1,1,1,1}
- path: research/experiments/planar-k2d-a9-column-2-0355z-20261214/output/verify_9x11_k19_s1.json
  role: verifier
  note: catalog-free Fraction 検査（verify_witness.py・出版 pin・外心明示・SA 列挙器とコード非共有）。C(19,4)=3876 組・0違反・safe
- path: research/experiments/planar-k2d-a9-column-2-0355z-20261214/output/indep_verify_9x11_k19_s1.json
  role: verifier
  note: 第二ホスト独立検証器（indep_verify_witness.py・main 出版版を byte-exact 取得）でも 3876 組 0違反
- path: research/experiments/planar-k2d-a9-column-2-0355z-20261214/output/control_tamper_9x11_k19.json
  role: verifier
  note: タンパーコントロール（witness 1点置換 id 20→4 → 7違反検出）正しく発火・検証器の偽陰性を排除
- path: research/experiments/planar-k2d-a9-column-2-0355z-20261214/output/sa_9x11_k19_s1.json
  role: data
  note: SA 発見記録（hunt20_sa.js seed 1・443.1s・3,906,957 moves・best_score 0）
- path: research/experiments/planar-k2d-a9-column-2-0355z-20261214/output/ext_9x12_k20_new.json
  role: data
  note: (9,12) k=20 構成的延長（new モード・19 基底・本 (9,11) witness 含む）全陰性・budget 中断ゼロ。all モード（ext_9x12_k20_all.json）も全陰性。(9,11) k19+1点では k=20 に届かない
- path: research/experiments/planar-k2d-a9-column-2-0355z-20261214/output/ext_9x10_k19_new.json
  role: data
  note: (9,10) k=19 構成的延長（9 基底・(9,9) k18 ×2 含む）全陰性・budget 中断ゼロ（all モードも）。(9,10) k=19 は K1808 の6番目の等号セル候補で、SA seed 1-3 も陰性（非証明）
- path: research/experiments/planar-k2d-a9-column-2-0355z-20261214/output/ext_9x15_k23_new.json
  role: data
  note: (9,15) k=23 構成的延長（28 基底・(9,14) k22+1点含む）全陰性・budget 中断ゼロ（all モードも）。線形予測 23 の未達（SA seed 1-2 も陰性・非証明）
- path: research/experiments/planar-k2d-a9-column-2-0355z-20261214/output/sa_9x12_k20_s1.json
  role: data
  note: (9,12) k=20 SA seed 1-3 陰性データ（非証明・best_score 1・各600s）。s2/s3 は sa_9x12_k20_s2/s3.json
- path: research/experiments/planar-k2d-a9-column-2-0355z-20261214/output/sa_9x15_k23_s2.json
  role: data
  note: (9,15) k=23 SA seed 1-2 陰性データ（非証明・best_score 2・各600s）。s1 は sa_9x15_k23_s1.json
scope: >-
  平面格子 {0..8}×{0..10}（禁止=4相異点が同一円周上 or 同一直線上）の
  最大安全集合サイズの下界 K_2D(9,11) ≥ 19 の確定。上界は K1758 予算定理により
  26。値域 [19,26]。K1808 予想の下では [19,20]。
  転置対称性により K_2D(11,9) ≥ 19 も従う。
---

## 主張

1. **K_2D(9,11) ≥ 19**（a=9 列・線形域予測 K=m+a−1=19 の直撃）。
   witness `[1,7,16,18,19,20,27,32,44,49,53,61,66,73,78,86,87,96,98]`
   （box [9,11,1]・id=x+9y・SA seed 1・443.1s・3,906,957 moves）。
   catalog-free Fraction 検査 C(19,4)=3876 組 0違反。
   独立実装（indep_verify_witness.py・main 出版版 byte-exact）でも
   3876 組 0違反。タンパーコントロール（1点置換→7違反）正しく発火。
   旧下界は (8,12) k19（K1801）の 9×11 埋め込み不能のため
   (8,11) k18（K1799）埋め込みの 18。本 witness は +1 更新。
2. **上界 26 は K1758 予算定理**: min(3a, m+2a−3) = min(27, 26) = 26。
   値域 **[19,26]**。**K1808 予想が真なら [19,20]**。
   転置で K_2D(11,9) ≥ 19。
3. **a=9 列の線形域は3目**（飛び石）: (9,11) ≥ 19・(9,13) ≥ 21・
   (9,14) ≥ 22 が予測値（m+8）を直撃。m=12（k=20）は未達
   （SA 3 seed 陰性・構成的延長 19 基底陰性・いずれも非証明）。
4. **witness 構造（K1808 スラック1形）**: 行 (t,u,v,R0)=(1,6,4,0) で
   2t+u=8=a+R0−1・列 (t',u',v',R0')=(4,2,3,0) で 2t'+u'=10=m+R0'−1。
   行対和予算 3t+u=9 ≤ 15・列対和予算 3t'+u'=14 ≤ 19（非飽和）。
   列不足和 8 = 3a−k・分割 {2,2,1,1,1,1}・空行・空列なし。
   線形則値セルが K1808 等号でなくスラック1をとる例は (7,8) k14 と同型。
5. **(9,11) k=20 は K1808 反証セル**（2t+u−R0=10 > a=9 を要求）。
   SA seed 1-3・構成的延長（本 witness を含む 19 基底・all/new 両モード・
   budget 中断ゼロ）はすべて陰性。陰性は非存在の証明にならない
   （K1808 支持の弱い証拠にとどまる）。
6. **(9,12) k=20 は本 witness+1点では構成不能**（完全排除・構成族のみ）。
   (8,12) k19+1点・(9,9) k18+2点・(8,11) k18+2点ほか全 19 基底
   （all/new 両モード・budget 中断ゼロ）でも k=20 に届かない。
   (9,12) の witness（存在するなら）は新構造。

## 方式

- SA（hunt20_sa.js・出版 pin・xorshift seed 指定）で探索。catalog は
  9×11（51,968 quads・sha256 pin 4877c6f6…・gen_catalog --verify PASS）。
  生成器較正として 9×13 catalog を再生成し出版 pin fd6457d9… と一致確認。
  SA 検索のみに使用し、下界の正当性は witness の catalog-free
  Fraction 検査に依存する。
- 検証は2実装（verify_witness.py・indep_verify_witness.py）+
  タンパーコントロール。
- 構成的延長は extend_k23.js（出版 pin 6169802c…）の BASES/W 差し替え
  コピー（検索コ核不改変・selftest pass）。基底 witness は全て出版
  ファイルを byte-exact 取得（sha256 pin 照合）し verify_witness.py で
  safe 再確認（32/32）。例外: (6,13) k16 は単体ファイルが未出版のため
  除外・記録。(6,13) k18 は出版 pack_6x13.json から再構成し safe 確認。

## エピステミック状態

K_2D(9,11) ≥ 19 は2実装 Fraction 検査 witness による厳密下界。
上界 26 は K1758 出版予算定理。SA はヒューリスティック（陰性は何も
証明しない・成功 witness は検査後にのみ採用）。構成的延長の陰性は
「出版 witness を部分集合として含む k 点安全集合は存在しない」という
構成族の完全排除であり、一般の非存在証明ではない。
(9,11) k=20 (=3a−7) の完全列挙は未構築（本項目の主張には未使用）。
標準 11×11 空盤・19 roots・二石 root {60,27}・第三手 {100,108}・
全 closure class は全時点 UNKNOWN・verdict 不消費。check.py/build.py 未実行
（sandbox に repo 全体なし・慣例開示）。
