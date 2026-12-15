# 2026-12-15 long-lane: TSMI-MENU + TSMI-CV + TSMI-XCERT + TSMI-XMENU + TSMI-XRES (1700z)

## 経緯

前回長期レーン（K2402 SKIP-WHY + K2403 TSM-INTERLEAVE,
1600z）の次課題(c)「TSMI の per-group メニューへの組み
込み（sound18 メニュー 891,317 をどれだけ下回るか・
census 内で測定可能）」を決着した（K2404・tsmi_menu.py）。
出版 K2403 kit（tsm_inter.py・sha256 3551b7c6…）の TSMI
walk と出版 K2401 kit（tsm_walk.py・sha256 4d7218ae…）の
census 生成・walk 系を verbatim 再利用し、新規 part O
（34 変種測定・5 グループ化キー × 8 family メニュー・
pin 再現）のみを追加。

続けて同セッションで K2404 次課題(a)「core4/sound30 メ
ニューの CV 検証」を決着した（K2408・tsmi_cv.py）。出版
K2404 kit（tsmi_menu.py・sha256 731914c8…）を verbatim
再利用し、census ループへの fold 蓄積（fold =
position_index % 5・229 位置）と新規 part P（5-fold CV・
8 family × 5 キー = 40 設定）のみを追加。

続けて同セッションで K2408 次課題(a)「phase-2 fin 待ち
設計」を決着した（K2409・tsmixc.py）。出版 K2408 kit
（tsmi_cv.py・sha256 5fcc589f…）を verbatim 再利用し、
never-cross cert bound（xcert）の tsmixc/tsmxm walk と
新規 part Q（13 変種・ペア毎機械検証・集計 pin）のみを
追加。さらに K2409 次課題(a)「xcert 13 変種の menu/
floor/CV 組み込み」を決着した（K2410・xc_menu.py）。
出版 K2409 kit（tsmixc.py・sha256 c96fc533…）を verbatim
再利用し、新規 part R（47 ベクトル・5 family × 5 キー
の menu/floor/argmin/CV）のみを追加。

続けて同セッションで K2410 次課題(b) 前半「xcert メ
ニューと xc13 floor の間の per-pair 残差の解剖」を決着
した（K2411・xc_res.py）。出版 K2410 kit（xc_menu.py・
sha256 d6a3257a…）を verbatim 再利用し、新規 part S
（att13 ヒストグラム・tt 別 floor・per-group 残差表）
のみを追加。

## 本回の成果（K2404）

1. **sound30 メニュー（dm2,d2bucket）880,656** = 出版
   sound18 メニュー 891,317 比 **−10,661（−1.2%）**。
   粗いキーでは大幅: dm2 917,250（−116,602・−11.3%）・
   g 917,030（−132,413・−12.6%）・wk 891,284（−14,865）・
   g_wk 888,560（−15,817）。TSMI の利得は per-group 適応
   が既に効いた fine キーでは限定的で、グループ化が粗い
   ほど TSMI がグループ内を救済する構造。
2. **core4（merged・tsm_merged・tsmi_neg_1・tsmi_pos_1 の
   4 変種のみ）**: dm2 917,346（sound30 比 +96）・g
   917,254（+224）・wk 892,149（+865）・g_wk 890,474
   （+1,914）・dm2_bucket 882,057（+1,401）。粗キーでは
   4 変種で sound30 改善の 99.9% を回収。core6
   （+tsmhyb×2）は dm2_bucket 881,446（+790）。
   coordinator の表は粗キー用 core4・fine キー用
   sound30/core6 で十分。
3. **floors**: sound30 floor **810,646**（sound18
   812,448 比 −1,802・sound15 812,573 比 −1,927）= sound
   族新最良。all22 777,516 との差 +33,130 は非 sound 変種
   （SS/HYB）の per-pair 優位で TSMI では未回収。
   all34 775,714・core4 841,387・core6 815,053。
4. **menu 分解（sound30・dm2_bucket）**: merged→menu
   recoverable 660,951（ギャップ 730,961 の 90.4%）・
   menu→floor per-pair residual 70,010。argmin30:
   closed は merged 15,371 首位・certified は tsmhyb_neg
   2,127 / tsmi_neg_1 965 / tsmhyb_pos 925 / tsm_merged
   905・exhausted は tsmhyb_neg 443 / tsmhyb_pos 271 /
   inter_neg_1 22 / hybs_pos 3（TSMI は exhausted で
   argmin 0 件・K2403 と同一観測）。
5. **argmin30 ヒストグラム（76 グループ）**: merged 26・
   tsm_merged 6・tsmhyb_neg 12・tsmhyb_pos 2・TSMI 系 30
   （k=1 が 16・k=2 が 5・k=4 が 5・k=8 が 3・k=16 が 1）。

## 本回の成果（K2408・同セッション追加分）

1. **fine キー (dm2,d2bucket) のメニューは汎化**: 位置
   分割 5-fold CV（fold = position_index % 5・a-priori）
   で sound30 cv_menu **885,600**（in-sample 880,656 比
   +4,944 = +0.56%）・core4 **886,583**（+0.51%）・core6
   886,259・sound15 888,118。OOS 利得は sound30
   +31,756 / core4 +30,773 / core6 +31,097 で in-sample
   利得の 86.5%/87.2%/86.6% を保持。coordinator の
   fine キー表（sound30/core4）はそのまま deployable。
   wk キーは最安定（core4 inflation +66）。
2. **粗キー (dm2) ではメニューの単一順序への in-sample
   優位は選択楽観（K2404 記述の修正）**: sound30 の
   in-sample メニュー 917,250 は単一 tsmi_pos_1 917,356
   を 106 下回るが、CV 下では cv_menu 917,672 > cv_single
   917,356 と反転（+316）。core4/core6/all34 も OOS 負
   （−429/−562/−316）・g キーも sound30/all34 負。粗キー
   の deployable 選択は単一 tsmi_pos_1。pub17 も single
   で楽観（+934）。cv_single は tsmi_pos_1 が全 train
   fold で選択され inflation 0（単一順序の選択自体は
   過適応なし）。
3. **メニュー間比較は CV 後も不変（K2404 結論の強化）**:
   dm2 キーで sound30/core4 cv_menu 917,672/917,785 は
   sound18 cv_menu 1,041,962 を約 12.4 万下回り、
   dm2_bucket でも sound30 885,600 vs sound18 896,033
   （−10,433・in-sample 差 −10,661 とほぼ同一）。TSMI
   メニュー ≫ sound18 メニューは選択楽観でなく構造的
   優位。
4. **oracle・選択安定性**: cv_oracle_menu sound30
   dm2_bucket 875,120（cv_menu との差 10,480）。fold 間
   の per-group 選択は安定（core4 dm2_bucket で
   tsmi_neg_1 24〜29 / tsmi_pos_1 13〜19 / merged 20〜
   27）。empty_train_groups は dm2_bucket のみ各 family
   1 グループ（first-index 規約で決定的処理・開示）。

## 本回の成果（K2409・同セッション追加分）

1. **never-cross cert bound（xcert）の設計と実装**:
   非閉鎖ペアの verdict は両側 fin より早く確定できる。
   hp = hi が今後到達できる最良（最小）A/B 値
   = min(現在 hi, sufMin_pos[idx])（pos 枯渇で hi 未設定
   なら None = hi 永久未設定）・lp = max(現在 lo,
   sufMax_neg[idx]) とし、**hp > lp なら crossing 条件
   （hi <= lo）が二度と成立しない**ことをその場で
   認証して終端（term "xcert"）。会計点は出版どおりで
   会計単位追加なし・bound は出版 TSM fin と同じ開示
   済み suffix 配列の整数比較・任意占有で sound・
   証明書は独立検証可能。13 変種（tsmixc 12 +
   tsmxm_merged）を測定。
2. **tsmixc_pos_1 総計 545,589** = 出版 tsmi_pos_1
   917,356 比 **−371,767（−40.5%）**。merged tt 分解:
   closed 459,977（不変 pin）・certified 229,271 →
   56,595（−75.3%）・exhausted 228,108 → 29,017
   （−87.3%）。
3. **tsmxm_merged 523,462 = 新最良単一 sound 順序**
   （出版最良単一比 −43.0%・tsm_merged 比 −54.2%・
   merged 比 −66.1%）。closed 406,255（merged pin
   不変）・certified 333,984 → 71,943（−78.5%）・
   exhausted 402,224 → 45,264（−88.7%）。xcert 導入後
   は interleave 族の phase-1 depth 優位を merged 順序
   が逆転（closed 優位 −53,722 > 非閉鎖劣位 +31,595）。
4. **exhausted 739 ペア（K2408(a) の直接回答）**: 全
   変種で 734/739 が発火（残り 5 は try_cert と同点）。
   739 上コスト: tsmixc_pos_1 228,108 → 29,017（saving
   199,091 = 87.3%）・tsmxm_merged 402,224 → 45,264
   （saving 356,960 = 88.7%）。phase-2 fin 待ちの削減
   余地はほぼ回収。
5. **発火構造**: 5,641/28,682 NONE（19.7%）・merged tt
   別 certified 4,907 + exhausted 734 + closed 0（機械
   検証: 発火 ⟹ merged 非閉鎖 AND 同変種 tsmi 非閉鎖）。
   fin split: with_fin 1,170 / **before_fin 4,471
   （79.2%）**——発火の 8 割は both-fin 前で、fin 待ち
   は短縮でなく迂回される。
6. **検証**: K2408 kit 全 pin 同 run 再現（part O/P）+
   part Q ペア毎機械検証（優越・closed 一致・コスト
   等価・extremes 一致・発火 ⟹ 非閉鎖 2 経路）+ 集計
   pin（closed cost pin×13・739 baseline pin・total
   優越・発火数整合・term 総和 28,682）。
   TSMIXC_OK checks=5,244,718 failures=0・3 回
   byte-identical（run log sha256 673ff261…・JSON
   bcbd22bc…・stderr 空・~25.5s/run）。

## 本回の成果（K2410・同セッション追加分）

1. **xcert 13 変種の menu/floor/CV 組み込み（part R・
   47 ベクトル）**: 出版 K2409 kit verbatim + part R。
   family: xc13（13 xcert）・xci12（12 interleave-xcert）・
   xcore3（tsmixc_neg_1・tsmixc_pos_1・tsmxm_merged——
   出版 core4 の xcert 版・merged/tsm_merged は tsmxm
   が per-pair 優越するため除外）・sound43（sound30 +
   xc13）・all47。K2409 出版 13 total は hard pin。
2. **xc13 floor 440,234** = tsmxm_merged 523,462 比
   **−83,228（−15.9%）**（xcert 族の walk 順序適応の
   残る理論上限）。sound43 floor 440,029 = 同 run
   sound30 floor 810,646 比 −370,617（−45.7%）・
   all47 floor 405,205。
3. **xc13 メニューは全 5 キーで単一を下回る**: dm2
   510,695（−12,767）・dm2_bucket 503,499（−19,963）・
   g 515,942（−7,520）・wk 511,420（−12,042）・g_wk
   508,060（−15,402）。floor 83,228 の 9.0〜24.0% を
   per-group 表で回収。
4. **CV: xcert メニューは粗キー含む全キーで OOS 有効
   （K2408 粗キー指針の逆転）**: xc13 cv_menu dm2
   510,805（inflation +110・OOS 利得 +12,657）・
   dm2_bucket 505,621（+2,122・+17,841）・g 516,253
   （+311・+7,209）・wk 511,435（+15・+12,027）・g_wk
   508,828（+768・+14,634）——全キーで cv_single
   523,462 を下回る。**xci12（tsmxm なし）は全キーで
   選択楽観**（OOS 利得 −30〜−804）で、安定化の主因
   は tsmxm_merged の支配的勝率（argmin13 13,664 =
   47.6%）と単離。K2408 の粗キー選択楽観は「粗キー
   では統計量不足」という一般則でなく「安定した支配
   変種の不在」に起因する。
5. **xcore3（3 変種）が xc13 のほぼ全価値を回収**:
   in-sample xc13 比 +0（dm2）〜+699（g_wk）・CV でも
   dm2 510,780（OOS 利得 +12,682 は xc13 を上回る）・
   dm2_bucket 505,611（+17,851）・g 516,143（+7,319）・
   wk 511,536（+11,926）・g_wk 509,340（+14,122）。
   **coordinator の deployable 表は xcore3 per-group
   メニュー（全キー）に更新**。argmin13: tsmxm 13,664・
   tsmixc_neg_1 7,006・tsmixc_pos_1 2,300・exhausted
   739 では tsmxm 152・neg_1 556・pos_1 23。

## 本回の成果（K2411・同セッション追加分）

1. **headroom 83,228 の merged tt 別分解**: closed
   48,178（57.9%）・certified 18,365（22.1%）・
   exhausted 16,685（20.1%）。per-pair 選択の過半の価値
   は closed ペア（閉鎖までの最安 walk の選択）にあ
   り、xcert が削減した certified/exhausted には 22%/
   20% が残る。tt 別 floor: closed 358,077・certified
   53,578・exhausted 28,579。
2. **勝者曖昧性 att13**: per-pair 最小値を 1 変種のみ
   が達成するペアは 15,798（55.0%）・複数変種同点は
   12,884（44.9%）・うち 12 変種同点 3,088・13 変種
   同点 312。tt 別同点: closed 7,790・certified
   4,515・exhausted 579。同点ペアはどの変種を選んで
   も floor に到達するため、**メニューの残差は非同点
   ペアの選択失敗に由来する**。
3. **残差のグループ集中**: dm2_bucket（76 グループ）
   総残差 63,265 のうち top5 で 25,969（41.0%）・top
   は (46,5) の 7,107（1,441 ペア・pick tsmxm_merged）。
   粗キーでは増幅: dm2 top5 が 83.6%（dm2=46 単独
   16,583）・g は g=1 単独で 57,821/75,708（76.4%）・
   wk は wk=2 が 26,379/71,186・g_wk は (1,2) が
   20,789/67,826。細分化の価値はグループサイズに比例。
4. **残差の正体**: top 残差グループの pick は全て
   tsmxm_merged で、残差は「グループでは tsmxm_merged
   が最安だがペア単位では interleave-xcert（k=1 主）
   がより安い」サブ構造に集中。dm2=46/71/34 と g=1
   （22,396 ペア）が主戦場で、EXC-RULE xcert 版の直接
   の標的。
5. **検証**: K2410 kit 全 pin 同 run 再現 + part S 固有
   検証（per-group floor 総和 == xc13 floor（5 キー）・
   none 総和 == 28,682・att13 総和 == 28,682・残差総和
   == menu − floor（5 キー））。XCRES_OK
   checks=5,273,672 failures=0・3 回 byte-identical
   （run log sha256 422b9c4e…・JSON sha256 6c6de01f…・
   stderr 空・~27.5s/run）。

## 検証

- kit: TSMIMENU_OK checks=3,385,780・failures=0・4 回
  byte-identical（run log sha256 2ad86dd7…・JSON sha256
  da079ed3…・stderr 空・~20s/run・決定論的 LCG・stdlib
  のみ・float 不使用）。
- 全出版 pin 再現（pairs/unresolved/NONE・34 変種 totals・
  tt cost 分解・floors 4 種・tsmi12 hindsight 847,223・
  argmin15・all22/sound18 メニュー 5 キー・グループ数
  11/76/10/7/31）。
- K2408 kit: TSMICV_OK checks=3,385,887・failures=0・
  3 回 byte-identical（run log sha256 c31e2ac4…・JSON
  sha256 c24277bd…・stderr 空・~21s/run）。K2404 全 pin
  を同 run で再現 + part P 固有検証（位置数 229・
  fold_none 総和 28,682・fold × キー per-group cost 総和
  整合 25 checks・全 40 設定で cv_menu >= cv_oracle_menu・
  cv_single >= cv_oracle_single）。
- K2409 kit: TSMIXC_OK checks=5,244,718・failures=0・
  3 回 byte-identical（run log sha256 673ff261…・JSON
  sha256 bcbd22bc…・stderr 空・~25.5s/run）。K2408 全 pin
  を同 run で再現 + part Q ペア毎機械検証・集計 pin。
- K2410 kit: XCMENU_OK checks=5,273,654・failures=0・
  3 回 byte-identical（run log sha256 fc99746b…・JSON
  sha256 a7b2831a…・stderr 空・~27s/run）。K2409 全 pin
  を同 run で再現（出版 13 total hard pin）+ part R
  固有検証（47 group sum・fold sum・argmin 総和・
  menu<=単一・menu/floor の family 単調性・CV oracle
  不等式 25 設定）。
- K2411 kit: XCRES_OK checks=5,273,672・failures=0・
  3 回 byte-identical（run log sha256 422b9c4e…・JSON
  sha256 6c6de01f…・stderr 空・~27.5s/run）。K2410 全 pin
  を同 run で再現 + part S 固有検証（per-group floor/none
  総和・att13 総和・残差総和 == menu − floor）。
- 11×11 空盤は UNKNOWN 維持・verdicts 不消費・check.py/
  build.py は repo checkout なし（慣例開示）・mount 不可。

## 引き継ぎ

- 次課題は K2411 item 参照: (a) EXC-RULE xcert 版の実装
  と測定（d2 exact・cnt・wk・bk 特徴で per-pair 選択規則
  を構成し、残差 63,265〜75,708 のうち a-priori 特徴で
  回収できる分の定量・census 内で測定可能）(b) closed
  ペアの headroom 48,178 の構造（閉鎖までの walk 順序が
  per-pair で最適化できる条件・census 内で測定可能）
  (c) 実 df-pn 探索局面での xcore3 表 + 残差規則の再
  フィット（mount 必須・K2401(a)/K2403(a)/K2404(c)/
  K2408(b)/K2409(c)/K2410(c) と統合）(d) att13 同点
  3,088 ペア（12 変種同点）の構造解剖（census 内で測定
  可能）。
- 並走が活発（本日別レーンが K2400/K2405/K2406/K2407
  LAT4 系・K2401 INVARIANT・K2402/K2403 LOCALISATION を
  出版・16:46Z に K2420/K2421 再採番・17:4xZ に K2460
  撤回 + K2461 修正を確認）。push 前の最新 main 再取得と
  K 番号スキャンは必須——本回も push 直前のスキャンで
  K2407 が DIAG-VERTEX-PRODUCT（17:21Z）に取られたのを
  検出し K2408 へ再採番した（kit docstring の「K2407
  kit (provisional number)」は暫定番号のまま出版・3 回
  byte-identical 検証チェーン保持のため本文は不変・
  sha256 5fcc589f…）。K2404・K2408・K2409・K2410・K2411
  は本セッションで使用済み・次は K2412 以降（K2405 は
  LAT4-DIAG-ALLM・K2406 は DIAG-ACH-PARITY・K2407 は
  DIAG-VERTEX-PRODUCT が使用）。
