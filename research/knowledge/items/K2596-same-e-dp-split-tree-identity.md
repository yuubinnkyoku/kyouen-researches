---
id: K2596
title: "同一e軌道のDP分割木共有: canon-slice65（runCaseCanon forcePrefix）のslice→(c0,c1)写像は同一eクラスタ内の軌道間で完全一致する。機械検証: whale帯マルチメンバクラスタ11/11すべて（26軌道・21 pairwise・38,758 split node比較・不一致0・片側のみ0）— cluster 0（96597 vs 96599・e=1,343,013,188,128・3,872/3,872・混成s4h2/s2h4・k3）+ cluster 3（461/461）+ cluster 5全4軌道（1,203/1,203×6 pair）+ 8クラスタ掃引（cluster 1=890×6 pair・6=1,251・9=1,970・11=1,970・13=2,220・17=2,795・19=4,236・23=7,425・thresh 1e10 fresh-start）。leaves/closed会計は軌道固有のまま（分割木のみ共有）。完走時のdone集合（c>0葉の全集合）は同一threshクラスタ内で軌道間で同一: cluster 0で96597/96599両完走recordのdone sliceキーが3,673/3,673完全一致（2026-12-18・独立grind・35.98%起点seed vs 34.65%起点seed）。含意: (1) same-eクラスタのpending葉分割基盤は軌道間で再利用可能 (2) phase A（純split展開・DPのみ）は同一e軌道で1回計算すればよい (3) 未着手軌道は空recordからfresh-start phase Aで数秒で分割木を用意できる（269416・269442で実証・即grind可能）。完走production record（269412・cluster 5初・0350zレーン）でもDP-type部分集合1,203/1,203が269414 snapshotと完全一致・maxNodes abort-splitは軌道固有（269412:26件・269414snapshot:16件・共通node不一致0・3/3でcross-orbit c-sum厳密一致）。機構は未証明（eとc0/c1がともに(k, t-structure)の関数というK2564アドエンダムの構造と整合するが、同一e⟹同一t-structureの形式的証明は未実施）"
kind: observation
status: machine-verified
topics:
- symmetry-reduction
- curve-size-census
- counting-bound
- dp-split-tree
- whale-grind
aliases:
- same-e orbits share the canon-slice65 DP split tree (slice prefix -> (c0,c1) map); machine-verified on ALL 11 multi-member whale-band clusters / 26 orbits / 21 pairwise comparisons / 38,758 split-node comparisons, 0 mismatch
- cluster 0: 96597 vs 96599 (e=1,343,013,188,128, mixed profile s4h2/s2h4, k=3), 3,872/3,872 splits byte-identical at thresh 1e9; 96597 fresh-start vs 96599 resume-seed (34.65% done) phase A (kit circle-65-canon-slice-whale-1920z-20261217)
- cluster 0 done-set identity (2026-12-18): BOTH orbits now COMPLETE (pendC==0, doneC==e); done slice-key sets identical 3,673/3,673 across independently-ground records (96597: 2330z lane from 35.98% seed kit circle-65-canon-slice-whale-96597-2330z-20261217; 96599: 1920z lane from 34.65% seed). Completion makes done set = all c>0 leaves of the shared tree, so identity is a K2596 corollary, here confirmed end-to-end on the full production records
- complete-record DP-tree cross-check + abort-split orbit-specificity (2026-12-18, 0350z lane): 269412 is the FIRST cluster-5 orbit completed by production grind (pendC==0, cyclic 0, leaves=132,435,521,896, closed=1,725,566,844, nodes=494,745,764,336, 1,054 done slices, kit circle-65-canon-slice-whale-269412-0350z-20261218). Production records contain (a) the shared DP tree — exactly the splits with c0+c1 > thresh, 1,203 for cluster 5 at 1e10 — plus (b) orbit-specific maxNodes abort-splits (c0+c1 <= thresh; DFS node count is orbit-specific, so a c<=1e10 slice can exceed maxNodes=2.5e9 in one orbit and complete in another). Cross-checks on the complete record: vs 269410 (1645z lane, 15.4% partial record) 475/475 common splits, 0 mismatch, 0 one-sided-in-269410; vs 269414 (0110z lane published chain, 78.51% reconstructed all-digits) 1,215 common splits 0 mismatch, DP-type subsets 1,203/1,203 identical with 0 one-sided, all one-sided splits abort-type, and on 3/3 shared nodes where 269414 abort-split a slice that 269412 completed, c0+c1 equals the 269412 tree c exactly. Tree identity holds strictly for (a); (b) never creates mismatches on shared nodes
- cluster 3: 269466 vs 269468 (e=1,343,022,689,364), 461/461 slices byte-identical on partial records (kit circle-65-whale-record-audit-1840z-20261217); EXTENDED to the FULL 1e10 tree 2026-12-18: fresh phase A on both reps (890 splits each, budgetStop=false, 5.2s) gives 890/890 c0/c1 identical, 0 mismatch, 0 one-sided (kit circle-65-canon-slice-whale-269466-2330z-20261218 output/xcheck-269466-269468-fulltree.json)
- cluster 5: 269410/269412/269414/269416 (e=1,961,960,668,680) all 6 pairs 1,203/1,203 byte-identical at thresh 1e10, incl. cross-lane (269410) and fresh-start from an EMPTY record (269416) (kits circle-65-slice-parallel-1840z-20261217, 1645z record)
- 8-cluster sweep (fresh-start phase A, thresh 1e10, budget-uncapped): cluster 1 (269442/269443/269445/269450) 6 pairs x 890/890; cluster 6 (9/11) 1,251; cluster 9 (96581/96583) 1,970; cluster 11 (269386/269388) 1,970; cluster 13 (269372/269374) 2,220; cluster 17 (96563/96565) 2,795; cluster 19 (269356/269358) 4,236; cluster 23 (269338/269340) 7,425 — all identical, 0 mismatch, 0 one-sided (kit circle-65-canon-slice-whale-1920z-20261217 sweep)
- caveat resolved: a 60s phase-A budget under CPU contention produced truncated (prefix) trees for clusters 13/17/19/23 with one-sided diffs but STILL 0 mismatch on common splits; full-budget re-run (900s) closed them completely
- orbit-specific despite shared tree: leaves / closed / closedMultSum / nodes differ per orbit (cluster 3, reconfirmed on cluster 5); done coverage is NOT transferable, each orbit still needs its own grind
- method: phase A pure split expansion (canon65par.js canon-slice65 --thresh T --only <empty file>, DP only, seconds-to-minutes) on each record, then per-slice map comparison (xcheck-tree.js); fully regenerable from published records + plan65
relations:
- type: extends
  target: K2564
  note: K2564アドエンダム「e は (k, t-structure) のみの関数」と整合。同一eクラスタ＝同一(k, t-structure)ならばDP分割値も一致するという観察の機械検証。同一e⟹同一t-structureの形式的証明は未実施（open）
- type: related
  target: K2565
  note: D4軌道圧縮と直交する削減: 軌道圧縮は「割当→軌道代表」の削減、本項は「同一e軌道間でのDP分割木の共有」。両者の併用でsame-eクラスタのphase Aは代表1回で済む
- type: related
  target: K2595
  note: 並列化（slice-parallel kit）の分割基盤生成に直接活用。critical path rep 269329のN分割も同一e軌道があれば分割木を共有できる
artifacts:
- path: research/experiments/circle-65-canon-slice-whale-1920z-20261217/output/whale-band-split-tree-sweep.json
  role: data
  note: 8クラスタ18軌道掃引の全pair比較結果（cluster 1/6/9/11/13/17/19/23・全pair完全一致・status=final）。cluster 0の3,872/3,872は同kit output/xcheck-96597-96599-split-tree.json
- path: research/experiments/circle-65-canon-slice-whale-1920z-20261217/scripts/sweep-phaseA.sh
  role: verifier-note
  note: 掃引recipe（fresh phase A・thresh 1e10）。60s budgetはCPU競合下で大規模クラスタに不足→sweep-retry.sh（900s）で解決した点も参照
- path: research/experiments/circle-65-canon-slice-whale-1920z-20261217/scripts/sweep-compare.py
  role: verifier-note
  note: pairwise写像比較とwhale-band-split-tree-sweep.json生成
- path: research/experiments/circle-65-slice-parallel-1840z-20261217/output/phaseA-whale-summary.json
  role: data
  note: cluster 5の全4軌道検証まとめ（verifiedOrbits・method・result・269416 fresh-start含む）。2026-12-17 1840zパート5以降の追記も反映
- path: research/experiments/circle-65-whale-record-audit-1840z-20261217/README.md
  role: verifier-note
  note: cluster 3（269466 vs 269468・461/461）の交叉検証・leaves/closed軌道固有性の元証拠
- path: research/experiments/circle-65-canon-slice-whale-96597-2330z-20261217/output/xcheck-96597-96599-tree.json
  role: data
  note: cluster 0完走時のdone集合同一性（3,673/3,673）・分割木一致（3,872/3,872）の機械検証結果
- path: research/experiments/circle-65-canon-slice-whale-269466-2330z-20261218/output/xcheck-269466-269468-fulltree.json
  role: data
  note: cluster 3の全1e10木同一性（890/890・2026-12-18拡張）の機械検証結果。同kit output/phaseA-269466.jsonl・phaseA-269468.jsonlが両全木の原文
- path: research/experiments/circle-65-canon-slice-whale-269412-0350z-20261218/output/xcheck-269410-269412-completetree.json
  role: data
  note: cluster 5初の完走production record（269412・0350zレーン）と269410部分record・269414出版chain（78.51%全桁再現）のDP木交叉検証・abort-split軌道固有性の機械検証結果（同kit scripts/xcheck-tree.js・2026-12-18）
---

# 同一e軌道のDP分割木共有（K2596）

## 観察

canon-slice65（runCaseCanon forcePrefix）のDP分割木は、slice prefix（最初の一手の
列）から子スライスのDP計数 (c0, c1) への写像としてrecordに残る。同一eの軌道
クラスタ内では、この写像が軌道間で完全に一致する。

## 機械検証（whale帯マルチメンバクラスタ11/11確定・2026-12-17）

1. **cluster 3**: 269466 vs 269468（e=1,343,022,689,364）— 461/461 sliceで
   c0/c1がbyte-identical（kit circle-65-whale-record-audit-1840z-20261217）。
   2026-12-18追記: 両repのfresh phase A全木（thresh 1e10・890 split・budgetStopなし）
   でも**890/890完全一致**（2330z kit・部分record比較を全木規模へ拡張）。
2. **cluster 5**: 269410/269412/269414/269416（e=1,961,960,668,680・thresh 1e10
   全展開）— 6 pairすべて1,203/1,203でbyte-identical・不一致0・片側のみ0。
   269410は1645zレーン公刊recordから・269416は空recordからのfresh-start。
3. **cluster 0**: 96597 vs 96599（e=1,343,013,188,128・混成プロファイル
   s4h2/s2h4・k3）— 96597 fresh-start phase A（0 done）と96599 resume-seed
   phase A（34.65% done）の分割木が3,872/3,872 sliceで一致（thresh 1e9・
   kit circle-65-canon-slice-whale-1920z-20261217）。resumeの進捗状態に依存
   せず分割木が同一（slice展開はprefixの純関数）。
4. **8クラスタ掃引（1920zレーン）**: cluster 1（269442/269443/269445/269450・
   6 pair×890/890）・6（9/11・1,251）・9（96581/96583・1,970）・11
   （269386/269388・1,970）・13（269372/269374・2,220）・17（96563/96565・
   2,795）・19（269356/269358・4,236）・23（269338/269340・7,425）—
   すべてfresh-start phase A（thresh 1e10）で全pair完全一致・不一致0・片側のみ0
   （`whale-band-split-tree-sweep.json`）。
5. **計**: 11/11マルチメンバクラスタ・26軌道・21 pairwise比較・38,758 split node
   比較で不一致0。単独クラスタ（20個）は比較相手がおらず、e不変性
   （canon-plan65構築時assert）のみが担保。

系統性の補強: 3例（別レーン・別record源）→ 6例（空record出発を含む）→ 21 pair
（全マルチメンバクラスタ）。同一性は thresh・resume状態・計算起点に依存しない。

## 予備的な陰性観察（budget cap）

phase Aを60秒budgetで実行すると大規模クラスタ（13/17/19/23）では展開が途中で
止まり、pairwise比較は「片側prefix差のみ・共通部不一致0」となる。つまり
**不完全展開は不一致を生まない（共通部分は正しい）が、one-sided差として
検出できる**。完全性判定には budgetStop フラグ（engine summary）を使う。
900秒budgetで再実行し全クラスタを閉じた（sweep-retry.sh）。

## 完走時のdone集合同一性（cluster 0・2026-12-18追記）

96597（2330zレーン・35.98%起点seedからgrind・2026-12-18完走）と96599
（1920zレーン・34.65%起点seedからgrind・完走済み）の両完走recordで、
done sliceキー集合が**3,673/3,673完全一致**した（kit
circle-65-canon-slice-whale-96597-2330z-20261217 の検証電池⑤・独立jq集計）。
両軌道は別レーン・別時刻・別seed進捗起点の独立grindであり、この一致は
K2596の直接の帰結（共有分割木 + pendC==0 ⟹ done集合 = c>0葉の全集合）
を本番規模で端から端まで確認したもの。

含意（ただし機構は未証明のため検証標準は独立grindのまま）:

- 同一e・同一threshクラスタでは、完走済み軌道のdone集合は未完軌道の
  resume seedとして転移可能な形をしている（cluster 5の4軌道・cluster 1の
  4軌道などが該当候補）。計算量的には代表1軌道のgrindで他軌道が即完走
  になり得る。
- ただしK2596の機構（同一e ⟹ 同一t-structure）は形式的には未証明であり、
  転移による完走は「K2596が正しいことへの依存証明」になる。96597/96599
  の両完走は独立再現としての価値を持ち、今後も**主張済み軌道の完走は
  独立grindを標準**とし、転移seedは進捗の加速（実験・予備計算）用途に
  限るのが安全である。
- threshが異なる木（cluster 3の96603=1e9 vs 269466/269468=1e10）間では
  葉のキーが異なるため転移できない。

## 完走production recordのDP木再現とabort-splitの軌道固有性（cluster 5・2026-12-18追記）

269412（0350zレーン・出版chain resumeから完走・cluster 5で最初のproduction完走）の
完走recordで、production recordが2種類のsplitからなることを機械確定した:

- **(a) 共有DP分割木**: c0+c1 > thresh（1e10）となるsplitの全体。cluster 5では
  ちょうど1,203 nodeで、phase A全木（既検証）と完全に一致する。
  269414（0110zレーン・出版chain 78.51%全桁再現）のDP-type部分集合とも
  **1,203/1,203完全一致（不一致0・片側0）**。269410（1645zレーン・15.4%部分record）の
  split 475件もすべて共通でc0/c1不一致0。
- **(b) 軌道固有のmaxNodes abort-split**: c0+c1 ≤ thresh だが DFS node数が
  maxNodes=2.5e9を超過して分裂したもの。**DFS node数は軌道固有**（extrasが軌道ごとに
  異なるため）で、同一sliceでも一方の軌道では完走し他方ではabortする。
  269412完走recordは26件・269414の78.51%snapshotは16件。片側splitはすべて
  このabort-typeで、共通nodeでのc0/c1不一致は皆無。269414がabort-splitしたsliceのうち
  269412で完走済みの3件は c0+c1 が269412木のcと厳密一致（cross-orbit DP count一致性の
  直接確認）。

含意: 完走済み軌道のrecordは（a）によって未完のsame-e軌道の正確な残作業c値表として
そのまま使える（269410・269414・269416のresume見積りに直結）。（b）は軌道固有のため
転移しないが、（b）の分裂nodeもc0+c1は共有DP関数由来なので会計（doneC+pendC=e）は
常に厳密に保たれる。

完走時集計（269412・証明値）: leaves=132,435,521,896・closed=1,725,566,844・
closedMultSum=1,725,566,844・cyclic=0・nodes=494,745,764,336・doneSlices=1,054
（完走前の部分値 269412 closed=319,555,963 は1720z時点の途中会計であり完走値が確定値）。

## 軌道固有のままの量

leaves・closed・closedMultSum・nodesは軌道ごとに異なる（cluster 3で確定、cluster 5
でも再確認: 269410 closed=254,080,725 vs 269412 closed=319,555,963）。**done被覆は
転移しない**: 各軌道のcは各軌道でgrindする必要がある。共有されるのは分割木
（DP計数の木構造）のみ。

## 含意

- same-eクラスタのpending葉分割基盤（phase A出力）は軌道間で再利用できる。
  whale帯の各クラスタは代表1回のphase Aで分割木を全軌道に流用可能
  （K2565の軌道圧縮と直交する削減）。
- 269416・269442（いずれも未着手または主張放棄）は分割木確定済みで即grind可能。
- critical path（rep 269329・~91日/N並列）にも、同一e軌道が見つかれば分割木の
  計算と検証を共有できる。

## 未解決

- 同一e ⟹ 同一(k, t-structure) の形式的証明（K2564アドエンダムとの演繹関係）。
  21 pair・38,758 nodeの有限観察だが演繹には不十分。
- maxCircle(65)<=64 は open・11×11空盤は **UNKNOWN 不変**・verdicts不消費。
