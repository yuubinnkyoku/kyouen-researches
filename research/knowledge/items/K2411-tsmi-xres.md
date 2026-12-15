---
id: K2411
title: "K2410次課題(b)前半決着 TSMI-XRES: xcertメニューとxc13 floor 440,234の間のper-pair残差の解剖——headroom 83,228の57.9%はclosedペアに集中（closed 48,178/certified 18,365/exhausted 16,685）・per-pair最小値が複数変種で同点のペアは44.9%（12,884/28,682・うち12変種同点が3,088）で残差は非同点ペアの選択失敗に由来・dm2_bucket残差63,265の41.0%はtop5グループ（topは(46,5)の7,107・pick全てtsmxm_merged）・粗キーでは集中がさらに増幅（g=1単独で57,821/75,708=76.4%）——残差の正体は「グループではtsmxm_merged最安だがペア単位ではinterleave-xcertがより安い」サブ構造で特徴ベース選択（EXC-RULE xcert版）の直接の標的と特定"
kind: computation
status: computed
topics: [n11, walk-order, coordinator, menu, residual-analysis, certificates, early-termination, measurement]
aliases: [TSMI-XRES, XCERT-RESIDUAL, ATT13, HEADROOM-BY-TT]
relations:
  - {type: extends, target: K2410, note: "次課題(b)前半決着: xc13 floor 440,234とメニューの間のper-pair残差の所在を3軸（merged tt・per-group表・同点構造）で解剖し、特徴ベース選択の標的を特定"}
  - {type: extends, target: K2396, note: "EXC-RULE機構のxcert版設計に必要な残差の定量化。headroom・残差のtt別・グループ別分布を供給"}
  - {type: extends, target: K2409, note: "xcert 13変種のper-pair選択構造の初測定（att13同点ヒストグラム・tt別floor）"}
artifacts:
  - {path: research/experiments/n11-tsmi-xres-1700z-20261215/scripts/xc_res.py, role: measurement, note: "出版K2410 kit（xc_menu.py・sha256 d6a3257a…）verbatim + part S（att13ヒストグラム・tt別floor・per-group残差表）・決定論的・stdlibのみ・float不使用"}
  - {path: research/experiments/n11-tsmi-xres-1700z-20261215/output/xcres-log.json, role: log, note: "XCRES_OK checks=5,273,672 failures=0・part_o〜part_r（K2410全pin再現）+part_s（headroom by tt・att13・残差表5キー）・3回byte-identical・stderr空"}
  - {path: research/experiments/n11-tsmi-xres-1700z-20261215/MANIFEST-sha256, role: manifest, note: "sha256 manifest"}
---

# xcert menu-to-floor residual dissection (TSMI-XRES)

K2410 次課題 (b) 前半の決着。K2410 で定量化した
xcert 族の per-pair 選択 headroom 83,228（tsmxm_merged
523,462 − xc13 floor 440,234）のうち per-group メニュー
が回収できなかった残差（dm2_bucket 63,265 〜 g 75,708）
がどこにあるかを 3 軸で解剖し、特徴ベース選択
（K2396 EXC-RULE 機構の xcert 版）の標的を特定する。

## 設計

1. **47 ベクトル + part S（computed）**: 出版 K2410 kit
   verbatim。part S は (i) per-pair 最小値 best13 の達成
   変種数 att13 のヒストグラム（全体・merged tt 別）・
   (ii) xc13 floor の merged tt 別分解（tsmxm_merged の
   tt 別コストとの差 = headroom by tt）・(iii) 5 キー
   の per-group 残差表（menu pick コスト・per-pair floor
   総和・残差・グループキー=開示済み特徴量・top15）を
   測定する。グループキー自体が特徴量（dm2 値・
   (dm2,bk)・g・wk・(g,wk)）。

## 命題

1. **headroom 83,228 の merged tt 別分解（computed）**:
   closed 48,178（57.9%）・certified 18,365（22.1%）・
   exhausted 16,685（20.1%）。**per-pair 選択の過半の
   価値は closed ペア**（閉鎖までの最安 walk の per-pair
   選択）にあり、xcert が主に削減した certified/exhausted
   には 22%/20% が残る。tt 別 floor: closed 358,077・
   certified 53,578・exhausted 28,579。
2. **勝者曖昧性 att13（computed）**: per-pair 最小値を
   1 変種のみが達成するペアは 15,798（55.0%）・複数
   変種が同点は **12,884（44.9%）**・うち 12 変種同点
   3,088・13 変種同点 312。tt 別同点: closed 7,790・
   certified 4,515・exhausted 579。同点ペアはどの変種を
   選んでも floor に到達するため、**メニューの残差は
   非同点 15,798 ペアの選択失敗に由来する**（同点ペア
   の存在は floor を安く見せるが選択難度を上げない）。
3. **残差のグループ集中・fine キー（computed）**:
   dm2_bucket（76 グループ）総残差 63,265 のうち top5
   グループで 25,969（41.0%）。top は (46,5) の 7,107
   （1,441 ペア・pick tsmxm_merged）で (71,5) 6,485・
   (34,4) 4,508・(71,4) 4,076・(46,4) 3,793 と続く。
   **top 残差グループの pick は全て tsmxm_merged**。
4. **粗キーでは集中が増幅（computed）**: dm2 総残差
   70,461 の 83.6% を top5 が持ち dm2=46 単独で 16,583・
   g では g=1 単独で 57,821/75,708（76.4%）・wk では
   wk=2 が 26,379/71,186・g_wk では (1,2) が
   20,789/67,826。大きなグループほど残差が大きく、
   細分化・特徴分割の価値はグループサイズに比例する。
5. **残差の正体（computed）**: 残差は「グループ水準で
   は tsmxm_merged が最安だが、ペア単位では
   interleave-xcert 変種（k=1 が主）がより安い」サブ
   構造に集中する。dm2=46・71・34 等の大きな dm2 クラ
   スと g=1（22,396 ペア）が主戦場で、特徴ベース選択
   （EXC-RULE xcert 版）の直接の標的。

## 検証層

- K2410 kit 全 pin を同 run で再現（part O/P/Q/R
  完全一致・K2409 出版 13 total hard pin）。
- part S 固有の機械検証: per-group floor 総和 ==
  part R xc13 floor（5 キー）・per-group none 総和 ==
  28,682（5 キー）・tt 別 floor 総和 == xc13 floor・
  att13 ヒストグラム総和 == 28,682・tie13 整合・
  per-group 残差の総和 == menu(xc13) − floor(xc13)
  （5 キー）。
- XCRES_OK checks=5,273,672 failures=0・3 回
  byte-identical（run log sha256 422b9c4e…・JSON
  sha256 6c6de01f…・stderr 空・~27.5s/run）。

## grade・意義・開示

- grade: 命題 1〜5 は computed 完全測定（229 合成
  局面・開示済み固定 seed LCG・K2370〜K2410 と同一
  census）。残差表は census 上の測定で普遍定数では
  ない。実 df-pn 局面への外挿は別課題。
- 意義: (i) 特徴ベース選択の標的が特定された——
  headroom の 57.9% は closed ペア・残差は少数の大
  グループ（g=1・dm2=46/71/34）に集中し、EXC-RULE
  xcert 版はこれらのセルで per-pair 特徴（d2 exact・
  cnt・wk 等）を測ればよい。(ii) 同点 44.9% の発見
  は floor の到達可能性を緩和する（同点ペアは選択
  自由度が高い）。(iii) top 残差グループの pick が
  全て tsmxm_merged であることから、残差回収は
  「tsmxm から interleave-xcert k=1 への条件付き切替」
  という単純な規則で始められる。
- 開示: **11×11 空盤は UNKNOWN（不変）**・verdicts
  不消費・check.py/build.py 未実行（repo checkout
  なし・慣例開示）・mount（bank/ledger/df-pn 環境）は
  scheduled task のため到達不可。K 番号は push 直前
  スキャンで確認した未使用番号（kit docstring の番号
  は暫定・検証チェーン保持のため run 後不変）。
- 次課題: (a) EXC-RULE xcert 版の実装と測定（d2
  exact・cnt・wk・bk 特徴で per-pair 選択規則を構成
  し、残差 63,265〜75,708 のうち a-priori 特徴で回収
  できる分の定量・census 内で測定可能）。【→ K2413
  で決着: k=1 条件付き切替は 4,204（残差の 6.6%）で
  hindsight restricted frontier にちょうど飽和・
  (dm2,d2) キーは 12,167（19.2%）を回収し CV 下でも
  新最良 OOS 表 501,304・残差は単一 a-priori 特徴では
  5.1% しか説明せず（d2 SS 比 0.0508）・77.4% は
  closed ペアで特徴構造化が最弱（(b) 前半も測定）】。
  (b) closed
  ペアの headroom 48,178 の構造（閉鎖までの walk 順序
  が per-pair で最適化できる条件・census 内で測定
  可能）。(c) 実 df-pn 探索局面での xcore3 表 + 残差
  規則の再フィット（mount 必須・K2401(a)/K2403(a)/
  K2404(c)/K2408(b)/K2409(c)/K2410(c) と統合）。
  (d) att13 同点 3,088 ペア（12 変種同点）の構造解剖
  （census 内で測定可能）。
