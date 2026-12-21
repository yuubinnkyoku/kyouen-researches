---
id: K2404
title: "K2403次課題(c)決着 TSMI-MENU: TSMI 12変種をcoordinatorのper-group adaptive menuへ組み込むとsound30メニュー(dm2,d2bucket)は880,656=出版sound18メニュー891,317比−10,661（−1.2%）で、粗キーではdm2 917,250（−11.3%）・g 917,030（−12.6%）・wk 891,284・g_wk 888,560。core4（merged・tsm_merged・tsmi_neg_1・tsmi_pos_1のみ）は粗キーでsound30改善の99.9%を回収（dm2 +96・g +224）。sound30 floor 810,646はsound族新最良（sound18 812,448比−1,802）だがall22 floor 777,516との差+33,130は非sound変種のper-pair優位でTSMIでは未回収。merged→menu回収660,951（ギャップの90.4%）・per-pair residual 70,010"
kind: computation
status: computed
topics: [n11, walk-order, pruning, certificates, measurement, coordinator, menu]
aliases: [TSMI-MENU, SOUND30-MENU, CORE4-MENU, SOUND30-FLOOR]
relations:
  - {type: extends, target: K2403, note: "次課題(c)決着: TSMI系のper-groupメニューへの組み込み。fineキー(dm2,d2bucket)ではsound18比−1.2%に留まるが、粗いグループ化キーほどTSMIのグループ内救済が効きdm2で−11.3%・gで−12.6%"}
  - {type: extends, target: K2401, note: "per-group adaptive menu測定（K2401 part N）のTSMI拡張。all22メニュー5キー・グループ数（dm2 11・dm2_bucket 76・g 10・wk 7・g_wk 31）全pin再現"}
  - {type: related, target: K2398, note: "per-group menuが全interleave変種を全グループで支配した観測のTSMI版。TSMI系は76グループ中30グループのfirst-winner"}
  - {type: related, target: K2392, note: "coordinatorのper-group表候補としてcore4（4変種）が粗キーで十分なことを特定"}
artifacts:
  - {path: research/experiments/n11-tsmi-menu-1700z-20261215/scripts/tsmi_menu.py, role: measurement, note: "出版K2401 kit（tsm_walk.py・sha256 4d7218ae…）のcensus生成・walk系verbatim + 出版K2403 kit（tsm_inter.py・sha256 3551b7c6…）のTSMI walk verbatim + 新規part O（34変種測定・5キー×8familyメニュー・pin）・決定論的・stdlibのみ・float不使用"}
  - {path: research/experiments/n11-tsmi-menu-1700z-20261215/output/tsmimenu-log.json, role: log, note: "TSMIMENU_OK checks=3,385,780 failures=0・totals・tt cost分解・floors・menus 5キー×8family・分解・argmin15/30・4回byte-identical・stderr空"}
  - {path: research/experiments/n11-tsmi-menu-1700z-20261215/MANIFEST-sha256, role: manifest, note: "sha256 manifest"}
---

# TSMI per-group adaptive menu (TSMI-MENU)

K2403 次課題 (c) の決着。K2403 で新最良単一 sound 順序と
なった TSMI（TSM exact per-side suffix bound 適用
interleave-k walk・pos/1 = 917,356）12 変種を、K2401 が
出版した coordinator の per-group adaptive menu
（グループ毎に in-sample 最良変種を選択）へ組み込み、
出版 sound18 メニュー（merged + interleave×12 + hybs×2 +
tsmhyb×2 + tsm_merged の 18 変種）891,317 をどれだけ
下回るかを測定する。測定は K2370〜K2403 と同一の 229
合成局面（同一 LCG・568,836 ペア・126,518 未解決・NONE
28,682）の証明会計で、census 内で完結する。

## 命題

1. **sound30 メニュー（computed）**: sound18 + TSMI×12
   の 30 変種 per-group メニューは (dm2, d2bucket) 76
   グループで **880,656** = 出版 sound18 メニュー
   891,317 比 **−10,661（−1.2%）**。粗いキーでは大幅:
   dm2（11 グループ）**917,250**（sound18 1,033,852 比
   **−116,602・−11.3%**）・g（10）**917,030**（1,049,443
   比 **−132,413・−12.6%**）・wk（7）**891,284**
   （906,149 比 −14,865）・g_wk（31）**888,560**
   （904,377 比 −15,817）。TSMI の利得は per-group 適応が
   既に効いている fine キーでは限定的で、グループ化が
   粗いほど TSMI がグループ内の高コストペアを救済する。
   参照: 単一最良 TSMI pos/1 は 917,356 で、dm2 メニュー
   917,250 はこれをも下回る（グループ混合の効果）。
2. **core4（computed・coordinator 実装の実質）**: merged・
   tsm_merged・tsmi_neg_1・tsmi_pos_1 の **4 変種のみ**で
   dm2 **917,346**（sound30 比 +96 のみ）・g **917,254**
   （+224）・wk 892,149（+865）・g_wk 890,474（+1,914）・
   dm2_bucket 882,057（+1,401）。粗キーでは 4 変種で
   sound30 改善の 99.9% を回収する（dm2 では TSMI 12
   変種の追加価値が 96 walk 分のみ = k=1 の両 sign で
   ほぼ飽和）。core6（+tsmhyb×2）は dm2_bucket
   881,446（+790）。coordinator が保持すべき表は粗キー
   用に core4・fine キー用に sound30（または core6）で
   十分。
3. **floors（computed）**: **sound30 floor（30 変種
   per-pair min）810,646** = sound 族の新最良 floor
   （sound18 812,448 比 −1,802・sound15 812,573 比
   −1,927）。all34 floor 775,714・all22 777,516 との差
   **+33,130** は非 sound 変種（SS/HYB・K2402 で sound
   と判定済みだが族の定義は出版どおり）の per-pair 優位
   で、TSMI では未回収。core4 floor 841,387・core6
   815,053（floor は変種追加に単調）。
4. **menu 分解（computed・sound30・dm2_bucket）**:
   merged 1,541,607 → メニュー 880,656 の **recoverable
   660,951**（merged→floor ギャップ 730,961 の 90.4% を
   per-group 適応で回収）・メニュー → floor 810,646 の
   **per-pair residual 70,010**。argmin30（first-winner
   規約・in-sample 開示）by merged term type: closed は
   merged 15,371 が首位・certified は tsmhyb_neg 2,127 /
   tsmi_neg_1 965 / tsmhyb_pos 925 / tsm_merged 905
   （TSMI が certified 4,944 中 965 を奪取）・exhausted
   は tsmhyb_neg 443 / tsmhyb_pos 271 / inter_neg_1 22 /
   hybs_pos 3（TSMI は exhausted ペアで argmin 0 件 =
   K2403 と同一観測・739 ペアは TSM-HYB の走査が僅かに安い）。
5. **argmin30 ヒストグラム（computed・dm2_bucket・76
   グループ）**: merged 26・tsm_merged 6・tsmhyb_neg 12・
   tsmhyb_pos 2・tsmi_neg_1 9・tsmi_neg_2 2・tsmi_neg_8 1・
   tsmi_pos_1 7・tsmi_pos_2 3・tsmi_pos_4 5・tsmi_pos_8 2・
   tsmi_pos_16 1。**TSMI 系が 30/76 グループの
   first-winner**（k=1 が 16・k=2 が 5・k=4 が 5・k=8 が
   3・k=16 が 1）。

## 検証層

- 全出版 pin 再現: pairs 568,836・unresolved 126,518・
  NONE 28,682・34 変種 totals（merged 1,541,607・
  tsmi_pos_1 917,356・tsmi_neg_1 919,565・tsm_merged
  1,142,463・tsmhyb_pos 1,081,818・tsmhyb_neg 1,093,220・
  inter_pos_1 1,328,980・hyb_nf 1,869,703 等）・tt cost
  分解（merged 406,255/733,096/402,256・TSM-HYB・TSMI）・
  floors（pub17 1,122,179・sound18 812,448・all22
  777,516・sound15 812,573）・tsmi12 hindsight 847,223・
  argmin15 ヒストグラム・all22 メニュー 5 キー（dm2
  1,033,852・dm2_bucket 830,909・g 1,049,394・wk 862,385・
  g_wk 858,825）・sound18 メニュー 5 キー（dm2_bucket
  891,317 等）・グループ数（dm2 11・dm2_bucket 76・g 10・
  wk 7・g_wk 31）。
- TSMIMENU_OK checks=3,385,780 failures=0・4 回実行
  byte-identical（run log sha256 2ad86dd7…・JSON sha256
  da079ed3…・stderr 空）・~20 s/run・決定論的 LCG・
  stdlib のみ・float 不使用・乱数は開示済み固定 seed LCG
  のみ。

## grade と次課題

- grade: 命題 1〜5 は computed 完全測定（229 合成局面・
  開示済み固定 seed LCG）。walk 会計は census への測定で
  普遍定数ではない。メニューは in-sample per-group 選択
  （first-winner 規約・開示）で、coordinator 実運用の
  deployable 表とは別。
- 意義: (i) K2403(c) に定量回答——TSMI 系のメニュー価値
  は fine キーでは −1.2% に留まり、粗キー（グループ情報
  が少ない実運用側）で −11〜13% と大きい。(ii) core4 の
  発見は coordinator の実装コストを 30 変種から 4 変種へ
  削減しつつ粗キー改善の 99.9% を保持する。(iii) sound30
  floor 810,646 は sound 族の新最良で、per-pair residual
  70,010 が次の削減余地の定量上限。
- 開示: **11×11 空盤は UNKNOWN（不変）**・verdicts 不消費・
  check.py/build.py 未実行（repo checkout なし・慣例開示）・
  mount（bank/ledger/df-pn 環境）は scheduled task のため
  到達不可。
- 次課題: (a) core4/sound30 メニューの CV 検証（K2394 の
  nested CV 手法を core4 表へ適用・in-sample 選択の
  過適応を定量・census 内で測定可能）【→ K2408 で決着:
  fineキー(dm2,d2bucket)は+0.5%の楽観のみで汎化（sound30
  cv_menu 885,600・OOS利得はin-sample利得の86.5%を保持）。
  粗キー(dm2)の単一順序へのin-sample優位（sound30 −106）は
  CV下で反転（+316）し粗キーのdeployable選択は単一
  tsmi_pos_1。メニュー間優位（TSMI系 vs sound18）はCV後も
  不変】。(b) K2401(d)/K2403(b) phase-2 fin 待ち設計
  （exhausted 739 ペアの cert bound による早期認証・
  census 内測定可能）。(c) 実 df-pn 探索局面での core4 表
  再フィット（mount 必須・K2401(a)/K2403(a) と統合）。
