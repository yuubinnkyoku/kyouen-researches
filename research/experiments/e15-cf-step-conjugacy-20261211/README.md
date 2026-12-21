# e15 CF step map の σ 共役（2026-12-11）

## 主張

e15 判定歩行（pinned `e15_block_flat.js` / `e17_main_resume.js` の `e15WalkCycleMatch`）
は、非平方 D・s = isqrt(D) に対し状態 (P,Q)（Q | D−P²）を次のステップ写像で進める:

```
a = (Q>0) ? floor((P+s)/Q) : -floor((P+s)/(-Q))-1
tau(P,Q) = (aQ-P, (D-(aQ-P)^2)/Q)
```

1 つの「周期」= reduced entry state の τ-軌道全体、その長さが λ である。

**定理（σ 共役）**。σ(P,Q) := (P, (D−P²)/Q) は involution であり、
領域条件 `0 <= s-P < (D-P^2)/Q` を満たす状態（特に reduced 状態、すなわち
歩行周期上の全状態）で **τστσ = id**、すなわち σ は τ を τ⁻¹ に共役する。

*代数的証明*（2 行）：σ(x)=(P,Q̄)（Q·Q̄ = D−P²）とおくと
τ(σ(x)) = (P', Q') で P' = aQ̄−P, a = floor((P+s)/Q̄)。
σ(τσ(x)) = (P', Q̄)（D−P'² = Q'Q̄ から Q̄ に戻る）。
τ(σ(τσ(x))) の P 成分は a''Q̄−P'（a'' = floor((P'+s)/Q̄) = a + floor((s−P)/Q̄)）
なので a''=a ⟺ floor((s−P)/Q̄)=0 ⟺ 0 ≤ s−P < Q̄。
Q 成分は (D−P²)/Q̄ = Q（Q·Q̄=D−P² を使用）。∎

reduced 条件（Galois の純周期判定: √D−P < Q < √D+P）はこの領域条件を
含意する（Q < √D+P ⟹ Q̄ = (√D−P)(√D+P)/Q > √D−P ≥ s−P）。

**系**。σ は τ-軌道を同周期の τ-軌道へ写す（向きを反転）。よって

- 判定歩行 census の**完全一致 λ 重複は共役軌道対**（σ で結ばれる別周期）であり、
  偶然ではない（λ 帯幅 ~1.5×10⁵ に対し同一周期一致が多数）。
- **σ-自己共役（ambiguous）軌道は重複を作らない**（自分自身が σ-ペア）。

これは連分数の回文対称性（Galois symmetry）の、e15 歩行へのピン留めである。

## 観測（in-flight census、provenance に注意）

2026-12-11 の判定歩行 census（w6g = neg(1338397,1020548)、w6j = neg(2992580,1533781)、
w6h = pos(8875105,825266)、w6k = neg(17305348,12046613)）で:

- w6g: 34 周期中 32 記録済み λ のうち**7 組の完全一致対**（25 distinct）:
  (6,14), (8,9), (10,31), (11,33), (12,32), (15,29), (16,34)。
- w6j（e18 measure 完結 18 周期）: **4 対**（14 distinct）: (8,9), (10,13), (11,15), (12,14)。
  52/52 regime の #10..#15 はちょうど {A,B,C,A,C,B}。
- w6h（完結 8 周期）・w6k（3 周期）: 重複なし（w6h は ~6.75G/~3.375G の双峰）。

これらの λ 値そのものは各歩行レーンの出版物（census・W 行）に属する。
本 kit は**定理と系**を出版し、観測は動機付けとして上記に留める。
周期 #7..#10 の entry state 集合（下記 data/）のみ、σ-目撃検証の入力として抽出した。

## 検証（scripts/conjugacy_verify.js、依存なし・BigInt のみ）

- **V0**: 4 branch key からの D 導出（published e11 式: P=pq, C=p∓q, aL=9P±2C², D=aL·P）
  と抽出 583 entry state の整除監査 → ALL OK。
- **V1**: **τστσ = id を 583/583 entry state**（w6g 333 + w6j 250）で検証、
  領域条件も 583/583 で成立。
- **V2**: σ-像目撃表。**連続重複対 #8↔#9（両 family）のみが非零**:
  w6j S8→S9 = 6（逆方向も 6）、w6g S8→S9 = 1（逆方向も 1）。
  非重複ベースライン対（S7/S8/S9/S10 のその他全組み合わせ）はすべて 0。
  連続重複周期対が σ-共役軌道であることの直接目撃。
- **V3**: 境界反証。w6g の D で領域外の妥当状態
  (s−600)/4367343789900（Q̄=347 < s−P=600）を構成し、
  τστσ ≠ id を確認（定理に領域条件が必要なことの機械確認）。
- **V4**: 小 D 完全周期 census（D = 2026, 5035, 12345, 104729）。
  全 cycle state（52+100+216+700）を列挙し τ-軌道分割（14+4+4+2 軌道）:
  **σ は全 cycle state を cycle state に写し、周期不一致 0**。
  σ-自己共役軌道も存在（2/4/4/2）— D=5035 と D=12345 では全軌道が自己共役。
- 出力: `E15_CONJUGACY_BAD=0`（全 check PASS）。

## エピステミック状態

- 定理は全称（領域条件つき・代数証明は README 内 2 行・V1/V3 で機械確認）。
  系は σ の軌道間全単射性から従う（V4 で有限全称確認）。
- V2 の data/ は in-flight 歩行 ckpt backup からの抽出（決定論的鎖・byte-pair 検証済み）。
  周期の完全帰属は歩行完了後の census 出版で独立に再現可能。
- **verdicts 不消費・WIN/LOSS は chain owner 専限・11×11 空盤は UNKNOWN のまま**。
- 応用上の未解決（本 kit では主張しない）: 共役周期対の判定カテゴリ
  （catMain/catFlip）対応による判定費用半減の可能性。要個別検証。

## 再現

```sh
node scripts/conjugacy_verify.js   # exit 0, E15_CONJUGACY_BAD=0
```

## Amendment 1（2026-12-11 夜）: step-sum 署名・プール帰属・pair 世代再現・事前登録判定

### 命題（step-sum 署名）

σ-共役周期対 (A,B)（B = σ(A)、共通長 λ）の歩行 entry state を e_A, e_B（各周期
walk の step 0）とする。τστσ = id から στ = τ⁻¹σ が従うので、x = τ^t(e_A) に対し

```
σ(x) = τ^(−t)(σ(e_A)),  σ(e_A) = τ^s(e_B)（s ∈ [0,λ) は一意）
⟹  step_B(σ(x)) ≡ s − t (mod λ)  ⟹  t + step(σ(x)) ≡ s (mod λ)
```

t + step(σ(x)) は**定数 s（署名）**。σ-自己共役軌道（B = A）でも同様。
assigned 状態 x で σ(x) も assigned である witness はこの定数を観測でき、
**周期ごとの分割なしに**プール内 witness の帰属先の共役対を特定できる。

### 機械検証結果（5 スクリプト、依存なし・BigInt のみ、全て exit 0）

**scripts/sigma_stepsign.js**（入力: data/w6j-assigned-steps.json = 完走 e18 measure
ckpt 1050 [state, step] ペア・18/18 周期・ハッシュ順、data/w6j-S1..S10.txt、
λ は w6j census から pin）:

- 検証（既知の連続重複対）: **w6j #8↔#9 = 6+6 witnesses、step-sum は全て
  s = 532,113,501 mod 2,128,515,916 で定数**（命題の直接確認）。
- **w6j #4・#5・#6 が σ-自己共役と目撃**（intra witness + 定数 step-sum）:
  #4: 2 witnesses s=1,064,232,819 / #5: 4 s=1,064,231,029 / #6: 4 s=1,064,188,957
  （各 mod 自 λ）。#1..#3, #7, #10 は intra witness なし（非証明）。
- **プール（#11..#18、分割なし）の順次帰属**: 24 witness が 24/24 完全説明:
  **(11,15)** 6 witnesses s=1,752,880,929 mod 2,128,469,614、
  **(12,14)** 6 s=1,752,866,377 mod 2,128,446,662、
  **#17 自己共役** 6 s=1,220,764,695 mod 2,128,436,532、
  **#18 自己共役** 6 s=1,220,800,761 mod 2,128,440,132。
  **(10,13) は直接 witness 0 → UNDETERMINED**（absence は証明でない）。
  52/52 regime の #10..#15 = {A,B,C,A,C,B} 予想のうち (11,15)/(12,14) が
  署名で直接目撃され、#13 は未決定のまま。

**scripts/sigma_w6g_intra.js**（入力: data/w6g-S7..S10 + S32..S35）:

- **w6g #7 が σ-自己共役と目撃**（intra witness 2）— V2 の候補から格上げ。
- w6g #32..#35 は intra 0（partner #12/#11/#16/#17 の集合は rotation 喪失で
  直接の cross-set 検証は不可。次の pool 検定で #32/#33 の片側 witness が得られた。
  census 重複対 (12,32),(11,33),(16,34),(17,35) と矛盾しないが
  証明ではない）。
- w6g #8↔#9 = 1+1（base 出版 V2 の再確認、下記 pair 世代でも再現）。

**scripts/sigma_w6g_pool.js**（入力: data/w6g-pool-assigned.txt = main walker
ckpt の assigned 2615 状態（cyclesDone=35 時点の in-flight snapshot・step なし）
+ data/w6g-S7..S10, S32..S35）:

- partner 集合が rotation 喪失した重複対も、pool が partner の assigned を
  含むため**片側 witness 検定が可能**: x ∈ S_k の σ(x) ∈ pool は
  σ(orbit_k)（長さ λ_k）上の発見済み周期への帰属を意味する。
- **(12,32) が 2 witness で目撃**（σ(S32)∩pool = 2、行き先は記録済み λ の
  うち唯一の λ32 周期 #12。#27/#28 は λ 未記録のためこの留保を開示）。
- **(11,33) が 2 witness で目撃**（同様、行き先 #11）。
- **w6g #7 の整合検定**: σ(S7)∩pool = 2 = intra 数と完全一致
  （自己共役なら σ(S7) ⊆ S7 なので pool 命中は全て intra になる。
  観測どおり 2/2）。#8→#9 = 1、#9→#8 = 1（base V2 と一致）。
- (10,31), (16,34), (17,35) は片側 witness 0 → UNDETERMINED
  （absence は非証明。#34/#35 は事前登録の鏡映予想と矛盾しない）。

**scripts/sigma_w6h_w6k.js**（入力: data/w6h-assigned-steps.json = 完走
e18 measure ckpt 73 [state, step]、data/w6k-assigned-steps.json = e19 ckpt
630 [state, step]・cyclesDone=3）:

- 両 family は census λ 全 distinct（重複対なし）。系により共役対は
  作れないので、pool witness は自己共役の目撃になるはずである。
- **w6h: witness pair は周期 #2 の entry state x（t=0）と σ(x)（t=3,375,253,718）。
  τ(σ(x)) = x を機械検証（= σ(x) は τ⁻¹(x)、x と同一軌道）→ 自己共役が
  1 行で確定。σ(x) の first-hit step から λ = 3,375,253,719 = census λ(#2)
  が復元され、**目撃周期は #2 と完全帰属**（λ 一意）。σ(entry) = τ⁻¹(entry)、
  すなわち署名 δ = λ−1。**
- **w6k: witness pair y（t=10）と σ(y)（t=5）。entry e2 からの直接 walk で
  τ^10(e2) = y、τ^5(e2) = σ(y) を機械検証 → 同一軌道 → 自己共役。
  あわせて σ(e2) = τ^15(e2)（署名 δ = 15 の entry での直接確認）。
  周期番号は e19 backup 差分（y ∈ cyclesDone=2 snapshot、周期 #3 差分に
  非含有、e18 ckpt の進捗 12 状態に含有）から #2 と帰属（lane artifact
  につき README 開示のみで script 範囲外）。**

**scripts/sigma_pair_check.js**（独立世代再現）:

- pairs walker（16:02Z レーン、同一アルゴリズムの fresh instance）の
  ckpt 差分周期集合 #7..#10 が**両 family 8/8 セットで base 出版 data と
  sha 一致（byte-identical）**。witness 数も完全再現:
  w6j #8↔#9 = 6+6、w6g #8↔#9 = 1+1、w6g #7 intra = 2。
  pair census（10 周期）の λ も main census と全一致（監査表出力）。
  **周期発見順は独立 instance 間で決定論的**であることを実証。
  ただし pair ckpt の assigned は step なしの状態文字列のみのため、
  pair 世代では step-sum 署名は計算できない（set 同一性 + witness 数再現
  が本再現の主張範囲）。

### 事前登録判定（w6g main レーン、黒板に着地前登録）

90/90 regime の第1群 {#16,#17,#18} と第2群 {#34,#35,#36} が周期構造の鏡映
（共役対 (16,34) は #34 で確定済み）という予想から:

- 予想（登録済み）: **λ(#35) = λ(#17) = 1,107,306,082**、
  **λ(#36) = λ(#18) = 1,107,196,508**。
- **#35 着地 18:05:01Z: λ = 1,107,306,082 — 的中。**
- **#36 着地 20:27:4xZ（w6g run21・本レーン）: λ = 1,107,196,508 — 的中。**
  事前登録の両半分がともに的中し、第2 90/90 regime {#34,#35,#36} が
  第1 {#16,#17,#18} の鏡映として周期ごとに確定
  （#34=λ16=1,107,263,642・#35=λ17=1,107,306,082・#36=λ18=1,107,196,508、
  3 対とも完全一致）。**(18,36) は w6g census の第9重複対**
  （監査表 work/check_lambda_duplicates.sh で確認、34 記録 λ・25 distinct・9 対）。
- **erratum（census note 第3弾）**: #34・#35・#36 の census note は "new distinct
  lam" 型の記載だが、監査表（権威）では (16,34), (17,35), (18,36) はともに
  完全一致重複対。w6g 監査状態: 34 記録 λ・**25 distinct**・9 重複対
  (6,14),(8,9),(10,31),(11,33),(12,32),(15,29),(16,34),(17,35),(18,36)。

### データ provenance と開示

- data/w6j-assigned-steps.json: 完走 e18 measure ckpt（neg(2992580,1533781)）
  の assigned 1050 [state, step] の正確な写し（一致検証済み）。
- data/w6j-S1..S6.txt: main ckpt backup 差分（rotation 喪失前に保存）。
- data/w6g-S32..S35.txt: 同上（#31 は保存前に rotation で喪失 — 開示）。
- data/{w6g,w6j}-pair-S7..S10.txt: pairs walker ckpt backup 差分。
- data/w6g-pool-assigned.txt: main walker e16 ckpt の assigned 2615 状態
  （cyclesDone=35 時点の in-flight snapshot・step なし・2026-12-11 18:2xZ に
  pin。歩行継続で増えるためこの snapshot を pin した時点で開示）。
- data/w6h-assigned-steps.json: 完走 e18 measure ckpt（pos(8875105,825266)）
  の assigned 73 [state, step] の正確な写し。
- data/w6k-assigned-steps.json: e19 ckpt（neg(17305348,12046613)）の
  assigned 630 [state, step] の正確な写し（cyclesDone=3 時点）。
- check.py/build.py は repo checkout なしのため慣例通り未実行（出版時に開示）。

### エピステミック状態（Amendment 1 追記分）

- 署名命題は共役定理から普遍に従う（証明は上記 3 行・全 witness で機械確認）。
- witness は存在証拠であり、非存在は非証明: (10,13) は UNDETERMINED のまま。
- **verdicts 不消費・WIN/LOSS は chain owner 専限・11×11 空盤は UNKNOWN のまま**。

### 再現（Amendment 1 分）

```sh
node scripts/sigma_stepsign.js    # exit 0, SIGMA_STEPSIGN_BAD=0
node scripts/sigma_w6g_intra.js    # exit 0
node scripts/sigma_w6g_pool.js     # exit 0, SIGMA_W6G_POOL_BAD=0
node scripts/sigma_w6h_w6k.js      # exit 0, SIGMA_W6HW6K_BAD=0
node scripts/sigma_pair_check.js   # exit 0, SIGMA_PAIR_BAD=0
```
