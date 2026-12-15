---
id: K2408
title: "K2404次課題(a)決着 TSMI-CV: K2404のper-group adaptive menu表の位置分割5-fold CV（fold=position_index%5・229位置・決定論的開示分割）で選択楽観性を定量——fineキー(dm2,d2bucket)のメニューは汎化する（sound30 cv_menu 885,600=in-sample比+4,944=+0.56%・core4 886,583=+0.51%・OOS利得sound30 +31,756/core4 +30,773でin-sample利得の86.6%/87.2%を保持・cv_singleはtsmi_pos_1が全train foldで選択されinflation 0）が、粗いキー(dm2)ではメニューの単一順序に対するin-sample優位（sound30 −106）はCV下で反転（cv_menu 917,672>cv_single 917,356・core4 −429・core6 −562）し粗キーのdeployable選択は単一tsmi_pos_1。メニュー間比較はCV後も不変（sound30/core4 cv_menuはsound18 cv_menu 1,041,962を約12.4万下回る）でK2404のTSMIメニュー≫sound18メニュー結論は強化される。wkキーは最も安定（core4 inflation +66）"
kind: computation
status: computed
topics: [n11, walk-order, pruning, certificates, measurement, coordinator, menu, cross-validation]
aliases: [TSMI-CV, MENU-CV, SOUND30-CV, CORE4-CV, COARSE-KEY-OPTICISM]
relations:
  - {type: extends, target: K2404, note: "次課題(a)決着: K2404メニュー表のin-sample選択楽観性の定量。fineキーは汎化（+0.5%）・粗キー(dm2)の単一順序に対する優位は選択楽観でdeployableは単一tsmi_pos_1。メニュー間（TSMI系 vs sound18）の優位はCV後も不変"}
  - {type: related, target: K2397, note: "CV protocolの系譜。K2397は例外個数Kのnested選択が必要だったが、メニューはhyperparameterなしのためplain 5-fold CVが正しいestimator（nested層不要の理由を開示）"}
  - {type: related, target: K2401, note: "per-group表のdeployable評価の枠組み。K2401 part Nのin-sample menu測定にCV層を追加"}
  - {type: related, target: K2394, note: "同-split表のCV比較手法のwalk-orderメニューへの適用（K2404 itemが予定した次課題(a)のprotocol実装）"}
artifacts:
  - {path: research/experiments/n11-tsmi-cv-1700z-20261215/scripts/tsmi_cv.py, role: measurement, note: "K2404 kit（tsmi_menu.py・sha256 731914c8…）verbatim + censusループへのfold蓄積追加（fold=position_index%5）+ part P（cv_menu/cv_single/cv_oracle・40設定・pick hists）・決定論的・stdlibのみ・float不使用"}
  - {path: research/experiments/n11-tsmi-cv-1700z-20261215/output/tsmicv-log.json, role: log, note: "TSMICV_OK checks=3,385,887 failures=0・part_o（K2404全pin再現）+part_p（fold分布・cv 40設定・oracle・pick hists）・3回byte-identical・stderr空"}
  - {path: research/experiments/n11-tsmi-cv-1700z-20261215/MANIFEST-sha256, role: manifest, note: "sha256 manifest"}
---

# TSMI per-group menu cross-validation (TSMI-CV)

K2404 次課題 (a) の決着。K2404 が測定した per-group
adaptive menu（sound30 (dm2,d2bucket) 880,656・core4
882,057・粗キー dm2 917,250 等）は全て in-sample 選択
（28,682 NONE ペア全体で per-group argmin を選び、同じ
ペアで評価）であり、選択の楽観性は未定量だった。本 kit
は決定論的な位置分割 5-fold CV（fold = position_index % 5・
229 位置の列挙順・a-priori 開示）でこれを定量する。
各 fold の train 4/5 で per-group argmin（または単一順序）
を選び、held-out fold のペアに適用する。全ペアがちょうど
1 回 test になるため cv_menu/cv_single は 28,682 ペア全体
を被覆する estimator で、in-sample 値と直接比較できる。
メニューに hyperparameter はなく（family と group key は
a-priori）、K2397 のような nested 選択層は不要である。

## 命題

1. **fine キー (dm2,d2bucket) のメニューは汎化する
   （computed）**: sound30 cv_menu **885,600**（in-sample
   880,656 比 **+4,944 = +0.56%**）・core4 **886,583**
   （882,057 比 **+4,526 = +0.51%**）・core6 886,259
   （+4,813）・sound15 888,118（+6,651）。選択の楽観性は
   0.5〜0.8% で per-group 表は過適応していない。cv_single
   は tsmi_pos_1 が全 5 train fold で選択され 917,356
   （single_inflation 0）。**per-group 適応の OOS 利得は
   sound30 +31,756 / core4 +30,773 / core6 +31,097**
   （in-sample 利得 36,700/35,299/35,910 の 86.5%/87.2%/
   86.6% を保持）。wk キーは最も安定: core4 inflation
   **+66**・sound30 +125・sound15 +59（OOS 利得 ~25k）。
   g_wk は中間（core4 +2,067）。
2. **粗いキー (dm2) ではメニューの単一順序に対する優位が
   選択楽観であった（computed・K2404 記述の修正）**:
   sound30 の in-sample メニュー 917,250 は単一最良
   tsmi_pos_1 917,356 を 106 下回るが、**cv_menu 917,672
   は cv_single 917,356 を 316 上回る**。core4 は inflation
   +439 で OOS −429・core6 −562・all34 −316・g キーでも
   sound30/all34 は負（−41/−459）。粗キーの deployable
   選択は**単一順序 tsmi_pos_1** であり、per-group 表の
   価値は fine キーに局在する（11 グループでは per-group
   選択の統計量が不足）。pub17 も single で楽観
   （cv_single 1,329,914 = in-sample 比 +934・fold 間で
   inter_pos_1/inter_neg_1 が入れ替わる）。
3. **メニュー間比較は CV 後も不変（computed・K2404 結論の
   強化）**: TSMI 系メニューの sound18 メニューに対する
   優位は in-sample だけでなく CV 下でも維持される——
   dm2 キー: sound30/core4 cv_menu 917,672/917,785 は
   sound18 cv_menu 1,041,962 を **約 12.4 万下回る**。
   dm2_bucket: sound30 885,600 vs sound18 896,033
   （−10,433・in-sample 差 −10,661 とほぼ同一）。K2404 の
   「TSMI メニュー ≫ sound18 メニュー」は選択楽観ではなく
   構造的優位である。
4. **oracle と選択安定性（computed）**: cv_oracle_menu
   （per-fold test hindsight）は sound30 dm2_bucket
   875,120・cv_menu との差 10,480 が fold 毎選択の残余。
   fold_pick_hist（core4・dm2_bucket）: tsmi_neg_1 24〜29 /
   tsmi_pos_1 13〜19 / merged 20〜27 / tsm_merged 4〜7
   で選択は fold 間で安定。empty_train_groups は
   dm2_bucket のみ各 family で 1 グループ（その group の
   ペアが単一 fold に集中・first-index 規約で決定的に
   処理・開示）。fold_none [6148, 5990, 6448, 4408, 5688]
   （計 28,682）。
5. **cv_single の完全安定（computed）**: TSM-HYB を含む
   family では tsmhyb_pos 1,081,818、TSMI を含む family
   では tsmi_pos_1 917,356 が全 train fold で選択され
   single_inflation 0。単一順序の選択自体は過適応して
   いない（pub17 のみ +934）。

## 検証層

- K2404 kit の全 pin を同 run で再現: 34 変種 totals・
  tt cost 分解（merged 406,255/733,096/402,256 等）・
  floors（pub17 1,122,179・sound18 812,448・all22 777,516・
  sound15 812,573・sound30 810,646）・menus 5 キー×
  8 family（sound30 dm2_bucket 880,656 等・全て K2404
  出版値）・argmin15/30・exhausted 739/739・tsmi12
  hindsight 847,223。
- part P 固有の機械検証: 位置数 229・fold_none 総和
  28,682・各 fold × 5 キーで per-group cost 総和 ==
  fold_tot 総和（25 整合 checks）・全 40 設定で
  cv_menu >= cv_oracle_menu・cv_single >= cv_oracle_single。
- TSMICV_OK checks=3,385,887 failures=0・3 回実行
  byte-identical（run log sha256 c31e2ac4…・JSON sha256
  c24277bd…・stderr 空）・~21 s/run・決定論的 LCG・
  stdlib のみ・float 不使用・乱数は開示済み固定 seed LCG
  のみ。

## grade と次課題

- grade: 命題 1〜5 は computed 完全測定（229 合成局面・
  開示済み固定 seed LCG・a-priori な決定的位置分割 5-fold）。
  CV は同一合成 census 内の位置分割での転移測定であり、
  実 df-pn 局面への外挿は別課題。fold 分割は a-priori
  （列挙順 mod 5）で結果を見ての選択ではない。
- 意義: (i) K2404(a) に定量回答——fine キーの per-group
  表は +0.5% の楽観のみで汎化し、coordinator の fine キー
  表（sound30/core4）はそのまま deployable。(ii) 粗キー
  (dm2) では単一順序が deployable 最良で、K2404 の
  「core4 で粗キー改善の 99.9% 回収」はメニュー間比較
  （sound18 メニューに対する優位）としては正しいが
  単一順序に対する優位ではない、という修正を確定。
  (iii) cv_single の完全安定は tsmi_pos_1 の単一順序として
  の頑健性を示す。
- 開示: **11×11 空盤は UNKNOWN（不変）**・verdicts 不消費・
  check.py/build.py 未実行（repo checkout なし・慣例開示）・
  mount（bank/ledger/df-pn 環境）は scheduled task のため
  到達不可。K 番号について: kit は暫定番号 K2407 で構築・
  検証したが、push 直前スキャンで K2407 が並走レーン
  （DIAG-VERTEX-PRODUCT・17:21Z）に取得されたため本成果は
  K2408 として出版。kit 本文 docstring の「K2407 kit
  (provisional number)」は 3 回 byte-identical 検証
  チェーン（tsmi_cv.py sha256 5fcc589f…）保持のため
  不変のまま出版する。
- 次課題: (a) K2401(d)/K2403(b)/K2404(b) phase-2 fin 待ち
  設計（exhausted 739 ペアの cert bound による早期認証・
  census 内測定可能）【→ K2409 で決着: never-cross cert
  bound（xcert・hp > lp で crossing 不可能を確定）を追加
  すると 739 ペアは tsmixc_pos_1 228,108 → 29,017
  （−87.3%）・tsmxm_merged 402,224 → 45,264（−88.7%）。
  tsmxm_merged 523,462 が新最良単一 sound 順序（tsmi_pos_1
  比 −43.0%）。発火の 79.2% は both-fin 前で fin 待ちは
  迂回される】。(b) 実 df-pn 探索局面での core4 表
  （fine キー）+ 単一 tsmi_pos_1（粗キー）の再フィット
  （mount 必須・K2401(a)/K2403(a)/K2404(c) と統合）。(c)
  fold 分割の感度解析（seed 分割・fill 分割・leave-one-
  position-out）と empty_train グループの解剖（census 内
  測定可能）。
