---
id: K2413
title: "K2411次課題(a)決着 TSMI-XRULE: EXC-RULE xcert版の実装と測定——残差63,265は単一a-priori特徴では5.1%しか説明しない（d2 exact SS比0.0508・cntはこのcensusではd2と同一分割）・k=1条件付き切替（best-of-two平均規則）は6.6%（4,204）でhindsight restricted frontierにちょうど飽和・(dm2,d2)キーは19.2%（12,167）を回収しCV下でも新最良OOS表501,304（dm2_bucket xc13 cv_menu 505,621比−4,317・xcore3比−4,307）・残差の77.4%はclosedペアで特徴構造化が最弱（d2 SS比0.0600・(dm2,d2)回収6.2%）・非closedはd2 SS比0.25〜0.33で50.8〜76.3%回収"
kind: computation
status: computed
topics: [n11, walk-order, coordinator, menu, residual-analysis, exception-rules, cross-validation, certificates, measurement]
aliases: [TSMI-XRULE, EXC-RULE-XCERT, FINER-KEY-MENU, CLOSED-RESIDUAL]
relations:
  - {type: extends, target: K2411, note: "次課題(a)決着: EXC-RULE xcert版の実装と測定。残差の特徴分解・例外規則・細かいキーのメニューとCVを定量"}
  - {type: extends, target: K2396, note: "EXC-RULE機構のxcert版。K2396のdcls-vs-foldback saving（d2 SS比0.428）と対照的に、メニュー→floor残差のsavingはどの単一特徴でも5.1%以下"}
  - {type: extends, target: K2410, note: "xc13メニューの第6キー(dm2,d2)を追加測定。CV下で新最良OOS表（501,304）を確立"}
artifacts:
  - {path: research/experiments/n11-tsmi-xrule-1843z-20261215/scripts/xc_rule.py, role: measurement, note: "出版K2411 kit（xc_res.py・sha256 172cba91…）verbatim + per-pair record + part T（T1細かいキーメニュー・T2 SS分解・T3例外規則・T4 CV・tt別分解）・決定論的・stdlibのみ・float不使用"}
  - {path: research/experiments/n11-tsmi-xrule-1843z-20261215/output/xcrule-log.json, role: log, note: "XCRULE_OK checks=5,279,618 failures=0・part_o〜part_s（K2411全pin再現）+part_t・3回byte-identical・stderr空"}
  - {path: research/experiments/n11-tsmi-xrule-1843z-20261215/MANIFEST-sha256, role: manifest, note: "sha256 manifest"}
---

# EXC-RULE xcert edition (TSMI-XRULE)

K2411 次課題 (a) の決着。出版 K2411 kit（xc_res.py）を
verbatim 再利用し、NONE ペア 28,682 個それぞれの 13 xcert
変種コストと a-priori 特徴量（dm2・d2 exact・g・wk・bk・
binder 数・dp2・delta1・fold・merged tt）を record して
part T を組んだ。

## 設計

1. **T1**: 細かい a-priori キー（d2・(d2,wk)・(dm2,d2)・
   (d2,g)）での xc13 per-group メニュー。細分化単調性
   （(dm2,d2)⊆(dm2,bk)・(d2,wk)⊆(wk)・(d2,g)⊆(g)）を
   機械検証。K2410 出版 xc13 メニュー 5 キーと floor
   440,234 を hard pin。
2. **T2**: per-pair saving s(p) = dm2_bucket pick コスト
   − best13（総和 = 出版残差 63,265・pin）の between/
   total SS 分解（厳密 Fraction）を 9 特徴（d2・cnt・
   wk・bk・g・dm2・nbd・dp2・delta1）で、強い層の表と
   merged tt 別分解（K2411 次課題 (b) 前半）を含む。
3. **T3**: dm2_bucket base の例外規則（override 先を
   tsmixc_neg_1/tsmixc_pos_1 に限定）: per-d2-cell 平均
   saving 規則・best-of-two・hindsight restricted
   frontier・top-N カーブ。
4. **T4**: 位置分割 5-fold CV（fold = position index % 5・
   part P と同一 a-priori 分割）: 新キーメニューの汎化と
   規則の fold-back / re-fit base での OOS 挙動。

## 命題

1. **(dm2,d2) キーが残差の 19.2% を in-sample 回収
   （computed）**: xc13 メニュー dm2_bucket 503,499 →
   (dm2,d2) 491,332（523 グループ・12,167）。d2 単独は
   504,537（−1,038）・(d2,g) 503,778・(d2,wk) 503,021。
   d2 exact は saving の最強予測子だが単独キーでは無力
   （dm2 との交互が本質）。
2. **残差は単一 a-priori 特徴で 5.1% しか説明できない
   （computed）**: SS 比 d2 0.0508 = cnt 0.0508（この
   census では 57 d2 クラスの census count が全て異なり
   cnt は d2 の全単射）> g 0.0280 > bk 0.0149 > delta1
   0.0142 > dp2 0.0120 > dm2 0.0079 > wk 0.0071 > nbd
   0.0012。K2396 の dcls-vs-foldback saving では d2 が
   0.428 を説明したのと対照的で、メニュー→floor 残差は
   per-pair 情報が本質的に必要。
3. **k=1 条件付き切替の価値は 4,204（残差の 6.6%）で
   hindsight restricted frontier にちょうど飽和
   （computed）**: best-of-two 平均規則 499,295（正 d2
   cell 14/57・override 3,779 ペア・うち負 1,652 ペア
   −6,126）== hindsight restricted 499,295。K2411 が標的
   とした「tsmxm → interleave-xcert k=1」サブ構造の
   全価値はこれで、残差の本体（closed ペアの walk 順序・
   全 13 変種の per-pair 選択）には届かない。
4. **残差の 77.4% は closed ペアで、特徴構造化が最弱
   （computed・K2411 (b) 前半）**: tt 別 saving: closed
   48,941（n=22,999）・certified 6,976（n=4,944）・
   exhausted 7,348（n=739）。closed は d2 SS 比 0.0600・
   (dm2,d2) 回収 3,024（6.2%）。certified は d2 SS 比
   0.2547・回収 3,540（50.8%）・exhausted は 0.3291・
   5,603（76.3%）。非 closed 残差は特徴表で半分以上回収
   できるが、closed 残差は per-pair 情報が必須。
5. **CV 下で (dm2,d2) メニューが新最良 OOS 表
   （computed）**: cv_menu 501,304（in-sample 491,332・
   inflation +9,972・empty train 52 グループは
   first-index 規約・開示）= dm2_bucket xc13 cv_menu
   505,621 比 −4,317・xcore3 cv 505,611 比 −4,307・
   tsmxm 単一 523,462 比 −22,158。d2 単独キーは
   507,707 で OOS では dm2_bucket を下回らない。
6. **k=1 例外規則の OOS（computed）**: fold-back base
   では cv_rule 502,373（in-sample saving 4,204 の
   26.8% にあたる 1,126 が OOS で保持）。re-fit base
   では cv_rule 504,245（cv_base 505,621 比 −1,376）で
   OOS でも改善——K2396 の「re-fit base 上では例外は
   常に悪化」とは逆の観測。ただし (dm2,d2) メニュー
   501,304 が OOS でも規則を支配し、deployable 表は
   (dm2,d2) キーが最良。

## 検証層

- K2411 kit 全 pin を同 run で再現（part O/P/Q/R/S）+
  K2410 出版 xc13 メニュー 5 キー・floor 440,234 の
  hard pin。
- part T 固有: record 数 28,682・fold 別 record 数 ==
  fold_none・tt 別 record 数 == pin・record 表が streaming
  集計（r_groups dm2_bucket・fold_c13_tot）を完全再現・
  saving 総和 == part S 残差・between+within == total
  （9 + tt 別 15 設定）・規則会計恒等式・top-N カーブ
  単調性・端点 == hindsight restricted・CV oracle 不等式
  （fold 毎）・re-fit base == part R cv_menu 505,621。
- XCRULE_OK checks=5,279,618 failures=0・3 回
  byte-identical（run log sha256 eb39cc66…・JSON
  sha256 66c25183…・stderr 空・~28s/run）。

## grade・意義・開示

- grade: 命題 1〜6 は computed 完全測定（229 合成局面・
  開示済み固定 seed LCG・K2370〜K2411 と同一 census）。
  表・規則は census fit で普遍定数ではない。CV は同一
  census 内の位置分割での転移測定（実 df-pn 局面への
  外挿は別課題・mount 必須）。全規則は sound な walk 順
  序の費用選択で soundness に影響しない。
- 意義: (i) K2411(a) への完全定量回答——a-priori 特徴で
  回収できる残差は細かいキー表で 19.2%（OOS でも
  dm2_bucket 比 −4,317）、k=1 切替は 6.6%、単特徴の
  予測力は 5.1% が上限。(ii) 残差の本体は closed ペア
  （77.4%）で、特徴構造化が最も弱い——per-pair 選択の
  残る価値は closed ペアの walk 順序に局在（K2411(b)
  の後半課題）。(iii) deployable 表の更新: (dm2,d2) キー
  xc13 メニューが OOS 最良 501,304。ただし 13 変種全て
  の walk 実装が必要で、実装コストと xcore3（3 変種・
  505,611）のトレードオフは coordinator 判断。
- 開示: **11×11 空盤は UNKNOWN（不変）**・verdicts 不消費・
  check.py/build.py 未実行（repo checkout なし・慣例開示）・
  mount は scheduled task のため到達不可。K 番号は push
  直前スキャンで確認した未使用番号（kit docstring の
  番号は暫定・検証チェーン保持のため run 後不変）。
- 次課題: (a) (dm2,d2) メニュー上の例外規則（残り
  in-sample 残差 51,098 の特徴分解・closed 残差 48,941
  の per-pair 構造との接続・census 内で測定可能）。【→ K2414 で決着: 第 2 特徴細分化は最大 1,150（2.2%）・(dm2,d2,wk)=(dm2,d2,delta1) が CV 499,847 で OOS 新最良・k=1 切替は 1,064 が上限・bk/cnt は d2 の関数で細分化無効（機械確認）】。
  (b) K2411(b) 後半: closed ペア残差 48,941 の walk
  順序構造（閉鎖までの phase-1 depth が per-pair でどこ
  まで最適化できるか・census 内で測定可能）。【→ K2414 で決着: headroom 48,178 は h>0 の 7,628 ペアに全量集中（h=0 は 15,371 ペア）し長裾で拡散（top10 cell 14.5%）・h>0 vs h=0 は特徴無分離・勝者は 12 interleave 変種に拡散——特徴ベースの条件は存在せず per-pair 選択のみ】。(c) 実
  df-pn 探索局面での (dm2,d2) 表の再フィット（mount
  必須・K2401(a)〜K2410(c) と統合）。(d) att13 同点
  3,088 ペアの構造解剖（K2411(d) から継承・census 内）。【→ K2414 で決着: 唯一の敗者は 3,086 ペアで tsmxm_merged（残り 2 は ±32 各 1）・gap 79.3% が 1（mean 8.93）・d2 小に集中（d2=2: 1,470）・att1 の 86.5% は tsmxm が唯一勝者で両極化】。
