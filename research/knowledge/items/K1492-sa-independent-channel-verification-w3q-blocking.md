---
id: K1492
title: "K1490 pencil 族の独立検証（JS・交代形式・SA/LNS チャネル）。SA が q=3/5/7 の最小サイズで pencil 型 witness を構造的事前知識なしに再発見、q=7 の k=54/53 は全シード失敗・LNS 55→54 縮小も全失敗（τ(W(3,7))=55 のヒューリスティック支持、証明ではない）"
kind: verification
status: verified
topics: [geometry, search-methods, verification]
aliases:
- independent SA/LNS verification of the W(3,q) pencil blocking family
- simulated annealing rediscovery of minimum blocking sets in W(3,q)
- heuristic evidence for tau(W(3,7)) = 55
relations:
- type: verifies
  target: K1490
  note: pencil 構成の独立実装検証（族インスタンス数 2,880/140,400/2,822,400 の厳密一致、q=3/q=5 全インスタンス・q=7 k=1 全件 blocking・size 検証、SA witness 3/3 が族内）
- type: related
  target: K1487
  note: q=5 出版 witness 29 点 indices が本ラベリングで blocking・histogram 完全一致、SA も k=29 で発見・k=28 で失敗
artifacts:
- path: research/experiments/w37-sa-independent-channel-20261201/w37kit.js
  role: verifier
  note: 統合キット（モデルA/B・厳密DFS・SA・LNS・plane構成・verifyset・structure）
- path: research/experiments/w37-sa-independent-channel-20261201/pencil.js
  role: verifier
  note: pencil 族の独立列挙・メンバーシップ・blocking 検証（M_i=T_i^⊥ は射影直線として実装）
- path: research/experiments/w37-sa-independent-channel-20261201/run_all.sh
  role: manifest
  note: 全 outputs の再現スクリプト
- path: research/experiments/w37-sa-independent-channel-20261201/outputs/models_check.json
  role: data
  note: GQ パラメータ検査・明示共役モデル B の同型確認（全 ok）
- path: research/experiments/w37-sa-independent-channel-20261201/outputs/pencil_q3_membership.json
  role: data
  note: q=3 族 2,880 インスタンス全 blocking・size 検証、2 witness とも族内 k=1
- path: research/experiments/w37-sa-independent-channel-20261201/outputs/pencil_q5_membership.json
  role: data
  note: q=5 族 140,400 インスタンス全 blocking・size 検証、SA witness・出版 witness とも族内 k=2
- path: research/experiments/w37-sa-independent-channel-20261201/outputs/pencil_q7_membership.json
  role: data
  note: q=7 族総数 2,822,400 の厳密一致、k=1 全 156,800 件 blocking・size 55、両 SA witness 族内 k=3・histogram クラス {1:392,6:8}
- path: research/experiments/w37-sa-independent-channel-20261201/outputs/sa_q7_k55_seed101.json
  role: data
  note: q=7 k=55 SA 発見ログ（seed 101、13.1 秒、55 点 witness）
- path: research/experiments/w37-sa-independent-channel-20261201/outputs/sa_q7_k54_seed101.json
  role: data
  note: k=54 失敗ログ（seed 101、best 未カバー 19、83 秒）。k=55 の失敗 seeds 202/303/505/606/808/909 も別ファイル（best 6..15）
- path: research/experiments/w37-sa-independent-channel-20261201/outputs/lns_q7_shrink_seed101.json
  role: data
  note: LNS 55→54 縮小試行 201 回・厳密修復全失敗
scope: W(3,q)（q=3,5,7）の blocking set に関する K1490 pencil 構成の独立検証と、SA/LNS による補助的探索証拠。τ(W(3,7))≥55 の証明は含まない。
evidence: "① 独立実装（Node.js・交代形式 x0y1−x1y0+x2y3−x3y2・first-nonzero=1 正規化・K1489 互換ラベリング・モデルBは明示共役行列で線形同型確認）で pencil 族インスタンス数が q=3:2,880・q=5:140,400・q=7:2,822,400 と K1490 と厳密一致。q=3/q=5 は全インスタンスの blocking・size を検証、q=7 は k=1 全 156,800 件を検証（全件検証は K1490 の Python 実装済み）。② キャリブレーション: q=3 厳密 DFS で τ=11 を再現（K=10 非存在 1,398,101 nodes・K=11 存在 58,036 nodes）、q=5 出版 witness が histogram {1:145,2:5,3:5,4:1} で完全一致。③ SA（k 固定・mulberry32 シード決定論的）が q=3 k=11・q=5 k=29・q=7 k=55 で blocking witness を再発見し、3/3 すべて pencil 族メンバー（q=3: k=1、q=5: k=2、q=7: k=3・histogram {1:392,6:8} は K1490 出版 witness と同一クラス）。k=54（seed 101、best 未カバー 19）・k=53（24）は 83 秒予算で失敗、k=55 も 6 シードは 83 秒内に未到達（best 6..15）、LNS（destroy r∈[3,9]＋厳密 hitting-set 修復）55→54 縮小 201 試行全失敗 — τ(7)=55 のヒューリスティック支持（証明ではない）。④ plane-minus-radical 構成（τ≤q²+q、pencil k=0 に相当）も A/B 両モデルで blocking 検証。開示: 実行環境リセット2回で点順序が変わり witness index 表現は現行コード準拠に再実行で統一、q=7 族全件 blocking の重複実行はせず k=1 全件+全 membership に限定、check.py/build.py は repo 全体が sandbox に無く未実行。"
---

# K1490 pencil 族の独立検証（SA/LNS チャネル付き）

## 命題・範囲

K1490 の pencil 構成（τ(W(3,q))≤q²+q−1、全素数冪 q・PROVED）を、独立した実装・ラベリング・言語で検証する。
本項は証明を行わない。追加の探索的証拠（SA/LNS）はヒューリスティックであり、いずれも
「K=54 非存在」や「最小 blocking set = pencil 族」の証明としては使わない。

## 検証内容（全て機械検証・本キットで再現可能）

1. **モデル**: 交代形式 x0y1−x1y0+x2y3−x3y2、first-nonzero=1 正規化。
   q=3/5/7 で点数=直線数=(q+1)(q²+1)・直線長・次数・srg(400,56,6,8)（q=7・抽出）を確認。
   明示共役行列 AB による第二モデル（last-nonzero 正規化）は線形写像で第一モデルと同型。
2. **キャリブレーション**: q=3 厳密 DFS が τ=11 を再現（K=10 非存在を 1,398,101 nodes で完走、
   K=11 を 58,036 nodes で発見）。q=5 の K1487 出版 witness（29 点 indices）が blocking・
   histogram {1:145,2:5,3:5,4:1} 完全一致。
3. **pencil 族の独立列挙・検証**: インスタンス数 2,880（q=3）/ 140,400（q=5）/ 2,822,400（q=7）が
   K1490 と厳密一致。q=3/q=5 は全インスタンス blocking・size を検証。q=7 は k=1 部分族
   156,800 件全 blocking・size 55 を検証（全 k は K1490 で実施済みのため重複実行せず）。
4. **SA 再発見**: 構造的事前知識なしの k 固定焼きなましが、q=3 k=11（0.005s）・q=5 k=29
   （13.2s）・q=7 k=55（13.1s/23.1s、2 シード）で blocking witness を発見。
   発見物は 3/3 とも pencil 族メンバー（q=7 は k=3・histogram {1:392,6:8}、K1490 出版 witness と
   同一 histogram クラス）。これは「最小 blocking set = pencil 族」分類予想（q=5 は K1490 で
   106/106 族内・q=3 は全 360 が族内で確定済み）への独立チャネルからの観察的支持。
5. **負の証拠（ヒューリスティック）**: q=7 k=54 は seed 101 の 83 秒で best 未カバー 19・
   k=53 は同 seed で 24、いずれも失敗。さらに k=55 でも seeds 202/303/505/606/808/909 は
   83 秒予算内に到達できず（best 未カバー 6..15）、SA が確率的であることを確認。
   LNS（55 点 pencil witness から r∈[3,9] 点を壊し K=54 以下で厳密修復）は 201 試行全失敗。
   これらは τ(W(3,7))=55 を示唆する探索的証拠にすぎない。τ(W(3,7)) の下界状況は
   K1490 と同じく未解決のまま。

## 現在の根拠と限界

- 検証は有限（q≤7・k=1..q−1 の族と特定 witness）で、族の一般 q への blocking 性は
  K1490 の証明（F1–F7）に依存する。本項はその証明を独立に再検証するものではない
  （族インスタンス数式 400·56·Σ C(7,k) 等の構造的帰結との一致を機械確認した）。
- SA/LNS の失敗は探索の非存在証明ではない。q=7 の K=54 非存在は未解決のまま（K1490 と同一）。
- 実行環境リセットで点順序（正規化点の遭遇順）が変わったため、witness の index 表現は
  本キット現行コードに統一してある（旧順序での membership 結合値は破棄・再実行済み）。
