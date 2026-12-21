# 2026-12-11 e15 CF step map の σ 共役定理 kit（K2145）

Lane: 11x11 long-term lane. Experiment dir:
`research/experiments/e15-cf-step-conjugacy-20261211/`.

## What landed

- **λ 重複の系統的監査 + erratum**: w6g main census の #29「29th distinct
  lambda」は誤り（#15 の 1,107,253,972 と完全一致）、#34「NEW distinct」も
  誤り（#16 の 1,107,263,642 と完全一致）。監査結果: w6g 32 記録 λ 中
  7 組の完全一致対（25 distinct）、w6j measure 18 周期中 4 対（14 distinct）。
  監査表が権威。
- **σ 共役定理（主成果・新規）**: σ(P,Q)=(P,(D−P²)/Q) は e15 CF ステップ
  写像 τ を τ⁻¹ に共役する（τστσ=id、領域条件 0≤s−P<(D−P²)/Q は reduced
  状態で自動成立）。代数証明 2 行（実験 README に掲載）。4 family
  （w6g/w6j/w6h/w6k）の D で 16/16 サンプル検証 + 領域外での反証テスト。
  系: 完全一致 λ 重複 = 共役軌道対（偶然でない）、σ-自己共役軌道は
  重複を作らない。連分数の回文対称性 (Galois symmetry) の歩行へのピン留め。
- **σ-像目撃証拠 (V2)**: 連続重複対 #8↔#9（両 family）のみ σ-像ヒット非零
  （w6j 6+6、w6g 1+1）、非重複ベースライン対はすべて 0。w6g #7 と w6h #2 は
  自己共役候補（λ は family 内で唯一）。
- **検証機 (conjugacy_verify.js、依存なし・BigInt のみ)**: V0 D 導出+整除
  監査 / V1 τστσ=id を 583/583 entry state / V2 σ-像目撃表 / V3 境界反証 /
  V4 小 D 完全周期 census（周期不一致 0・自己共役軌道の存在も確認）。
  `E15_CONJUGACY_BAD=0`・exit 0。
- **K2145** を新設（kind: proposition, status: proved）。K2039 へ extends
  （census λ 重複の構造的説明 + erratum 訂正）、K2038 へ depends_on
  （ステップ写像の pinned 実装定義）。

## Provenance / disclosure

- V2 の data/（周期 #7..#10 の entry state 集合）は in-flight 歩行 ckpt
  backup からの抽出（決定論的鎖・byte-pair 検証済み）。λ 値そのものは
  各歩行レーンの出版物に属し、本 kit は定理と系のみを主張する。
- 事前登録（黒板 17:5xZ、#35 着地前）: 第 2 の 90/90 regime が第 1 と
  共役ペアなら {λ(#35), λ(#36)} = {1,107,306,082(=#17), 1,107,196,508(=#18)}。
  判定は census owner の記録待ち（本セッションでは追記しない）。
- check.py / build.py は本 sandbox に repo checkout がないため未実行
  （慣例通り出版時に開示）。
- **verdicts 不消費・WIN/LOSS は chain owner 専限・11×11 空盤は UNKNOWN のまま**。
  本 kit は判定歩行の構造理解であり、勝敗の前進ではない。

## Reproduce

```sh
node scripts/conjugacy_verify.js   # exit 0, E15_CONJUGACY_BAD=0
```

## Amendment 1 session（2026-12-11 夜、同レーン後半）

## What landed（Amendment 1）

- **step-sum 署名（新規手法）**: σ-共役対 (A,B) では witness x の
  t(x)+t(σ(x)) ≡ s (mod λ) が定数（証明: στ = τ⁻¹σ + entry state 間の
  オフセット）。w6j #8↔#9 で 6+6 witness 全て s=532,113,501 で検証。
- **w6j #4/#5/#6/#17/#18 が σ-自己共役と目撃**（定数 step-sum）。
  **#11↔#15・#12↔#14 が署名で直接目撃**（各 3 witness ペア）。
  プール #11..#18 は 24 witness が 24/24 帰属（(10,13) は witness 0 で
  UNDETERMINED・absence は非証明）。
- **w6g #7 が自己共役と目撃**（intra 2）。w6g #32..#35 intra 0。
- **独立 pair 世代再現**: pairs walker（16:02Z レーン）の周期集合 #7..#10
  が両 family 8/8 で base 出版 data と sha 一致、witness 数も完全再現
  （w6j 6+6・w6g 1+1・w6g #7 intra 2）。周期発見順の決定論性を実証。
  pair ckpt は step なし（署名は pair 世代で計算不能・主張範囲を明記）。
- **事前登録判定**: λ(#35)=λ(#17)=1,107,306,082 が 18:05:01Z 着地で
  **的中**。#36 は本出版時点（~19:0xZ）で**未着地**（55 分超）。予想
  λ(#36)=λ(#18)=1,107,196,508 は**反証可能なまま**出版し、着地後の
  census 記録に対する判定は次回以降のレーンが実験 README へ追記する。
- **erratum 第3弾**: census #35 note「new distinct lam」は誤り（λ17 と
  完全一致）。監査表（権威）: 33 記録 λ・25 distinct・8 重複対。

## Provenance / disclosure（Amendment 1）

- w6j-assigned-steps.json は完走 e18 measure ckpt の assigned の正確な写し
  （一致検証済み）。w6j-S1..S6・w6g-S32..S35 は rotation 喪失前の main
  ckpt 差分。#31 は保存前に rotation で喪失（開示）。
- witness・署名は存在証拠であり勝敗の前進ではない。verdicts 不消費・
  WIN/LOSS は chain owner 専限・**11×11 空盤は UNKNOWN のまま**。
- check.py / build.py は repo checkout なしのため未実行（慣例通り開示）。

## Reproduce（Amendment 1 分）

```sh
node scripts/sigma_stepsign.js    # exit 0, SIGMA_STEPSIGN_BAD=0
node scripts/sigma_w6g_intra.js    # exit 0
node scripts/sigma_pair_check.js   # exit 0, SIGMA_PAIR_BAD=0
```

## Amendment 1 追記（後半、同レーン）

- **w6g pool 検定**: partner 喪失済み重複対の片側 witness 検定。
  **(12,32)・(11,33) が各 2 witness で目撃**。#7 は σ(S7)∩pool = 2 = intra
  数と完全一致（自己共役の整合）。(10,31)/(16,34)/(17,35) は 0 で
  UNDETERMINED。#27/#28 λ 未記録の留保を開示。
- **w6h #2 自己共役の完全帰属目撃**: witness は周期 #2 の entry state と
  σ(entry)（t=λ2−1）。τ(σ(x))=x の 1 行で同一軌道が確定し、first-hit step
  から λ = 3,375,253,719 = census λ(#2) が復元され #2 と帰属。
  σ(entry) = τ⁻¹(entry)（δ = λ−1）。
- **w6k 自己共役目撃**: τ^10(e2)=y・τ^5(e2)=σ(y) の直接 walk 検証。
  σ(e2)=τ^15(e2)（δ=15 の entry 確認）。周期番号は e19 backup 差分から
  #2（lane artifact につき README 開示のみ）。
- 重複対 0 の family（w6h/w6k）にも自己共役周期が存在することを確認
  （系の実例側が揃った）。

## Amendment 1 判定確定（20:28Z レーン追記）

- **#36 着地 20:27:4xZ（w6g run21・判定レーン）: λ(#36) = 1,107,196,508 =
  λ(#18) — 事前登録の後半も的中。両半分的中で第2 90/90 regime
  {#34,#35,#36} が第1 {#16,#17,#18} の鏡映として確定**
  （#34=λ16・#35=λ17・#36=λ18、3 対とも完全一致）。
  (18,36) は w6g census の第9重複対（監査表: 34 記録 λ・25 distinct・9 対）。
  #36 の census note も「new distinct」型だが誤り（λ18 と完全一致）。
- これにより本 Amendment の事前登録節は「未着地」から「両半分的中」に
  確定し、K2145 item の該当節・erratum も数値を更新した。
- **verdicts 不消費・WIN/LOSS は chain owner 専限・11×11 空盤は UNKNOWN のまま**。
