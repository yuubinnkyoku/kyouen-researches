---
id: K1786
title: b=6 列の全確定 K_circ(2,6,6)=20・(2,6,7)=22・(2,6,8)=23・(2,6,9)=25、(2,5,9)=22 の決定（修正予想 m≥b+3 等号の 2 点目・例外帯 m∈[b,b+2] は b≥5 で一律予算−1）、decide_2bm_v2/v2f（Y軸対和予算・X線矩形補題・Sum2マスクバケット化・flush）による (2,6,8) T=24 実行可能性の回復、平面値 K_2D(6,8)=13、hunt_2d_3a.js の safeAdd 正誤、b=6・(2,5,9) カタログの 3 実装検証
kind: proposition
status: proved
topics: [circle-4, 3d-box, capacity, column-exact, budget-theorem, counterexample-structure, decision-procedure]
aliases: [b6 column exact values, 2bm decide v2 y-budget, 259 decision, m=b+2 exception b6, k2d 6x8, x-line rectangle lemma, hunt safeAdd erratum, catalog triple verification]
relations:
- type: depends_on
  target: K1755
  note: 行対和予算定理 (行上限3・Sum2 互いに素 ⊆ [1,2m−3]) とスプリット分類定理 (P/C のみ・3+1 不存在) は v1・v2 両方の前提
- type: depends_on
  target: K1759
  note: v2 の Y 軸予算 (y 線対和の全 y 線での互いに素・[1,2b−3]・列 cap 3) は全 3 軸対和補題の o=y インスタンス
- type: extends
  target: K1757
  note: b=5 列 (2,5,m) の決定法を b=6 に拡張。(2,5,9)=22 は K1757 の修正予想 (m≥b+3 で等号) の b=5 での 2 点目の確認
- type: related
  target: K1758
  note: 平面値 K_2D(6,8)=13 は a=6 列の延長 ((6,7)=13 の m+a−1 則超過が増分 0 で回収)。hunt_2d_3a.js の safeAdd 正誤は K1758 正誤 2 参照
- type: related
  target: K1783
  note: hunt_2d_T.js (行優先) による K1783 (列優先 pack_enum) の独立交叉検証 (K_2D(5,11)=14・(5,12)=15・m_stab(5)=12)
- type: related
  target: K1784
  note: 平面側の a=6 データ点。K1784 が m_stab(6)=13 (K_2D(6,13)=18・2a+1 則は a=6 で復活) を確定。本項の K_2D(6,8)=13 はその成長期データ点 (m+a−1 則超過の増分 0 回収)
- type: related
  target: K1785
  note: any-direction Sum2 補題。本項 v2 の Y 軸予算は 3 軸対和補題 (K1759) の軸インスタンス化であり方向一般化の観点で接続
artifacts:
- path: research/experiments/dimensional-circle-kyouen-20261206/scripts/decide_2bm_v2.js
  role: verifier
  note: 予算タイプ完全決定法 v2。v1 (K1757) に Y 軸予算 (K1759 の o=y・列 cap 3・colPairs 枝刈り)・X 線矩形補題 (満杯 x 線 2 本は矩形→共円→禁止・ゆえに |pts0∩pts1|≤1)・Sum2 マスクバケット化 (v1 の全 c0×c1 検査を置換) を追加。z 軸予算・x-swap 商・P-safe・C 型・全カタログ最終検査は不改変で v1 が健全なら v2 も健全。較正 (2,6,6) T=21 は v1 と同一結果 (0 解) を 59.4s→32.5s で再現
- path: research/experiments/dimensional-circle-kyouen-20261206/scripts/decide_2bm_v2f.js
  role: verifier
  note: v2 の flush 付き変種 (FLUSH_FILE 環境変数で witness を発見即座にワークスペース内ファイルへ書き出し)。サンドボックス環境リセットで実行中プロセスが全滅しても witness を紛失しないための機構。並走インスタンスの環境リセット 2 回の対策として導入
- path: research/experiments/dimensional-circle-kyouen-20261206/scripts/hunt_2d_T.js
  role: verifier
  note: hunt_2d_3a.js の safeAdd バグ (2+1+1 分割の取りこぼし) 修正版。暫定マーキング検査・行サイズ型 (t,u,v) 優先列挙・予算先読み・ターゲット T 引数化・witness 内部再検証。較正 9 ケース ((2,5) 発見・(3,6) 尽くし・(3,7) 発見・(4,8) 尽くし・(4,9) 発見 (有効 witness・旧ツール比 1/9.2 nodes)・(5,10) 尽くし・(5,11) 尽くし・(5,12) 発見・(5,11) T=14 正対照) すべて既知値と一致
- path: research/experiments/dimensional-circle-kyouen-20261206/scripts/catalog_verify_full.js
  role: verifier
  note: カタログ第 3 実装 (Node・整数演算・出版済み witness_check.py の catalog-free 判定と同一のリフトアフィン従属性基準)。b=6・(2,5,9) の 5 カタログを全列挙検証し全て MATCH (missing 0・extra 0)
- path: research/experiments/dimensional-circle-kyouen-20261206/output/decide/decide_2_5_9_T23.json
  role: data
  note: (2,5,9) T=23 完全決定: 0 解 (予算空虚・arrangements_total=0・complete)。K_circ(2,5,9) ≤ 22 の補完
- path: research/experiments/dimensional-circle-kyouen-20261206/output/decide/witness_2_5_9_22_decide.json
  role: data
  note: (2,5,9) 22 点 witness [0,2,5,10,19,20,23,24,27,33,45,46,57,61,62,71,76,78,82,84,88,89] (型 {3,3,2^8}・decide v2f flush で発見)。catalog-free Fraction 検査 7315 組 0 違反。K_circ(2,5,9)=22 の下界 (系統 1)
- path: research/experiments/dimensional-circle-kyouen-20261206/output/decide/witness_2_5_9_22_ext.json
  role: data
  note: (2,5,9) 22 点 witness (系統 2・既刊 (2,5,8) 21 点 decide witness の埋め込み + 1 点 (z=8 層))。catalog-free 検査 7315 組 0 違反。系統 1 とは独立に構成
- path: research/experiments/dimensional-circle-kyouen-20261206/output/decide/decide_2_6_6_T21.json
  role: data
  note: (2,6,6) T=21 完全決定 (v1): 0 解 (arrangements 220→110・pair_checks 2,072・59.4s)。K_circ(2,6,6) ≤ 20
- path: research/experiments/dimensional-circle-kyouen-20261206/output/decide/decide_2_6_6_T21_v2.json
  role: data
  note: (2,6,6) T=21 の v2 較正: 0 解・32.5s・pair_checks=0 (全候補が mask/colPairs/xline 枝刈りで pair 検査前に排除)。v1/v2 一致
- path: research/experiments/dimensional-circle-kyouen-20261206/output/decide/decide_2_6_6_T20_v2.json
  role: data
  note: (2,6,6) T=20 完全決定 (v2): 8 解 (型 {2^8,1^4} 4・{3,2^6,1^5} 4)・complete。witness 20 点は catalog-free 検査 4845 組 0 違反。K_circ(2,6,6)=20 の下界
- path: research/experiments/dimensional-circle-kyouen-20261206/output/decide/decide_2_6_7_T23.json
  role: data
  note: (2,6,7) T=23 完全決定 (v1): 0 解 (pair_checks 1,288・134.6s)。K_circ(2,6,7) ≤ 22
- path: research/experiments/dimensional-circle-kyouen-20261206/output/decide/witness_2_6_7_22_decide.json
  role: data
  note: (2,6,7) 22 点 witness (decide v2f flush で発見)。catalog-free 検査 7315 組 0 違反。K_circ(2,6,7)=22 の下界
- path: research/experiments/dimensional-circle-kyouen-20261206/output/decide/decide_2_6_8_T24_v2.json
  role: data
  note: (2,6,8) T=24 完全決定 (v2): 0 解・complete (arrangements 133→67・pair_checks 29,976・xline_pruned 26,008・colpairs_pruned 32,648・712s)。K_circ(2,6,8) ≤ 23 → m=b+2 例外の b=6 拡大。round7 正誤 2 の「実行不可能」見積り (対和のみ上界 95,590,080 スライス設定) は Y 軸予算導入で実測 2,230 に激減し撤回
- path: research/experiments/dimensional-circle-kyouen-20261206/output/decide/witness_2_6_8_23_decide.json
  role: data
  note: (2,6,8) 23 点 witness [0,5,9,13,14,21,27,29,32,34,36,40,47,50,61,63,66,79,80,88,90,91,94] (型 {2^11,1}・decide v2f flush で発見)。catalog-free 検査 8855 組 0 違反。K_circ(2,6,8)=23 の下界 (予算 24 の 1 下・m=b+2 例外の確定値)
- path: research/experiments/dimensional-circle-kyouen-20261206/output/decide/witness_2_6_9_25_decide.json
  role: data
  note: (2,6,9) 25 点 witness [0,6,9,12,15,19,25,27,30,40,43,52,59,60,65,74,77,80,83,85,92,94,98,105,106] (型 {3,2^11}・decide v2f flush で発見)。catalog-free 検査 12650 組 0 違反。予算上界 25 (K1755) と合わせ K_circ(2,6,9)=25 (m=b+3 で等号回復)
- path: research/experiments/dimensional-circle-kyouen-20261206/output/cat_2_6_6.json
  role: data
  note: b=6 カタログ (2,6,6)。decide 法の前提データ (box_catalog.js で生成)
- path: research/experiments/dimensional-circle-kyouen-20261206/output/cat_2_6_7.json
  role: data
  note: b=6 カタログ (2,6,7)
- path: research/experiments/dimensional-circle-kyouen-20261206/output/cat_2_6_8.json
  role: data
  note: b=6 カタログ (2,6,8)
- path: research/experiments/dimensional-circle-kyouen-20261206/output/cat_2_6_9.json
  role: data
  note: b=6 カタログ (2,6,9)
- path: research/experiments/dimensional-circle-kyouen-20261206/output/cat_2_5_9.json
  role: data
  note: (2,5,9) カタログ
- path: research/experiments/dimensional-circle-kyouen-20261206/output/cat_check_2_6_6.json
  role: data
  note: (2,6,6) カタログの独立幾何全数照合 (catalog_check.py・Python/Fraction・JS とコード非共有)。C(72,4)=1,028,790 サブセット・双方向集合一致
- path: research/experiments/dimensional-circle-kyouen-20261206/output/cat_check_2_6_7.json
  role: data
  note: (2,6,7) カタログ照合。1,929,501 サブセット・双方向一致
- path: research/experiments/dimensional-circle-kyouen-20261206/output/cat_check_2_6_8.json
  role: data
  note: (2,6,8) カタログ照合。3,321,960 サブセット・双方向一致
- path: research/experiments/dimensional-circle-kyouen-20261206/output/cat_check_2_6_9.json
  role: data
  note: (2,6,9) カタログ照合。5,359,095 サブセット・双方向一致
- path: research/experiments/dimensional-circle-kyouen-20261206/output/cat_check_2_5_9.json
  role: data
  note: (2,5,9) カタログ照合。2,555,190 サブセット・双方向一致
- path: research/experiments/dimensional-circle-kyouen-20261206/output/catverify/
  role: data
  note: 第 3 実装 (catalog_verify_full.js) による 5 カタログの全列挙検証レポート (すべて MATCH)
- path: research/experiments/dimensional-circle-kyouen-20261206/output/k2d/k2d_6x8.json
  role: data
  note: K_2D(6,8)=13 (完全 B&B・nodes 162,832,604・complete:true・witness 13 点は witness_check.py (box [6,8,1]) 715 組 0 違反)
- path: research/experiments/dimensional-circle-kyouen-20261206/output/hunt/hunt_5x11_3a.json
  role: data
  note: (5,11) T=15 尽くし (212,055,150 nodes・688s)。K1783 pack_enum とは列挙順序が独立な実装での found:false 再現
- path: research/experiments/dimensional-circle-kyouen-20261206/output/hunt/hunt_5x12_3a.json
  role: data
  note: (5,12) T=15 発見 (2.3s)。K1783 witness とは異なる独立 15 点 witness (witness_check.py 1365 組 0 違反)
- path: research/experiments/dimensional-circle-kyouen-20261206/output/hunt/hunt_5x10_3a.json
  role: data
  note: (5,10) T=15 尽くし (25,083,750 nodes・43.8s)。B&B 値 14 との陰性一致 (修正ツールの較正)
- path: research/experiments/dimensional-circle-kyouen-20261206/output/hunt/calib_T/
  role: data
  note: 修正ツールの較正 5 ケース ((2,5)/(3,6)/(3,7)/(4,8)/(4,9)) の出力。(4,9) はバグ入り旧 witness の代替となる有効 12 点 witness を含む (catalog-free 検査 495 組 0 違反)
- path: research/experiments/dimensional-circle-kyouen-20261206/output/k2d/witness_5x11_14.json
  role: data
  note: (5,11) 14 点 witness (hunt_2d_T.js 直接発見・1001 組 0 違反)。K1783 の埋め込み下界とは別系統
- path: research/experiments/dimensional-circle-kyouen-20261206/output/k2d/witness_5x12_15_ind.json
  role: data
  note: (5,12) 15 点独立 witness (1365 組 0 違反)
- path: research/log/2026-12-06-dimcirc-round8-b6-column.md
  role: log
  note: 第 8 ラウンド (b=6 列・(2,5,9)・hunt 正誤・v2/v2f 開発・カタログ 3 実装検証・並走インスタンスのインシデント) の発見順序・較正・記録
scope: >-
  共円 4 点ゲームの 3D 箱 B(2,b,m) の b=6 列 (m=6,7,8,9) の容量の全確定、
  (2,5,9) の決定、予算タイプ完全決定法の v2/v2f (Y 軸対和予算・X 線矩形
  補題・Sum2 マスクバケット化・flush) による (2,6,8) T=24 の実行可能性
  回復、平面格子 6×8 の共円 4 点容量の初計算値、hunt_2d_3a.js の safeAdd
  正誤と修正ツール hunt_2d_T.js、b=6・(2,5,9) カタログの 3 実装検証。
---

## 命題

1. **K_circ(2,5,9) = 22**。下界: 22 点安全集合が 2 系統 (decide v2f の
   flush witness [0,2,5,10,...,89] 型 {3,3,2^8} と既刊 (2,5,8) 21 点
   witness の埋め込み + 1 点拡張。いずれも catalog-free Fraction 検査
   7315 組 0 違反)。上界: 予算定理の min(m+3b−2, 6b) = 22 (m≥b+2) +
   T=23 の完全排除 (予算空虚・arrangements_total=0)。
   **K1757 の修正予想 (K_circ(2,b,m)=min(m+3b−2,6b) ∀m≥b+3) が
   b=5 で m=8,9 の 2 点目の確認**。
2. **K_circ(2,6,6) = 20・K_circ(2,6,7) = 22**。上界: T=21・T=23 の
   完全列挙は 0 解 (complete: true・v1 と v2 の両方)。下界: T=20 は
   8 解 (型 {2^8,1^4} 4・{3,2^6,1^5} 4・witness 20 点は catalog-free
   検査 4845 組 0 違反)、T=22 は witness あり (catalog-free 検査
   7315 組 0 違反)。予算上界 21・23 を 1 ずつ改善して確定。
3. **K_circ(2,6,8) = 23**。上界: T=24 の完全決定 0 解 (complete・712s)。
   下界: 23 点 witness [0,5,9,...,94] 型 {2^11,1} (catalog-free 検査
   8855 組 0 違反)。**m=b+2 例外 (b=5 の (2,5,7)=19 < 20 と同型) の
   b=6 への拡大が確定** (予算 24 の 1 下)。
4. **K_circ(2,6,9) = 25**。上界: 予算定理 min(m+3b−2, 6b) = 25。
   下界: 25 点 witness 型 {3,2^11} (catalog-free 検査 12650 組 0 違反)。
   **m=b+3 で予算と等号が回復**。b=6 列 m=6..9 が全確定
   (20, 22, 23, 25) となり、**例外帯 m∈[b,b+2] は b=5・b=6 の両方で
   予算−1・m=b+3 は両方で等号**。修正予想は「m≥b+3 で等号・
   m∈[b,b+2] は b≥5 で一律 −1」に再修正される (b=2,3,4 は m=b+2 から
   等号。b=7 以降は未検証)。
5. **decide_2bm_v2.js の 3 つの全称制約** (いずれも既刊補題から従う):
   (i) Y 軸予算: y 線 (x,z 固定) 内対和集合は全 y 線で互いに素で
   [1, 2b−3] 収まる (K1759 の o=y インスタンス)。列 cap 3 (y 線上
   4 点共線)。colPairs(slice) ≤ (2b−3) − minColPairs(他スライス)。
   (ii) X 線矩形補題: 満杯 x 線 2 本 (y,z 固定) は軸平行矩形→共円→禁止、
   ゆえに安全集合の 2 スライスは局所 id で |pts0∩pts1| ≤ 1。
   (iii) Sum2 マスクバケット化 (実装手法・健全性は v1 と同一)。
   **round7 正誤 2 の「(2,6,8) T=24 実行不可能」見積りを撤回**:
   {2^12} 型スライス {2^6} (6×8) の P-safe 設定数は対和のみの上界
   95,590,080 に対し Y 軸予算導入で実測 2,230 (1/42,865)・通過ペア
   1,468。T=24 は実測 712s で完全実行された。v2f (flush 付き) は
   環境リセットで実行中プロセスが全滅しても witness を紛失しない。
6. **K_2D(6,8) = 13** (完全 B&B・補助平面値)。a=6 列は m=2..8 で
   6,8,9,10,11,13,13。(6,7)=13 の m+a−1 則超過 (2a+1) は (6,8)=13 の
   増分 +0 で回収される (a=4 の (4,5)=9→(4,6)=9 と同型)。**偶数 a の
   m=a+1 超過は m=a+2 の増分 0 で m+a−1 線が追いつく**という成長則の
   精緻化データ点。平面側の m_stab(6)=13 (K1784) と接続。
7. **hunt_2d_3a.js の safeAdd 正誤** (K1758 正誤 2): 旧 safeAdd は
   2 新点 + 2 旧点の 2+1+1 分割を取りこぼし、出版済み (4,9) witness
   が 1 組の禁止組を含む (catalog-free 検査 495 組中 1 違反)。
   **値は不変** (B&B witness と修正ツールの新 witness の 2 系統で下界
   維持・全称閉包 K_2D(4,m)=12 ∀m≥9 は影響なし・尽くし結果は健全)。
   修正ツール hunt_2d_T.js の較正 9 ケースはすべて既知値と一致し、
   K1783 (pack_enum) の K_2D(5,11)=14・(5,12)=15・m_stab(5)=12 を
   行優先の独立実装で交叉検証した。
8. **b=6・(2,5,9) カタログの 3 実装検証** (catalog_check.py・JS と
   コード非共有の Python/Fraction 全数照合 + catalog_verify_full.js
   の第 3 実装): (2,6,6)/(2,6,7)/(2,6,8)/(2,6,9)/(2,5,9) の 5 カタログで
   全 C(n,4) サブセット (計 14,194,536) の双方向集合一致
   (only_in_python=0・only_in_catalog=0・第 3 実装も全 MATCH)。
   決定法の前提カタログは 3 実装で一致。

## 方法

decide_2bm.js (v1・K1757) は予算定理により T 点安全集合の行サイズ型を
全列挙し、x-swap 商・P-safe スライス設定・対和非交差・C 型交差検査・
全カタログ最終検査を行う完全決定手続き (較正 15/15)。v2 は上記 3 制約を
追加し、(2,6,6) T=21 で v1 と同一結果 (0 解) を 59.4s→32.5s で再現、
(2,6,8) T=24 を 712s で完全決定した。v2f は witness を発見即座に
flush する変種。witness はすべて catalog-free Fraction 検査
(witness_check.py) で独立検証し、(2,5,9) は 2 系統が相互独立。
並走インスタンスが flush で確保した witness 4 件は本インスタンスが
出版前に独立検査してすべて safe を確認した。

## 根拠と限界

- 厳密値 6 件 ((2,5,9)=22・(2,6,6)=20・(2,6,7)=22・(2,6,8)=23・
  (2,6,9)=25・K_2D(6,8)=13) は有限完全列挙 (決定法・B&B) による
  上界 + catalog-free 検査済み witness による下界の一致。
  決定法は K1755 の予算定理・分類定理 (全称証明+機械検証済み) に、
  v2 はさらに K1759 (全称証明+機械検証済み) に依存。依存は
  depends_on フィールドと JSON の depends_on で明示。
- 決定法が使用するカタログは 5 箱とも独立幾何全数照合 + 第 3 実装で
  検証済み (計 14,194,536 サブセット・双方向一致)。
- K_2D(6,8)=13 は完全 B&B (planar_capacity.js・complete:true)。
- hunt_2d_T.js の尽くし結果 ((5,10)・(5,11)) は行 cap 3・行間対和補題
  (K1758)・完全カタログ検査に基づく有限完全列挙。(5,11)・(5,12) は
  K1783 との交叉検証として位置づけ (主張の新規性は K1783 が保有)。
- (2,6,7) T=22・(2,6,8) T=23・(2,6,9) T=25・(2,5,9) T=22 の完全列挙
  レポートは実行中 (値の確定には不要: 上界は T+1 の完全排除・下界は
  検証済み witness で確定)。
- 修正予想 (m≥b+3 等号・m∈[b,b+2] は b≥5 で −1) は有限データに基づく
  予想のまま (b=7 の (2,7,9) T=28 判定が次の検証対象)。

## エピステミック状態

K_circ(2,5,9)=22・K_circ(2,6,6)=20・K_circ(2,6,7)=22・K_circ(2,6,8)=23・
K_circ(2,6,9)=25・K_2D(6,8)=13 は有限完全探索による厳密値 (witness は
catalog-free 検査済み・(2,5,9) は 2 系統)。修正予想と m∈[b,b+2] 例外の
一般化は有限データに基づく予想。標準 11×11 空盤・19 roots・
二石 root {60,27}・第三手 {100,108}・全 closure class は全時点 UNKNOWN・
verdict 不消費・check.py/build.py 未実行 (sandbox に repo なし・SCHEMA.md と
K1757/K1758 型に手動準拠・慣例開示)。
