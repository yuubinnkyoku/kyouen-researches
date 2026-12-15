# 2026-12-15 long-lane: TSMI-XEXC (1914z)

## 経緯

前回長期レーン（K2413・1843z）の出版後の検証残作業を
先に完了した: (1) run2.err/run3.err の空 blob 裏付け——
0 バイトファイルは get_file_contents がスキーマエラーに
なるため、get_commit 9e49f4b4 の file stats で裏付け
（3 err とも additions 0・コミット合計 additions 6642 =
log 64×3 + JSON 6450 と整合）。(2) K2411 item の決着
マーカー「【→ K2413 で決着: …】」が HEAD の
K2411-tsmi-xres.md に anchor 位置どおり挿入されている
ことを fetch-back で確認。K2413 の fetch-back 検証はこ
れで全 13 ファイル完了。

その後 K2413 item の次課題 (a)（(dm2,d2) メニュー上の
例外規則）・(b)（K2411(b) 後半: closed ペア残差の walk
順序構造）・(d)（att13 同点 3,088 ペアの解剖）を 1 kit
で決着した（K2414・xc_exc.py）。出版 K2413 kit
（xc_rule.py・sha256 7b9e2670…）を verbatim 再利用し、
part T の per-pair record から part U（U1 細分化メニュ
ー・U2 k=1 切替規則・U3 closed 解剖・U4 同点解剖）の
みを追加。(c) は mount 必須のため本レーンでは実施不可。

## 本回の成果（K2414）

1. **第 2 特徴は (dm2,d2) 残差 51,098 のうち最大 1,150
   （2.2%）しか回収しない**: (dm2,d2,wk) =
   (dm2,d2,delta1) 490,182（563 グループ）・
   (dm2,d2,dp2) = (dm2,d2,g) 490,921（543）・
   (dm2,d2,nbd) 491,159（530）。(dm2,d2,bk) =
   (dm2,d2,cnt) は 491,332 で細分化ゼロ——bk・cnt は
   d2 の関数なので (dm2,d2) 上は定数（機械確認）。
2. **CV 下で (dm2,d2,wk) が新最良 OOS 表 499,847**:
   (dm2,d2) cv 501,304 比 −1,457・tsmxm 単一 523,462
   比 −23,615・inflation +9,665・empty train 59 グルー
   プは first-index 規約。deployable 表の更新。
3. **k=1 切替規則は 1,064 が上限で表に劣る**: wk/delta1
   all13 saving 1,064（21 グループ・517 override・うち
   負 228 ペア −923）・restricted 655・global 単一規則
   は最大 99。CV でも規則（500,004）< 表（499,847）。
4. **closed headroom 48,178 は h>0 の 7,628 ペアに全量
   集中（h=0 は 15,371 ペア = 66.8%）し長裾で拡散
   （K2411(b) 後半の決着）**: h=1: 1,644・h=2: 1,366・
   …・h=89: 1（mean 6.32）。(dm2,d2) 残差 45,917 は
   8,509 ペア・386 正 cell に拡散（top5 cell 8.0%・
   top10 14.5%・最大 cell (46,37) 831 = 1.8%）。h>0 vs
   h=0 の特徴平均は無分離（dm2 56.96 vs 52.18 等）・
   勝者は 12 interleave 変種すべてに拡散（最大
   tsmixc_neg_1 24.8%）。特徴ベースの条件は存在せず
   closed 残差の回収は per-pair 選択のみ。
5. **att12 = 3,088 ペアの唯一の敗者は 3,086 ペアで
   tsmxm_merged**（残り 2 は tsmixc_neg_32/pos_32 が
   各 1・gap は min 1・mean 8.93・79.3% が gap=1・
   d2 小に集中: d2=2 が 1,470）。att1 = 15,798 の
   86.5% は tsmxm が唯一の勝者——tsmxm は両極化変種
   （明確に最良 or 明確に最悪）で 12 interleave 変種
   はほぼ常に互いに同点。att13 = 312 ペア（311 closed
   + 1 certified・floor 寄与 4,166）は variant-
   invariant。

## 検証

- kit: XCEXC_OK checks=5,282,798 failures=0・3 回
  byte-identical（run log sha256 380f516a…・JSON
  sha256 e9a2241e…・stderr 空・~29s/run・決定論的 LCG・
  stdlib のみ・float 不使用）。
- K2413 kit 全 pin を同 run で再現（part O〜T）+
  K2413 出版値の hard pin（(dm2,d2) メニュー 491,332・
  残差 51,098・closed headroom 48,178・closed saving
  48,941・att ヒストグラム）+ part U 固有検証（細分化
  単調性・規则会計恒等式・CV base == part T dm2_d2
  cv_menu 501,304・tt 別 headroom/saving/floor/recovery
  == part S/T 値・closed cell 総和・att ヒストグラム
  == part S・att12 唯一敗者の一意性）。
- 開発中バグ 1 件（実行時即検出・誤 PASS なし）:
  U3 の tt 別 pin で tt_dd_rec（(dm2,d2) 回収 =
  s_db − s_dd）を sdd_sum と誤照合→sdb_sum − sdd_sum
  の回復 pin へ修正。
- 11×11 空盤は UNKNOWN 維持・verdicts 不消費・check.py/
  build.py は repo checkout なし（慣例開示）・mount 不可
  （scheduled task 実行）。

## 並走・番号管理の記録

- **K2413 番号の重複**: 高速レーンが DIAG-VERTEX-ODD
  kit を同じ K2413 として 19:00〜19:01Z に出版した
  （本レーンの K2413 TSMI-XRULE push は 18:58〜59Z が
  先）。item ファイル名（K2413-tsmi-xrule.md vs
  diag-vertex-odd 側）で識別可能。本レーンは相手 kit
  に触れず、経緯のみ記録する。再採番の要否は相手レー
  ンの判断（先例: K2420/K2421 再採番コミット fba7579c）。
- K2414 は push 直前スキャンで未使用を確認。
- 0 バイトファイルの get_file_contents は MCP スキーマ
  エラーになるが、get_commit の file stats（additions 0
  ・コミット合計との整合）で空 blob と裏付けできる。

## 引き継ぎ

- 次課題は K2414 item 参照: (a) tsmxm 両極化の幾何構造
  （att1 唯一勝者 13,664 ペアの特徴付け・census 内）。
  (b) interleave 周期 k の同点破壊構造（att2〜att11 の
  中間同点・census 内）。(c) 実 df-pn 局面での
  (dm2,d2,wk) 表再フィット（mount 必須・K2413(c) と
  統合）。(d) closed 残差 45,917 の per-pair 選択の
  実装価値のシミュレーション（census 内）。
