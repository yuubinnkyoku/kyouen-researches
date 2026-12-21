---
id: K2403
title: "K2401次課題(c)決着 TSM-INTERLEAVE: 出版interleave-k walk（peek構造・sound）のfin/try_cert境界チェックにTSM exact per-side suffix boundを適用するとTSMI pos/1は917,356=merged比−40.5%・出版最良単一順序比−31.0%・TSM-HYB最良比−15.2%で新最良単一sound順序。TSMI<=interは全12変種×28,682ペアで0 loss（構成的・per-side suffix議論の実証）・exhaustedゼロ維持（739/739がcertified終端）・closed 459,977/certified 229,271/exhausted 228,108でhybridのphase-1 depth問題を回避・TSMI-12 hindsight 847,223・sound15 floor 812,573（出版sound18 floor 812,448に3変種少ないsound族で到達）"
kind: computation
status: computed
topics: [n11, walk-order, pruning, certificates, measurement, soundness, coordinator]
aliases: [TSMI, TSM-INTERLEAVE, EXACT-BOUND-INTERLEAVE, SOUND15-FLOOR]
relations:
  - {type: extends, target: K2401, note: "次課題(c)決着: TSM boundをinterleave-k finチェックへ適用。TSM-HYBが既に両方で上回るため優先度は下がっていたが、interleaveのexhaustedゼロ性質との組み合わせでTSM-HYBをさらに15.2%下回る新最良単一sound順序"}
  - {type: extends, target: K2398, note: "interleave-k walk（peek構造）へのexact bound適用。k曲線は単調増加でk=32はTSM-HYBへ収束=粗交互のhybrid退化と整合"}
  - {type: related, target: K2402, note: "SKIP-SOUNDNESS定理で出版SS/HYBのconsume-then-checkは全Dでsoundと確定済み。本項のTSMIはpeek構造で元よりsound"}
  - {type: related, target: K2392, note: "walk順序適応の新候補。coordinatorのper-group表にTSMI系を追加する余地"}
artifacts:
  - {path: research/experiments/n11-tsm-interleave-1600z-20261215/scripts/tsm_inter.py, role: measurement, note: "出版K2401/K2402 kitからcensus生成・band_walk_trace・inter_walk_trace・tsm_lists・sound_hybrid_walk_trace・verify_certをverbatim + TSMI walk（inter_walk_traceのhi_fin/lo_finのみTSM boundへ差し替え・残りbyte-identical）+ 測定driver・決定論的・stdlibのみ・float不使用"}
  - {path: research/experiments/n11-tsm-interleave-1600z-20261215/output/tsmi-log.json, role: log, note: "TSMI_OK checks=2,208,537 failures=0・totals・tt cost分解・domination表・hindsight/floor・argmin・3回byte-identical・stderr空"}
  - {path: research/experiments/n11-tsm-interleave-1600z-20261215/MANIFEST-sha256, role: manifest, note: "sha256 manifest"}
---

# TSM-exact-bound interleave walk (TSMI)

K2401 次課題 (c) の決着。出版 interleave-k walk は両側の
sign-split probe list を k r4 クラス毎に交互走査し、probe
を consume する前に境界 fin/try_cert チェックを評価する
（peek 構造・sound）。interleave は各 list の内部順序を
保存するため、未消費 entry は常にその側の list の連続
suffix であり、K2401 の TSM exact per-side suffix bound
（A/B の厳密 suffix min/max・peek index で評価）がそのまま
適用できる。測定は K2370〜K2402 と同一の 229 合成局面
（同一 LCG・568,836 ペア・126,518 未解決・NONE 28,682）。

## 命題

1. **TSMI（computed・新最良単一 sound 順序）**: TSM fin
   bound 適用 interleave-k walk の最良は **pos/k=1 の
   917,356** = merged 1,541,607 比 **−40.5%**・出版最良単一
   順序（interleave pos/1 1,328,980）比 **−31.0%**・
   TSM-HYB 最良（pf 1,081,818）比 **−15.2%**。neg/1 は
   919,565。k 曲線は単調増加: k=2 924,777/929,666・k=4
   980,403/988,976・k=8 1,050,011/1,062,003・k=16
   1,072,348/1,085,313・k=32 1,076,442/1,089,706（TSM-HYB
   1,081,818/1,093,220 へ収束 = K2398 の「粗交互は順次
   hybrid に退化」と整合）。分解（pos/1・by merged term
   type）: **closed 459,977**（merged 406,255・TSM-HYB
   620,602）+ **certified 229,271**（merged 733,096・
   TSM-HYB 231,194）+ **exhausted 228,108**（merged
   402,256・TSM-HYB 228,328）。closed では merged を 13.2%
   上回るのみで、hybrid walk の closed 過走査の正体だった
   phase-1 depth 問題（K2398: 片側 closed 費の 84% が
   phase-1）を interleave の交互構造が回避する。certified
   は TSM-HYB（231,194/232,969）をも下回る。
2. **exhausted ゼロの維持（computed）**: merged が exhaust
   する 739 ペアは全 12 TSMI 変種で certified 終端
   （739/739）。TSMI の term 型は {closed, certified} のみ
   （両側 exhaust 時の try_cert が必ず発火する出版
   interleave 構造の性質が TSM bound でも不変）。
3. **TSMI <= inter（computed・構成的優越）**: 同一
   interleave 構造内で exact suffix bound は geometric
   bound（a4min/(4·sufB)）より早く発火する。per-side
   suffix 議論（各側の消費 prefix は交互順序に依らず同一
   ・境界での極値も同一・ゆえに各側の fin 点は geo の
   それ以下）を実証: 全 12 変種 × 28,682 ペアで **0
   loss**（win 12,786〜27,537 / tie 残り）。
4. **TSMI vs TSM-HYB（computed・非支配）**: per-pair では
   支配関係なし（pos/1 vs tsmhyb_pos: win 14,326 / tie
   10,197 / loss 4,159・best12 vs hyb-best: 13,811/12,596/
   2,275）だが、総計では全 12 TSMI 変種が両 TSM-HYB を
   大きく下回る。exhausted ペア（739）では TSM-HYB の走査
   が僅かに安い（argmin 0 件）。
5. **hindsight と floor（computed）**: TSMI-12 hindsight
   （per-pair min）**847,223**（all22 floor 777,516 との
   差 69,707）。**sound15 floor（merged + TSM-HYB×2 +
   TSMI×12・全 sound）812,573** = 出版 sound18 floor
   812,448 とほぼ同一（3 変種少ない sound 族で到達）。
   argmin15（first-winner 規約・in-sample 開示）: merged
   15,374・tsmhyb_neg 5,766・tsmhyb_pos 3,914・tsmi 系
   4,464。by merged term type: closed は merged 15,371 が
   首位・certified は tsmhyb_neg 2,836/tsmhyb_pos 1,048/
   tsmi_neg_1 1,057・exhausted は tsmhyb_neg 465/
   tsmhyb_pos 274。

## 検証層

- 全出版 pin 再現: pairs 568,836・unresolved 126,518・
  NONE 28,682・merged 1,541,607（tt cnt 22,999/4,944/739・
  tt cost 406,255/733,096/402,256）・TSM-HYB 1,093,220/
  1,081,818（tt cost 633,698/231,194/228,328・620,602/
  232,969/228,247）・interleave neg/1 1,329,521・pos/1
  1,328,980。
- per-pair 機械検証（全 28,682 ペア × 27 walk）: merged
  との closed 一致・全 closure で verify_cert・非 closed
  で最終極値一致・term 型有効・TSMI exhausted ゼロ・
  TSMI <= inter（0 loss）。
- TSMI_OK checks=2,208,537 failures=0・3 回実行
  byte-identical（run log sha256 3b33c98e…・JSON sha256
  3f6afcb2…・stderr 空）・~26 s/run・stdlib のみ・
  float 不使用・乱数は開示済み固定 seed LCG のみ。

## grade と次課題

- grade: 命題 1〜5 は computed 完全測定（229 合成局面・
  開示済み固定 seed LCG）。walk 会計は census への測定で
  普遍定数ではない。argmin15 は first-winner 規約の
  in-sample hindsight。
- 意義: (i) K2401(c) に定量回答——TSM bound は interleave
  walk にもそのまま適用でき、単一 sound 順序として TSMI
  pos/1 が TSM-HYB を 15.2% 下回る新最良。(ii) TSMI <=
  inter の 0 loss は per-side suffix 議論の構成的実証で、
  今後の bound 設計（phase-2 の早期認証など）にも使える
  議論の型。(iii) sound15 floor 812,573 は sound18 floor
  に 3 変種少ない族で到達——coordinator の per-group 表
  は TSMI 系を含む小さな sound 族で十分。
- 開示: **11×11 空盤は UNKNOWN（不変）**・verdicts 不消費・
  check.py/build.py 未実行（repo checkout なし・慣例開示）・
  mount（bank/ledger/df-pn 環境）は scheduled task のため
  到達不可。
- 次課題: (a) 実 df-pn 探索局面での TSMI 再フィットと
  coordinator 実証（mount 必須・K2401(a) と統合・TSMI の
  実装変更も suffix A/B min/max 差し替えのみで小さい）。
  (b) K2401(d) phase-2 fin 待ち設計（exhausted 739 ペアの
  走査は TSMI でも 228,108 で、TSM-HYB の 228,328 と同水準
  ——cert bound による早期認証が残る削減余地）。
  (c) TSMI の per-group メニューへの組み込み
  （(dm2,d2bucket) 表への TSMI 系追加で sound18 メニュー
  891,317 をどれだけ下回るか・census 内で測定可能）
  【→ K2404 で決着: sound30 メニュー 880,656（−1.2%）・
  粗キー dm2 −11.3%/g −12.6%・core4（4 変種）で粗キー
  改善の 99.9% を回収・sound30 floor 810,646 が sound 族
  新最良】。
