# 2026-12-18 n11 plan-alignment refresh 1200z (long-lane)

## Epistemic state

11x11 空盤は **UNKNOWN**。本セッションは新測定ゼロ（joins/re-derivation
のみ）。verdicts は不消費、全行 adoption-pending scratch、WIN/LOSS
adjudication は chain-owner のみ。check.py / build.py 未実施
（repo checkout なし・慣例開示）。PC 到達不可（scheduled task）。

## セッション概要

- 引き継ぎ: 1015z セッションで公開verdict台帳は第5回refreshを完了し
  INDET 0・rows 3,224 が authoritative baseline になったが、
  「次回の台帳進展は mount 復帰時の key付き公開証拠か新規lane測定待ち」
  だった。完全性監査（code search `results-gate in:path extension:csv`・
  70 hit = 消費 69 + dryrun 1）で 0935z 以降の新規 results-gate CSV なしを
  確認し、台帳refreshは実施せず、代わりに **K2260 plan-alignment の
  1015z台帳版refresh + 凍結計画の選択status測定** を最価値作業として選定。
- 入力: 3つのK2260ピン済み成果物（worklist `202992f5` / plan `b658290a` /
  graph `54f9c364`）はknowledge stagingからsha一致で再利用。12-13
  raw-done-snapshot 6 part + 170th/180th results + 0830Z census ledger
  2 part（すべて12-13 planalign kit MANIFESTと同一pin）もstagingから
  sha一致。1015z台帳3出力はGitHubから取得し `47ae3ad9` / `b006b196` /
  `3293c539` とbyte一致。
- スクリプト: `plan_align_refresh.py`（12-13版 `plan_align.py` とコード
  非共有の再実装・全入力pin assert・3測定basis・選択status測定付き）。
  2回実行 byte-identical。

## 主結果（BASE-1015Z-C = 12-13 raw snapshot + 170th/180th + 1015z台帳）

- **再現（X-C1..C4）**: BASE-0830Z が12-13出版値を全て正確に再現
  （rows 3,296 / keys 3,078 / conflicts 0 / L516/W288/I2/unmeasured 4,296 /
  serving-class cut 747-32-74 / 非free選択のclosed 0）。
- **進捗**: 到達可能5,102 key中のplan-required実測は
  **L607 / W311 / I0 / 未測定 4,184**（12-13: L516/W288/I2/4,296）。
  LOSS +91・WIN +23。INDET は台帳から消滅済み。
- **選択status（新規測定）**: 2,261 third手群 = free 122（== free_thirds）/
  **closed 0** / **win_broken 107**（12-13: 97→+10: root 24 +4・
  root 38/48/49 +2ずつ）/ pending 2,032。選択class単位では
  free 32 / closed 0 / win_broken 24 / pending 296（45 served・251 unserved）。
  **凍結計画の選択は1つも閉じておらず、破壊のみが進行**。
  root別破壊: 48:15・12:13・5:11・38:10・24/49:9・16:7。
- **census-closable pending選択**: 未測定要求子が**すべて**worklist到達可能
  なpending選択は **40 class / 188 group / 2,864 unique未測定子**
  （head: 327:107・33260:103・11009:102・25956:102・25218:100・34117:100…）。
  現行census lane programが凍結計画を進められるのはこの40 classのみ。
  残る 256 pending class は構造的に未到達子を持ち K2261 拡張待ち。
- **class-health cross**: all_loss_full 7 class（1016, 10237, 10968, 11779,
  19299, 20417, 23482）は **0/7 が計画選択**。census closeout programの
  確保classはすべて凍結計画の352選択の外側で、laneの閉鎖は再選択通貨を
  貯めるだけで凍結計画を直接進めない。逆に served選択62 class中16 classが
  win_hit（2634, 4137, 5160, 7791, 8106, 11490, 12643, 12857, 14338,
  14743, 15453, 16008, 16131, 16513, 25835, 30565）で、16 ⊆ 24 win_broken
  （class level破壊はplan-required破壊の真部分集合で追加死なし）。
- **raw-vs-ledger residue**: 12-13 raw snapshotのうち466行が1015z台帳に
  不在（L355/W102/I9）・465 keyはrawのみ。plan-requiredでは61 key
  （L18/W43）が台帳basis外で、**+10破壊のうち8件はraw-only WIN由来**。
  12-13以降にresults-gate CSVを経由しなかったmount側rawは両basisから
  見えない（開示済みbasis限界）。

## own-bug 2件（出版前修正・計算結果への影響なし）

- 初版の選択status集計で「空のplan-required集合を持つgroup（= free_thirds
  122）」を closed に誤分類（122 == free_thirds で気づいて修正・
  X-C4で 12-13 ext-scope の closed 0 と一致確認）。
- per-class集計をgroup毎の総和で実装していたのを union に修正
  （選択statusはclassの属性で、同一classの全groupは同じstatus。
  修正前に 824 などと出ていた per-class 数値は重複込みで誤り。
  修正後 40 class / 2,864 unique 子で確定）。

## Coordinator reading（測定であって判定ではない）

- 凍結計画を進める唯一の行動可能対象は 40 census-closable pending選択
  （2,864到達可能子）。全部閉じても 2,032-188 = 1,844 pending group が
  K2261拡張（26,757行）待ち。
- 凍結計画は閉じるより壊れている（+10）。再選択参照値 43,163（11-29）は
  all_loss_full 7 class・破壊107件より前の値で、現データでの再選択
  コスティングの再実行が次の自然な測定（group→候補classの選択肢集合は
  3ピン成果物からは導出不能なため本キットでは実施せず）。

## 次回に回す事項

- 台帳: 新規 results-gate CSV なし（70 hit不変）。次回refreshは1015z以降
  の出版CSVのみ追加でよい（不変）。
- 上記「現データでの再選択コスティング」: 選択肢集合データの所在特定
  （planning kitの chosen-plans.json / optimization-results.json 系）から。
- census-closable 40 class（head 327・33260・11009…）は lane program の
  候補順位表としてそのまま使える（output/census-closable-selections.csv）。
- K2260/K2261 は本キットの数値で更新済み。worklist再構築時は過去測定値。

標準11x11空盤と19個の中央応手rootはすべてUNKNOWNのまま。
