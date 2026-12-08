---
id: K1845
title: b=5 列 m≥14 の完全決定 K_circ(2,5,m)=min(m+13,30)（予算等号・m=14,15,16 は 27,28,29 に・m≥17 は 30 に・いずれも witness と cap の一致・構造強制 SA）・(2,5,14) T=27 プール相対陰性の witness による反転・旧予想 K=m+12 の m=14..17 での反証
kind: proposition
status: proved
topics: [circle-4, 3d-box, capacity, column-exact, budget-theorem, tail-determination, witness, greedy-search, worklist-protocol]
aliases: [b5 column tail 30 decided, circ 2 5 m19 equals 30, circ 2 5 m17 equals 30, circ 2 5 m18 equals 30, b5 lower bounds m14..16, 2514 t27 pool-relative negatives, anneal structure-forced sa, sum2 mask 32-bit bug fix]
relations:
- type: extends
  target: K1844
  note: b=5 列の確定を m≥14 の全てに拡張（16, 18, 19, 21, 22, 23, 24, 25 に続き m≥14 はすべて予算等号）。m=13 のみ残る。round17 の更新予想 K=m+12（m=13..17）は m=14..17 で反証
- type: depends_on
  target: K1755
  note: 上界は行対和予算定理 K_circ(2,b,m) ≤ min(m+3b−2, 6b) = min(m+13, 30)（b=5・m≥17 で cap 30・全称証明+機械検証済み）
- type: related
  target: K1843
  note: チェーン/プール拡張ルートは m=13,14 では予算等号に届かず（greedy が m=15..17 で下界を回復）、m=19 で greedy が cap 到達 witness を発見
artifacts:
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/witness_2_5_14_27cap.json
  role: data
  note: 27点 witness（B(2,5,14)・汎用構造強制 SA anneal_2bm_gen.js・seed 9000・470,963 iters・7.5s）→ cap 27 と一致し K_circ(2,5,14)=27。greedy 180k restarts 陰性・プール相対陰性を反転。独立第2 witness は witness_2_5_14_27cap_b.json
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/wcheck_2_5_14_27cap.json
  role: verifier
  note: (2,5,14) 27点 witness 2個の三重検査（catalog-free Fraction 0 違反・カタログ交差 0・構造 行サイズ 2,2,2,3×7・Sum2 24個 disjoint ≤ 25）verdict PASS
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/witness_2_5_15_28cap.json
  role: data
  note: 28点 witness（B(2,5,15)・seed 8000・633,924 iters・13.2s）→ cap 28 と一致し K_circ(2,5,15)=28。独立第2 witness は witness_2_5_15_28cap_b.json
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/wcheck_2_5_15_28cap.json
  role: verifier
  note: (2,5,15) 28点 witness 2個の三重検査（Fraction 0 違反・カタログ交差 0・構造 行サイズ 2,2,3×8・Sum2 26個 disjoint ≤ 27）verdict PASS
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/witness_2_5_16_29cap.json
  role: data
  note: 29点 witness（B(2,5,16)・seed 7000・453,652 iters・12.2s）→ cap 29 と一致し K_circ(2,5,16)=29。独立第2 witness は witness_2_5_16_29cap_b.json
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/wcheck_2_5_16_29cap.json
  role: verifier
  note: (2,5,16) 29点 witness 2個の三重検査（Fraction 0 違反・カタログ交差 0/78,620・構造 行サイズ 2,3×9・Sum2 28個 disjoint ≤ 29）verdict PASS
- path: research/experiments/dimcirc-b7-round10-20261207/scripts/anneal_2bm_gen.js
  role: code
  note: 汎用構造強制 SA（T∈[4b,6b]・行サイズ {2,3} 強制・move A/B/C/D/E・2語 Sum2 mask）。b=5 m=14,15,16 の cap witness 発見に使用
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/witness_2_5_17_30.json
  role: data
  note: 30点 witness（B(2,5,17)・構造強制 SA anneal_2bm_cap3.js・seed 999・iter 139,757・warm start は Sum2 欠落値 μ=10 の exact cover）。cap 30 と一致し K_circ(2,5,17)=30・旧予想 K=m+12（m=17 で 29）の反例
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/wcheck_2_5_17_30.json
  role: verifier
  note: (2,5,17) 30点 witness の三重検査（catalog-free Fraction 27,405 組 0 違反・カタログ交差 0/94,238・構造 全行3点・Sum2 30個 disjoint・max 31≤31・欠落値 10）verdict PASS
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/witness_2_5_18_30.json
  role: data
  note: 30点 witness（B(2,5,18)・構造強制 SA anneal_2bm_cap.js・seed 1234・iter 25,688・wall 0.59s・commit 6c67e745）。cap 30 と一致し K_circ(2,5,18)=30
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/wcheck_2_5_18_30.json
  role: verifier
  note: (2,5,18) 30点 witness の三重検査（catalog-free Fraction 27,405 組 0 違反・カタログ交差 0/112,029・構造 全行3点・Sum2 30個 disjoint ≤ 33）verdict PASS
- path: research/experiments/dimcirc-b7-round10-20261207/scripts/anneal_2bm_cap3.js
  role: code
  note: 構造強制 SA witness 探索器（cap セル T=6b 専用・move A/B/C/D・2語 Sum2 mask）。旧版 anneal_2bm_cap.js の 1<<s 32ビット符号バグ（s=31 で mask 負化・s=32,33 のビット折り返し偽衝突）を修正。m=17 witness の発見に使用
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/witness_2_5_19_30.json
  role: data
  note: 30点 witness（B(2,5,19)・greedy seed 173205・wall 156s・reached_target）。cap 30 と一致し K_circ(2,5,19)=30、id 保存埋め込みで全 m≥19 に拡張
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/wcheck_2_5_14_19_witnesses.json
  role: verifier
  note: 6 witness（m=14..19・26,27,28,29,29,30点）の catalog-free Fraction 検査。30点は C(30,4)=27,405 組 0 違反
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/witness_2_5_14_26.json
  role: data
  note: 26点 witness（チェーン・addable 136=(0,3,13) 新 z=13 層）→ K_circ(2,5,14) ≥ 26
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/witness_2_5_15_27.json
  role: data
  note: 27点 witness（greedy・restart 29032）→ K_circ(2,5,15) ≥ 27
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/witness_2_5_16_28.json
  role: data
  note: 28点 witness（greedy・sandbox reset で中断時の flush best）→ K_circ(2,5,16) ≥ 28
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/witness_2_5_17_29.json
  role: data
  note: 29点 witness（greedy・restart 45684）→ K_circ(2,5,17) ≥ 29
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/witness_2_5_18_29.json
  role: data
  note: 29点 witness（greedy・restart 5780・m=17 witness とは別集合）→ K_circ(2,5,18) ≥ 29
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/greedy_2_5_14_19_sweep_report.json
  role: data
  note: b=5 列 m=14..19 greedy スイープの統合レポート（m=19 で reached_target・列状態表・更新予想）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/chain_2_5_14_18_report.json
  role: data
  note: プールの super-box チェーン拡張（m=14..18・完全 addable DFS）。チェーンは新 z 層のみから +1点/1-2層で飽和
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/witness_2_5_15_chain_26.json
  role: data
  note: チェーン witness 群（構造証拠・catalog-free 検証済み）: witness_2_5_15_chain_26.json・witness_2_5_16_chain_26.json・witness_2_5_17_chain_27.json・witness_2_5_18_chain_27.json（下界としては greedy witness に置換済み）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/negative_2_5_14_t27_pool_routes.json
  role: data
  note: (2,5,14) T=27 のプール相対完全陰性（23点プール k=4・711基底 0・24点プール k=3・102基底 0・25点プール チェーン最大 26）+ greedy 180k restarts best=26（ヒューリスティック）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/scan_addable_2_5_14_from_2513_25pool.json
  role: data
  note: 25点プール（37件）の B(2,5,14) addable 走査: 2/37 拡張可能・addable はすべて 136
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/scan_addable_2_5_14_from_2511_24pool.json
  role: data
  note: 24点プール（301件）の B(2,5,14) addable 走査: 102/301 拡張可能・addable 数 1..4
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/scan_addable_2_5_14_from_2510_23pool_ge4.json
  role: data
  note: 23点プール（2158件）の B(2,5,14) addable 走査（addable ≥4 の 711 基底を保持・分布 1:396 2:516 3:405 4:351 5:220 6:86 7:38 8:13 9:3・拡張可能 2028/2158）。k=4 DFS の再現用
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/README.md
  role: data
  note: 分母表・判断規則・キューの更新（b=5 列 tail 決定・m=14..18 窄化の記録）
- path: research/log/2026-12-08-dimcirc-worklist-round17-b5-column-tail.md
  role: log
  note: ラウンド17: b=5 列 m=14..19 スイープと tail 決定の経過
- path: research/log/2026-12-08-dimcirc-round22-2517-30-anneal-maskfix.md
  role: log
  note: ラウンド22: (2,5,17)=30 witness 発見（構造強制 SA）・Sum2 mask バグ修正・(2,5,18)=30 の記録の経過
- path: research/log/2026-12-08-dimcirc-round23-b5-m141516-cap-witnesses.md
  role: log
  note: ラウンド23: b=5 m=14,15,16 の cap witness 発見（汎用構造強制 SA）・b=5 列 m≥14 予算等号確定・r23 事前登録予測の即時確認の経過
scope: >-
  共円4点ゲームの 3D 箱 B(2,5,m) の容量について、b=5 列が m≥14 の
  全てで予算等号 K_circ(2,5,m)=min(m+13,30) に厳密に確定されたこと
  （m=14,15,16 は 27,28,29・m≥17 は 30・いずれも下界は catalog-free
  検証済み cap サイズ witness（構造強制 SA・各セル独立2個）・上界は
  行対和予算定理の cap）、(2,5,14) T=27 のプール相対陰性・greedy 陰性
  の witness による反転（非存在証明にならない3度目の事例）、
  チェーン拡張の構造観察（addable 点は新 z 層のみ・予算等号は
  チェーンでは m=12 まで）、旧予想 K=m+12（m=13..17）の m=14..17
  での反証、および新作業予想 K=min(m+13,30)（予算等号）∀m≥13
  （残る未判定は m=13 のみ・並走 decide 待ち）。
---

## 命題

1. **K_circ(2,5,m) = 30（全ての m ≥ 17）。**
   下界: B(2,5,19) 内の 30点 witness（`witness_2_5_19_30.json`・greedy
   seed 173205・wall 156,351ms・reached_target）。点 id は x + 2(y+5z) で
   m 非依存のため B(2,5,19) ⊂ B(2,5,m)（m≥19）への埋め込みは id 保存
   （witness のまま安全）。よって K_circ(2,5,m) ≥ 30。
   上界: 行対和予算定理 [K1755] より K_circ(2,5,m) ≤ min(m+13, 30) = 30
   （m ≥ 17）。両者が一致し **K=30（m≥17 の全て）**。
   witness 検証: witness_check.py（catalog-free・Fraction 厳密）で
   C(30,4)=27,405 組すべて 0 違反・30点 distinct・safe。さらに
   scan_addable で B(2,5,19)・B(2,5,20) の両方で極大（cap と整合）。
   m=17・m=18 の 30点 witness は構造強制 SA（anneal_2bm_cap.js 系・
   予算定理の強制構造「全行3点 + Sum2 disjoint ≤ 2m−3」内のみを探索し
   カタログ禁止 quad 包含数を最小化）で発見。m=17: seed 999・
   iter 139,757・warm start（Sum2 欠落値 μ=10 の exact cover から構築）・
   三重検査（Fraction 27,405 組 0 違反・カタログ 0/94,238・構造検査
   全行3点・Sum2 30個 disjoint・max 31≤31・欠落値 10）。m=18: seed 1234・
   iter 25,688・wall 0.59s・三重検査（Fraction 27,405 組 0 違反・
   カタログ 0/112,029・構造 全行3点・Sum2 30個 disjoint ≤ 33）。
   **旧更新予想 K=m+12（m=13..17）は m=17 で反証**（予想値 29 に対し
   K=30）。m=18 の予想値 30 は的中。

2. **K_circ(2,5,14) = 27・K_circ(2,5,15) = 28・K_circ(2,5,16) = 29
   （いずれも cap 到達 witness による厳密決定・予算等号）。**
   汎用構造強制 SA（anneal_2bm_gen.js・T<6b に行サイズ {2,3} 構造を
   一般化・move A/B/C/D/E・2語 Sum2 mask）が各セルで cap サイズの
   witness を発見（各セル2個の独立 witness）:
   - m=14: 27点（seed 9000・470,963 iters・7.5s / seed 509000・
     629,960 iters・10.1s）→ cap min(14+13,30)=27 と一致し **K=27**。
   - m=15: 28点（seed 8000・633,924 iters・13.2s / seed 508000・
     261,614 iters・5.3s）→ cap 28 と一致し **K=28**。
   - m=16: 29点（seed 7000・453,652 iters・12.2s / seed 507000・
     716,657 iters・19.3s）→ cap 29 と一致し **K=29**。
   全 witness 三重検査済み（catalog-free Fraction・カタログ交差・
   構造検査: 行サイズは 2^c・3^a（c=6b−T）・Sum2 2T−8b 個 distinct
   ≤ 2m−3）。**旧予想 K=m+12 は m=14,15,16 でも反証**（予想値
   26,27,28 に対し K=27,28,29）。単調性により K_circ(2,5,m) ≥ 29
   (m≥16)・≥30 (m≥17)。**b=5 列は m≥14 の全てで予算等号
   min(m+13,30) に確定**（m=13 のみ並走 decide 待ち）。
   注意: T<6b では行サイズ {2,3} 以外（1 を含むパターン等）も
   予算上可能だが、K の決定は witness（検証済み）と cap [K1755] のみに
   依存し、SA の探索構造の完全性には依存しない。

3. **(2,5,14) T=27 のプール相対陰性は witness により反転された。**
   23点プール（T23_2510 census 2158件）k=4 拡張: 711 基底・0 witness。
   24点プール（301件）k=3 拡張: 102 基底・0 witness。25点プール（37件）
   チェーン（全 k）: 最大 26。greedy T=27（180k restarts・warm 26）も
   best=26。**しかし命題2 の 27点 witness が実在した**（構造強制 SA が
   7.5s で発見）。プール相対陰性・greedy 陰性は非存在の証明にならない
   3度目の確定事例（(2,4,14) 24点 [K1755 命題4]・(2,5,17/18) 30点に続き）。
   教訓: cap セルの witness 探索は行対和構造を強制した SA が greedy より
   桁違いに強力。

4. **構造観察（有限実験に基づく・全称主張ではない）。**
   チェーン拡張の addable 点は常に最新 z 層のみに現れ、成長は
   約 +1点 / 1-2層。m=8..12 の予算等号列はチェーンでは m=12 で終わり、
   greedy が m=15..17 で下界を予算−1まで回復、m=19 で cap 30 に到達。
   旧更新予想 K_circ(2,5,m) = m+12（m=13..17）・=30（m≥18）は
   **m=14..17 の全てで反証**（構造強制 SA が各 cap の witness を発見）。
   **新作業予想: K_circ(2,5,m) = min(m+13, 30)（予算等号）∀m≥13 は
   m≥14 で全て確定済み**（r23 セッションの事前登録予測（11:02Z・
   b=5 m=14,15,16 → 27,28,29）と一致・r22 セッションの独立発見による
   即時確認）。残るは m=13 のみ。並走セッションの事前登録予測
   K_circ(2,5,13)=26（m+13・予算等号）は m=13 decide で判定される。

## エピステミック状態

- 命題1・2 は witness（完全4組検査・Fraction 厳密）と出版済み予算定理
  [K1755] による厳密主張。命題3 はプール相対（全称ではない）。命題4 は
  有限観察。
- 構造強制 SA は発見手段（ヒューリスティック）であって証明の一部では
  ない。witness の効力は三重検査（catalog-free Fraction・カタログ交差・
  構造検査）で独立に確定される。T<6b の行サイズ {2,3} 構造は必要条件
  （行 cap 3 は共線・Sum2 disjoint は [K1755/K1848]）に基づく探索制限で
  あり、K の決定（witness + cap）はこの制限の完全性に依存しない。
- ツールノート: 旧 anneal_2bm_cap.js の Sum2 mask は JS `1 << s` を
  使用し s=31 で負化（pair-sum 31 の行が crash/黙禁止）・s=32,33 は
  ビット折り返しで sum 1,2 と偽衝突した。m=18 witness は独立検証済み
  で効力に影響なし。修正版（2語 mask [lo,hi]・move C/D 追加）が
  `scripts/anneal_2bm_cap3.js` として、T<6b 汎用版（行サイズ {2,3}・
  move E）が `scripts/anneal_2bm_gen.js` として出版済み。
- greedy 陰性（m=14 T=27 の未到達）は証明にならない。
  m=17/18 T=30 の greedy 陰性は witness 発見で解消済み。
- m=13 の T=26 decide は並走セッションのレーン（事前登録 55d23c3d）。
- 標準 11×11 空盤・19 roots は全時点 UNKNOWN・verdict 不消費・
  check.py/build.py 未実行（repo checkout なし・慣例開示）・
  パソコン到達不可（scheduled task 実行）。
