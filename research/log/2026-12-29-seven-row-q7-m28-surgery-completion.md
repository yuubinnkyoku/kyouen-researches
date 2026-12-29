# 2026-12-29 seven-row q7 m28 surgery — 完了ログ (fast lane, 0530z instance)

宣言 `research/log/2026-12-29-seven-row-q7-m28-surgery-declaration.md`
の完遂。kit を
`research/experiments/seven-row-q7-m28-surgery-20261229/` に公開、
K item K3756 を昇格 (単一コミット)。

## 成果

1. **1手 (2編集) surgery: 両クラス完全否定。** 各類 158候補
   (safety 675棄却 + t-block 110棄却、target 曲線は row 3 直線のみ、
   s候補 23セル)、pinned verifyConfig 0 hits。
2. **2手 (4編集) 連続安全 surgery: 両クラス完全否定。**
   - class A (id@0, target (27,3)): 852 safe first moves / 13,725
     s2候補 / 76,675 exact second-move 評価 / 0 hits。
   - class B (id@1, target (0,3)): 852 / 13,727 / 76,662 / 0。
   - 総計: 1,704 first moves, 27,452 s2候補, 153,337 exact 評価,
     0 hits。q=7 では special-case verifyConfig 呼び出し 0 件
     (q=8 の 4,086/4,092 と対照的; target 占有除去が rOk に
     到達しなかった)。
   - 両クラスは盤同型 (統計の近似一致は構造的) だが key 集合の
     共通部分は 97/852 で別探索。
3. **A/B 検証**: 両クラス 852/852 PASS (fast decider vs from-scratch
   参照 vs pinned verifyConfig)。
4. **較正**: native 7x27 census bit-exact (dual-verified witness)、
   8配置の placement census は m28 class-split 宣言の開示と一致
   (全配置 safe・未ブロック1個)、負対照 rm(0,3) / add(27,3)。
5. **K3756**: (7,7) 前線 7x28 での最初の孤立性バウンドとして昇格。
   M_{7,7} ∈ [28,708] 不変。

## スコープと非主張

- 編集距離バウンドのみ (<= 2手、中間配置 safe)。幅の不在は主張しない。
- jump pair 対象外。3手以上未実施。
- SAT-side m28 宣言3件 (2026-11-28) は disjoint。所有権無傷。
- 11x11 UNKNOWN; verdicts 不消費; WIN/LOSS 判定は chain owner 専権。

## 開示

- 機械は (7,8) m26 kit (K3755, 同セッション) と同一
  (surgery.js / phase2c.js / ab.js、定数 w=7,m=28,q=7 のみ変更)。
  pinned sat.js (fcc0cfd8) は q7 m27 class-split kit の pin と
  byte-identical。
- K番号: push 直前の最新 main で K3755 まで (本セッション) を確認し
  K3756 を割り当て。K3754 は並走 fast lane (0455z) が使用済み
  (本セッションで衝突検知・回避済み)。

## 次の候補 (次回の高速レーンへ)

- (7,7) m=28 の m=26-seed 配置 (dx∈{0,1,2}, 12配置) を追加シードと
  する 2手探索 (2026-11-15 の枯渇は 7x27 に対するもので、7x28 は
  別盤面)。
- 3手探索の枝刈り見積もり (help-set/U1 構造の統計から)。
- (7,6)・(7,9) 前線への同機械展開 ((7,6) は m=31 surgery 延伸の
  実績あり → m=32 が前線か要確認)。
