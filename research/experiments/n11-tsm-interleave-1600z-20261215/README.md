# N11 TSM-INTERLEAVE kit (K2403, long lane 1600z, 2026-12-15)

K2401 次課題 (c) の決着キット。出版 interleave-k walk
（K2398・peek 構造で sound）の fin/try_cert 境界チェックに
K2401 の TSM exact per-side suffix bound（A/B の厳密
suffix min/max）を適用した TSMI walk を測定する。interleave
は各 list の内部順序を保存するため、未消費 entry は常に
その側の list の連続 suffix であり、TSM bound が peek index
でそのまま適用できる。測定は K2370〜K2402 と同一の 229
合成局面（同一 LCG・568,836 ペア・126,518 未解決・NONE
28,682）の証明会計。census 生成・LCG は出版 K2402 kit から
verbatim、band_walk_trace（merged 参照）・inter_walk_trace・
tsm_lists・sound_hybrid_walk_trace（TSM-HYB）・verify_cert は
出版 K2401 kit（tsm_walk.py・sha256 4d7218ae…）から verbatim。
TSMI walk は出版 inter_walk_trace の hi_fin/lo_fin のみを
TSM bound に差し替えたもの（diff は docstring・tsm_lists
呼び出し・2 つの bound 本体のみ・残りは byte-identical）。

## 内容

1. **TSMI（主成果）**: TSM fin bound 適用 interleave-k walk。
   **最良は pos/k=1 の 917,356** = merged 1,541,607 比
   **−40.5%**・出版最良単一順序（interleave pos/1
   1,328,980）比 **−31.0%**・TSM-HYB 最良（pf 1,081,818）比
   **−15.2%**。neg/1 919,565。k 曲線は単調増加で k=32 は
   1,076,442/1,089,706（TSM-HYB 1,081,818/1,093,220 へ収束
   = K2398 の「粗交互は hybrid に退化」と整合）。
   分解（pos/1）: closed 459,977（merged 406,255・TSM-HYB
   620,602）+ certified 229,271（merged 733,096・TSM-HYB
   231,194）+ exhausted 228,108（merged 402,256・TSM-HYB
   228,328）。closed では merged を 13.2% 上回るのみで
   hybrid の phase-1 depth 問題（K2398: closed 過走査の
   84% が phase-1）を interleave 構造が回避し、certified は
   TSM-HYB を下回る。
2. **exhausted ゼロの維持**: merged が exhaust する 739 ペア
   は全 12 TSMI 変種で certified 終端（739/739）。TSMI の
   term 型は {closed, certified} のみ。
3. **TSMI <= inter（構成的・per-pair 機械検証）**: 同一
   interleave 構造内で exact bound は geometric bound より
   早く発火し、全 12 変種 × 28,682 ペアで **0 loss**
   （win 12,786〜27,537 / tie 残り）。per-side suffix 議論
   （各側の消費 prefix は交互順序に依らず同一・境界での
   極値も同一・ゆえに各側の fin 点は geo 以下）の実証。
4. **TSMI vs TSM-HYB**: per-pair では非支配（pos/1: win
   14,326 / tie 10,197 / loss 4,159・best12 vs hyb-best:
   13,811/12,596/2,275）だが、総計では全 12 変種が両
   TSM-HYB を大きく下回る。
5. **hindsight と floor**: TSMI-12 hindsight（per-pair min）
   **847,223**（all22 floor 777,516 との差 69,707）。
   **sound15 floor（merged + TSM-HYB×2 + TSMI×12・全
   sound）812,573** = 出版 sound18 floor 812,448 とほぼ
   同一（3 変種少ない sound 族で到達）。argmin15（first
   winner 規約・開示）: merged 15,374・tsmhyb_neg 5,766・
   tsmhyb_pos 3,914・tsmi 系 4,464。by merged term type:
   closed は merged 15,371 が首位、certified は tsmhyb_neg
   2,836/tsmhyb_pos 1,048/tsmi_neg_1 1,057、exhausted は
   tsmhyb_neg 465/tsmhyb_pos 274（TSMI は exhausted ペアで
   argmin 0 件 = 739 ペアは TSM-HYB の走査が僅かに安い）。

## 検証層

- 全出版 pin 再現: pairs 568,836・unresolved 126,518・
  NONE 28,682・merged 1,541,607（tt cnt 22,999/4,944/739・
  tt cost 406,255/733,096/402,256）・TSM-HYB 1,093,220/
  1,081,818（tt cost 633,698/231,194/228,328・620,602/
  232,969/228,247）・interleave neg/1 1,329,521・pos/1
  1,328,980。
- per-pair 機械検証（全 28,682 ペア × 27 walk）: merged と
  の closed 一致・全 closure で verify_cert・非 closed で
  最終極値一致・term 型有効・TSMI exhausted ゼロ・
  TSMI <= inter（0 loss）。
- TSMI_OK checks=2,208,537 failures=0・3 回実行
  byte-identical（run log sha256 3b33c98e…・JSON sha256
  3f6afcb2…・stderr 空）・~26 s/run・stdlib のみ・
  float 不使用・乱数は開示済み固定 seed LCG のみ。

## grade と開示

- 命題は全て computed 完全測定（229 合成局面・開示済み
  固定 seed LCG）。walk 会計は census への測定で普遍定数
  ではない。argmin15 は first-winner 規約（in-sample
  hindsight・開示）。
- **11×11 空盤は UNKNOWN（不変）**。本 kit は証明会計の
  walk 順序改善であり、verdicts は不消費。
- check.py/build.py 未実行（repo checkout なし・慣例開示）。
  mount（bank/ledger/df-pn 環境）は scheduled task のため
  到達不可。

## ファイル

- scripts/tsm_inter.py: kit 本体（出版 kit からの verbatim
  部 + TSMI walk + 測定 driver・決定論的・stdlib のみ・
  float 不使用）。
- output/tsmi-log.json: 全出力（totals・tt cost 分解・
  domination 表・hindsight/floor・argmin）。
- output/run{1,2,3}.log / .err: 3 回実行の run log（byte-
  identical）・stderr は空。
- MANIFEST-sha256: sha256 manifest。
