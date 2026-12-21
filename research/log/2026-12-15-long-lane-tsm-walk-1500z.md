# 2026-12-15 long-lane: TSM-WALK (1500z)

## 経緯

前回長期レーン（K2398 INTERLEAVE, 1145z）の次課題(b)「phase-1 depth
の構造的削減と floor までの残りの walk 順序側回収量」に対し、
K2398 kit（interleave.py・parts A〜M）を verbatim 再利用した
part N 追加で決着した。

## 本回の成果（K2401）

1. **出版 SS/HYB walk の潜在的自明性ギャップ発見（SOUND-BOUNDARY
   AUDIT）**: 出版 split_walk_trace / hybrid_walk_trace は probe を
   consume した後に境界 fin/try_cert チェックを評価するため、
   発火時のスキップ probe は suffix bound の被覆外になる。出版
   merged（probe 前チェック）と interleave（peek）は sound。
   計装複製 walk 57,364 本の直接監査: skips 65,230（fin 53,927・
   cert 11,303）・on-board 50,739・occupied 23,929・
   improving-at-skip 0・improving-final 0。census 上未顕現
   （出版 failures=0 と整合）で出版測定値は有効のまま。
   occupied skip が一度も improving にならない構造的理由は open。
2. **HYB-S**: 同じ geometric bound を fetched probe の index で
   評価する sound 修正を単離。blanket 1,898,727/1,901,726
   （出版 HYB 比 +29,024/+28,939 が自明化の代償）。
3. **TSM fin bound（主目的）**: A=(r4-d2)/4 の厳密性から出版 bound
   の hi<=a4min/(4·sufB) を per-side suffix A/B min/max
   （sufMin_pos/sufMax_neg・per-(dx,dy) memo）に置き換え。
   TSM-HYB blanket **1,093,220/1,081,818**（merged 1,541,607 比
   -29.1/-29.8%・出版最良単一順序 1,328,980 比 -18.6%）。
   constructive 優越 tsm<=hybs（0 loss）。**phase-1 depth（closed
   ペア）: 885,876→468,016（-47.2%）**。closed 費用 633,698
   （出版 HYB 比 -39.7%）。certified 費用 231,194（-59.5%）。
4. **TSM-MERGED 1,142,463**（merged 比 -25.9%・closed 費用は
   per-pair 一致）・**exhausted 739→721: 18 ペアが certificate
   を獲得**（certificate 基盤の直接増強）。
5. **BLANKET WALK-ORDER MENUS**: 22 変種の per-group hindsight-best
   単一順序選択。(dm2,d2bucket) 76 グループで **830,909**
   （gap 764,091 の 93.0% が per-group 回収可能・per-pair 残差
   53,393 のみ）。floors: pub17 1,122,179(pin)→sound18
   812,448→all22 777,516。per-pair argmin は certified 4,944 中
   4,911 を TSM 系が最良。K2398(b) の答え: walk 順序側の適応は
   per-group 表で十分。

## 検証

- kit: TSMWALK_OK checks=18,301,995・failures=0・3 回 byte-identical
  （run log sha256 cfda8464…・JSON sha256 99f2491b…・stderr 空・
  ~178s/run・決定論的 LCG・stdlib のみ・float 不使用）。
- parts A〜M verbatim で全出版 pin 再現（merged/ss_nf/ss_pf/hyb_*
  /interleave 12 変種/hindsight/floor17/closed/certified/
  tight-merged/exhausted）。
- part N per-pair 機械検証: 全 22 変種で closed 一致・非 closed
  最終極値一致・全 closure で verify_cert・term 型有効・
  tsm<=hybs 0 loss・tsm_merged<=merged 0 loss・phase-1 mirror
  prefix 性・improving_final==0。
- 11×11 空盤は UNKNOWN 維持・verdicts 不消費・check.py/build.py
  は repo checkout なし（慣例開示）・mount（bank/ledger/df-pn
  環境）は scheduled task のため到達不可。

## 引き継ぎ

- 次課題は K2401 item 参照: (a) 実 df-pn 探索局面への TSM 移植
  （suffix 配列の A/B min/max 差し替えで実装変更小・mount 必須）
  (b) occupied skip 23,929 が improving 0 の構造的理由の解明
  （定理なら出版 SS/HYB の証明ギャップが閉じる）
  (c) TSM を interleave-k fin チェックへ適用（優先度低下）
  (d) TSM-HYB phase-2 の fin 待ち設計の再検討。
- 並走が活発（本日 K2370〜K2400）。push 前の最新 main 再取得と
  K 番号スキャンは必須。大ファイル（tsmwalk-log.json 1,093,818B）
  は read_file 64KB cap を超えるため TS サンドボックスでチャンク
  読み+結合+push_files（K2396/K2399 の truncation 事故の再発防止）。
