---
id: K2401
title: "K2398次課題(b)決着 TSM-WALK: per-side suffix fin bound の厳密化（A=(r4-d2)/4 の厳密性を用いた suffix A/B min/max）と sound 境界構造で phase-1 depth は closed ペアで 885,876→468,016（-47.2%）・TSM-HYB blanket 1,093,220/1,081,818（merged 比 -29.1/-29.8%・出版最良単一順序比 -18.6%）・TSM-MERGED 1,142,463（merged 比 -25.9%・exhausted 739→721 で 18 ペアが certificate 獲得）・22 変種 per-group メニューは (dm2,d2bucket) で 830,909（gap の 93.0% が per-group 回収可能・per-pair 残差 53,393）・出版 SS/HYB walk の境界 fin/cert チェックに潜在的自明性ギャャップを発見（consume 後評価でスキップ probe が bound 外・監査で occupied skip 23,929 件・improving 0 で census 上未顕現・merged/interleave は sound）"
kind: computation
status: computed
topics: [n11, pruning, certificates, measurement, walk-order, soundness, coordinator]
aliases: [TSMWALK, TSM-FIN-BOUND, SOUND-BOUNDARY, HYB-S, TSM-HYB, TSM-MERGED, BLANKET-WALK-MENU]
relations:
  - {type: extends, target: K2398, note: "次課題(b)決着: phase-1 depth の構造的削減と floor までの残りの walk 順序側回収量。kit（interleave.py）parts A〜M verbatim + part N"}
  - {type: depends_on, target: K2390, note: "phase-1-extended hybrid walk・tight-merged・per-side suffix bound の設計を前提"}
  - {type: related, target: K2389, note: "符号分割 sublist walk（SS）と fin 境界構造。SS/HYB の境界チェックの潜在ギャップは本項で発見・監査"}
  - {type: related, target: K2392, note: "a-priori 表の適応とは別軸の walk 順序適応。(dm2,d2bucket) blanket メニュー 830,909 が sound な単一構成候補"}
artifacts:
  - {path: research/experiments/n11-tsm-walk-1500z-20261215/scripts/tsm_walk.py, role: measurement, note: "K2398 kit verbatim + part N（N1 監査/N2 HYB-S・TSM-HYB・TSM-MERGED/N3 blanket メニュー・決定論的・stdlib のみ・float 不使用）"}
  - {path: research/experiments/n11-tsm-walk-1500z-20261215/output/tsmwalk-log.json, role: log, note: "TSMWALK_OK checks=18301995 failures=0・part N 全出力・3 回 byte-identical・stderr 空"}
  - {path: research/experiments/n11-tsm-walk-1500z-20261215/MANIFEST-sha256, role: manifest, note: "sha256 manifest"}
---

# TSM fin bounds, sound boundary structure, blanket walk-order menus (TSMWALK)

K2398 次課題 (b) の決着。測定は K2370〜K2398 と同一の
229 合成局面（同一 LCG・568,836 ペア・126,518 未解決・
NONE 28,682・tests 1,021,162）の証明会計。K2398 kit
（interleave.py）の parts A〜M を verbatim 再利用し、
part N を追加した。

## 命題

1. **SOUND-BOUNDARY AUDIT（computed・出版 SS/HYB walk の
   潜在的自明性ギャップ・新規発見）**: 出版
   split_walk_trace / hybrid_walk_trace は probe を
   consume（idx += 1）した後に境界 fin/try_cert チェックを
   走らせ、その suffix bound は consume 後 index から始まる。
   したがって発火時にスキップされる probe（consumed
   unprobed）は bound の被覆から外れ、|B| が残り suffix max
   を超える（または A が次クラスの a4min を下回る）occupied
   probe が極値を更新する可能性が原理的に残る。出版 merged
   walk（境界チェックは probe 前・suffix は境界エントリを
   含む）と出版 interleave walk（peek 構造）は sound。
   機械検証（closed 一致・最終極値一致・verify_cert）は
   顕現を捕捉するため census 上では未顕現（出版 failures=0
   と整合）。part N の計装複製 walk（57,364 walk）による
   直接監査: **skips 65,230（fin 53,927・cert 11,303）・
   on-board 50,739・occupied 23,929（ギャップは live）・
   improving-at-skip 0・improving-final 0**。occupied
   probe のスキップは日常的に起きているが、この census
   では一度も極値を変えない。その構造的理由（幾何 bound
   とクラス境界の暗黙の相互作用の可能性）は open question
   【→ K2402 で決着: CHAIN/THALES-SKIP/UNREACHABLE の
   3 場合で全 skip-capable 境界を被覆、occupied skip
   23,929 は全て構造的に dominated で D 非依存に sound】。
2. **HYB-S（computed・sound 修正の単離）**: 同じ geometric
   bound を fetched probe の index で評価すると、スキップ
   された probe は bound 内に入る（sound）。blanket
   1,898,727（nf）/1,901,726（pf）= 出版 HYB 比
   +29,024/+28,939 が自明化の代償。per-pair 優越なし
   （hybs_vs_hyb 0/16,691/11,991 win/tie/loss）。closed
   21,076/22,999 ペアで merged より高い。
3. **TSM fin bound（computed・K2398(b) 主目的の phase-1
   depth 削減）**: A = (r4 - d2)/4 が厳密（r4 = 4A + d2）
   であることから、出版 bound の hi <= a4min/(4·sufB) は
   「残り全 probe の A/B の下界」であり、これを A/B の
   厳密 suffix min/max（sufMin_pos/sufMax_neg・per-(dx,dy)
   memo・出版 suffix 配列と同一の会計基盤・occupied は
   listed の部分集合で sound）に置き換える。TSM-HYB
   （sound 境界 + TSM bound）: **blanket 1,093,220（nf）/
   1,081,818（pf）= merged 1,541,607 比 -29.1/-29.8%・
   出版最良単一順序（interleave pos/1 1,328,980）比
   -18.6%・出版 HYB 1,869,703/1,872,787 比 -41.5/-42.2%**。
   constructive 優越（per-pair 機械検証）: tsm <= hybs
   （27,544/1,138/**0 loss**）。**phase-1 depth（closed
   ペア）: 出版 885,876/890,605 → HYB-S 911,579/916,223
   → TSM 468,016/457,068（出版比 -47.2/-48.7%）**。
   closed 費用 633,698/620,602（出版 HYB 1,051,558/
   1,054,139 比 -39.7%・merged 406,255 との過走査は
   +147,691 に縮小・tsm_gt_merged は 16,330/22,999 ペア）。
   certified 費用 231,194/232,969（出版 HYB 571,475/
   571,951 比 -59.5%・merged 733,096 比 -68.4%）。
   exhausted は 228,328/228,247（ゼロではない: TSM-HYB
   の phase-2 は fin を待たず閉鎖/認証のみ走査するため）。
   certified ペアの phase-1 も 280,366/299,083（HYB-S）→
   109,066/120,205（TSM）。
4. **TSM-MERGED（computed）**: merged 順序の認証を
   per-side exact bound に強化（境界チェックは出版 merged
   と同じ probe 前・suffix 内含構造なので閉鎖点は完全一致
   ・closed 費用一致を per-pair 機械検証）。
   **blanket 1,142,463 = merged 1,541,607 比 -25.9%**
   （tight-merged 1,541,012 比 -25.9%・優越 4,782/901/
   0）。certified 333,984（merged 733,096 比 -54.4%）。
   **exhausted 739 → 721: 18 ペアが full walk から
   certificate を獲得**（tight-merged と同数・認証時点は
   大幅に早い）。certified 総数 4,962 は tight-merged と
   一致。
5. **BLANKET WALK-ORDER MENUS（computed・K2398(b) の分解
   定量）**: 22 変種（5 出版 + 12 interleave + 2 HYB-S +
   2 TSM-HYB + 1 TSM-MERGED）の per-group hindsight-best
   単一順序選択（in-sample・開示）。**(dm2, d2bucket)
   76 グループ: all22 830,909（merged 1,541,607 比
   -710,698・all22 floor 777,516 との per-pair 残差は
   53,393 = gap 764,091 の 93.0% が per-group 選択で回収
   可能）**。wk 7 グループ 862,385（-679,222）・(g,wk)
   31 グループ 858,825・dm2 11 グループ 1,033,852・g
   10 グループ 1,049,394。sound18 メニュー（出版 SS/HYB
   4 変種を除く sound のみ）は (dm2,bucket) 891,317。
   floors: pub17 1,122,179（pin）→ sound18 812,448 →
   **all22 777,516**。per-pair argmin（all22・by merged
   term type）: closed は ss_nf 13,936 + merged 8,947（
   22,883/22,999）・certified は tsm_nf 2,808 + tsm_pf
   1,199 + tsm_merged 908（4,944 中 4,911 を TSM 系が
   最良）・exhausted は tsm 681/739。**K2398(b) の答え:
   walk 順序側（per-group a-priori 選択）で gap の大部分
   が回収可能で、per-pair 選択の領分は (dm2,bucket) で
   53,393 のみ。ただし closed ペアの per-pair 最良は
   ss_nf（潜在ギャップ持ち）で、sound 制約下の closed
   per-group 最良は merged/tsm 系**。

## 検証層

- parts A〜M verbatim で全出版 pin 再現（part M walk
  totals・interleave 12 変種・hindsight 1,248,120・
  floor17 1,122,179・closed/certified 構造・ext5 メニュー・
  phase-1 885,876/890,605・tight-merged 1,541,012）。
- part N per-pair 機械検証: 全 22 変種で closed 一致・
  非 closed で最終極値一致・全 closure で verify_cert・
  term 型有効・TSM-HYB/TSM-MERGED の closed/certified 以外
  の終端なし・tsm <= hybs（0 loss）・tsm_merged <= merged
  （0 loss・closed 費用一致）・phase-1 mirror の prefix 性
  （fin なら <= total・term なら == total）・監査の
  improving_final == 0。
- TSMWALK_OK checks=18,301,995 failures=0・3 回実行
  byte-identical（run log sha256 cfda8464…・JSON sha256
  99f2491b…・stderr 空）・~178 s/run・stdlib のみ・
  float 不使用・乱数は開示済み固定 seed LCG のみ。

## grade と次課題

- grade: 命題 1〜5 は computed 完全測定（229 合成局面・
  開示済み固定 seed LCG）。walk 会計は census への測定で
  普遍定数ではない。per-group メニューは hindsight
  （in-sample census fit）。
- 意義: (i) K2398(b) に完全定量回答——per-side suffix
  fin bound の厳密化（TSM）で phase-1 depth は半減し、
  単一 sound 順序として TSM-HYB が出版最良単一順序を
  18.6% 下回る。(ii) TSM-MERGED は merged 順序の認証を
  25.9% 安くし、exhausted ペア 18 件を certificate に
  変換する（certificate 基盤の直接の増強）。(iii) walk
  順序適応の理論上限は all22 floor 777,516 で、その 93%
  は (dm2,bucket) per-group 選択で回収可能——coordinator
  の walk 順序選択は per-group 表で十分。(iv) 出版 SS/HYB
  walk の境界チェックに潜在ギャップを発見したが、census
  上は未顕現（improving 0/23,929 occupied skip）で、
  出版測定値はそのまま有効。証明級の利用には HYB-S/
  TSM 系（sound）を使うべき。
- 開示: **11×11 空盤は UNKNOWN（不変）**・verdicts 不消費・
  check.py/build.py 未実行（repo checkout なし・慣例開示）・
  mount（bank/ledger/df-pn 環境）は scheduled task のため
  到達不可。
- 次課題:
  (a) 実 df-pn 探索局面での TSM-HYB/TSM-MERGED の再フィッ
      トと coordinator 実証（mount 必須・K2378(a)〜K2398(a)
      と統合）。TSM bound は実装変更が小さい（suffix 配列
      の A/B min/max への差し替え）で実 df-pn への移植が
      容易な構造改善。
  (b) occupied skip 23,929 件が一度も improving にならない
      構造的理由の解明（幾何 bound と r4 クラス境界の関係・
      定理なら出版 SS/HYB の証明ギャップは閉じる）
      【→ K2402 で決着】。
  (c) TSM を interleave-k walk の fin チェックへ適用
      （k=1 は closed で merged 的・certified/exhausted で
      hybrid 的な単一順序だったが、TSM-HYB が既に両方で
      上回るため優先度は下がる・census 内で測定可能）
      【→ K2403 で決着: TSMI pos/1 917,356 = TSM-HYB 比
      −15.2% の新最良単一 sound 順序・exhausted ゼロ維持】。
  (d) TSM-HYB の phase-2 も fin を待たない設計の再検討
      （exhausted 228,328/228,247 の残り・phase-2 の
      早期認証は per-side bound の更なる活用余地）。
