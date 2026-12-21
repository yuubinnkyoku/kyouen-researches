---
id: K2200
title: "放物線盤の最小極大サイズ s(23)=8・s(24)=8・s(25)=s(26)=s(27)=s(28)=s(29)=s(30)=s(31)=s(32)=s(33)=9（完全探索で確定・k=8計数可能域 n=25..31 全域で s=9 が閉じる・n=32・n=33 は鳩の巣下界+9点証人で s=9・n=34..42 は s(n) ∈ {9,10}（10点証人+鳩の巣・n=34・n=35 の k=9完全探索が継続中・n=40..42 は 0100z 連鎖））— K2191 予想 s(n)=4+⌊√(n−3)⌋ は n=25 で反例（予想値8に対し s(25)=9）により refuted。鳩の巣必要条件 m−k ≤ C(k,3)（1420z xcheckキットP3と同時独立導出・s(n)決定への適用）"
kind: computation
status: computed
date: 2026-12-12
experiment: research/experiments/parabola-s-extension-1350z-20261212/
topics: [geometry, maximal-safe, strategy-length, verification, search-methods]
aliases:
- s(23)=8, s(24)=8, s(25..30)=9 on the parabola zero-sum board
- parabola sqrt conjecture counterexample at n=25
- pigeonhole necessary condition for saturated zero-sum-free sets
- s(32)=9 on the parabola zero-sum board (pigeonhole lower bound + verified 9-point witness)
- s(33)=9 on the parabola zero-sum board (pigeonhole lower bound + verified 9-point witness, 0433z kit)
- s(34)..s(39) in {9,10} on the parabola zero-sum board (verified 10-point witnesses, 3-swap chain, maxSat=39)
- s(40)..s(42) in {9,10} on the parabola zero-sum board (0100z all-seed 3-swap sweep + 4-swap chain, maxSat=42)
relations:
- type: refutes
  target: K2191
  note: "K2191 予想 s(n)=4+⌊√(n−3)⌋（全 n≥3）は n=25 で反例。予想値は 8、完全探索による実際値は 9（k≤8 完全不在・k=9 証人）。n=3..24 では予想と一致し続けた"
- type: extends
  target: K2189
  note: "K2189/K2191 の s(n) 確定値（n≤22）を n=23..31 に拡張。n=23,24 は予想どおり 8、n=25..31 は 9（s(31)=9 は 1830z キット・k=8 完全不在 1,048,567,599n + 1550z k=9 証人）"
- type: related
  target: K2219
  note: "K2219 は satsearch.mjs の m≥65 マスクエイリアシングのエラータ。本項の n≤31 結果は無影響。n=32 は s(32)=9 として本項の s(n) 表に入る（2121z・9点証人・K2219 の10点上界は置き換え）"
- type: related
  target: K2190
  note: "最大側 K(n)=n+2（全称証明）と対照的に、最小極大側 s(n) は √n 型予想が反例を受けた。s=8 ブロックは n=19..24、s=9 ブロックは n=25 から開始"
- type: related
  target: K2220
  note: "K2220 が本項 §4 の単調性による推移を精密化: フィッティング補題「T ⊆ [−n,n] が盤 N ≥ n で飽和なら盤 n でも飽和」は成立（証明+機械検証）するが、端をはみ出す証人は s(33) の結果から排除されず「s(33)=10 確定 ⟹ s(34..39)=10」の自動確定は無効（各盤の k=9 探索が引き続き必要）"
artifacts:
- path: research/experiments/parabola-s-extension-1350z-20261212/README.md
  role: proof
  note: "主結果・実装・較正・独立検証・鳩の巣補題・限界の説明"
- path: research/experiments/parabola-s-extension-1350z-20261212/solver/satsearch.mjs
  role: solver
  note: "出版 Go ソルバー（parabola-zerosum-20261212/solver/satsearch.go）の Node.js 移植。DFS順序・剪定・ノード計数の意味論を完全保存（ビットマスクは lo/hi 2語分割）"
- path: research/experiments/parabola-s-extension-1350z-20261212/solver/independent_satcheck.mjs
  role: verifier
  note: "独立第3実装（BigInt 単語マスク・逆順序DFS・構造的に異なるコード）。n=25 k=8 の完全不在をノード数まで一致で独立確認"
- path: research/experiments/parabola-s-extension-1350z-20261212/output/results_s.json
  role: data
  note: "n=23..28（n=29,30 は追記予定）の全探索結果と証人（Python 独立述語で検証済み）・鳩の巣フラグ"
- path: research/experiments/parabola-s-extension-1350z-20261212/output/calibration.jsonl
  role: data
  note: "較正15探索（n=15,19,20,21,22 × k=6,7,8）。出版 go_search.json とノード数・found・exhausted・証人まで完全一致（CALIBRATION OK=15 BAD=0）"
- path: research/experiments/parabola-s-extension-1350z-20261212/output/search_log.jsonl
  role: data
  note: "本番ドライバの全探索ログ（n=25 k9 以降・wall時間付き）"
- path: research/experiments/parabola-s-extension-1350z-20261212/output/indep_n25_k8.jsonl
  role: data
  note: "n=25 k=8 独立実装の結果（nodes=155,782,435 が前方実装と完全一致）"
- path: research/experiments/parabola-s-extension-1830z-20261212/README.md
  role: proof
  note: "s(31)=9 の完全確定（k=8 完全不在 1,048,567,599n・k=8計数可能域 n=25..31 全域で s=9 が閉じる）と n=32.. k=9 証人掃引の一次記録"
- path: research/experiments/parabola-s32-determination-2121z-20261212/README.md
  role: proof
  note: "s(32)=9 の完全確定（鳩の巣下界+9点証人 t={−20,−10,−7,−4,−3,−1,1,19,32}・verify_new_witnesses.py と self-contained 検証の2系統・satcheck2.mjs node-exact較正）"
- path: research/experiments/parabola-s32-determination-2121z-20261212/output/witness_n32_k9.jsonl
  role: data
  note: "n=32 k=9 発見行（nodes=1,022,676,845・first-witness-stop・verify_new_witnesses.py 入力形式）"
- path: research/experiments/parabola-s-extension-1830z-20261212/output/search_log_reset7.jsonl
  role: data
  note: "n=31 k=8 完全不在の結果行（nodes=1,048,567,599・found=false・exhausted=true）と n=32 k=9 行（エイリアシング由来の10点証人・s(32) ≤ 10 の根拠・K2219 エラータ参照）"
- path: research/experiments/parabola-s33-determination-2254z-20261212/README.md
  role: proof
  note: "s(33) ∈ {9,10}（10点証人 t={−17,−12,−8,−6,−4,0,1,6,30,32} の5軸検証+鳩の巣）と k=9 完全探索の継続状態（出版時点 2,164,839,879n・チェックポイント再開可能・較正3件 node-exact）"
- path: research/experiments/parabola-s33-determination-2254z-20261212/output/search_status.json
  role: data
  note: "出版時点の k=9 探索スナップショット（found=false・limit 2×10¹⁰ に未到達）"
- path: research/experiments/parabola-s33k9-witness-0433z-20261213/README.md
  role: proof
  note: "s(33)=9 の完全確定（9点証人 t={−20,−13,−9,−3,0,2,3,24,28}・5,319,311,885n・独立検証 V0..V5+C1 ALL PASS・探索系譜）"
- path: research/experiments/parabola-s33k9-witness-0433z-20261213/scripts/verify_s33_witness.py
  role: verifier
  note: "自己完結独立検証器（両述語・ckptビットマスク復号・instance完全性・飽和・鳩の巣・負の対照）"
- path: research/experiments/parabola-s33k9-witness-0433z-20261213/output/search_final_line.json
  role: data
  note: "エンジン最終行（found=true・nodes=5,319,311,885・witness_idx・first-witness-stop）"
- path: research/experiments/parabola-s34-39-witness-chain-2254z-20261212/README.md
  role: proof
  note: "s(34)..s(39) ≤ 10（3-swap完全列挙連鎖・14証人・最高 maxSat=39）と鳩の巣系論（k=9 は n≤46 でのみ可能 ⟹ n≥47 で s≥10 が先験的）"
- path: research/experiments/parabola-s34-39-witness-chain-2254z-20261212/output/witnesses_s3439.json
  role: data
  note: "連鎖全証人（step1: 10件・step2: 3件・step3: 1件）・種子・失敗記録（n=40 は3-swap全滅・アニーリング best 2 未被覆）"
- path: research/experiments/parabola-s3439-geometric-xcheck-2312z-20261212/README.md
  role: verification
  note: "2312z による s(34)..s(39) 証人14件+種子の独立幾何軸検証（零和還元不使用・整数行列式で P_t=(t,t²) を直接評価・G1 安全・G2 飽和・maxSat 全件一致・G4 被覆 14/7/6/4/3/1）+ 出版C1表示メッセージの符号 erratum（t0 の n=34 未被覆点は +34・−34 は P_{−4},P_6,P_{32} の円で被覆・検証ロジックには不影響）"
- path: research/experiments/parabola-s31k8-second-system-2312z-20261212/README.md
  role: verification
  note: "n=31 k=8 完全不在の第二系統交叉確認（fast_satcheck_v3.mjs・independent_satcheck BigInt 系統の Number 3語高速移植・nodes=1,048,567,599 で1830z出版単回実行と完全一致・1830zキットの先送り検証軸を閉鎖）"
- path: research/experiments/parabola-s40-witness-chain-0100z-20261213/README.md
  role: proof
  note: "s(40)..s(42) ≤ 10 の証人連鎖 W40/W41/W42（既知全証人 3-swap 掃引 + 4-swap 連鎖・鳩の巣で s ∈ {9,10}）・エンジン較正・Python 独立検証・単調性フィッティング補題の機械検証（0100z）"
- path: research/experiments/parabola-s40-witness-chain-0100z-20261213/scripts/verify_witnesses_n40n42.py
  role: verifier
  note: "W40/W41/W42 の V1..V3 + C1..C5 ALL PASS（探索エンジンとコード共有なし・出版検証器と同一述語）"
- path: research/experiments/parabola-s40-witness-chain-0100z-thirdparty-xcheck-0150z-20261213/README.md
  role: verification
  note: "0150z 長期レーンによる第三者検証（独立 Python 検証器・零和+整数Bareiss 幾何の両系統・出版キットとコード共有なし）: W40/W41/W42 の安全・maxSat 再導出（40/41/42）・幾何飽和・盤34..42被覆を独立再確認・K2220 機械検験（63事例・20/20・4/20・未被覆数全件一致）を独立再現・出版エンジン再実行7件（n40k3全17種子 scanned=132,238,920 node-exact・s2c37較正 7,156,680・W40→41→42 連鎖再発見 combo 118/48 一致・43不在 k=3 全19 t集合 scanned=9,859,080/行・k=4 全19 t集合 scanned=349,385,190/行・とも found=0）"
scope: "放物線盤（整数窓 [−n,n]、零和4部分集合ゲーム）の s(23)..s(32)（k=8 計数可能域 n=25..31 の全域で s=9 が確定し閉じる・n=32 は鳩の巣下界+9点証人・n=33 は s(33)=9（鳩の巣+9点証人・0433zキット）・n=34..39 は s(n) ∈ {9,10}（10点証人連鎖・2254z後半キット）・n=40..42 は s(n) ∈ {9,10}（10点証人連鎖・0100zキット））。s(n) は飽和（極大）安全集合の最小サイズ。n=23..31 の各値は k 昇順の完全探索（ノード上限 2×10⁹ に未到達・exhausted=true）で確定。n=32 は k=8 が鳩の巣で先験的不可能（65−8=57 > C(8,3)=56）なため k=9 証人のみで確定。証人は Python の零和述語 + 一般化円行列式 + 飽和性の独立検証済み。並走1420zセッションが独立実装で s(23)/s(24) の k=8 証人探索を実行中（本項出版時点で未着地）であり、着地すれば s(23)/s(24) の交叉確認になる"
evidence: "s(23)=8: k=6 (5,131,485n)・k=7 (23,104,431n) 完全不在、k=8 証人 t={−23,−2,−1,2,4,6,9,14}。s(24)=8: k=6 (6,674,579n)・k=7 (31,782,426n) 完全不在、k=8 証人 t={−24,−14,0,1,2,4,7,14}。s(25)=9: k=6 (8,582,932n)・k=7 (43,115,919n)・**k=8 (155,782,435n) 完全不在**、k=9 証人 t={−25,−24,−20,−7,−5,9,11,17,25}（13,953,590n）。s(26)=9: k=7 (57,759,656n)・k=8 (221,004,500n) 完全不在、k=9 証人 t={−26,−25,−20,−9,−1,9,19,21,23}（21,564,590n）。s(27)=9: k=7 (76,508,802n)・k=8 (309,200,347n) 完全不在、k=9 証人 t={−27,−26,−16,−7,−2,10,12,14,27}（39,983,575n）。s(28)=9: k=8 (426,920,014n) 完全不在、k=9 証人 t={−28,−27,−7,−2,3,5,7,13,14}（59,984,227n）。s(29)=9: k=8 (582,361,180n) 完全不在（計数上可能 51≤56 なので探索が本質的）、k=9 証人 t={−29,−28,−9,0,2,4,8,9,14}（79,667,371n）。s(30)=9: k=8 (785,597,537n) 完全不在（計数上可能 53≤56）、k=9 証人 t={−30,−29,−3,0,2,3,4,11,20}（106,302,264n）。s(31)=9: **k=8 (1,048,567,599n) 完全不在**（計数上可能 55≤56・1830zキット・4度のリセット喪失を経て5回目の試みで完走・**2312z に independent 系高速移植 fast_satcheck_v3.mjs でノード数一致の第二系統交叉確認完了**・parabola-s31k8-second-system-2312z キット）、k=9 証人 t={−31,−27,−1,1,2,3,5,9,18}（440,682,651n・1550zキット）。s(32)=9: k=8 は鳩の巣で先験的不可能（65−8=57 > 56）、k=9 証人 t={−20,−10,−7,−4,−3,−1,1,19,32}（satcheck2.mjs・independent_satcheck.mjs の Number 3語 node-exact 移植・1,022,676,845n で発見・verify_new_witnesses.py 両述語+飽和と self-contained 検証の2系統で検証・2121zキット）。k≤5 の不在は鳩の巣補題で先験的（n=25: 46>10）。較正: 実装は出版 Go 結果（n=15..22 の15探索）とノード数・証人まで完全一致。n=25 k=8 の反例決定的探索は独立実装（逆順序・BigInt）でノード数一致（155,782,435）で二重確認。s(33)=9: k=8 は鳩の巣で先験的不可能（67−8=59 > C(8,3)=56）、k=9 証人 t={−20,−13,−9,−3,0,2,3,24,28}（fast_satcheck_v3.mjs・逆順序木・5,319,311,885n で発見・2026-12-13T04:30Z 完了・first-witness-stop・0433zキット）。証人は両述語（零和・整数一般化円行列式）で安全・飽和（58/58外点ブロック）を独立検証（V0..V5+C1 ALL PASS）・maxSat=33 で n=34 へは延長不可。s=9 ブロックは n=25..33（長さ9）に延長。10点証人 t={−17,−12,−8,−6,−4,0,1,6,30,32}（2254z）は上界として置き換え。s(34)..s(39) ≤ 10: n=33証人からの3-swap完全列挙連鎖（4,538,400→6,013,920→7,156,800候補・各ステップ近傍完全）で14証人を発見・最高証人 t={−22,−17,−8,−6,−4,0,1,6,35,37} は n=39 まで飽和（maxSat=39・Python独立検証 V1/V2/V3 + コントロールC1..C3 ALL PASS・2254z後半キット）。n ≥ 47 では鳩の巣により k=9 が先験的不可能（m−9 > C(9,3)=84）なので s(n) ≥ 10。s(34)..s(39) の14証人+種子は 2312z の独立幾何軸（零和還元不使用の整数行列式・P_t=(t,t²) 具現化）で maxSat 全件一致・G4 被覆 14/7/6/4/3/1 で追認済み（parabola-s3439-geometric-xcheck-2312z キット・出版C1表示メッセージの符号誤記 [+34 が正しい] を同時記録）。s(40)..s(42) ≤ 10（0100z・キット parabola-s40-witness-chain-0100z-20261213）: 2254z の n=40 失敗は3種子のみの 3-swap であったため、0100z が既知証人17種子の全走査（132,238,920候補・found=1）に拡張し s1b 近傍の Hamming≤3 で W40 t={−24,−15,−12,−4,−1,0,1,6,32,34}（maxSat=40）を発見、以後 4-swap 連鎖（各ステップ近傍完全）で W41 t={−24,−12,−11,−6,−3,−1,0,1,32,40}（maxSat=41）・W42 t={−27,−20,−12,−6,−3,−1,0,1,37,41}（maxSat=42）に到達（Python 独立検証 V1..V3+C1..C5 ALL PASS）。鳩の巣により s(40)..s(42) ∈ {9,10}。target 43 は既知全証人20種子の k≤4 近傍（各 (seed,k) 近傍完全・計約4.19G候補）で不在（0100z・chain2/chain3掃引・k=5 は chain4 で継続）。0150z 長期レーン第三者検証（キット parabola-s40-witness-chain-0100z-thirdparty-xcheck-0150z-20261213）: 独立 Python 検証器（零和+整数Bareiss 幾何の両系統で W40/W41/W42 の安全・maxSat 40/41/42 再導出・幾何飽和・盤34..42被覆を再確認・K2220 機械検証63事例・20/20・4/20・未被覆数全件一致を独立再現）+ 出版エンジン再実行7件 node-exact（n40k3全17種子 132,238,920・found=1 W40・ckpt/found 出版と byte-identical・s2c37較正 7,156,680 証人再発見・W40→41→42 連鎖再発見 combo 118/48 一致・43不在 k=3/k=4 全19 t集合ずつ found=0）"
solution:
  board: 放物線盤 [−n,n]（零和4部分集合ゲーム）
  level: strong
  outcome: conditional
  classification: [minimal-maximal-size]
  coverage: "n=23..33 の s(n) 完全確定 + n=34..42 は s(n) ∈ {9,10}（k=8 計数可能域 n=25..31 全域で s=9・n=32・n=33 は鳩の巣下界+9点証人・n=34..42 は10点証人+鳩の巣・n=34・n=35 の k=9完全探索が継続中・n≥47 は s≥10 が先験的）"
  conditions: "零和4点 = 共円4点の同値（放物線盤）・飽和 = 極大安全"
  verification: [exact-search, independent-implementation, calibrated-against-published-go]
  certificate: "k 昇順完全探索（全て exhausted=true）+ 証人の独立述語検証"
  independent_check: "逆順序 BigInt 独立実装（n=25 k=8 ノード数一致）+ 出版 Go 実装との15探索較正 + n=31 k=8 の第二系統ノード数一致（2312z・fast_satcheck_v3.mjs・parabola-s31k8-second-system-2312z）"
  note: "K2191 予想の n=25 反例が主新しい知識。s=8 ブロック n=19..24・s=9 は n=25..30 で確認"
---

# 放物線盤 s(n) の n=23..28 確定と K2191 予想の反例

## 1. 結果

完全探索（k 昇順・ノード上限に未到達）により:

| n | 23 | 24 | 25 | 26 | 27 | 28 | 29 | 30 | 31 | 32 | 33 | 34 | 35 | 36 | 37 | 38 | 39 | 40 | 41 | 42 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|---|---|---|---|---|---|---|
| s(n) | **8** | **8** | **9** | **9** | **9** | **9** | **9** | **9** | **9** | **9** | **9** | {9,10} | {9,10} | {9,10} | {9,10} | {9,10} | {9,10} | {9,10} | {9,10} | {9,10} |

- s(23)=8・s(24)=8 は K2191 予想（4+⌊√(n−3)⌋）と一致。
- **s(25)=9 は予想値 8 に対する反例**。s=8 ブロックは n=19..24 で終わり、
  s=9 への移行は予想の n=28 ではなく **n=25**。
- s(26)=s(27)=s(28)=s(29)=s(30)=s(31)=9（移行後も 9 が継続。元予想の移行点 n=28 は s=9 ブロックの内部）。
- **s(31)=9 で k=8 計数可能域 n=25..31 の全域が閉じる**（1830z・k=8 完全不在 1,048,567,599n）。
- **s(32)=9**（2121z・n≥32 では鳩の巣で k=8 が先験的不可能・k=9 証人で確定・K2219 の s(32) ∈ {9,10} を解決）。
- **s(33)=9**（0433z・鳩の巣+9点証人で確定・s=9 ブロックは n=25..33（長さ9）に延長・2254z の s(33) ∈ {9,10} を解決）。

証人（いずれも Python 独立述語で安全・飽和を検証済み）:

- n=23, size 8: t = {−23, −2, −1, 2, 4, 6, 9, 14}
- n=24, size 8: t = {−24, −14, 0, 1, 2, 4, 7, 14}
- n=25, size 9: t = {−25, −24, −20, −7, −5, 9, 11, 17, 25}
- n=26, size 9: t = {−26, −25, −20, −9, −1, 9, 19, 21, 23}
- n=27, size 9: t = {−27, −26, −16, −7, −2, 10, 12, 14, 27}
- n=28, size 9: t = {−28, −27, −7, −2, 3, 5, 7, 13, 14}
- n=29, size 9: t = {−29, −28, −9, 0, 2, 4, 8, 9, 14}
- n=30, size 9: t = {−30, −29, −3, 0, 2, 3, 4, 11, 20}
- n=31, size 9: t = {−31, −27, −1, 1, 2, 3, 5, 9, 18}（1550zキット出版済み）
- n=32, size 9: t = {−20, −10, −7, −4, −3, −1, 1, 19, 32}（2121zキット）
- n=33, size 9: t = {−20, −13, −9, −3, 0, 2, 3, 24, 28}（0433zキット・両述語+飽和の独立検証 ALL PASS・5,319,311,885n で発見。従来の10点証人 t={−17,−12,−8,−6,−4,0,1,6,30,32}（2254z）は上界として置き換え）
- n=39, size 10（上界証人・s(34)..s(39) ≤ 10 を1証人で被覆）: t = {−22, −17, −8, −6, −4, 0, 1, 6, 35, 37}（maxSat=39・2254z後半キット・Python独立検証 PASS）
- n=40..42, size 10（上界証人連鎖・s(40)..s(42) ≤ 10）: W40 t = {−24, −15, −12, −4, −1, 0, 1, 6, 32, 34}（maxSat=40・17種子3-swap全走査で唯一）→ W41 t = {−24, −12, −11, −6, −3, −1, 0, 1, 32, 40}（maxSat=41・W40から4-swap）→ W42 t = {−27, −20, −12, −6, −3, −1, 0, 1, 37, 41}（maxSat=42・W41から4-swap）（0100zキット・Python独立検証 V1..V3+C1..C5 ALL PASS）

## 2. 鳩の巣必要条件（paper remark・証明付き）

帰属: この必要条件は parabola-zerosum-thirdparty-xcheck-1420z-20261212 の P3
（2026-12-12 13:52Z 出版・k=6 は n=15..22 全点で・k=7 は n=21,22 で探索なしに
不可能とする独立証明）が repo 内で先に出版しており、本項は同年同日の別セッション
（1350z）での同時独立導出である。本項の追加内容は、この補題を s(n) の完全決定の
整理軸に使い、n=25..31 で k=8 が計数上可能（n≤31）であることを指摘して「どの探索が
本質的か」を特定した点と、n=3..28 全点でのタイト性の機械確認である。

サイズ k の飽和集合 S（|盤| = m = 2n+1）は **m − k ≤ C(k,3)** を満たす必要がある。
証明: 外点 t がブロックされる ⟺ S のある3点組が和 −t を持つ。3点組は
高々 C(k,3) 個で各々和が1値 → 高々 C(k,3) 個の外点しかブロックできない。∎

系: n=25 では k≤7 は先験的に不可能（51−7=44 > C(7,3)=35）。k=8 は計数上可能
（43 ≤ 56）だが完全探索で不在 — **s(25)=9 の決定は計数だけでは決まらず、
k=8 の全数探索が本質的**（n=26..31 も同型: k=8 は n≤31 まで計数上可能）。
check_pigeonhole.py が n=3..28 全点で k_min(n) ≤ s(n) を機械確認し、タイトなのは
n=3..6, 8..11, 13..18, 21..24、slack は n=7,12,19,20,25..28
（slack 領域は各ブロック開始点から k_min が追いつく点まで）。

## 3. 実装・較正・独立検証

- 主実装 `satsearch.mjs` は出版 Go ソルバーの Node.js 移植（同一アルゴリズム・
  同一DFS順序・同一ノード計数）。**較正: n=15,19,20,21,22 × k=6,7,8 の15探索が
  出版 go_search.json とノード数・found・exhausted・証人 t 値まで完全一致**
  （CALIBRATION OK=15 BAD=0）。本環境に Go ツールチェーンが無かったため、
  Go 実装の全既存結果はこの第2実装による木同一性で再確認された。
- **独立第3実装** `independent_satcheck.mjs`（BigInt 単語マスク・逆順序DFS・
  構造的に異なるコード）。盤の t→−t 対称性により逆順序木は前方木と同型で、
  n=22 k=6 でノード数一致（3,901,429）を確認後、**n=25 k=8（反例決定的な
  探索）を独立実行し found=false/exhausted=true/nodes=155,782,435 が
  前方実装と完全一致**。
- 証人は Python で独立検証（零和述語 + 一般化円行列式（Laplace）+ 飽和性）。

## 4. 限界・次の一手

- **s(31)=9 完全確定（解決・1830z・キット `parabola-s-extension-1830z-20261212/`）**:
  k=8 完全不在 1,048,567,599n（found=false・exhausted=true・limit 2×10⁹ に
  未到達・wall 1886s・4度のコンテナリセット喪失を経て5回目の試みで完走）。
  k=8 計数可能域 n=25..31 の全域で s=9 が確定し閉じた。n=29/30/31 k=8 は
  582M/786M/1049M nodes（k=8 木の成長は約1.33-1.35倍/step・観測）。
  鳩の巣補題により n≥32 では s≥9 が先験的で、k=9 は n≤46 まで計数上可能。
  **エラータ（K2219・2026-12-12 20:1xZ）**: 当初の「1830z掃引で n≥32 の
  s(n)=9 を確定」は撤回。掃引エンジン satsearch.mjs の lo/hi 2語マスクは
  m≥65（n≥32）で JS `1<<32` ラップにより不健全。n=32 k=9 ラインは10点
  t={−32,−31,−25,−16,0,8,18,20,22,+32} に復号し、独立検証の結果
  **s(32) ≤ 10 が成立**（当時・2121z に s(32)=9 で解決、次項参照）。
  出版済み n≤31 結果は全て無影響（m≤63）。s(32) の決定は独立実装
  independent_satcheck.mjs（BigInt・m=65 健全）の探索による（着地: 次項）。
- **s(32)=9 完全確定（解決・2121z・キット `parabola-s32-determination-2121z-20261212/`）**:
  independent_satcheck.mjs の Number 3語忠実移植 satcheck2.mjs（同一の木・
  n=23/24/25 k=8・n=25 k=9 で original と node-exact・witness-exact・
  n=25 k=8 は出版較正値 155,782,435 に一致・チャンク+チェックポイント機構）で
  n=32 k=9 を探索（limit 1e12・7チャンク・計~28分・2回のコンテナリセットを
  挟むも進捗喪失なし）、**1,022,676,845 nodes で9点証人
  t={−20,−10,−7,−4,−3,−1,1,19,32} を発見**（first-witness-stop）。
  証人は verify_new_witnesses.py（1550z pin・両述語+飽和）と self-contained
  検証（安全3定式化+飽和2定式化・84三重組→66値が56必要値を過不足なく被覆）
  の2系統で PASS。**s(32)=9 完全確定**（下界=鳩の巣 57>56・上界=構的証人・
  エンジン健全性に依存しない）。K2219 の s(32) ∈ {9,10} 解決・10点証人は
  上界として置き換え。s=9 ブロックは n=25..32 に延長。
- **s(33)=9 完全確定（解決・0433z・キット `parabola-s33k9-witness-0433z-20261213/`）**:
  下界は鳩の巣（67−8=59 > 56）で先験的。k=9 完全探索
  （fast_satcheck_v3.mjs・n=31 k=8 で第二系統交叉確認済み・較正3件
  node-exact・2312z起動→0150z/0350z/0401z継承再開・チェックポイントで
  進捗喪失ゼロ）が **5,319,311,885n で9点証人
  t={−20,−13,−9,−3,0,2,3,24,28} を発見**（2026-12-13T04:30Z・
  first-witness-stop）。証人は0433z独立検証器で両述語の安全・飽和
  （58/58）・instance完全性（7,810 quads 総当たり一致）・鳩の巣下界と
  あわせ ALL PASS（V0..V5+C1）。**s=9 ブロックは n=25..33（長さ9）**。
  maxSat(証人)=33 で n=34 への延長は不可（2254z の10点証人
  t={−17,−12,−8,−6,−4,0,1,6,30,32} は上界として置き換え）。
  次の未確定は s(34)・s(35)（k=9 完全探索が0434zレーンで実行中）。
- **s(34)..s(39) ∈ {9,10}（2254z後半・キット `parabola-s34-39-witness-chain-2254z-20261212/`）**:
  上界は10点証人連鎖: n=33証人からの3-swap完全列挙（4,538,400候補）で
  n=34 飽和証人10件（うち2件は n=36 まで飽和）・そこからの連鎖
  （6,013,920→7,156,800候補）で最高 **maxSat=39** の証人
  t={−22,−17,−8,−6,−4,0,1,6,35,37} に到達。下界は鳩の巣（k=8 は
  n ≥ 32 で先験的不可能）。Python独立検証（V1 安全・V2 飽和・V3 maxSat
  再導出 + C1..C3 コントロール）ALL PASS。**2312z 独立幾何軸でも全件追認**
  （零和還元を使わない整数行列式検証・15件の maxSat が全件一致・
  キット parabola-s3439-geometric-xcheck-2312z-20261212）。
  **erratum（表示のみ）**: 出版C1の固定メッセージ "missing -34" は符号
  誤記（真の未被覆点は +34・−34 は P_{−4},P_6,P_{32} を通る円で被覆・
  det=0 を機械確認）。検証器の covers 実装と全主張には影響なし。n=40 への延長は当初3種子
  （s3_39・s1g36・seed_n33）の 3-swap で found=0・アニーリングも ±40 の
  2未被覆で停滞していた（当時 s(40) ≤ 10 は未解決 → 0100z が全17種子
  掃引+4-swap 連鎖で解決・次項）。
  **系論（鳩の巣の即時帰結）**: k=9 は m ≤ 93 すなわち n ≤ 46 でのみ
  可能 ⟹ **n ≥ 47 で s(n) ≥ 10 が先験的**（同様に k=10 は n ≤ 64 なので
  n ≥ 65 で s(n) ≥ 11）。連鎖が n=47 に到達すれば s=10 が確定する。
  **単調性の精密化（0100z・K2220）**: フィッティング補題「T ⊆ [−n,n] が
  盤 N ≥ n で安全かつ飽和なら盤 n でも飽和」は成立（初等証明+機械検証
  63 事例・0 違反）するが、端をはみ出す証人（maxAbs=maxSat・s1d/s1j/
  貪欲2件が実在）は s(33) の結果から排除されず、制限 T ∩ [−n,n] は
  既知証人 20/20 で飽和を破壊するため、「s(33)=10 確定なら
  s(34..39)=10 も自動確定」という従来の推移は無効化される（各盤の
  k=9 完全探索が引き続き必要・K2220 参照）。
- **s(40)..s(42) ∈ {9,10}（0100z・キット `parabola-s40-witness-chain-0100z-20261213/`）**:
  上界は10点証人連鎖: n=40 は既知証人17種子の 3-swap 全走査
  （132,238,920 候補・found=1）で W40 t={−24,−15,−12,−4,−1,0,1,6,32,34}
  （maxSat=40・s1b 近傍・全種子で唯一）を発見、以後 4-swap 近傍完全
  連鎖で W41（maxSat=41）・W42（maxSat=42）に到達。下界は鳩の巣
  （k=8 は n≥32 で先験的不可能）。Python 独立検証 V1..V3+C1..C5 ALL
  PASS・出版 maxSat 15/15 較正再現・s2c37→39 全列挙エンドツーエンド較正
  でエンジン健全。43 への延長は既知全証人20種子の k≤4 近傍で不在（0100z・chain2/chain3・各近傍完全・chain3_log.jsonl）。次の未確定は s(43) 以降（k=5 掃引は chain4 で継続・進捗はキット output/ 参照）。
  **0150z 長期レーン第三者検証完了**（キット `parabola-s40-witness-chain-0100z-thirdparty-xcheck-0150z-20261213/`・
  独立 Python 検証器・出版キットとコード共有なし）: W40/W41/W42 は零和と整数 Bareiss
  行列式（放物線点 (t,t²) の共円行列 [x²+y²,x,y,1]・幾何 grounding は
  [-45,45] 全走査 79,680 quadruples det 不一致 0・[-20,20] 全 4 部分集合
  で det=0 ⟺ sum=0）の両系統で安全・maxSat 再導出 40/41/42 一致・各外点の
  ブロック三つ組が実円（det=0）である幾何飽和確認・盤 34..42 全被覆を
  独立再確認（s(34)..s(42) ≤ 10 の独立再導出）。出版エンジン再実行:
  n40k3 全17種子掃引 scanned=132,238,920・found=1（W40・s1b・ckpt/found
  出版と byte-identical）・s2c37→39 較正 7,156,680・証人再発見・
  W40→41→42 連鎖再発見（combo 118/48 が出版記録と一致）・43 不在
  k=3 全 19 t 集合（scanned=9,859,080/行）・k=4 全 19 t 集合
  （scanned=349,385,190/行）すべて found=0。K2220 機械検証（63 事例・
  20/20・4/20・未被覆数全件一致）も独立再現。

- K2191 の修正予想は未提出。移行点の実測列 4, 7, 12, 19, 25 は
  (s−4)²+3 型（4, 7, 12, 19, 28）から n=25 で外れる。
- 11×11 空盤には影響しない（放物線盤の局所結果）。
