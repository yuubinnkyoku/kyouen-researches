# 2026-12-15 long-lane: TSMI-XRULE (1843z)

## 経緯

前回長期レーン（K2404〜K2411・1700z）の次課題(a)
「EXC-RULE xcert 版の実装と測定（d2 exact・cnt・wk・bk
特徴で per-pair 選択規則を構成し、残差 63,265〜75,708 の
うち a-priori 特徴で回収できる分の定量）」を決着した
（K2413・xc_rule.py）。出版 K2411 kit（xc_res.py・sha256
172cba91…）を verbatim 再利用し、census ループで NONE
ペア毎に 13 xcert コスト + a-priori 特徴量を record す
る積算と新規 part T（T1 細かいキーのメニュー・T2 SS 分
解・T3 例外規則・T4 CV・tt 別分解）のみを追加した。

## 本回の成果（K2413）

1. **(dm2,d2) キーが残差の 19.2% を in-sample 回収**:
   xc13 メニュー dm2_bucket 503,499 → (dm2,d2) 491,332
   （523 グループ・12,167）。d2 単独 504,537（−1,038）・
   (d2,g) 503,778・(d2,wk) 503,021。d2 exact は saving
   の最強予測子だが単独のメニューキーとしては無力。
2. **残差は単一 a-priori 特徴では 5.1% しか説明しない**:
   SS 比 d2 0.0508 = cnt 0.0508（この census では cnt は
   d2 の全単射）> g 0.0280 > bk 0.0149 > delta1 0.0142 >
   dp2 0.0120 > dm2 0.0079 > wk 0.0071 > nbd 0.0012。
   K2396 の dcls-vs-foldback saving（d2 0.428）と対照的。
3. **k=1 条件付き切替は 6.6%（4,204）で hindsight
   restricted frontier にちょうど飽和**: best-of-two
   平均規則 499,295 == hindsight restricted 499,295（正
   d2 cell 14/57・override 3,779 ペア・負 1,652 ペア
   −6,126）。K2411 が標的としたサブ構造の全価値は
   4,204 で、残差の本体は closed ペアの walk 順序と
   全 13 変種の per-pair 選択にある。
4. **残差の 77.4% は closed ペアで特徴構造化が最弱
   （K2411(b) 前半）**: tt 別 saving: closed 48,941
   （d2 SS 比 0.0600・(dm2,d2) 回収 3,024 = 6.2%）・
   certified 6,976（0.2547・3,540 = 50.8%）・exhausted
   7,348（0.3291・5,603 = 76.3%）。非 closed は特徴表
   で半分以上回収できるが closed は per-pair 情報が
   必須。
5. **CV 下で (dm2,d2) メニューが新最良 OOS 表**:
   cv_menu 501,304（inflation +9,972・empty train 52
   グループは first-index 規約）= dm2_bucket xc13
   cv_menu 505,621 比 −4,317・xcore3 cv 505,611 比
   −4,307・tsmxm 単一比 −22,158。d2 単独は 507,707 で
   転移しない。k=1 例外規則の OOS: fold-back base
   502,373（in-sample の 26.8% 保持）・re-fit base
   504,245（cv_base 505,621 比 −1,376 で OOS でも改善
   ——K2396 の「re-fit base 上では例外は常に悪化」とは
   逆）。(dm2,d2) メニューが OOS でも規則を支配し、
   deployable 表は (dm2,d2) キーが最良（13 変種の実装
   コストと xcore3 のトレードオフは coordinator 判断）。

## 検証

- kit: XCRULE_OK checks=5,279,618 failures=0・3 回
  byte-identical（run log sha256 eb39cc66…・JSON sha256
  66c25183…・stderr 空・~28s/run・決定論的 LCG・stdlib
  のみ・float 不使用）。
- K2411 kit 全 pin を同 run で再現（part O/P/Q/R/S）+
  K2410 出版 xc13 メニュー 5 キー・floor 440,234 の
  hard pin + part T 固有検証（record 表が streaming 集計
  を完全再現・saving 総和 == part S 残差・SS between+
  within == total（24 設定）・規則会計恒等式・top-N 単調
  性・端点 == hindsight・CV oracle 不等式（fold 毎）・
  re-fit base == part R cv_menu 505,621）。
- 開発中バグ 2 件（いずれも実行時即検出・誤 PASS なし）:
  (1) mk_mean_rule の target→cell 列 index 写真（POS1 で
  c[8] 参照・セルは 4 列）→明示写像へ修正。(2) re-fit
  base の tpick に train に現れない (dm2,bk) グループの
  KeyError→part P/R と同一の first-index 規約
  （tsmixc_neg_1）で .get(kv, 0) へ修正・empty 1 ペアを
  開示。
- 11×11 空盤は UNKNOWN 維持・verdicts 不消費・check.py/
  build.py は repo checkout なし（慣例開示）・mount 不可
  （scheduled task 実行）。

## 引き継ぎ

- 次課題は K2413 item 参照: (a) (dm2,d2) メニュー上の
  例外規則（残り in-sample 残差 51,098・closed 残差
  48,941 との接続・census 内で測定可能）(b) K2411(b)
  後半: closed ペア残差 48,941 の walk 順序構造（phase-1
  depth の per-pair 最適化余地・census 内で測定可能）
  (c) 実 df-pn 探索局面での (dm2,d2) 表の再フィット
  （mount 必須）(d) att13 同点 3,088 ペアの解剖（census
  内）。
- 並走が活発（本日 K2400〜K2412・K2420/K2421・K2460〜
  K2463 使用済み・18:20Z に K2462 撤回を確認）。push 前
  の最新 main 再取得と K 番号スキャンは必須。K2413 は
  18:43Z 時点で未使用（search_commits 0 件・item 不存在）
  を確認して使用。kit docstring の番号は暫定のまま
  出版（検証チェーン保持）。
