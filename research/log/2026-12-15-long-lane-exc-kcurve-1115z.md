# 2026-12-15 long lane 1115z: EXC-KCURVE (K2397)

## 実施内容

K2396（EXC-RULE・1035zセッション）の L4B「re-fit base
上では例外は常に悪化」は例外個数 K を制御しない
1 動作点（train正saving全件オーバーライド）の測定
だった。本セッションは K 掃引 CV と train 側だけの
nested K 選択（part M）でこの次元を埋め、
`research/experiments/n11-exc-kcurve-1115z-20261215/`
として出版した（K2397）。

- dev で K 掃引（dev7）→ 同一 modulus nested の退化
  発見（dev8: mod2 で inner fold が空train/空test になり
  K 不変・K*=0 はプロトコル artifact）→ modulus 2m・
  空 fold 除外に修正（dev8b）→ 全 grid 点の re-fit
  下界健全性を事前検証（dev9: bad=0）。
- kit: K2396 kit の parts A〜L verbatim + part M
  （census loop 再実行・route counts/tight/eb oracle を
  part J/part L に pin、K=0 と hindsight を同一 run の
  L4 fold costs に pin、全 grid 点 ≥ per-fold re-fit
  下界を機械検査）。3 回実行 byte-identical・
  stderr 空。EXCRULE_OK checks=15,336,140（A〜L・
  K2396 kit と同一）+ EXCKCURVE_OK checks=15,428,169
  failures=0。run log sha256 bea10a58…（3 本同一）・
  JSON 1,079,615B sha256 fa4fc5c6…（per-run snapshot
  3 本同一）・stderr 空・~7.5 min/run。

## 主結果（全て合成 census 上の証明会計・11×11 空盤は UNKNOWN）

1. **K2396 L4B は db 族では反証**: re-fit db 曲線は
   両 split で中間最小値（mod5 K=64 で 1,533,160・
   base 1,556,224 比 −23,064）。nested（train側だけ
   で K を inner CV modulus 2m で選択）は mod5
   **1,533,190**・mod2 **1,541,720** で、両 split とも
   最良既知同-split表（dbg re-fit base 1,542,444/
   1,549,476）を下回る（−9,254/−7,756）。
   **db re-fit + 個数制限例外が新最良 deployable 表族**
   （coordinator 方針を更新）。
2. **dbg 族では L4B が全 K で確定**: re-fit dbg は
   global 曲線単調・nested も悪化（+94/+295）。
   per-fold oracle の微小な谷（−453）は train 側
   選択で捕捉不能。
3. fb base は nested で大幅改善（mod5 fb/db −97,743）
   するが re-fit base 未達。

## 障害・教訓

- サンドボックス環境がセッション中にリセットされ
  `/home/user/work` 全消失（実行中の 3-run driver も
  停止）。出版済み GitHub kit（sha256 照合）から
  exc_rule.py を再取得し再組み立てで復旧。以後の
  教訓: (a) 長時間実行は setsid デタッチで bash call
  をまたがせられる（プロセスグループ kill を回避）、
  (b) 環境リセットを前提に、作業状態は repo/knowledge
  側に早めに反映する。
- 同一 modulus nested CV の退化（空 fold）は測定前に
  自分で発見・修正できた好例。プロトコルの artifact を
  結論として採らないための事前検証の価値。

## 次課題

- (a) db re-fit + nested K 表の実証機実装・実測
  （mount 必要）。
- (b) K2396(a)/(b)・b31 pin-horizon orphan-reclaim は
  mount 必要のまま持ち越し。
- (c) fb base の nested 改善と re-fit base 差の逆転
  条件解析（低優先・mount 不要）。
