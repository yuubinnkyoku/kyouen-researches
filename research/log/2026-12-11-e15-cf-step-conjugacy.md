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
