# N11 TSMI-MENU kit (K2404, long lane 1700z, 2026-12-15)

K2403 次課題 (c) の決着キット。K2403 で新最良単一 sound
順序となった TSMI（TSM exact per-side suffix bound 適用
interleave-k walk）12 変種を coordinator の per-group
adaptive menu（K2401 出版の (dm2, d2bucket) 等 5 グループ
化キー）へ組み込み、sound18 メニュー 891,317 をどれだけ
下回るかを census 内で測定する。測定は K2370〜K2403 と
同一の 229 合成局面（同一 LCG・568,836 ペア・126,518
未解決・NONE 28,682）の証明会計。census 生成・LCG・
band_walk_trace・inter_walk_trace・tsm_lists・
sound_hybrid_walk_trace・verify_cert は出版 K2401 kit
（tsm_walk.py・sha256 4d7218ae…）から、TSMI walk は出版
K2403 kit（tsm_inter.py・sha256 3551b7c6…）から verbatim。
新規は part O（34 変種測定・メニュー・pin）のみ。

## 内容

1. **sound30 メニュー（sound18 + TSMI12・主成果）**:
   (dm2, d2bucket) 76 グループで **880,656** = 出版
   sound18 メニュー 891,317 比 **−10,661（−1.2%）**。
   粗いキーでは大幅: dm2（11 グループ）**917,250**（−116,602・
   −11.3%）・g（10）**917,030**（−132,413・−12.6%）・
   wk（7）**891,284**（−14,865）・g_wk（31）**888,560**
   （−15,817）。TSMI の利得は per-group 適応が既に効いた
   fine キーでは限定的で、グループ化が粗いほど TSMI が
   グループ内を救済する構造。
2. **core4（merged・tsm_merged・tsmi_neg_1・tsmi_pos_1 の
   4 変種のみ）**: dm2 **917,346**（sound30 比 +96 のみ）・
   g **917,254**（+224）・wk 892,149（+865）・g_wk
   890,474（+1,914）・dm2_bucket 882,057（+1,401）。
   粗キーでは 4 変種で sound30 改善の 99.9% を回収
   （dm2 では TSMI 12 変種の追加価値が 96 walk 分のみ）。
   core6（+tsmhyb×2）は dm2_bucket 881,446（+790）。
3. **floors**: **sound30 floor 810,646**（sound18
   812,448 比 −1,802・sound15 812,573 比 −1,927）= sound
   族の新最良 floor。all34 floor 775,714・all22 777,516
   との差 +33,130 は非 sound 変種（SS/HYB）の per-pair
   優位で TSMI では未回収（K2402 で SS/HYB も sound と
   判定済みだが族の定義は出版どおり）。core4 floor
   841,387・core6 815,053。
4. **menu 分解（sound30・dm2_bucket）**: merged 1,541,607
   → メニュー 880,656 で **recoverable 660,951**
   （merged→floor ギャップ 730,961 の 90.4% を per-group
   適応で回収）・メニュー → floor 810,646 の
   **per-pair residual 70,010**。argmin30（first-winner）:
   closed は merged 15,371 が首位・certified は
   tsmhyb_neg 2,127 / tsmi_neg_1 965 / tsmhyb_pos 925 /
   tsm_merged 905・exhausted は tsmhyb_neg 443 /
   tsmhyb_pos 271 / inter_neg_1 22 / hybs_pos 3
   （TSMI は exhausted ペアでは argmin 0 件 = K2403 と
   同一観測）。
5. **argmin30 ヒストグラム（dm2_bucket・76 グループ）**:
   merged 26・tsm_merged 6・tsmhyb_neg 12・tsmhyb_pos 2・
   tsmi_neg_1 9・tsmi_neg_2 2・tsmi_neg_8 1・tsmi_pos_1 7・
   tsmi_pos_2 3・tsmi_pos_4 5・tsmi_pos_8 2・tsmi_pos_16 1。
   TSMI 系が 30/76 グループの first-winner。

## 検証層

- 全出版 pin 再現: pairs 568,836・unresolved 126,518・
  NONE 28,682・34 変種 totals（merged 1,541,607・
  tsmi_pos_1 917,356・tsmi_neg_1 919,565 等）・tt cost
  分解（closed/certified/exhausted）・floors pub17
  1,122,179 / sound18 812,448 / all22 777,516 / sound15
  812,573・tsmi12 hindsight 847,223・argmin15 ヒストグラ
  ム・all22 メニュー 5 キー全て（dm2 1,033,852・
  dm2_bucket 830,909・g 1,049,394・wk 862,385・g_wk
  858,825）・sound18 メニュー 5 キー（dm2 1,033,852・
  dm2_bucket 891,317・g 1,049,443・wk 906,149・g_wk
  904,377）・グループ数（dm2 11・dm2_bucket 76・g 10・
  wk 7・g_wk 31）。
- TSMIMENU_OK checks=3,385,780 failures=0・4 回実行
  byte-identical（run log sha256 2ad86dd7…・JSON sha256
  da079ed3…・stderr 空）・~20 s/run・決定論的 LCG・
  stdlib のみ・float 不使用。

## grade と開示

- 命題は全て computed 完全測定（229 合成局面・開示済み
  固定 seed LCG）。walk 会計は census への測定で普遍定数
  ではない。メニューは in-sample per-group 選択
  （first-winner 規約・開示）。coordinator 実運用の
  deployable 表とは別で、CV 検証は次課題。
- **11×11 空盤は UNKNOWN（不変）**。本 kit は証明会計の
  walk 順序改善であり、verdicts は不消費。
- check.py/build.py 未実行（repo checkout なし・慣例開示）。
  mount（bank/ledger/df-pn 環境）は scheduled task のため
  到達不可。

## ファイル

- scripts/tsmi_menu.py: kit 本体（出版 kit からの verbatim
  部 + part O 測定 driver・決定論的・stdlib のみ・float
  不使用）。
- output/tsmimenu-log.json: 全出力（totals・tt cost 分解・
  floors・menu 5 キー×8 family・分解・argmin15/30）。
- output/run{1,2,3}.log / .err: 3 回実行の run log（byte-
  identical）・stderr は空。
- MANIFEST-sha256: sha256 manifest。
