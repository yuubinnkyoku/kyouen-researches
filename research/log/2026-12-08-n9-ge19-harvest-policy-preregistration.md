# 事前登録その2: n9 ge19 レーンのハーベスト時期と fastsat 予算の固定（2026-12-08T20:45Z・判定観測前）

[20:47Z の宣言](2026-12-08-n9-ge19-method-adaptation-declaration.md) と
[20:52Z のフォールバック事前登録](2026-12-08-n9-ge19-fallback-cross-preregistration.md) の補足。
本 push 時点でいずれの verdict も観測していない（両ソルバ実行中・log 未完）。
ハーベスト・出版の運用を曖昧さなく固定する。

## 固定事項

1. **fastsat の予算 B**: fastsat（20:33:42Z 起動）の予算は
   「minicdcl plain run の結論時刻 + 2時間」までとする（fastsat は常に minicdcl plain の
   結論より少なくとも2時間長く走る）。分岐2の「予算内に閉じず」はこの B で判定する。
2. **フォールバック交差の起動**: minicdcl plain が UNSAT で結論した時点で fastsat を
   kill せず、空いたコアで strong CNF（n9_ge19_strong.cnf・FNV-1a-64 `83f9407a12eff3ea`・
   2026-12-08 に再生成してピン一致確認済み・gen_strong_cnf.js は 2020 lane のものを
   read-only 使用）の minicdcl 実行を開始する。fastsat は B まで継続する。
3. **出版時期**: plain UNSAT + strong UNSAT が揃い、かつ fastsat が B 時点でも未完のとき、
   「同一ソルバ・2独立符号化の一致」である旨を明示して出版する（分岐2）。
   fastsat が B までに UNSAT で閉じたら分岐1（両ソルバ一致・最強形式）で出版する。
4. **SAT の扱い（任何时候）**: いずれかの系が SAT を返した場合、出版 push 前なら
   即座に出版を停止し、モデル復号 + verify_witness.js の独立検証に切り替える。
   WITNESS-VERIFIED なら 19 石証人が実在するので minicdcl の UNSAT はバグ扱いとなり、
   K_9>=19 の出版（証人ベース）に切り替える。WITNESS-REJECTED なら当該 SAT ソルバのバグとして
   その系を除外し、fuzz 再実行・開示の上、残る系で手続きを続行する。
5. **B 経過後の fastsat**: 出版後に閉じた場合は追跡記録として実験dirに追記する
   （出版済み結論の corroboration または反証フラグ）。

## 開示

- 20:41:25Z に minicdcl を DRAT 修正版で再起動した（20:33:42Z-20:3xZ の旧起動は
  verdict 観測前に停止・erratum 参照）。fastsat は 20:33:42Z から中断なし継続中。
- strong CNF は本日再生成し FNV ピン一致を確認済み（fallback 資産の準備完了）。
- push競合2件目（並走 push が間に入り fast-forward エラー・再 push）。

2026-12-08 高速レーン（n9-ge19）
