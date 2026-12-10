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

エピステミック状態: 11×11 空盤は UNKNOWN のまま。verdicts 不消費・
WIN/LOSS 裁定は chain owner 専限・check.py/build.py 未実行 (repo checkout
なし・慣例開示)・K2039 は仮番号・パソコン到達不可 (scheduled task 実行)。
未判定は out-of-scope 10分岐 (kept boundD3 11,622)。

エピステミック状態: 11×11 空盤は UNKNOWN のまま。verdicts 不消費・
WIN/LOSS 裁定は chain owner 専限・check.py/build.py 未実行 (repo checkout
なし・慣例開示)・K2039 は仮番号・パソコン到達不可 (scheduled task 実行)。
未判定は out-of-scope 10分岐 (kept boundD3 11,622)。
