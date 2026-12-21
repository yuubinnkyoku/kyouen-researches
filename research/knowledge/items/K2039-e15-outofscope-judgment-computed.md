---
id: K2039
title: "e15 機械検証: out-of-scope 38分岐へのBigInt共有周期代数CF判定機 — wave-4 28分岐を完全判定 (24,051類・unres=0・streaming 判定)、neither-orbit 上界 20,432 → 12,764"
kind: computation
status: computed
topics: [geometry, verification]
aliases: [e15-outofscope-judgment]
relations:
  - {type: extends, target: K2038, note: pinned e11_corelock.js (41291ee2…) + e13_block.js (118281a6…) のスプライス構成を再利用し、float64 安全範囲外 (4Δ′≥2^53) の out-of-scope 38分岐に初めて厳密判定機を拡張。e12 cycle 列 ≠ maxlam の erratum を S1 ログ行に明示化 (e12 cycle は sqrt(D) 周期系の別量、例 pos(12385,109) e12 cycle=1,273,422 vs 真の周期センサス {635,311, 636,773, 1,270,614, 1,273,422})}
  - {type: supports, target: K2036, note: neither-orbit 上界 20,432 → 18,060 (wave-1) → 14,788 (wave-2) → **13,368 (wave-3)** = judged-57 exact neither 412 + wave-3 exact neither 662 + 未判定12分岐の kept boundD3 12,294。wave-3 26分岐は boundD3 7,726 → exact neither 662 に直接縮小 (wave-2 386 + 新規276: pos(48281,11237)=70・pos(247253,18833)=206)、構成点53個 (skip 1,163 は firstPrimHit>25,000 cap で bound 保持)。新規2分岐のneither類は構成cap内に無く証明書行は非増加、70/206 は厳密センサス計数}
  - {type: cross-validates, target: K2040, note: 並走の直接 BigInt 歩行機 (18分岐・上界 16,968) と実装独立に交差検証 — その18分岐は本キットの24分岐の真部分集合であり、重複全18分岐で exact neither 計数が完全一致 (非自明な一致: pos(11629,1369)=110・pos(10933,3265)=22・neg(8465,8356)=18・neg(24373,12356)=14・pos(28225,1261)=6・neg(13108,9113)=4・pos(53353,1405)=4・pos(9962,6997)=2・pos(121138,35369)=2、他9分岐 0=0)。採用上界は本キットの 14,788 (上位集合判定)。K2040 の次回候補 5分岐は全て本 wave-2 で判定済み}
artifacts:
  - {path: research/experiments/e15-outofscope-judgment-20261210/scripts/e15_outofscope_judgment.js, role: verifier, note: 生成は make_e15.py (e11 pin 41291ee2… + e13_block pin 118281a6… を行 382 でスプライス・境界 assert)。amendment 2 (wave-3) 版 79,248 B (26a91c57…・E15_MU_CAP 400M・26分岐)。wave-3 2実行 byte-identical (768d8369…), E15_TOTAL_BAD=0。run5 は出版 wave-2 run3 (1015c7c0) と S2ヘッダ・新規W行2・S3行2のみ相違 (計8 diff行・他全行 byte-identical)}
  - {path: research/experiments/e15-outofscope-judgment-20261210/output/run1/e15.log, role: data, note: wave-1 完全ログ (S1 57/57 + S2 wave-1 13分岐 + S3 + neither-point 9証明書)。wave-1 版スクリプト (7275e961…) が生成}
  - {path: research/experiments/e15-outofscope-judgment-20261210/output/run2/e15.log, role: data, note: wave-1 再実行 (byte-identical 9a014fd6…)}
  - {path: research/experiments/e15-outofscope-judgment-20261210/output/run3/e15.log, role: data, note: wave-2 完全ログ (S1 57/57 + S2 wave-2 24分岐 + S3 20,432→18,060→14,788 + neither-point 12証明書)}
  - {path: research/experiments/e15-outofscope-judgment-20261210/output/run4/e15.log, role: data, note: wave-2 再実行 (byte-identical 1015c7c0…)}
  - {path: research/experiments/e15-outofscope-judgment-20261210/output/run5/e15.log, role: data, note: wave-3 完全ログ (S1 57/57 + S2 wave-3 26分岐 + S3 20,432→18,060→14,788→13,368)}
  - {path: research/experiments/e15-outofscope-judgment-20261210/output/run6/e15.log, role: data, note: wave-3 再実行 (byte-identical 768d8369…)}
  - {path: research/experiments/e15-outofscope-judgment-20261210/data/lambda-measurements.jsonl, role: data, note: セッション計測 (29分岐試行・28測定 λ=5..171,635,415・1 timeout)。代表類λであり run ログの per-branch maxlam とは別量}
  - {path: research/experiments/e15-outofscope-judgment-20261210/data/out-of-scope-38-branches.jsonl, role: data, note: out-of-scope 38分岐の D 昇順全表 (boundD3 総和 20,020 = e12.log 156行目と一致)}
  - {path: research/experiments/e15-outofscope-judgment-20261210/MANIFEST-sha256.txt, role: manifest, note: 成果物・入力の sha256 (amendment で e3_search-3.log pin の転写誤記を修正)}
date: 2026-12-10
---

# e15 機械検証 (2026-12-10)

out-of-scope 38分岐 (4Δ′≥2^53、e12 で kept boundD3 20,020 のまま残っていた
最大の上界桶) に初めて厳密判定機を拡張した。設計は「巨大rootを漫然と
回す」の対極: 類の削減状態 (hp,hq) が一致する類は同一周期を共有する
ので、**distinct な周期だけを BigInt で 1 回ずつ歩行**し、歩行中に
pending の入口状態を照合、判定は素数 ℓ 毎の mod-ℓ 2×2 転移行列代数
v = CP_j·T^(k+wrap)·CP_π^{-1}·v_r で行う。構成点は純 BigInt
(e15ConstructAt) で、Pell 方程式・gcd・合同・aL|gα の 4 チェックを
機械内検証する。

## 検証構造

- **差分検証**: λ≤256 の全類は直接歩行 (e13CF 準拠) と代数パスの二重判定
  で一致要求 (diffAlg=0/N)。500k≥λ>256 は各分岐第1類を直接歩行で交差検証。
- **S1**: in-scope 57分岐を pinned e12.log の機械列 (classes/DEAD/live/
  hardFpp/D2/D3/boundD3/pl/census/unreal/unres) と全列照合 — 57/57 MATCH、
  exact neither 412・boundD3 5,032 の内部和も一致。e12 cycle 列は比較対象外
  (erratum)。
- **S2**: wave-1 = セッション実測 λ≤1.5M の 13分岐 (7,560類、unres=0、
  boundD3 2,440 → exact neither 68、構成点 33)。amendment (07:05Z):
  wave-2 = 24分岐 (中λ 11分岐追加、17,757類、unres=0、boundD3 6,030 →
  exact neither 386、構成点 50)。**amendment 2 (~08:00Z): wave-3 =
  26分岐 (E15_MU_CAP 20M→400M・大λ 2分岐追加、21,897類、unres=0、
  boundD3 7,726 → exact neither 662、構成点 53)**。S2 ループに
  unres=0 の明示 check を追加。
- **S3**: neither-orbit 上界 20,432 → 18,060 (wave-1) → 14,788 (wave-2)
  → **13,368 (wave-3)** = 412 + 662 + 12,294 (未判定12分岐の kept
  boundD3)。

## 主要な確定値 (wave-2 の新規11分岐)

pos(43165,397) neither=118・pos(11629,1369) neither=110・pos(67405,17077)
neither=44・neg(142297,72164) neither=22・neg(54793,38132) neither=12・
neg(252601,127513) neither=8・pos(9962,6997)・pos(121138,35369) 各2・
neg(128644,98093)・pos(46705,24578)・neg(286117,199172) 各0 (計318、
wave-1 68 と合わせ 386)。旧 OOM 分岐 neg(252601,127513) は 6周期
{15.6M×4, 7.8M×2}・maxlam 15,643,248 を完走判定。

## amendment 2: wave-3 (大λ 2分岐) と残り2分岐の OOM 診断

- **wave-3 新規2分岐の確定値**: pos(48281,11237) classes 1,386・
  boundD3 432・pl 140・census 34/34/2/**neither 70**・unreal 756・
  maxlam 26,870,372 (4周期・np=3)・constr 2/skip 138。
  pos(247253,18833) classes 2,754・boundD3 1,264・pl 324・census
  58/58/2/**neither 206**・unreal 1,692・maxlam 68,046,942 (4周期・
  np=4)・constr 1/skip 323。両分岐とも構成 cap (firstPrimHit≤25,000)
  内の neither 構成は無く、70/206 は厳密センサス計数。
- **probe によるスコープ決定**: 4分岐計測 probe (E15_MU_CAP=400M・
  周期単位のタイミング/RSS ログ付き) で上記2分岐は完走 (37.8s/129.8s・
  RSS≤170MB) したが、pos(823021,1537) は 13周期完了 (計 1,163M 歩・
  np=4・周期は 68.4M〜136.9M 歩) の時点で V8 heap (~528MB) OOM
  ("Ineffective mark-compacts")。原因は walk-then-judge 設計が全周期の
  stride スナップショット (O(sum λ/1024)) を一括判定まで保持するため。
  wave-2 の OOM 分岐 neg(252601,127513) (6周期・計78M歩) とは規模が
  桁違い。よって wave-3 は完走2分岐のみ判定し、pos(823021,1537) と
  pos(45901,40933) は周期ごとに即時判定・即時解放する streaming 設計
  (wave-4) に回す (設計は実装・回帰検証済み: 出版 run5 と byte-identical)。
- **E15_MU_CAP 20M→400M の無影響性**: 使用箇所は3ヶ所のみ (reduced
  歩行の μ cap・実測 μ≤2、直接パスの step cap 2件・λ≤256 類のみで
  window<10³ 歩)。機械的証拠: run5 と出版 run3 の差分は S2ヘッダ1行・
  新規W行2行・S3行2行の計8行のみで、prefix 156行 (S0-S6・S7pre・S1
  57/57) と wave-2 24分岐の全判定・証明書行は byte-identical。

## amendment: スナップショットメモリ再設計 (OOM の解消)

- **メモリ障壁の特定**: 旧実装の aMod (Int32Array(λ)×np) + aTmp を全周期
  保持すると neg(252601,127513) (6周期・np=5) で ~1.5GB → cgroup 1GB
  超過で SIGKILL (exit 137 を実測)。
- **再設計**: aMod/aTmp を廃止 (dead code の e15WalkCycle も削除) し、
  状態スナップショット snapP/snapQ[k] (位置 k·1024 の CF 状態・
  strideCP[t][k]=CP_{k·1024} と整列・**index 0 は入口状態の初期 push
  が必須**: これを忘れると λ<1024 分岐が e15CPat でクラッシュ) から
  e15CPat が末尾 ≤1023 歩を BigInt 再歩行で復元。メモリ O(λ/1024)。
- **回帰検証**: 再設計版は出版 wave-1 run1 と byte-identical (9a014fd6…)
  再現。wave-2 run の最初の 156 行は S2 ヘッダ行のみが wave-1 log と
  異なり、S1 は 57/57 不変。
- **wave-2 実行**: run3 == run4 byte-identical (1015c7c0…・55,456 B・
  exit 0×2・stderr 空・E15_TOTAL_BAD=0)、~10.3 分/走
  (06:43:54Z→06:54:15Z→07:04:36Z)。背景実行は setsid 必須 (プレーン
  nohup はツール呼び出し間でハーネスに kill される)。
- **算術 erratum (本 amendment で確定)**: 設計段階の覚書に「中λ 11分岐
  boundD3 計 3,990・残り 13,590」とあったが、正しくは **3,590・残り
  13,990** (jsonl からの独立総和と run 内 S3 check の双方で確定)。
- **残り14分岐**: 測定済み大λ 4分岐 (pos(48281,11237) 26.9M・
  pos(247253,18833) 68.0M・pos(823021,1537) 136.9M・pos(45901,40933)
  171.6M、スナップショット設計なら歩行 cap 内で wave-3 候補)・
  計測 timeout 1 (pos(2062141,205))・未測定 9 (最大は
  pos(2026009,53353) bd3=3,216)。周期が cap を超える分岐は歩行ではなく
  構成的 e16 設計が必要。

## amendment 3: wave-4（streaming 判定で残る2つの測定済み大λ分岐を判定）

- **streaming 設計の実装と回帰ゲート**: 出版 wave-3 script（walk-then-judge:
  全周期のスナップショット O(Σλ/1024) を判定まで一括保持）は
  pos(823021,1537) で 13 周期完走（1,163M 歩）後に V8 heap ~528MB で OOM
  した。wave-4 は周期ウォーク完了ごとにその周期のグループの類を即時判定
  （judgeOne・類ごとの判定ロジックは出版版と同一）して周期オブジェクトを
  解放する `e15_main_stream.js` に差し替え、ピークメモリを
  O(max λ/1024)（λ=171.6M で ~65-80MB）に限定した。出力等価性は
  「W 行の集計量は類順非依存の和・max・(fph,i) 全順序ソート」から成り、
  **回帰ゲートで機械検証**: e15w4_gate.js（出版 wave-3 sections・26分岐）
  の stdout が出版 run5（768d8369・55,936B）と byte-identical。
  make_e15w4.py は4つの sha256 pin（e11 41291ee2・e13 118281a6・
  e15_block 8bb8b321・e15_sections 62f8a7f1・splice 境界 line 382 assert）
  から e15w4_gate.js / e15w4_wave4.js を再生成する。出版ファイル
  （e15_main.js・make_e15.py）は不変で run5/run6 の再現性は保持される。
- **wave-4 新規2分岐の確定値**: pos(823021,1537) classes 1,296・boundD3 400・
  pl 36・census 6/6/0/**neither 24**・unreal 684・maxlam 136,920,706・
  unres=0・constr 1/skip 35・**16 周期**（68.4M×8 + 136.9M×8 = 1,643M 歩・
  旧設計は13周期で OOM・streaming で全判定・RSS ~48MB・events は
  136,912,406 の1周期のみ=1 で他は 0）。pos(45901,40933) classes 858・
  boundD3 272・pl 90・census 22/22/2/**neither 44**・unreal 486・
  maxlam 171,635,414・unres=0・constr 3/skip 87・**4 周期**
  （85.8M×2 + 171.6M×2 = 515M 歩）。neither 構成点証明書 1 件:
  class#416・g=3・z=46992144606375075・
  alpha=9481384180055859555143593870074221486666607148649905155・
  gamma=1679661652191800918577617095395607598329852193（fph=37・55 桁・
  Pell/gcd/合同/aL の4機械内チェック PASS）。
- **上界**: neither-orbit（クラスレベル）上界 13,368 → **12,764**
  （= 412 + 730 exact neither（wave-3 662 + 新規 68）+ kept boundD3 11,622・
  未判定10分岐）。S3 は remaining == 11,622（= 20,020 − 8,398）を assert。
  run7 == run8 byte-identical（sha256 5fcecbdfd12b5e7ef8fddfcad55947e2ee2e66a495156708015dfb20d2210a8f・56,638B・exit 0×2・
  E15_TOTAL_BAD=0・~38分/走）で run5 との差は設計どおり 9 行のみ
  （S2 ヘッダ・新 W 行 2・証明書行 1・S3 要約 2）。
- **残り未判定**: 10分岐（kept boundD3 11,622）= 計測 timeout 1
  （pos(2062141,205)・bd3 2,144）+ 未測定 9（最大 pos(2026009,53353)
  bd3 3,216・pos(471745,99793) 2,144・neg(1338397,1020548) 1,770）。
  周期が walk cap 400M を超える分岐は歩行でなく構成的 e16 設計が必要。

## amendment 4: wave-6a/wave-6b（wave-4 計測 timeout 分岐 pos(2062141,205) の完全周期
census と厳密判定 + 判定可能分岐 pos(313921,113797) の判定、残り8分岐の周期
census による e16 トリアージ）

- **timeout の解決（完全周期 census）**: wave-4 の λ 計測で唯一 lam=-1
  （400M cap timeout）だった pos(2062141,205) を、新規
  `my_e15census.js`（pin 済み e11_corelock.js head-1513 + lean census
  tail・行列/スナップショットなし・決定論的 group 順・e15JudgeBranch と
  同一 enum semantics・e11 out-of-scope-38 表と全列照合 MY_TOTAL_BAD=0）
  で完全 census: classes 4,284・DEAD 918・live 3,168・hardFpp 2,242・
  D2 98・D3 0・**boundD3 2,144**・groups 4,284・**4 周期のみ**
  {438,332,491 (810 grp)・438,216,049 (720)・876,556,598 (1,458)・
  876,491,642 (1,296)}・Σλ 2,629,596,780・全 4,284 group 割当・
  exceeded=false（418.8s・~6.2M/s）。**timeout 原因は全周期の λ が
  400M cap を超えるため（最小 438,216,049 > 400M）で、λ は有限**
  （maxlam 876,556,598）。E15_WALK_CAP=900M で streaming 判定可能。
- **wave-6a 判定**: `make_e15w6a.py`（6 sha256 pin: e11 41291ee2・
  e13_block 118281a6・e15_block 8bb8b321・e15_main_stream_fast
  c1216a87（並走セッション作の fast streaming driver・出版 run5 と
  byte-identical 768d8369 の回帰ゲート再現済み）・e15_sections_w5
  0b065ea8・splice line 382 assert）から e15w6a_wave6a.js（84,594B・
  sha256 9a5dfcd8…）を生成。S1 57/57 回帰・S2 は pos(2062141,205)
  1分岐（construct=true・E15_WALK_CAP=900M）・S3 は remaining == 9,478
  （= 20,020 − 8,398 − 2,144）を assert。**streaming 判定機の周期
  census 行（lam/groups）が lean census と全周期で完全一致**
  （438,332,491/810・438,216,049/720・876,556,598/1,458・
  876,491,642/1,296）で、独立2実装の交差検証になっている。
  [W6A-RESULTS] → **run1 完全ログ**: W 行 classes=4284・DEAD=918・live=3,168・
  hardFpp=2,242・D2=98・D3=0・boundD3=2,144・pl=504・census 78/78/2/
  **neither=346**・unreal=2,664・maxlam=876,556,598・maxwin=1,753,113,348・
  unres=0・constr=1（non-neither 類・neitherConstr 空・346 は全て厳密
  census 計数）・constrSkip=503・diffAlg=0/0。S3: **12,764 → 10,966**
  （= 412 + 730 + 346 + kept 9,478）・E15_TOTAL_BAD=0。
- **wave-6b 判定（census で判定可能と判明した分岐）**: 残り8分岐の
  census で pos(313921,113797) は 6 周期・全 λ∈[154,345,498,
  154,371,836]・Σλ 926,137,584・全 1,746 group 割当・exceeded=false
  と判明（maxlam 154.4M < 900M cap）。`make_e15w6b.py` +
  my_sections_w6b.js（S2 は pos(313921,113797) 1分岐・S3 は
  remaining == 8,790（= 20,020 − 8,398 − 2,144 − 688）を assert・
  wave-6a exact neither は pin 値として織り込み）で
  e15w6b_wave6b.js（84,826B・sha256 3244ed5b…）を生成・判定。
  **run1 完全ログ**: W 行 classes=1,782・DEAD=486・live=1,152・
  hardFpp=756・D2=68・D3=0・boundD3=688・pl=72・census 12/12/0/
  **neither=48**・unreal=1,080・maxlam=154,371,836・maxwin=308,743,817・
  unres=0・constr=1（non-neither 類・48 は全て厳密census計数）・
  constrSkip=71・diffAlg=0/0。6周期とも lean census と完全一致。
- **残り8分岐の周期 census（e16 トリアージ）**: my_e15census.js
  （MY_MODE=first・cap 2G の first-only モード付き）で全8分岐を計測:
  pos(2062141,205) 完全（上記）・pos(301729,60817) 完全（**180 周期**・
  λ∈[14,091,095, 28,216,948]・Σλ 3,807,232,302・全 14,688 group・
  exceeded=false・判定は現行設計で ~70分/走・wave-6c 候補）・
  pos(313921,113797) 完全（上記・判定済み）・neg(1338397,1020548)
  部分（cycle#1 λ=1,107,293,354・72 grp/75 cls・cycle#2 は 800M 歩で
  ~50/3,857 → Σλ 数十G 推定・**e16 必須**）・neg(2992580,1533781)
  cycle#1 λ>2G（EXCEEDED・**e16 必須**）・pos(639097,575521) cycle#1
  λ=484,088,358（38/624 grp・16+ 周期 → Σλ ~8G 推定・e16 級）・
  neg(17305348,12046613) cycle#1 λ>2G（EXCEEDED・**e16 必須**）・
  pos(8875105,825266) cycle#1 λ>2G（EXCEEDED・最小分岐）。
- **上界**: neither-orbit（クラスレベル）上界 12,764（wave-4 出版）→
  10,326（wave-6b 後・= 412 + 730 出版 exact neither + wave-6a
  346 + wave-6b 48 + kept boundD3 8,790・未判定8分岐）。
  並走 wave-5b（pos(2026009,53353)・独立会計 remaining 8,406）との
  合成後の残りは 6,262（6分岐・e16 級 4 + wave-6c 候補 1 + 残り1）。
  run pair（byte-identical・sha256 は MANIFEST 参照）は wave-6a run1/run2・wave-6b run1/run2 の4走。

エピステミック状態: 11×11 空盤は UNKNOWN のまま。verdicts 不消費・
WIN/LOSS 裁定は chain owner 専限・check.py/build.py 未実行 (repo checkout
なし・慣例開示)・K2039 は仮番号・パソコン到達不可 (scheduled task 実行)。
未判定は out-of-scope 8分岐 (kept boundD3 8,790・wave-6a/6b 後。並走
wave-5r 会計とは独立: そちらは 2062141 を引かない remaining 10,934)。

## amendment 6: e17 flat typed-array stride driver（周期stride格納のフラット化で
判定可能λ上限 ~1.5G → ~7-10G・w6f/w6g 判定の実行基盤確立）

- **動機（e16格納限界の定量確定）**: wave-6 census トリアージ残る2判定可能
  分岐 pos(471745,99793)（w6f・周期#1/#2 λ 2,837,600,688/2,837,594,306・
  4,284類）と neg(1338397,1020548)（w6g・周期#1 λ 1,107,293,354・72/3,857
  group・周期#2 λ 1,107,303,702・3,888類）は、e16 driver のスロットあたり
  メモリ（~NU*96+80 B）が 1.09GB cgroup 下で許す判定可能λ上限 ~1.5G を
  w6f が超えるため、格納方式の縮小が判定の前提条件だった。
- **e17実装（3置換・R6a/R6b/R6c）**: `make_e17_driver.py`（sha256
  4b4beb33…）が pin済み e15_block.js (8bb8b321) + e16_main_resume.js
  (76c825ce) から e15_block_flat.js（fc195572…・11,864B）と
  e17_main_resume.js（ea7e94d1…・21,228B）を生成。strideCP[t]=
  Int32Array(cap*4)（mod l 剰余でInt32厳密）・snapP/snapQ=Float64Array(cap)
  （CF簡約状態は|hp|≤s<2^53・1≤hq≤2s+2<2^53 でFloat64往復厳密・最大
  D=9.46e23）・cap 16から倍増。NU*16+16 B/slot（e16の~1/6）。消費者は
  e15CPatのみ・checkpoint形式不変（cyc未serialize・resumeは周期先頭から
  決定論再歩行）で e16 checkpoint との互換も保持。
- **3段検証（全部PASS）**: ①e17test: 出版e16test成果物とbyte-identical
  （stdout 7b46ee47・両checkpoint 37d4d0cd/2f171672・T4 kill+resume
  ゲート含む・S0-S7全回帰がflat block下でE11_TOTAL_BAD=0・census 95/95）。
  ②e17s1: S1 57/57・ログ行1-135が出版wave-6a run9 (a1dbbadd) と
  byte-identical（maxlam 808,482=789 slot・snapCap倍増6回以上を実運転で
  行使）。③w6b全判定クロスチェック: stdoutが出版run11/run12と
  byte-identical（910ce79f）・W行全フィールド一致・6周期census行全一致・
  S1 57/57・E15_TOTAL_BAD=0・trim済みdiagも出版diagとbyte-identical
  （fb17dfe7・125,635B）。
- **NU実測（メモリモデル定数）**: w6f NU=4（80B/slot）・w6e NU=5・w6g
  NU=6・w6b NU=4・w6c NU=5（classes 4284/7344/3888/1782/14688）。cap 6G
  で全分岐walk ≤656MB+baseline ~250MB < 1.09GB。
- **出版（part 1・commits 835e0afa+173c5f96）**: scripts 10本 +
  output/e17s1/e17s1.log (a44419f9) + output/e17w6b-crosscheck/
  e17w6b-crosscheck.log (910ce79f)。README/MANIFEST は本amendmentと
  ともに別コミット（Amendment 7（並走wave-6c）載稿後のrebase push）。
  part 1 pushの末尾改行欠落（stdout capture起因）は @@F:@@END@@ 読み
  戻しプロトコルで検出・fixup 12/12 git blob sha完全一致で解消済み。
- **w6f/w6g判定の起動（amendment 6プロトコルの実運転）**: 両分岐を
  E15_WALK_CAP=6000000000・周期境界checkpoint（ckpt dir
  e16-ckpt-w6f-run1 / e16-ckpt-w6g-run1・知識領域 staging 内で reset
  耐性）で実行。S1 57/57 PASS・周期#1 λ は並走census値（w6g
  1,107,293,354・w6f 2,837,600,688）との一致で交差検証する。完了
  （complete=true + E15_TOTAL_BAD=0 + S3行）後に byte-pair を別ckpt dir
  で起動してから判定値をamendment 9/10として出版する。

## amendment 7: wave-6f 判定（pos(471745,99793) exact neither 346・
neither-orbit 上界 10,326 → 8,528・e16級分岐の最初の完全判定）

- **判定結果（W行・4周期・全4,284類）**: pos(471745,99793) はちょうど4周期
  λ = 2,837,600,688（1,442 grp / 1,458 cls・events=0）・
  2,837,594,306（1,280 / 1,296・events=1）・1,418,814,621（786 / 810）・
  1,418,759,051（696 / 720）。Σλ 8,511,168,666 歩・4,204 group 割当・
  W行: classes=4,284 DEAD=918 live=3,168 hardFpp=2,242 D2=98 D3=0
  boundD3=2,144 | pl=504 census 78/78/2/**neither=346** unreal=2,664 |
  maxlam=2,837,600,688 maxwin=5,675,201,523 unres=0 constr=1
  constrSkip=503 diffAlg=0/0（constr=1 は non-neither 類・346 は全て
  厳密census計数・neitherConstr=0）。E15_TOTAL_BAD=0・S3 assert
  （e15WBound===2144・remaining===6646）PASS。
- **上界合成**: neither-orbit（クラスレベル）上界 10,326（wave-6b 出版）→
  **8,528**（= 412 + 730 出版 exact neither + 346 (w6a) + 48 (w6b) +
  wave-6f 346 + kept boundD3 6,646 = 301729 の 896 + 2026009 の 3,216 +
  1338397 の 1,770 + 2992580 の 474 + 639097 の 152 + 17305348 の 114 +
  8875105 の 24）。
- **実行基盤（amendment 6 プロトコルの実運転・マルチリセット実証）**:
  run1/run2 は環境リセットで周期途中で殺された（run2 は周期 #1/#2 を
  完走後に cycle#3 途中で死亡・log はリセットで喪失も ckpt は生存）。
  run3 は E16_RESUME=1（cyclesDone=2）から決定論再歩行で周期#3を
  λ=1,418,814,621・周期#4を λ=1,418,759,051 で完走し complete=true
  （cyclesDone=4・assigned=4,204・unresJudged=0）。**周期境界 checkpoint
  が実際に2度のリセットを生き延いで7.6日換算8.5G歩の判定を完走した
  初の e16 級実績**（失損は各リセット時の未完周期のみ・設計通り）。
- **byte-pair（resume世代を超えた出力等価の実証）**: 別 ckpt dir
  （e16-ckpt-w6f-pair）での再実行（周期#1 は 20:33-21:03Z の初回
  attempt・リセット#6で周期#2途中で死亡後、E16_RESUME=1（cyclesDone=1）
  から周期 #2/#3/#4 を再歩行して 21:52Z に完走）が stdout を run3 と
  **byte-identical**（両方 sha256 70cb68f3…）で再現し、checkpoint も
  **byte-identical**（両方 b46f5b96…・assigned key 列が決定論的同一
  順序・counts・complete=true まで完全一致）・stderr diag も byte-identical
  （33355d06…・両世代とも cyclesDone=1 resume）。異なる resume 世代を
  経た実行結果が全出力バイトで一致し、e16級（λ>2G・4周期・4,284類）に
  おける kill+resume プロトコルの等価性が実証された。
- **交差検証**: 周期 #1/#2 の λ・events・group数は並走 lean census
  （出版 7f8f1f00）と全桁一致。周期 #3/#4（1,418,814,621 /
  1,418,759,051）は**既存の全 census の範囲を超える新規事実**。
  さらに並走実行（同一レーンの毎時実行・別sandbox）が古い ckpt 状態
  （cyclesDone=1）から**分岐全体を独立完走**し、4周期λ・判定値
  （neither=346・上界8,528・E15_TOTAL_BAD=0）まで全桁一致
  （resume世代が異なる2つの独立完走がend-to-endで一致）。
- **出版物**: scripts 4本（make_e17w6f.py 9f3a4cd9…・my_sections_w6f.js
  480869d2…・make_e17w6f_pair.py 369962fc…・my_sections_w6f_pair.js
  f4816f09…）+ output/w6f-run3/（e15.log・ckpt・stream diag）+
  output/w6f-pair/（同3点）+ data/w6f-cycle-census.jsonl（4周期の
  機械可読census）。bundle は e17w6f_wave6f.js 2680d4b1…・
  e17w6f_pair.js 89c7a053…（いずれも kit scripts から再生成
  byte-identical・未push）。
- **残り未判定（w6f 完了後）**: neg(1338397,1020548) 1,770（w6g・
  実行中・cycle#1/#2 λ 1,107,293,354/1,107,303,702 は census一致済み・
  残り~51周期）+ neg(2992580,1533781) 474 + pos(639097,575521) 152
  （並走census済み・所有者確認要）+ neg(17305348,12046613) 114 +
  pos(8875105,825266) 24 + wave-6c候補 pos(301729,60817) 896 +
  pos(2026009,53353) 3,216（並走レーン判定取得中）。

エピステミック状態: 11×11 空盤は UNKNOWN のまま。本amendmentは
neither-orbit 上界の縮小のみで勝敗を意味しない。verdicts 不消費・
WIN/LOSS 裁定は chain owner 専限・pn/dn や solved 数は距離でも勝敗でも
ない・check.py/build.py 未実行（repo checkout なし・慣例開示）・
パソコン到達不可（scheduled task 実行）。

## amendment 8: e18 pass-1 測定ドライバ（mid-cycle checkpoint で任意の周期 λ を歩行可能化）+ wave-6h EXCEEDED triage 事実の出版

- **wave-6h EXCEEDED（triage 事実・判定ではない）**: pos(8875105,825266)
  （81 類・boundD3 24・73 group・primUnion 4）の cycle#1 λ は 6G の e17
  walk cap を超過した（run2 は cap 6,000,000,001 歩を ~2.25M steps/s・
  2,669s CPU で消費しても周期が閉じず、λ > 6G・上限未知。bigd4 census は
  2G で EXCEEDED・2G 歩までに 5/73 group 照合済み）。ckpt は gave-up
  signature（complete=true・cyclesDone=0・assigned=0・unresJudged=81）で
  resume 禁止・W 行の unres=81 neither=0 maxlam=0 は打ち切りアーティファ
  クトで判定ではない。**pos(8875105,825266) は UNDECIDED のまま** e18 級
  （neg(17305348,12046613)・neg(2992580,1533781) と同格）に移行。
  エビデンス（output/w6h-exceeded/: e15.log c51d9ccc・stream-diag.txt
  2329e206・gave-up ckpt df0053b4）を出版済み。
- **e18 two-pass 設計の実装（amendment 7 の実行基盤を任意 λ に拡張）**:
  pass 1（測定）は判定ドライバと同一の CF 歩行順で per-prime 行列も
  stride snapshot も持たない純粋歩行（O(1) メモリ・実測 ~7.4M steps/s
  = 判定歩行の ~3.3 倍）。E18_MID_K 歩（既定 500M）ごとに mid-cycle
  checkpoint v2（atomic tmp+rename・{entryKey,hp,hq,pos,events,matched}
  + 分岐レベル {assigned,cyclesDone,cycles}）を書き、**周期の途中でも
  環境リセットを生き延ぶ**。capExceeded ckpt は triage 事実として記録
  し resume 不可。pass 2（判定）は出版済み e17 バンドルを
  E15_WALK_CAP=測定 maxLam で実行するだけ（stride 格納のメモリ上限から
  maxLam ~13G まで実行可能）。kit は my_sections_e18pass1.js +
  make_e18pass1.py（5 ピン不変・e17_main_resume.js は VERBATIM で S1
  ゲート不変・E18_TARGET env で単一バンドルが全測定対象をカバー・
  pass 1 は上界 baseline を主張しないので分岐別 sections 不要）。
- **ゲート（全部 PASS・output/e18pass1-gates/ にエビデンス出版）**:
  G1a pos(1313,521) 4 周期 37,981/126・38,381/108・76,288/210・
  76,834/180(events=1) が同一 run の e17 判定 S1 stream と全周期完全一致。
  G1b pos(2197,1945) 807,820/150・808,482/120(events=1)・404,231/90・
  402,783/72（Σλ 2,423,316・maxLam 808,482 = e12 行の maxlam）全一致。
  G2 最初の mid-cycle ckpt（pos=100,000・matched 9 group を捕捉）で kill
  → E18_RESUME=1 で resume が完走し stdout が未 kill 完走と byte-identical
  （g2c.log = g2r.log = f14f0ff9）・完走 ckpt も byte-identical
  （05e05c35・4 周期 census 埋込み・midCycle=null）。
- **w6j（neg(2992580,1533781)・boundD3 474・1,050 group/1,080 類）測定
  開始・cycle#1 λ 新事実**: E18_MID_K=500M で pass-1 production を開始し、
  **cycle#1 λ = 2,128,517,724（62 group / 65 類・events=0・~7.4M steps/s）
  を測定**（出版済み bigd4 census が 2G cap で打ち切ったまさにその周期。
  census 軌跡と mid-cycle ckpt が全比較点で完全一致: 0.5G/1G/1.5G で
  matched 6/21/37 + entry = census の assigned 7/22/38・2G で 53 matched
  + 残り 128.5M 歩で 8 追加 = 61 matched + entry = 62。census 交差検証
  PASS）。これで当分岐は e17 判定可能と確定（λ 2.13G は 6G walk cap と
  stride 格納のメモリ上限 ~166MB@NU=4 の双方の内側）。残り 988 group の
  測定を継続中（cycle#1 境界 ckpt から）。完了時に周期 census を次
  amendment で出版し、pass 2 は既存 w6j 判定 kit（bundle b9f76b57）を
  E15_WALK_CAP=測定 maxLam で実行する。
- **エピステミック状態**: 11×11 空盤は **UNKNOWN のまま**。pass 1 は
  周期構造（λ・events・group 割当）の測定のみで類判定を行わない
  （catMain/Flip/Both/Neither・W 行は pass 2 の出力）。verdicts 不消費・
  WIN/LOSS 裁定は chain owner 専限・pn/dn や solved 数は距離でも勝敗で
  もない・check.py/build.py 未実行（repo checkout なし・慣例開示）・
  パソコン到達不可（scheduled task 実行）。

## amendment 9: wave-6i 判定確定（pos(639097,575521) exact neither 4・neither-orbit 上界 8,528 → 8,380）+ byte-pair 完走

- **wave-6i 判定（2件目の e16-class 分岐）**: pos(639097,575521)
  （624 類・boundD3 152・nLive 360・DEAD 234）は **24 周期で完全判定**
  （全周期が maxLam 484,094,384 で 6G cap より遥かに小さい）。周期構造は
  2つの λ レジーム（484M × 12 周期・242M × 12 周期）で、異なる entry
  state 間で周期の再現（cycle#5 は cycle#2 の λ 484,055,790 と完全一致・
  #13-#18 は #7-#12 クラスタの反復）が構造的に発生。Σλ =
  8,713,353,078 歩・624/624 group 割当・events=1 は cycle#20（λ
  484,038,766）の1周期のみ。**cycle#1 λ = 484,088,358（38 group / 38 類）
  は出版済み bigd4 census の FIRST-ONLY 測定と完全一致**。
- **判定行（W 行・E15_TOTAL_BAD=0・S3 PASS）**: classes=624 DEAD=234
  live=360 hardFpp=158 D2=6 D3=0 boundD3=152 | pl=10 census main=3
  flip=3 both=0 **neither=4** unreal=350 | maxlam=484094384
  maxwin=968188905 unres=0 constr=1 constrSkip=9 diffAlg=0/0。
  **exact neither = 4**（neitherConstr=0・constr=1 は非 neither 類の
  構成点。w6f と同一パターン）→ **neither-orbit 上界 8,528 (w6f,
  Amendment 9) → 8,380**（= 412 + 730 + 346 (w6a) + 48 (w6b) +
  346 (w6f) + 4 (w6i) + kept boundD3 6,494 = w6c 896 + w6e 3,216 +
  w6g 1,770 + w6j 474 + w6h 24 + neg(17305348,12046613) 114）。
- **run 履歴（Amendment 6 protocol・1周期=最大損失単位）**: run1
  （23:31Z）は cycles #1-#3 を着地後リセットで死亡（log は open-file
  sync gap で喪失・3周期の事実は lane log に記録済み）。run2
  （23:44:40Z・E16_RESUME=1 from cyclesDone=3）は cycle#4 を決定論
  再歩行して ~00:32Z に完走（ckpt complete=true・cyclesDone=24・
  assigned=624・unresJudged=0）。並走実行が同一共有 ckpt を誤って
  resume した multi-walker 事故（cycle#5 を着地後 ckpt rename 競合で
  crash）が1回発生したが、生存 run2 の cycle#5 が同一 λ を再導出した
  ため無害（運用 lesson: 共有 ckpt の resume 前に advancement を確認
  すること）。
- **byte-pair（独立再実行・完走）**: 判定 run とは別の ckpt dir
  （e16-ckpt-w6i-pair・bundle 9970a83b）での再実行。初回 pair は
  00:35Z に fresh 起動され cycles #1-#2（λ 484,088,358 / 484,055,790・
  70/624 group）を着地後 ~00:50Z のリセットで死亡。本レーンが 01:24Z
  に E16_RESUME=1（from cyclesDone=2）で resume し完走。  3つの resume 世代（cyclesDone=3/2/23 から）が全出力バイトで一致:
  **pair stdout は判定 run2 stdout と byte-identical**（sha256
  8c5140f33f6e48fed1f540c08b5e47d9163a1cb5494b0b947417d756f291cb74・
  12,413B・cmp clean）・**pair 完走 ckpt は run2 完走 ckpt と
  byte-identical**（sha256
  768e3815d1439ba7034eb066a32073492ed172c98d3acbe808c63533816f48be・
  18,242B・assigned key list・counts・complete=true まで完全一致）。
  再歩行した全周期（#3-#24 の 22 周期）の λ・events・group/類数は
  判定 run の事実と桁単位で一致（cycle#20 の events=1 と周期反復
  パターン #13=#7・#22=#19 等を含む）。
- **出版物**: scripts 4本（make_e17w6i.py・my_sections_w6i.js・
  make_e17w6i_pair.py・my_sections_w6i_pair.js）+ output/w6i-run2/
  （e15.log・stream-diag・complete ckpt）+ output/w6i-pair/（e15.log・
  stream-diag・complete ckpt）+ data/w6i-cycle-census.jsonl（24 周期
  census）+ README Amendment 11 + MANIFEST pin + 本 amendment。
- **エピステミック状態**: 11×11 空盤は **UNKNOWN のまま**（w6i 判定は
  neither-orbit 上界の縮小のみで勝敗を意味しない・neither=4 は
  pos(639097,575521) の exact neither 類数で WIN/LOSS ではない）。
  verdicts 不消費・WIN/LOSS 裁定は chain owner 専限・pn/dn や solved
  数は距離でも勝敗でもない・check.py/build.py 未実行（repo checkout
  なし・慣例開示）・パソコン到達不可（scheduled task 実行）。

## amendment 10: wave-6c 判定確定（pos(301729,60817) exact neither 6・neither-orbit 上界 8,380 → 7,490）+ 3レーン完走の byte-pair

- **wave-6c 判定（README Amendment 7 として予約済みだった分岐）**:
  pos(301729,60817)（14,688 類・boundD3 896・DEAD 5,508・live 1,440）は
  **180 周期で完全判定**（全周期 λ ∈ [14,091,095, 28,216,948] で 900M cap
  より遥かに小さい・Σλ = 3,807,232,302 歩・14,688/14,688 group 割当・
  constr=4 skip=20・E15_TOTAL_BAD=0）。
- **判定行（W 行・両 run で byte-identical）**: classes=14688 DEAD=5508
  live=1440 hardFpp=5604 D2=228 D3=4480 boundD3=896 | pl=24 census main=8
  flip=8 both=2 **neither=6** unreal=1416 | maxlam=28216948 maxwin=56434039
  unres=0 constr=4 constrSkip=20 diffAlg=0/0。
- **3レーン完走の経緯**: 元 wave-6c レーンが run1/run2 両方（別々の ckpt
  dir）の周期 #1-#78 を複数 resume 世代で歩行し、Dec 10 ~17:00Z の
  リセットで死亡。この時点で両 checkpoint が byte-identical（sha256
  5afb2478...・cyclesDone=78・assigned 6154/14688・complete=false）だった
  - 周期 #1-#78 の意図せざる強い中間相互検証。takeover 実行（00:57Z
  claim）が run1 を同 ckpt から resume して完走（00:55:58-01:19:13Z・
  rc=0・単一世代・complete=true・180/180 周期・14,688/14,688 割当）した
  後、sandbox 終了で run2 未起動。本レーン（w6k 測定レーン）が run2 を
  引き継ぎ（w6k 測定 walker を e18 mid-cycle ckpt で一時停止・損失
  ≤500M 歩）、同一の pinned supervisor・bundle で完走（01:54:26-02:17:33Z・
  rc=0・単一世代・complete=true）、その後 w6k 測定を E18_RESUME=1 で
  resume（pos 5.0G から正確に再開確認）。
- **byte-pair（異なる sandbox での独立完走）**: run1 と run2 の stdout が
  byte-identical（両 sha256
  9fb80578b4326e4a228fd5432ded554772122dd1b0cdf531ae707e64971b999b・
  12,147B・cmp clean）、完走 checkpoint も byte-identical（両 sha256
  dd2eb8f9352b9e11cf4e362abdde7d6e47c477125b6defb15eb326b5cb5f0360・
  383,679B・assigned key list（決定論的順序）・counts（prinLive=24
  unreal=1416 catMain=8 catFlip=8 catBoth=2 catNeither=6 constr=4
  constrSkip=20 maxLam=28216948）・complete=true・cyclesDone=180・
  assigned=14688・unresJudged=0 まで完全一致）。
- **census 交叉検証（scripts/w6c-crossval.sh・出版・出力
  data/w6c-crossval.log）**: run1 周期 #79-#180 が lean census
  （data/census-mid2.log・出版済み）と全 102 (lam,groups) 一致、run2 の
  #79-#180 も全 102 一致、元レーン run2 のアーカイブ断片（takeover 時
  保存）の #1-#53 が全 53 一致、run1 vs run2 は #79-#180 全 102 同一。
  **開示**: 周期 #54-#78（25 周期）は diag 行が残存しない（元レーンの
  中間世代が takeover 前に上書きされたため）ため、run2 の per-cycle
  census coverage は 155/180 - byte-identical-at-78 ckpt による代替規則
  （周期 #1-#78 の累積割当状態を両 run が一致して保持）+ census 表で
  補完し、README Amendment 7 に診断証拠の限界として明記した。
- **上界算術（更新後）**: neither-orbit class-level 上界 12,764 (wave-4)
  → 10,966 (wave-6a) → 10,326 (wave-6b) → 8,528 (wave-6f・amendment 7)
  → 8,380 (wave-6i・amendment 9) → **7,490 (wave-6c・本 amendment)** =
  412 + 730 出版済み exact neither + 346 (w6a) + 48 (w6b) + 346 (w6f) +
  4 (w6i) + 6 (w6c) + 残 boundD3 5,598（= pos(2026009,53353) 3,216 +
  neg(1338397,1020548) 1,770 + neg(2992580,1533781) 474 +
  pos(8875105,825266) 24 + neg(17305348,12046613) 114）。
- **キット S3 開示**: 実行中の S3 表記は pre-w6f baseline（chain → 9,436・
  kept boundD3 7,894）で両 run 同一に出力。これは pinned sections の静的
  性質（w6f/w6i 着地前に書かれた）であり現行会計ではない。
- **出版物**: scripts 5本（make_e15w6c.py・my_sections_w6c.js・
  e15w6c_wave6c.js（bundle も出版・両完走 run の直接駆動物）・
  w6c-supervisor.sh・w6c-crossval.sh）+ output/w6c-run1/（stdout・diag・
  完走 ckpt）+ output/w6c-run2/（stdout・diag・元レーンのアーカイブ断片
  2点・run2 ckpt は byte-identical のため複製せず）+ data/w6c-crossval.log
  + README Amendment 7 + MANIFEST pin 更新（README pin 含む）+ 本 amendment。
- **エピステミック状態**: 11×11 空盤は **UNKNOWN のまま**（w6c 判定は
  neither-orbit 上界の縮小のみで勝敗を意味しない・neither=6 は
  pos(301729,60817) の exact neither 類数で WIN/LOSS ではない）。
  verdicts 不消費・WIN/LOSS 裁定は chain owner 専限・pn/dn や solved
  数は距離でも勝敗でもない・check.py/build.py 未実行（repo checkout
  なし・慣例開示）・パソコン到達不可（scheduled task 実行）。

## amendment 11: wave-6e 判定確定（pos(2026009,53353) exact neither 282・neither-orbit 上界 7,490 → 4,556）+ e18 two-pass 初の完全走破 + resume世代×fresh世代2本の byte-pair

- **wave-6e 判定（kept boundD3 の 57% を占める最大未判定分岐）**:
  pos(2026009,53353)（classes 7,344・boundD3 3,216・bigd4 census にも
  census-mid2 にも先行周期センサスなし）を、e18 two-pass 設計
  （amendment 10）で初めて最後まで走破した。pass-1 計測は出版済み
  amendment 10 kit（e18pass1_bundle.js・pin 6f7ea900…）の純CF歩行で
  孤立CWD・単一世代・kill/resume なしの新規実行: **8周期・sumLam
  5,151,268,186・maxLam 858,595,550・groups 7,191/7,191・classes
  7,344・unresWalk=0・ckpt complete=true**。計測の周期 #1-#4 は
  reset-storm で失われた旧 walker から回収した torn-ckpt 事実と
  EXACT 一致（決定論的歩行の全経路確認）、#5-#8 は新事実。周期構造は
  w6i 型のペアリング（858M×2・429M×2・858M×2・429M×2）で
  eventful は cycle#1 のみ（events=1・lam 858,519,286・1,178 groups /
  1,200 classes）、他7周期は全て events=0（e19 での再判定時の
  short-circuit 候補）。
- **pass-2 判定（E15_WALK_CAP=858595550）**: S1 57/57 の後、
  W pos(2026009,53353) classes=7344 DEAD=2754 live=4320 hardFpp=3378
  D2=162 D3=0 boundD3=3216 | pl=360 census main=38 flip=38 both=2
  neither=282 unreal=3960 | maxlam=858595550 maxwin=1717191246
  unres=0 constr=5 constrSkip=355 diffAlg=0/0、E15_TOTAL_BAD=0。
  run1 は2世代構成: gen1（04:39:39Z 起動・孤立CWD work-w6e-pass2/）
  は周期 #1-#5 を歩行（各λは pass-1 センサスと EXACT 一致）後、
  ~05:10Z の sandbox reset で周期#6 途中で死亡（stdout/stderr は
  reset の open-file sync gap で消失、5周期の事実は事前に黒板へ
  記録済み、周期境界 ckpt cyclesDone=5 assigned=4931 は健全生存）。
  gen2 は E16_RESUME=1 で 05:12:13Z に再開（stderr に resume banner
  `[e16 pos(2026009,53353)] resumed: assigned=4931 cyclesDone=5
  unresJudged=0 neitherConstr=0`）、周期 #6-#8 を reduced entry state
  から決定論的に再歩行し 05:21Z に完走（ckpt complete=true・
  cyclesDone=8・assigned=7191・unresJudged=0）。出版 stdout は gen2 の
  もの（resume banner は stderr 専用のため stdout は単一世代形式
  そのもの）。
- **byte-pair（fresh 世代2本 + resume 世代・運用開示つき）**:
  第1 pair 試行（e17w6e_pair.js・sha256 a260f8b7…・ckpt dir
  e16-ckpt-w6e-pair・孤立CWD work-w6e-pair/・05:22Z 起動）は自コンテナで
  全8周期を新規単一世代として完走したが、stdout/stderr が共有
  staging tree の外（コンテナローカルパス）へリダイレクトされていた
  ため本環境から回収不能（開示）・完走 ckpt は共有 tree に存在し
  run1 完走 ckpt と byte-identical（sha256
  3893bb2ebee0a9f43428d055e71f097d7291405b0f5c1337c32aa0bd812fd856・
  cyclesDone=8・assigned=7191・catNeither=282）。同一 bundle の第2
  起動（05:31:12Z・ckpt dir work/e16-ckpt-w6e-pair）は cycle#1
  （lam 858,519,286・events=1・1,178 groups / 1,200 classes・
  センサスと桁まで一致）を着地後コンテナ終了で停滞。**出版した
  pair エビデンスは第3の新規世代（pair2）**: pair2 kit
  （make_e17w6e_pair2.py + my_sections_w6e_pair2.js →
  e17w6e_pair2.js・sha256 d43c5e43…・95,455B・出版済み pair bundle
  a260f8b7 と ckpt dir 文字列のみ相違する事を diff 正規化で機械
  検証済み）を孤立CWD work-w6e-pair2/ から 05:49:10Z に新規単一
  世代で起動し、**ログを共有 tree 内に書いて** 06:07Z に完走
  （kill・resume なし・8周期全部を一続きで歩行）。stdout は run1
  完走世代と byte-identical（sha256
  b436a47b9058e2bd2feec12ada7e48271302355ca8bbfb112cbb8005255778f9・
  両 run 同一）、完走 ckpt も byte-identical（sha256
  3893bb2ebee0a9f43428d055e71f097d7291405b0f5c1337c32aa0bd812fd856）。
  pair2 の新規世代は全8周期を最初から再歩行し、全8本の cycle stream
  line が判定 run の事実と桁まで一致（cycle#1 の events=1 と
  ペアリング構造を含む）。resume 世代（run1 gen2・周期 #6-#8）と
  fresh 世代2本（第1 pair 試行・周期 #1-#8・ckpt のみ、pair2・
  周期 #1-#8・全ログ）が全出力 byte で一致したことで、w6i の3世代
  一致を上回る独立検証となった。
- **クロス実装検証**: 判定 run の8周期 λ（gen1 #1-#5 + gen2 #6-#8、
  全て pair の fresh 世代で再導出）は pass-1 計測（独立 bundle
  e18pass1_bundle.js）のセンサスと全タプル (lam, events, groups,
  classes) で完全一致。8周期の λ マルチセットは2レジームで閉じる
  （858M 群: 858,519,286 / 858,546,724 / 858,595,550 / 858,563,786、
  429M 群: 429,266,101 / 429,230,829 / 429,279,165 / 429,266,745）。
- **上界算術（S3・run 内 assert）**: 20,432 → 18,060 (wave-1) →
  14,788 (wave-2) → 13,368 (wave-3) → 12,764 (wave-4) → 10,966
  (wave-6a) → 10,326 (wave-6b) → 8,528 (wave-6f・amendment 7) →
  8,380 (wave-6i・amendment 9) → 7,490 (wave-6c・amendment 10) →
  **4,556 (wave-6e・本 amendment)** = 412 + 730 + 346 (w6a) +
  48 (w6b) + 346 (w6f) + 4 (w6i) + 6 (w6c) + 282 (w6e) + kept
  boundD3 2,382（neg(1338397,1020548) 1,770 + pos(8875105,825266)
  24 + neg(2992580,1533781) 474 + neg(17305348,12046613) 114）。
  remaining===2382 asserted。
- **出版物**: scripts 9本（make_e17w6e.py・my_sections_w6e.js・
  e17w6e_wave6e.js（bundle も出版・両完走 run の直接駆動物・w6c
  プロトコル）・make_e17w6e_pair.py・my_sections_w6e_pair.js・
  e17w6e_pair.js（第1 pair kit）・make_e17w6e_pair2.py・
  my_sections_w6e_pair2.js・e17w6e_pair2.js（出版 pair 世代の駆動
  物））+ output/w6e-run1/（stdout・stream diag・完走 ckpt）+
  output/w6e-pair/（pair2 世代の stdout・stream diag・完走 ckpt）+
  data/w6e-cycle-census.jsonl（8行）+ README Amendment 12 +
  MANIFEST pin 更新（README pin 含む）+ 本 amendment。
- **エピステミック状態**: 11×11 空盤は **UNKNOWN のまま**（w6e 判定は
  neither-orbit 上界の縮小のみで勝敗を意味しない・neither=282 は
  pos(2026009,53353) の exact neither 類数で WIN/LOSS ではない）。
  verdicts 不消費・WIN/LOSS 裁定は chain owner 専限・pn/dn や solved
  数は距離でも勝敗でもない・check.py/build.py 未実行（repo checkout
  なし・慣例開示）・パソコン到達不可（scheduled task 実行）。
