# 2026-11-29 宣言: AG(2,q) 完全cap最小値の厳密決定とPG(2,q)完全arc対応 (高速レーン・publish-then-execute)

- HEAD pin: `12f732fd3df8a59a86ada1ef84cbada3042cfdbe` (宣言時点のmain)
- 作成: 高速レーン単一オーナー (n11長期レーン・他レーンのパスには不参入)
- 実験dir (kit): `research/experiments/ag2q-complete-cap-minima-20261129/`
- K項目 (仮採番・統合時に衝突確認): K1410 (下界補題+AG最小値), K1411 (PG対応+PG最小値)

## 事前登録する結果 (宣言後に実施する鮮度再実行がすべて一致することを期待値として登録)

補題 (全称証明・PROOF.md):
- Lemma A: 完全capサイズk は C(k,2)(q−2) ≥ q²−k を満たす
- Lemma B: セカントの方向クラスはS上のマッチング (s_c ≤ ⌊k/2⌋)、容量 C(k,2) ≤ (q+1)⌊k/2⌋ (違反ならk-cap自体が存在しない)
- Lemma C: (M(q−2)−(q²−k))·h ≥ 2·P2min (M=C(k,2), h=⌊k/2⌋, P2min=C(M,2)−k·C(k−1,2)−maxsum_C(s_c,2))

AG(2,q) 完全capの最小サイズ:
- q=4: **4** (完全列挙: 非空cap 1,792個・完全4-cap 120個・完全6-cap 48個。K1408の「1,793」は空集合込みと解釈)
- q=5: **5** (Lemma Aでk≤4排除・witness [seed 1]。補助: 5-cap 6,600個・完全5-cap 600個は全て方向被覆5/6・6-cap 1,000個は全て完全かつ方向被覆6/6・7-capはLemma B2で存在しない)
- q=8: **6** (Lemma Cでk=5排除 [lhs·h=2 < 2·P2=20]・witness [seed 1, 方向被覆9/9])
- q=9: **6** (Lemma Aでk≤5排除・witness [seed 7, 方向被覆10/10])
- q=16: **9** (Lemma A/Cでk≤7排除 [k=7: 45·3 < 56]・**k=8は三角形正規化+正準順序+must-join counting枝刈りによる網羅バックトラックでEXHAUSTED 15,902,266 nodes**・k=9 witness 2個: B&B [0,1,16,17,36,40,70,133,138] と SA [29,76,99,106,128,135,148,204,206]、両方17/17方向被覆・独立検証PASS)
- q=32: **10 ≤ min ≤ 15** (Lemma Cでk≤9排除 [k=9: 65·4 < 2·324=648]・k=15 witness [253,280,287,304,318,343,454,533,537,545,563,760,777,799,949]・k=14はSA 50 restarts 60sでbest energy 1未発見 = ヒューリスティックevidenceのみ)

bb16.js較正連鎖 (q=16, 決定論的node数): K=6 EXHAUSTED 18,230 nodes・K=7 EXHAUSTED 768,616 nodes・K=8 EXHAUSTED 15,902,266 nodes・K=9 FOUND 5,272 nodes (witnessはK=8不在と対照的)

PG(2,q) 対応 (全称証明):
- D1: k-arcのセカントC(k,2)・接線k(q+2−k)・外部直線 q²+q+1−C(k,2)−k(q+2−k) (二重計数)
- D2: 完全cap (AG) + 全q+1方向セカント被覆 ⟺ 外部直線を持つ完全arc (PG)
- D4: C(k,2)+k(q+2−k) < q²+q+1 なら全k-arcが外部直線を持つ
- 帰結: PG(2,q) 完全arcの最小サイズ = q4: **6**, q5: **6**, q8: **6**, q9: **6**, q16: **9** (すべてAG最小値+方向被覆witnessから厳密導出)

## 事前登録するsha256 (kit 28ファイル+MANIFEST中の主要成果物)

- README.md: `a10f7c68afd6a62a03b556edbb45f9c8897eec96cf6af29222280851d7e847ba`
- PROOF.md: `ebc9ae73c9bb8c1fb8652c5f40bca9998b48fb4fc245f886eba7357f93d6a96c`
- MANIFEST-sha256.txt: `944632b7d79488da9de215ee4f007f5d72a89b2221f2344b22ab1e3f0680d20a`
- out/bounds_table.json: `296ef6fca7cc74ec94a9c3ed71ee29d67208ac6f863dc2bcda0f433f54f46318` (min_admissible_k {4:4,5:5,8:6,9:6,16:8,32:10})
- out/witnesses_small.json: `5f78ae6cc1f8367a8d7f70d32757b37f9365fdb4b25fe1e844eb4dddeb539561`
- out/verify_independent.json: `96ab7a85be6e9912a5b0f568d8be03b9af74b61e942dc5f0a408c14e2bfa8a1e` (verdict PASS)
- out/census.json: `dcc24dd4c4222ed748798e0199ff6230a53d7f331a114668751394012ae90d18` (CENSUS_PASS全)
- out/census_q16.json: `91d16ba3cd21397d0a0991f203065304610fd0bf3b70fd4bb043a11041de3905` (17/17方向, extPG=156=期待値)
- out/dircoverage_small.json: `9590c3f4150c588eb46f73ee56e1ee2da3934afc870c9f4a5f1429d40257d02f`
- out/q5_k6_scan.json: `2a7ea8248576f1ab16f43b24c73f2de1fa32dcfd84e83646f1ba2cb1e84852fb` (caps5 6600, caps6 1000, complete6 1000, dirhist {6:1000})
- out/bb_k8_exhaust.log: `841e6c9975a8deccdb1e2b61111b183c81a87ecbac2783737957cc10156c6278`
- out/bb_k9_found.log: `c76a5089ad4c6bfd2a2685744500d9af3fb77bb996ba8971f2e668457efb0546`
- out/verify_q16.json: `b204841b0674e834b4305b99582c5cde7dac247fd6b04abbdfe7e3b329697bab` (PASS: 16/9x2, 32/15)
- out/witnesses_q16.json: `48b28e1510f0980fc72c0ec85b75d754389745fc7edbab8f0dcadd285e88c672`

## 検証体制

- 3独立実装: capmin2.py (多項式シフトGF・line_of_pair) / verify_independent.py (log/antilog表GF・行列式共線判定) / search.js+bb16.js (増分line count・ラインマスク)
- run_all.py の鮮度再実行は2回 byte-identical を確認済み (宣言前にscratch実施・開示)
- bb16.js は決定論的: K=8のnode数 15,902,266 は2度の実行で一致
- 網羅探索の健全性: 三角形正規化 (AGL(2,16)の非共線3点組上の推移性)・正準順序・must-join counting枝刈り (加可能性は単調減少のためsound)・K=6/7がLemma A/Cと整合
- K番号 K1410/K1411 は2026-11-29時点でmain上に空き (commit search 0件) を確認済み

## 開示

- 途中でサンドボックス環境リセットが1回発生し作業treeが消滅した (成果は全て決定論的スクリプトで再生成し、byte-identicalであることを確認済み)
- q=32のk=14以下に対する「存在しない」主張はしない (SA evidence のみ)
- 文献 (Davydov–Marcugini–Pambianco 系) との照合は未実施。AG/PG最小値が既知結果と重複する可能性は排除しない
- 標準11×11空盤・19 central-reply roots・二石root {60,27}・第三手 {100,108}・S2・全closure class は全時点UNKNOWN・verdict不消費 (本成果はbookkeepingのみ)
