# 2026-12-15 long-lane: TSMI-MENU + TSMI-CV (1700z)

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
- 11×11 空盤は UNKNOWN 維持・verdicts 不消費・check.py/
  build.py は repo checkout なし（慣例開示）・mount 不可。

## 引き継ぎ

- 次課題は K2408 item 参照: (a) K2401(d)/K2403(b)/K2404(b)
  phase-2 fin 待ち設計（exhausted 739 ペアの cert bound
  による早期認証・census 内測定可能）(b) 実 df-pn 探索
  局面での core4 表（fine キー）+ 単一 tsmi_pos_1（粗
  キー）の再フィット（mount 必須・K2401(a)/K2403(a)/
  K2404(c) と統合）(c) fold 分割の感度解析（seed 分割・
  fill 分割・leave-one-position-out）と empty_train
  グループの解剖（census 内測定可能）。
- 並走が活発（本日別レーンが K2400/K2405/K2406/K2407
  LAT4 系・K2401 INVARIANT・K2402/K2403 LOCALISATION を
  出版・16:46Z に K2420/K2421 再採番）。push 前の最新 main
  再取得と K 番号スキャンは必須——本回も push 直前の
  スキャンで K2407 が DIAG-VERTEX-PRODUCT（17:21Z）に
  取られたのを検出し K2408 へ再採番した（kit docstring
  の「K2407 kit (provisional number)」は暫定番号のまま
  出版・3 回 byte-identical 検証チェーン保持のため本文
  は不変・sha256 5fcc589f…）。K2404・K2408 は本セッ
  ションで使用済み・次は K2409 以降（K2405 は LAT4-
  DIAG-ALLM・K2406 は DIAG-ACH-PARITY・K2407 は DIAG-
  VERTEX-PRODUCT が使用）。
