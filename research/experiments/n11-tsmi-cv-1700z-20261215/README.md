# N11 TSMI-CV kit (K2408, long lane 1700z, 2026-12-15)

K2404 次課題 (a) の決着キット。K2404 が測定した per-group
adaptive menu（sound30 (dm2,d2bucket) 880,656・core4
882,057 等）は全て in-sample 選択（同じ 28,682 NONE ペアで
argmin を選んで評価）であり、選択の楽観性（過適応）は未
定量だった。本 kit は決定論的な位置分割 5-fold CV で
これを定量する。K2404 kit（tsmi_menu.py・sha256
731914c8…）を verbatim 再利用し、census ループへの
追加は fold = position_index % 5（229 位置の列挙順・開示）
による per-(fold, group key, variant) コスト和の蓄積のみ。
part P は各 family（pub17/sound18/all22/sound15/sound30/
core4/core6/all34）× 各キー（dm2/dm2_bucket/g/wk/g_wk）に
ついて cv_menu（train 4 fold で per-group argmin を選び
test fold に適用・全ペアがちょうど 1 回 test）・cv_single
（同 protocol の単一順序選択）・per-fold test hindsight
（cv_oracle・機械検証下界）を測定する。メニューに
hyperparameter は無いため K2397 のような nested 層は不要
（plain 5-fold CV が正しい estimator）。

## 内容

1. **fine キー (dm2,d2bucket) のメニューは汎化する
   （computed）**: sound30 cv_menu **885,600**（in-sample
   880,656 比 +4,944 = +0.56%）・core4 **886,583**
   （882,057 比 +4,526 = +0.51%）。選択の楽観性は 0.5%
   程度で、per-group 表は過適応していない。cv_single は
   tsmi_pos_1 が全 5 train fold で選択され 917,356（
   single_inflation 0）で、**per-group 適応の OOS 利得は
   sound30 +31,756 / core4 +30,773**（in-sample 利得
   36,700/35,299 の 86.5%/87.2% を保持）。wk キーは更に
   安定（core4 inflation +66・sound30 +125）。
2. **粗いキー (dm2) ではメニューの単一順序に対する優位
   が選択楽観であった（computed・K2404 記述の修正）**:
   sound30 の in-sample メニュー 917,250 は単一最良
   917,356 を 106 下回るが、**cv_menu 917,672 は cv_single
   917,356 を 316 上回る**（core4 は inflation +439 で
   OOS −429・core6 −562・all34 −316・g キーでも
   sound30/all34 は負）。
   粗キーの deployable 選択は単一順序 tsmi_pos_1 で
   あり、per-group 表の価値は fine キーに局在する。
   ただしメニュー間比較は CV 後も不変: sound30/core4 の
   cv_menu（917,672/917,785）は sound18 cv_menu
   1,041,962 を約 12.4 万下回り、K2404 の「TSMI メニュー
   ≫ sound18 メニュー（粗キー）」結論は CV で強化される。
3. **pub17 は single でも楽観（computed）**: cv_single
   1,329,914（in-sample 1,328,980 比 +934）で fold 間で
   inter_pos_1/inter_neg_1 が入れ替わる。TSM-HYB/tsmi_pos_1
   の選択は全 family で完全安定。
4. **oracle と選択安定性（computed）**: cv_oracle_menu
   （per-fold test hindsight）は sound30 dm2_bucket
   875,120 で cv_menu との差 10,480 が fold 毎選択の
   残余。fold_pick_hist は core4 dm2_bucket で
   tsmi_neg_1 24〜29 / tsmi_pos_1 13〜19 / merged 20〜27
   と安定。empty_train_groups は dm2_bucket のみ各 family
   で 1 グループ（全ペアが同一 fold に集中・開示・
   first-index 規約で決定的に処理）。
5. **fold 分布**: fold_none [6148, 5990, 6448, 4408,
   5688]（計 28,682）。位置列挙順の mod 5 で fill 構成は
   各 fold に均等配分。

## 検証層

- K2404 kit の全 pin を同 run で再現（34 変種 totals・
  tt cost 分解・floors・menus 5 キー×8 family・argmin15/
  30・exhausted 739/739・TSMIMENU 相当の checks）。
- part P 固有の機械検証: 位置数 229・fold none 総和
  28,682・各 fold の per-group 和 == fold_tot 総和
  （5 キー×5 fold）・cv_menu >= cv_oracle_menu・
  cv_single >= cv_oracle_single（全 40 設定）。
- TSMICV_OK checks=3,385,887 failures=0・3 回実行
  byte-identical（run log sha256 c31e2ac4…・JSON sha256
  c24277bd…・stderr 空）・~21 s/run・決定論的 LCG・
  stdlib のみ・float 不使用。

## grade と開示

- 命題は全て computed 完全測定（229 合成局面・開示済み
  固定 seed LCG・位置分割 5-fold）。CV は同一合成 census
  内の位置分割での転移測定で、実 df-pn 局面への外挿は
  別課題（mount 必須）。fold = position_index % 5 は
  a-priori に開示済みの決定的分割。
- **11×11 空盤は UNKNOWN（不変）**。本 kit は証明会計の
  walk 順序改善であり、verdicts は不消費。
- check.py/build.py 未実行（repo checkout なし・慣例開示）。
  mount（bank/ledger/df-pn 環境）は scheduled task のため
  到達不可。

## ファイル

- scripts/tsmi_cv.py: kit 本体（K2404 kit verbatim +
  fold 蓄積 + part P・決定論的・stdlib のみ・float 不使用）。
  docstring の「K2407 kit (provisional number)」は暫定番号
  （push 直前に K2407 を並走レーンが取得したため本実験は
  K2408 として出版・検証チェーン保持のため本文不変・
  sha256 5fcc589f…）。
- output/tsmicv-log.json: 全出力（part_o: K2404 相当全
  出力・part_p: fold 分布・cv 40 設定・pick hists）。
- output/run{1,2,3}.log / .err: 3 回実行の run log（byte-
  identical）・stderr は空。
- MANIFEST-sha256: sha256 manifest。
