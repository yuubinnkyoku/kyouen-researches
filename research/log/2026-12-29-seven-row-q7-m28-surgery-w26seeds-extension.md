# 2026-12-29 seven-row q7 m28 surgery — m=26 seed 族拡張 (fast lane, 0530z instance)

完了ログ `research/log/2026-12-29-seven-row-q7-m28-surgery-completion.md`
の続き。kit (f2d23c4b) に part 2 として m=26 witness シード族の結果を
追加し、K3756 を拡張した (単一コミット)。

## 成果 (part 2)

1. **m=26 witness (7x26 rowY3, 41石, dual-verified) の 7x28 配置**:
   12配置 (4反射 x dx∈{0,1,2}) はすべて safe で未ブロックセル
   ちょうど2個 (ともに row 3)。3 orbit:
   {id@0,H@2,V@0,HV@2} / {id@1,H@1,V@1,HV@1} / {id@2,H@0,V@2,HV@0}。
2. **3代表の完全2手探索: すべて完全否定。**
   id@0: 905 safe first moves / 13,533 s2候補 / 73,416 exact 評価 /
   0 hits。id@1: 905 / 13,533 / 73,416 / 0。id@2: 905 / 13,533 /
   73,441 / 0。1手 repair (HIT1) は発生せず。
   key 集合の共通部分は 164/42/164 (of 905)、m=27 class A との
   共通部分は 143 で別探索。
3. **A/B 検証**: id@0 seed 905/905 PASS (fast decider vs from-scratch
   参照 vs pinned verifyConfig)。
4. **総計 (m=27 シード族 + m=26 シード族)**: 5 non-equivalent
   placements, 4,419 safe first moves, 68,052 s2候補,
   373,610 exact second-move 評価, 0 hits。
5. **K3756 拡張**: 主張4 (m=26 シード族) を追加、title/scope を
   両シード族に拡張。M_{7,7} ∈ [28,708] 不変。

## 非主張

- 編集距離バウンドのみ。7x28 の witness 不在は主張しない。
- jump pair 対象外。3手以上未実施。
- 11x11 UNKNOWN; verdicts 不消費; WIN/LOSS 判定は chain owner 専権。
