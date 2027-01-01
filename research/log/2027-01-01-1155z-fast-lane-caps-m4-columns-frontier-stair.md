# 2027-01-01 1155z fast lane — caps m=4 row: Census COLUMNS + Proposition FRONTIER-STAIR (K8443, K8444)

## セッション概要

- 1155z fast lane セッション。t=0 列を盤面単位で丸ごと全走査する
  列センサス (COLUMNS) を独立実装で実行し、K8401 の階段プログラムと
  K8439/K8440/K8442 のフロンティアプログラムを結ぶ辞書
  FRONTIER-STAIR を確定した。
- K番号: K8443 (命題: FRONTIER-STAIR 辞書・無条件恒等式)、
  K8444 (有限計算: COLUMNS 全盤面センサス)。K8401 にステータス更新
  セクションを追記 (STAIR-GAPS 解決・A_j(2) 拡張・BAND-CHARACT 拡張)。
- **並走ハンドリング**: 作業中の 11:42Z に並走 1130z fast lane セッション
  が K8441 (FRONT-DECOMP/LEADFLIP-GEN/NOFRONT-V4) + K8442
  (FRONTIER-DEEP: CONJ-FRONT1 強化 196/196・v=2 剰余則 150/150・
  CONJ-FRONT3 棄却+slip law 140/140) を出版した。本セッションは
  「新フロンティア法則の発見」から「辞書 + 列構造 + 独立検証」に
  位置づけを切り替え、K番号を K8441/K8442 の次 (K8443/K8444) に
  再割り当てした (push 直前に最新 main を再取得して衝突なしを確認)。
  結果として v=2 の 7 周期構造 (LAW-COLA・colB ドリフト) は
  2 つの独立な発見経路 (本セッションの列差分表と 1130z の O(j) 増分
  評価器) から同一の法則に収束したことになり、相互検証の価値が
  生まれた。

## 成果 1: Proposition FRONTIER-STAIR (K8443)

k_frontier(j,v) = A_{j+1}(v) − j (無条件・再パラメータ化 a=k+j のみ)。
階段とフロンティアが同じ対象の 2 座標系だったことを確定し、
- 傾き恒等式 σ_stair = σ_frontier + 1 (16/3, 54/7, 35/2)、
- CONJ-FRONT1 ⟺ v=1 階段閉形式、
- K8442 v=2 剰余則の階段版 A_i(2) = (54(i−1)+e)/7 (LAW-COLA は系)、
- v=3 slip law regime 1 の階段版 ⌈(35i−6)/2⌉、
- K8401 STAIR-GAPS の解決 (7-ギャップ = (i−1) ≡ 2,6 mod 7 +
  バンプ窓シフト。K8401 本文の「j=17」は j=18 の誤記と確定: pin 済み
  A_17−A_16 = 8)、
- 掃引下限 k=10 の cap エントリの真値 (k_f(1,1)=5・k_f(2,1)=9・
  k_f(1,2)=5)
を系として導いた。

## 成果 2: Census COLUMNS (K8444・1,755 盤面 412,425 セル)

v=1 a≤345・v=2 a≤575・v=3 a≤405・v=4 a≤450 の全 t=0 列を
NumL 行 → in-place 差分表で完全走査 (K8442 の O(j) 評価器とは
独立な実装)。

- **帯同値**: 全盤面で負集合 = ちょうど連続帯 [a+1−j*(a), a+1]
  (違反 0)。K8401 BAND-CHARACT 等号を v=1/v=4 は初めて、v=2/v=3 は
  窓拡張して確立。
- **DK-ZEROS**: 帯の下のゼロはちょうど構造ゼロブロック
  [0, ⌊(a−1)/(v+1)⌋]、ブロックと帯の間は厳格正 (違反 0)。
  NumL の t=0 重複度 = ⌊(a−1)/(v+1)⌋+1 と等価。
- **v=1 階段初抽出**: A_j(1) j≤65、閉形式 ⌈13(j−1)/3⌉+j は
  j∈[6,65] で 60/60、例外 j∈{1,2,3,5} (= CONJ-FRONT1 の定義域外)。
- **v=2 階段 j≤75**: K8401 pin 26/26、e則 73/73、LAW-COLA m≤10。
- **v=3 階段 j≤23**: pin 9/9、閉形式 22/22 (= slip law regime 1)。
  最初の slip (frontier j=23) は窓のすぐ外で K8442 と整合。
- **v=4**: 負は a∈[6,17] のみ・j*≤1・A_1(4)=6・フロンティア空。
  NOFRONT-V4 (j∈[2,6] 全称) と整合し j≥7 の有限証拠を追加。
- **独立検証**: K8401 pin 26+9・K8440 公開表 26+34+8・K8442 法則
  (60/73/22 点) を完全再現。

## キット caps-m4row-columns-20270101

- scripts/probe_columns.py: 決定論的生成器 (76秒・再生成 byte-identical
  を md5 で確認済み)。
- scripts/verify_columns.py: fail-closed 検証器。meta / band 1..4
  (全盤面独立再計算: 記録一致・帯同値・k_hi=a+1・構造ゼロ位置・
  帯下正値・階段一致) / laws (pin・公開表・閉形式・e則・LAW-COLA・
  辞書恒等式・cap 真値) / xcheck (セル単位直接有限差分の独立経路
  スポットチェック) / tamper 8/8 exit 1。`all` 一括 ALL PASS ~77秒。
- 実装バグ3件 (xcheck の境界下セルの k 再計算忘れ・v=4 の j*≠1 盤面
  (a∈[8,17] は上端セルのみ負で j*=0)・`all` のタプル展開) は
  すべて検証ゲート自体が捕捉・修正済み (センサスデータは無傷)。

## 教訓

- 並走セッションとの「同じ分野での独立到達」は衝突でもあり
  相互検証の機会でもある。位置づけを「新規法則」から「辞書・構造・
  独立確認」に切り替えることで、2 実装の収束を成果に変換できた。
  push 前の最新 main 再取得と K番号再確認は必須 (今回は本セッションの
  仮番号 K8441/K8442 が並走側に取られていた)。
- K8401 の STAIR-GAPS 観測の「j=17」のような小さな誤記は、
  辞書恒等式のような構造比較を通すと自然に浮上する
  (pin 済み値 A_17−A_16=8 との矛盾から即確定)。
- 列全体の符号構造 (帯同値・構造ゼロ・正値間隙) はフロンティア
  (最初の負セル) より強い主張で、しかも同じ計算コストで得られる。
  センサスは「最初の遷移」だけでなく盤面全体を記録すべき。

## エピステミック規約

COLUMNS は**明示有限窓の完了計算** (kind: computation, status: computed)。
帯同値・DK-ZEROS・閉形式・e則・LAW-COLA は有限窓内の完全列挙に基づく
観測であり全称ではない。FRONTIER-STAIR 恒等式のみ無条件全称命題
(kind: proposition, status: proved)。

## 次課題

- (a) v=1/v=3 階段閉形式の全称昇格: K8401 EXP-POLY + TIE-UNIV を
  (b1,b2) = (2,1) / (4,3) に適用し per-j 全称化 (pin 済み A_j は
  K8444 で j≤65/23 まで、K8442 変換で j≤200/140 まで既にある)。
- (b) DK-ZEROS 重複度公式 (NumL の t=0 重複度 = ⌊(a−1)/(v+1)⌋+1) の
  K8406 T-FACTOR からの全称証明。
- (c) 帯同値の全称化 (A_j の j 単調性の証明が鍵)。
- (d) v=4 の A_j (j≥2) 不存在の全称証明 (LEADFLIP-GEN + T-FACTOR)。
- (e) K8442 次課題 (b)「バンプ窓 [16,51] の正体」の階段側表現は
  i∈[17,52] の ≡2→≡3 シフトとして本センサスで確認済み。
  P_j 符号主張への帰着はフロンティア側の本命のまま。

check.py/build.py not run (PC unreachable, scheduled task).
11x11 empty board UNKNOWN. Verdicts NOT consumed. WIN/LOSS
adjudication is the chain owner's exclusive right.
