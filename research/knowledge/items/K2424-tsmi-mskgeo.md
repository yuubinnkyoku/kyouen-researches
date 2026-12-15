---
id: K2424
title: "K2416次課題(d)/K2417次課題(c)(d)決着 TSMI-MSKGEO: closed残差45,917はpair順で90%が5,257ペア・cell順で94.1%が200 cellsに集中（h>0 8,509ペア・max 60）するがOOS cell targetingは失敗（train順top-200 saving 13,032 vs oracle 45,515・K=5で203 vs 7,578）=per-pair対象選定はhindsight専攻・wk 3-key化で残差41,571（4,346回収・選択不要の全key適用）・within-key特徴(g,nbd,dp2)のper-pair矩形ruleはper-group表にin-sample/OOS両方で全面敗北（m2: rule_cv 513,510 vs menu CV 502,455・all13: 512,972 vs 499,847）・mask幾何X1はK2422と独立測定で一致（first-winner集中neg_1 9,674・pos_1 6,641・(tsmxm)単独2,663全closed）しつつcross-sign 3,538ペアは8特徴から分離不能（best 1D dp2≥2で誤分類3,230・best 2D d2≥8∧wk≤3で3,249・bk/cnt/d2はゼロ改善）=same/cross判定はdeployableでない・10-fold再測定はK2418のK=10点と独立kitから完全一致（m5prefix 499,520・all13 499,567）"
kind: computation
status: computed
topics: [n11, walk-order, coordinator, menu, winner-mask, geometry, cross-validation, oos, closed-residual, override, fold-stability, measurement, certificates]
aliases: [TSMI-MSKGEO, MSKGEO, MASK-GEOMETRY, CLOSED-RESIDUAL, CELL-TARGETING, TENFOLD-CROSSCHECK]
relations:
  - {type: extends, target: K2416, note: "次課題(d)決着・(a)はK2422と重複開示: closed残差45,917のper-pair試行シミュレーション・winner mask幾何の独立測定"}
  - {type: extends, target: K2417, note: "次課題(c)(d)決着: closed残差のper-pair曲線とOOS cell targeting・mask幾何"}
  - {type: extends, target: K2418, note: "part Zの10-fold再測定はK2418のK=10掃引点の独立kit（byte独立ソース）からの再導出で完全一致・per-fold分解は出版W4曲線のみのK2418 X1から5 nested subsetsへ拡大"}
  - {type: extends, target: K2422, note: "X1 per-mask censusはK2422 Z1（mask幾何・(d2,wk)単調構造）と独立測定で一致（top mask値・(tsmxm)単独2,663全closed等）・X2はK2422の分布記述に対し閾値ruleでの分離不能（deployability陰性）を与える"}
artifacts:
  - {path: research/experiments/n11-tsmi-mskgeo-1945z-20261215/scripts/xc_mskgeo.py, role: measurement, note: "出版K2417 kit（xc_twocv.py・sha256 bc788d39…）verbatim + part X（X1 mask census・X2 same/cross分離・X3 within-key矩形rule）+ part Y（Y1〜Y4 closed残差曲線・OOS targeting・wk key・部分表）+ part Z（Z1 per-fold分解・Z2 10-fold）・決定論的・stdlibのみ・float不使用"}
  - {path: research/experiments/n11-tsmi-mskgeo-1945z-20261215/output/xcmskgeo-log.json, role: log, note: "XCMSKGEO_OK checks=5,311,704 failures=0・part_o〜part_w（K2417全pin再現）+part_x/y/z・3回byte-identical・stderr空"}
  - {path: research/experiments/n11-tsmi-mskgeo-1945z-20261215/MANIFEST-sha256, role: manifest, note: "sha256 manifest"}
---

# winner-mask geometry + closed-residual override curves + 10-fold cross-check (TSMI-MSKGEO)

K2416 次課題 (a)/(d) と K2417 次課題 (c)/(d) の決着。
出版 K2417 kit（xc_twocv.py）を verbatim 再利用し、part
T/U/W の record と fold 表から part X/Y/Z を組んだ。
K2417(a)（fold 安定性）は本 kit 構築中に並走レーンが
K2418（TSMI-TWOFOLD・K=3/5/7/10 掃引）として出版した
ため、本 kit の part Z は K2418 の K=10 掃引点の独立
kit からの再導出（cross-kit 一致検証）として位置づける
（重複を開示）。K2416(a)（mask 幾何）も構築中に並走が
K2422（TSMI-MASKGEO）として出版したため、X1 は独立
測定として開示し（top mask 値・tt 構成で一致）、X2/X3/
Y は本 item が独自に決着する。

## 設計

1. **X1**: 56 interleave winner mask（att12i < 12 ペア）
   の per-mask census: tt 構成・sign 構造・k-span・8 特徴
   の厳密有理数平均。part V の mask/k-span/att12i 出版
   値に pin。
2. **X2**: same-sign vs cross-sign の分離可能性。非完全
   同点 23,233 ペアのうち cross-sign 3,538 を、a-priori
   特徴 1 つの最良閾値（majority vote・tie は same と
   開示）と最良 2D (d2, wk) 矩形で誤分類数を測定。
3. **X3**: within-key 特徴 (g, nbd, dp2)（published
   (dm2,d2,wk) group の内部で変動）による per-pair 矩形
   rule（特徴対ごとの 2 閾値 4 象限・fold 別 threshold
   fit + 象限 pick）を per-group 表と in-sample/CV で
   比較。部分表 {tsmxm}・m2・m3・all13。
4. **Y1〜Y4**: closed (dm2,d2) 残差 45,917（part U3
   closed-cell 表に pin）の oracle pair 順・cell 順の
   集中曲線、train fold で cell を fit した OOS
   targeting 曲線、published (dm2,d2,wk) key の closed
   残差、m2/m3 部分表の closed menu/floor/残差曲線。
   per-pair 処置値は hindsight proof-size accounting
   として開示。
5. **Z1/Z2**: 出版 OOS 部分表値（523,462 / 502,455 /
   499,734 / 499,111 / 499,847）の per-fold 分解と
   10-fold 位置分割（fold = pos % 10）での再測定。位置
   は verbatim generator で再列挙し NONE filter を再適
   用、per-position NONE 数と fold-5 割当を part T
   record と機械検証（28,682 checks）。

## 主結果

1. **first-winner は 2 変数に集中（K2416(a) の独立
   測定・K2422 Z1 と一致）**: first-winner
   histogram は neg_1 9,674（41.6%）・pos_1 6,641
   （28.6%）が支配的。top mask は {pos_1,pos_2} 3,155・
   {tsmxm,neg_1} 2,682・(tsmxm) 単独 2,663（全 closed）・
   (pos_1) 単独 2,096（全 closed）・cross-sign 専用の
   {tsmxm,neg_1,pos_1,pos_2} 1,639。56 mask 全ての tt
   構成・k-span・特徴平均を初測定したが、
2. **cross-sign 分離は不可能（K2416(a) の陰性面・
   K2417(d) 決着）**: cross-sign 3,538 ペアの誤分類は
   baseline（全 same 予測）3,538 に対し best 1D
   dp2≥2 で 3,230・best 2D (d2≥8, wk≤3) で 3,249。
   bk/cnt/d2 はゼロ改善・g は 1 ペア改善のみ。
   same/cross 判定を census 内特徴から事前に決める
   規則は deployable でない。
3. **within-key 特徴 rule は per-group 表に全面敗北**:
   (dm2,d2,wk) group 内で変動する (g, nbd, dp2) の
   per-pair 矩形 rule は、in-sample でも CV でも
   per-group 表より悪い（m2: rule_in 513,510 vs menu
   493,333・rule_cv 513,510 vs menu CV 502,455・
   all13: 512,944/512,972 vs 490,182/499,847）。
   per-pair 選択の価値は within-key 特徴にはなく
   key の選択（group 分割）にある。【K2426 訂正:
   「(g,nbd,dp2) は (dm2,d2,wk) group 内で変動」の
   前提は偽——K2426 の per-record 機械検証（28,682×7・
   forward violation 0）でこれらは出版 key の関数と
   確定。(g,nbd) 平面は key の粗化であり、X3 の負の
   結果は測定として有効のまま構造的必然。】
4. **closed 残差は強く集中するが OOS からは狙えない
   （K2416(d)/K2417(c) 決着）**: (dm2,d2) 残差 45,917
   は pair 順で 25% が 458 ペア・90% が 5,257 ペア
   （h>0 は 8,509 ペア・max 60・top100 ペアで 7.3%）、
   cell 順で top5 cells 8.0%（出版値 pin）・top200
   94.1%。しかし train fold で cell を fit した OOS
   targeting は saving K=5: 203 vs oracle 7,578・
   top-200: 13,032 vs 45,515 と一桁劣る（train-fitted
   残差 46,406）。「どの cell を per-pair 試行するか」
   は hindsight でしか特定できない=per-pair 試行の
   費用対効果は対象選定が本体で、census 内では
   deployable でない。
5. **表側の改良は OOS safe**: published (dm2,d2,wk)
   key の closed 残差は 41,571（dd key 45,917 から
   4,346 回収・選択不要の全key適用）。m2 表 closed
   menu 401,443・floor 386,677・残差 14,766、m3 は
   25,385。残差を下げる deployable なルートは
   per-pair 対象選定でなく key 細分化。【K2426 規約
   note: 「4,346 回収」は allfit dd 45,917 と
   closedfit ddw 41,571 の規約横断比較（各値は
   Y1/Y4 の定義どおり正しい）。deployable allfit
   規約では dd 45,917 → ddw 45,878（回収 39）・
   hindsight closedfit 規約では dd 41,900 → ddw
   41,571（回収 329）。】
6. **Z1: 5 nested subsets の per-fold 分解**: m5prefix
   は全 5 fold で all13 以下（per_fold 差 [−192, −21,
   −360, −31, −132]、出版 W4 曲線の K2418 X1 と一致）。
   m4 は fold 1 で all13 を上回る（101,622 vs
   101,445）=size 4 は fold 非依存には優位でない。
7. **Z2: 10-fold 再測定は K2418 の K=10 点と完全一致
   （cross-kit 検証）**: m5prefix 499,520・all13
   499,567・m4 500,394・m2 502,523・tsmxm 523,462。
   K2418（xc_fold.py・別ソース）の K=10 掃引値と
   m5prefix/all13 が完全一致=「中間サイズ優位」は
   10-fold でも維持され、m4 < all13 は 5-fold でのみ
   成立（10-fold で逆転）し最適 size の特定値は分割
   依存（K2418 の結論を独立裏付け）。

## 検証

- K2417 kit 全 pin を同 run で再現（part O〜W・
  XCTWOCV_OK 相当の全 check）+ 出版値 hard pin:
  W4 曲線 13 要素・W3 曲線・(dm2,d2,wk) メニュー
  490,182・floor 440,234・tsmxm 単一 523,462・
  mask/k-span/att12i 出版値・closed-cell 残差 45,917
  ・Y2 top5/top10 cell 出版値。
- part X/Y/Z 固有: X1 総数 23,233 = same 19,695 +
  cross 3,538 pin・X2 baseline == n_cross pin・X3
  tsmxm 単一の rule == 523,462・Y1 pairs_to_share
  の広域単調性・Y3 oracle >= OOS 各 K・Y4 dd 残差 ==
  45,917・Z1 per-fold 総和 == 出版値・Z1 m5prefix
  全 fold <= all13・Z2 positions 再列挙の fold-5
  割当 == part T record（28,682 checks）・Z2 tsmxm
  == 523,462（fold 非依存 pin）。
- XCMSKGEO_OK checks=5,311,704 failures=0・3 回
  byte-identical（run log sha256 eb4f6a55…・JSON
  sha256 65a6fff2…・stderr 空・~32s/run）。
- 開発中バグ 4 件（checks で即検出・誤 PASS なし）:
  (a) part Z の fold 割当が fold 別再グループ化順
  （census 順でない）→ census 順 t_records ベースへ
  修正。(b) part Y の res/menu 変数が part_o の
  res をシャドー→y_res/y_menu に改名。(c) main()
  print の str(k) キー不整合→修正。(d) Y2/X3 の
  quadrant prefix 計算重複→修正。

## エピステミック状態と次課題

- 全測定は K2370〜K2418 と同一 229 合成 census（固定
  LCG・568,836 ペア・126,518 未解決・NONE 28,682）の
  証明会計。CV は同一 census 内の位置分割（a-priori
  開示）での転移測定で実 df-pn 局面への外挿は別課題。
  表・rule・override 曲線は sound な walk 順序の費用
  選択で soundness に影響しない。census fit で普遍
  定数ではない。
- 実装への含意: coordinator の表は (dm2,d2,wk) 5 変種
  prefix（K2417・K2418）で、閉残差をさらに下げる
  deployable なルートは key 細分化（wk 3-key で
  4,346）のみ。per-pair 試行と same/cross 事前判定は
  census 内特徴からは構成できない。
- 開示: **11×11 空盤は UNKNOWN（不変）**・verdicts 不消
  費・check.py/build.py 未実行（repo checkout なし・慣
  例開示）・mount は scheduled task のため到達不可。
  K 番号は push 直前スキャンで確認した未使用番号
  （kit docstring の番号は暫定・検証チェーン保持のため
  run 後不変）。本 kit は暫定 K2418 で構築したが、構築
  中に並走レーンが K2418（TSMI-TWOFOLD・19:42Z）・
  K2419（TSMI-K7MECH・19:51Z）・K2422（TSMI-MASKGEO・
  19:59Z・K2416(a) を決着）を連続出版し、K2420/K2421
  も 420 コミット走査で使用済みのため、push 直前再
  スキャンで K2424 を採番した（K2412/K2416 と同じ
  手順）。docstring の暫定番号は run 後不変（番号は
  出力に非依存であることを 3 回の再採番で同一
  run log/JSON sha として確認済み）。X1 は K2422
  Z1 と重複するため独立測定として開示し、X2（分離
  不能の陰性結果）・X3（within-key rule 敗北）・Y（OOS
  cell targeting 失敗）は本 item が独自に決着する。
- 次課題: (a) 実 df-pn 探索局面での 5 変種 prefix 表
  の再フィット（mount 必須・K2416(c)/K2417(b)/
  K2418(b) と統合・census 内測定は飽和に近い）。
  (b) key 細分化の系統的掃引——(dm2,d2,wk) に 4 特徴
  目を加えた key の OOS 測定（wk 3-key 4,346 回収の
  延長・empty group の増加と引き換えになるか）。
  【→ K2426 で決着: 候補 4 特徴目（bk,g,cnt,dp2,
  delta1,nbd）はすべて出版 (dm2,d2,wk) key の関数
  （forward violation 0・per-record 機械検証
  28,682×7）で、全 4-comp key が出版 key と同一
  partition（groups 563・menu13 490,182・CV13
  499,847・m5p_cv 499,111・empty 59 全行同一）。
  測定済み a-priori 特徴集合内での key 細分化は
  飽和（delta1 ≡ wk・refinement lattice の最大元
  は wk と delta1）。】
  (c) K2418(a) K=7 逆転の機序は本 kit 構築中に並走の
  K2419（TSMI-K7MECH）が決着（構造変化でなく粗収支
  の僅差シフト）——本レーンでの再測定は不要。
