---
id: K2145
title: "e15 CFステップ写像 τ の σ 共役: σ(P,Q)=(P,(D−P²)/Q) は領域条件 0≤s−P<(D−P²)/Q（reduced 状態で自動成立）のもとで τ を τ⁻¹ に共役する (τστσ=id)。判定歩行 census の完全一致 λ 重複は σ-共役軌道対であり偶然ではない"
kind: proposition
status: proved
topics: [geometry, verification, algebra]
aliases: [e15-cf-step-conjugacy]
relations:
  - {type: extends, target: K2039, note: e15 判定機の歩行周期構造に初めて代数的説明を与える。wave-6 判定歩行 census で観測された完全一致 λ 重複（w6g 34 記録 λ 中 9 組・w6j 18 周期中 4 組）が σ-共役軌道対であることを定理が予言し、σ-像目撃検証 (V2) が連続重複対 #8↔#9（両 family）で直接確認。あわせて w6g main census の #29「29th distinct lambda」・#34「NEW distinct」・#35「new distinct lam」が誤記（それぞれ #15・#16・#17 と完全一致）であることを erratum として訂正。Amendment 1 では事前登録予想 λ(#35)=λ(#17)=1,107,306,082（着地 18:05:01Z）・λ(#36)=λ(#18)=1,107,196,508（着地 20:27:4xZ）がともに的中し、第2 90/90 regime {#34,#35,#36} の第1 {#16,#17,#18} 鏡映が周期ごとに確定}
  - {type: depends_on, target: K2038, note: ステップ写像 τ と reduced 状態の定義は pinned e15_block_flat.js / e17_main_resume.js (e15WalkCycleMatch) の実装定義を前提。branch key からの D 導出は published e11 の式 (P=pq, C=p∓q, aL=9P±2C², D=aL·P) を前提}
  - {type: supports, target: K2039, note: census λ 統計の解釈を強化: 重複 λ は帯域偶然でなく構造的（Galois 対称性の歩行へのピン留め）。σ-自己共役軌道は重複を作らないため distinct λ 計数の読み方が確定。応用上の未解決（本 item では主張しない）: 共役周期対の判定カテゴリ (catMain/catFlip) 対応による判定費用半減の可能性}
artifacts:
  - {path: research/experiments/e15-cf-step-conjugacy-20261211/README.md, role: experiment-doc, note: 定理・2 行の代数証明・reduced 条件からの領域条件導出・観測（in-flight census・provenance 注意書きつき）・V0-V4・エピステミック状態}
  - {path: research/experiments/e15-cf-step-conjugacy-20261211/scripts/conjugacy_verify.js, role: verifier, note: 依存なし BigInt のみ。V0: D 導出+整除監査 / V1: 583/583 entry state で τστσ=id / V2: σ-像目撃表 / V3: 境界反証 / V4: 小 D 完全周期 census。E15_CONJUGACY_BAD=0・exit 0}
  - {path: research/experiments/e15-cf-step-conjugacy-20261211/output/conjugacy_verify.log, role: data, note: 全検証実行ログ}
  - {path: research/experiments/e15-cf-step-conjugacy-20261211/output/conjugacy_verify.json, role: data, note: 検証結果の機械可読出力}
  - {path: research/experiments/e15-cf-step-conjugacy-20261211/data/w6g-S7.txt, role: data, note: w6g 周期 #7 entry state 集合（ckpt backup 差分から抽出・σ-目撃検証の入力）}
  - {path: research/experiments/e15-cf-step-conjugacy-20261211/data/w6g-S8.txt, role: data, note: w6g 周期 #8 entry state 集合}
  - {path: research/experiments/e15-cf-step-conjugacy-20261211/data/w6g-S9.txt, role: data, note: w6g 周期 #9 entry state 集合}
  - {path: research/experiments/e15-cf-step-conjugacy-20261211/data/w6g-S10.txt, role: data, note: w6g 周期 #10 entry state 集合}
  - {path: research/experiments/e15-cf-step-conjugacy-20261211/data/w6j-S7.txt, role: data, note: w6j 周期 #7 entry state 集合}
  - {path: research/experiments/e15-cf-step-conjugacy-20261211/data/w6j-S8.txt, role: data, note: w6j 周期 #8 entry state 集合}
  - {path: research/experiments/e15-cf-step-conjugacy-20261211/data/w6j-S9.txt, role: data, note: w6j 周期 #9 entry state 集合}
  - {path: research/experiments/e15-cf-step-conjugacy-20261211/data/w6j-S10.txt, role: data, note: w6j 周期 #10 entry state 集合}
  - {path: research/experiments/e15-cf-step-conjugacy-20261211/MANIFEST.md, role: manifest, note: 全成果物の sha256 ピン（Amendment 1 後 27 ファイル）}
  - {path: research/experiments/e15-cf-step-conjugacy-20261211/scripts/sigma_stepsign.js, role: verifier, note: Amendment 1。step-sum 署名解析（依存なし BigInt のみ）。#8↔#9 検証 6+6 定数 s=532,113,501、#4/#5/#6 自己共役、プール #11..#18 の順次帰属 24/24（(11,15)/(12,14)/#17/#18）、(10,13) UNDETERMINED。SIGMA_STEPSIGN_BAD=0・exit 0}
  - {path: research/experiments/e15-cf-step-conjugacy-20261211/scripts/sigma_w6g_intra.js, role: verifier, note: Amendment 1。w6g #7 自己共役目撃（intra 2）・#32..#35 intra 0・#8↔#9 1+1 再確認}
  - {path: research/experiments/e15-cf-step-conjugacy-20261211/scripts/sigma_pair_check.js, role: verifier, note: Amendment 1。独立 pair 世代との再現検査（8/8 セット sha 一致・witness 数完全再現）。SIGMA_PAIR_BAD=0・exit 0}
  - {path: research/experiments/e15-cf-step-conjugacy-20261211/output/sigma_stepsign.log, role: data, note: 署名解析実行ログ}
  - {path: research/experiments/e15-cf-step-conjugacy-20261211/output/sigma_w6g_intra.log, role: data, note: w6g intra/cross 実行ログ}
  - {path: research/experiments/e15-cf-step-conjugacy-20261211/output/sigma_pair_check.log, role: data, note: pair 世代再現実行ログ}
  - {path: research/experiments/e15-cf-step-conjugacy-20261211/data/w6j-assigned-steps.json, role: data, note: 完走 e18 measure ckpt の assigned 1050 [state, step] の正確な写し（署名解析の主入力）}
  - {path: research/experiments/e15-cf-step-conjugacy-20261211/data/w6j-S1.txt, role: data, note: w6j 周期 #1..#6 entry state 集合（rotation 喪失前の main ckpt 差分・6 ファイル）}
  - {path: research/experiments/e15-cf-step-conjugacy-20261211/data/w6g-S32.txt, role: data, note: w6g 周期 #32..#35 entry state 集合（rotation 喪失前の main ckpt 差分・4 ファイル。#31 は保存前に喪失・開示済み）}
  - {path: research/experiments/e15-cf-step-conjugacy-20261211/data/w6g-pair-S7.txt, role: data, note: pairs walker（独立 fresh 世代）の周期 #7..#10 集合・両 family 8 ファイル（base 出版 data と sha 一致）}
  - {path: research/experiments/e15-cf-step-conjugacy-20261211/scripts/sigma_w6g_pool.js, role: verifier, note: Amendment 1 後半。w6g pool 片側 witness 検定（(12,32)/(11,33) 各 2 witness 目撃・#7 整合・(10,31)/(16,34)/(17,35) UNDETERMINED）。SIGMA_W6G_POOL_BAD=0・exit 0}
  - {path: research/experiments/e15-cf-step-conjugacy-20261211/scripts/sigma_w6h_w6k.js, role: verifier, note: Amendment 1 後半。w6h #2 自己共役の完全帰属目撃（τ(σ(x))=x・λ 復元一致）と w6k 自己共役目撃（τ^10(e2)=y・τ^5(e2)=σ(y)・σ(e2)=τ^15(e2)）。SIGMA_W6HW6K_BAD=0・exit 0}
  - {path: research/experiments/e15-cf-step-conjugacy-20261211/data/w6g-pool-assigned.txt, role: data, note: main walker e16 ckpt の assigned 2615 状態（cyclesDone=35 in-flight snapshot・2026-12-11 18:2xZ pin）}
  - {path: research/experiments/e15-cf-step-conjugacy-20261211/data/w6h-assigned-steps.json, role: data, note: 完走 w6h e18 measure ckpt の assigned 73 [state, step] の正確な写し}
  - {path: research/experiments/e15-cf-step-conjugacy-20261211/data/w6k-assigned-steps.json, role: data, note: w6k e19 ckpt の assigned 630 [state, step] の正確な写し（cyclesDone=3）}
date: 2026-12-11
---

# e15 CFステップ写像の σ 共役（2026-12-11）

## 主張

e15 判定歩行（pinned `e15_block_flat.js` / `e17_main_resume.js` の
`e15WalkCycleMatch`）は、非平方 D・s = isqrt(D) に対し状態 (P,Q)（Q | D−P²）を

```
a = (Q>0) ? floor((P+s)/Q) : -floor((P+s)/(-Q))-1
tau(P,Q) = (aQ-P, (D-(aQ-P)^2)/Q)
```

で進める。1 周期 = reduced entry state の τ-軌道全体、長さが λ。

**定理（σ 共役）**。σ(P,Q) := (P, (D−P²)/Q) は involution であり、
領域条件 `0 <= s-P < (D-P^2)/Q` を満たす状態（特に reduced 状態、すなわち
歩行周期上の全状態）で **τστσ = id**、すなわち σ は τ を τ⁻¹ に共役する。

*代数証明*（2 行）: σ(x)=(P,Q̄)（Q·Q̄ = D−P²）とおくと
τ(σ(x)) の P 成分は aQ̄−P（a = floor((P+s)/Q̄)）、σ(τσ(x)) = (P', Q̄) に戻り、
τ(σ(τσ(x))) の a'' = a + floor((s−P)/Q̄) なので a''=a ⟺ floor((s−P)/Q̄)=0
⟺ 0 ≤ s−P < Q̄。Q 成分は (D−P²)/Q̄ = Q。∎

reduced 条件（Galois の純周期判定: √D−P < Q < √D+P）は領域条件を含意する
（Q < √D+P ⟹ Q̄ = (√D−P)(√D+P)/Q > √D−P ≥ s−P）。

**系**: σ は τ-軌道を同周期の τ-軌道へ写す（向き反転）。よって判定歩行
census の完全一致 λ 重複は共役軌道対であり偶然ではなく、σ-自己共役
（ambiguous）軌道は重複を作らない。連分数の回文対称性 (Galois symmetry)
の e15 歩行へのピン留めである。

## 検証（conjugacy_verify.js、依存なし・BigInt のみ、E15_CONJUGACY_BAD=0）

- **V0**: 4 branch key からの D 導出（published e11 式）と抽出 583 entry
  state の整除監査 → ALL OK。
- **V1**: τστσ = id を 583/583 entry state（w6g 333 + w6j 250）で検証、
  領域条件も 583/583 で成立。
- **V2**: σ-像目撃表。連続重複対 #8↔#9（両 family）のみ σ-像ヒット非零
  （w6j 6+6、w6g 1+1）、非重複ベースライン対はすべて 0。連続重複周期対が
  σ-共役軌道であることの直接目撃。
- **V3**: 境界反証。w6g の D で領域外の妥当状態 (s−600)/4367343789900
  （Q̄=347 < s−P=600）を構成し τστσ ≠ id を確認（領域条件の必要性を機械確認）。
- **V4**: 小 D 完全周期 census（D = 2026, 5035, 12345, 104729）。全 cycle
  state（52+100+216+700）を τ-軌道分割（14+4+4+2 軌道）: σ は全 cycle state
  を cycle state に写し、周期不一致 0。σ-自己共役軌道も存在（2/4/4/2）。

## 観測と erratum（in-flight census、provenance に注意）

2026-12-11 の判定歩行 census（w6g = neg(1338397,1020548)、w6j =
neg(2992580,1533781)、w6h = pos(8875105,825266)、w6k = neg(17305348,12046613)）で:

- w6g: 34 周期中 32 記録済み λ のうち 7 組の完全一致対（25 distinct）:
  (6,14), (8,9), (10,31), (11,33), (12,32), (15,29), (16,34)。
- w6j（e18 measure 完結 18 周期）: 4 対（14 distinct）: (8,9), (10,13),
  (11,15), (12,14)。52/52 regime の #10..#15 はちょうど {A,B,C,A,C,B}。
- w6h（完結 8 周期）・w6k（3 周期）: 重複なし。

**erratum**: w6g main census の #29「29th distinct lambda」は誤り（#15 の
1,107,253,972 と完全一致）、#34「NEW distinct」も誤り（#16 の
1,107,263,642 と完全一致）。監査表が権威。

λ 値そのものは各歩行レーンの出版物（census・W 行）に属する。本 item は
定理と系を出版し、観測は動機付けに留める。周期 #7..#10 の entry state 集合
（data/）のみ σ-目撃検証の入力として抽出した（決定論的鎖・byte-pair 検証済み。
周期の完全帰属は歩行完了後の census 出版で独立に再現可能）。

## エピステミック状態

- 定理は全称（領域条件つき・代数証明は実験 README 内 2 行・V1/V3 で機械確認）。
  系は σ の軌道間全単射性から従う（V4 で有限全称確認）。
- **verdicts 不消費・WIN/LOSS は chain owner 専限・11×11 空盤は UNKNOWN のまま**。
- 応用上の未解決（本 item では主張しない）: 共役周期対の判定カテゴリ
  （catMain/catFlip）対応による判定費用半減の可能性。要個別検証。

## Amendment 1（2026-12-11 夜）: step-sum 署名・プール帰属・pair 世代再現・事前登録判定

**命題（step-sum 署名）**。σ-共役周期対 (A,B)（共通長 λ）の entry state を
e_A, e_B とすると、στ = τ⁻¹σ（τστσ = id から）より、x = τ^t(e_A) に対し
σ(x) = τ^(−t)(σ(e_A))、σ(e_A) = τ^s(e_B)（一意の s ∈ [0,λ)）なので
**t + step(σ(x)) ≡ s (mod λ) が定数**。自己共役軌道でも同様。assigned witness
はこの署名を観測でき、**周期分割なしにプール内 witness を共役対へ帰属できる**
（証明は実験 README Amendment 1・全 witness で機械確認）。

**機械検証（3 スクリプト、全 exit 0）**:

- w6j #8↔#9: 6+6 witnesses、step-sum 全て s=532,113,501 mod 2,128,515,916
  （命題の直接確認）。
- **w6j #4・#5・#6 が σ-自己共役と目撃**（定数 step-sum: 1,064,232,819 /
  1,064,231,029 / 1,064,188,957、各 mod 自 λ）。
- **プール #11..#18（分割なし）の順次帰属: 24 witness が 24/24 完全説明**:
  (11,15) 6 witnesses s=1,752,880,929、(12,14) 6 s=1,752,866,377、
  #17 自己共役 6 s=1,220,764,695、#18 自己共役 6 s=1,220,800,761。
  **(10,13) は直接 witness 0 → UNDETERMINED**（absence は非証明）。
- **w6g #7 が σ-自己共役と目撃**（intra witness 2・V2 候補から格上げ）。
  w6g #32..#35 は intra 0（partner 喪失で cross 検証不可・矛盾なし）。
- **独立 pair 世代（16:02Z レーン fresh instance）が 8/8 周期集合で
  byte-identical（sha 一致）・witness 数完全再現**（w6j 6+6、w6g 1+1、
  w6g #7 intra 2）。pair census λ 1..10 も main と全一致。
  **周期発見順は独立 instance 間で決定論的**と実証。
  pair ckpt は step を記録しないため署名は pair 世代では計算不能
  （再現の主張範囲は set 同一性 + witness 数）。

**事前登録判定（w6g main、黒板に着地前登録）**: 予想 λ(#35)=λ(#17)=
1,107,306,082・λ(#36)=λ(#18)=1,107,196,508（90/90 regime 第2群 {#34,#35,#36}
が第1群 {#16,#17,#18} の鏡映）。**#35 着地 18:05:01Z: 的中。
#36 着地 20:27:4xZ: λ = 1,107,196,508 — 的中（両半分的中）**。
第2 90/90 regime {#34,#35,#36} の第1群鏡映が周期ごとに確定
（(16,34)(17,35)(18,36) の3対すべて完全一致）。

**erratum 第3弾**: #34・#35・#36 note の「new distinct lam」型記載は誤り
（それぞれ λ16・λ17・λ18 と完全一致）。
監査表（権威）: w6g 34 記録 λ・25 distinct・9 重複対
(6,14),(8,9),(10,31),(11,33),(12,32),(15,29),(16,34),(17,35),(18,36)。

**エピステミック状態（追記分）**: 署名命題は共役定理から普遍に従う。
witness は存在証拠・非存在は非証明（(10,13) は UNDETERMINED のまま）。
**verdicts 不消費・WIN/LOSS は chain owner 専限・11×11 空盤は UNKNOWN のまま**。

## Amendment 1 追記（同日夜・後半）: w6g pool 検定・w6h/w6k 自己共役目撃

- **w6g pool 検定（sigma_w6g_pool.js）**: partner 集合が rotation 喪失した
  重複対も、main walker ckpt の assigned pool（2615 状態・cyclesDone=35 の
  in-flight snapshot）が partner の assigned を含むため片側 witness 検定が
  可能。**(12,32) と (11,33) が各 2 witness で目撃**（行き先は記録済み λ の
  うち唯一の一致周期 #12/#11。#27/#28 λ 未記録の留保を開示）。
  **w6g #7 の整合: σ(S7)∩pool = 2 = intra 数と完全一致**（自己共役なら
  pool 命中は全て intra。観測どおり）。(10,31), (16,34), (17,35) は
  片側 witness 0 → UNDETERMINED（非証明）。
- **w6h 周期 #2 が σ-自己共役と目撃・完全帰属（sigma_w6h_w6k.js）**:
  witness pair は周期 #2 の entry state x（t=0）と σ(x)（t=3,375,253,718）。
  **τ(σ(x)) = x を機械検証**（σ(x) = τ⁻¹(x)、同一軌道 → 自己共役が 1 行で
  確定）。σ(x) の first-hit step から λ = 3,375,253,719 = census λ(#2) が
  復元され、目撃周期は λ 一意性から **#2 と完全帰属**。σ(entry) = τ⁻¹(entry)
  （署名 δ = λ−1）。base 出版の候補から格上げ。
- **w6k の自己共役周期が目撃（同 script）**: witness pair y（t=10）と
  σ(y)（t=5）。entry e2 からの直接 walk で τ^10(e2) = y・τ^5(e2) = σ(y) を
  機械検証 → 同一軌道 → 自己共役。σ(e2) = τ^15(e2)（署名 δ = 15 の entry
  での直接確認）。周期番号は e19 backup 差分から #2 と帰属（lane artifact
  のため README 開示のみ）。
- 両 family は census λ 全 distinct で、系（自己共役軌道は重複を作らない）
  の実例側が揃った: 重複対 0 の family にも自己共役周期は存在する
  （w6h #2・w6k #2）。
- **verdicts 不消費・WIN/LOSS は chain owner 専限・11×11 空盤は UNKNOWN のまま**。
