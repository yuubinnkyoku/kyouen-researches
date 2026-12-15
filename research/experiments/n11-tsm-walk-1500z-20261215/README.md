# N11 TSM-WALK kit (K2401, long lane 1500z, 2026-12-15)

K2398 次課題 (b) の決着キット。K2398 kit (interleave.py,
parts A..M verbatim) に part N を追加したもの。測定は
K2370/K2378/K2381/K2384/K2387/K2388/K2389/K2390/K2392/
K2394/K2396/K2398 と同一の 229 合成局面（同一 LCG・
568,836 ペア・126,518 未解決・NONE 28,682・tests
1,021,162）の証明会計。

## 内容

1. **SOUND-BOUNDARY AUDIT（出版 SS/HYB walk の潜在的自明性
   ギャップの直接監査）**: 出版 split/hybrid walk は probe を
   consume（idx += 1）した後に境界 fin/try_cert チェックを
   走らせ、その suffix bound は consume 後 index から始まる
   ため、スキップされた probe は bound の被覆から外れる。
   出版 merged walk（境界チェックは probe 前・suffix は境界
   エントリを含む）と出版 interleave walk（peek 構造）は
   sound。機械検証（closed 一致・最終極値一致・verify_cert）
   は顕現を捕捉するため、census 上では未顕現（failures=0）。
   part N は計装複製 walk で全 consumed-unprobed probe を
   記録し on-board / occupied / improving-at-skip /
   improving-vs-final を監査した: **skips 65,230（fin
   53,927・cert 11,303）・on-board 50,739・occupied 23,929
   （ギャップは live: occupied probe のスキップは日常的に
   発生）・improving 0（census 上ついに一度も極値を変えない・
   構造的理由は未解明の open question）**。
2. **HYB-S（sound 修正の単離）**: 同じ geometric bound を
   fetched probe の index で評価（スキップが bound 内に
   入る）。blanket 1,898,727/1,901,726（出版 HYB 比 +29,024/
   +28,939 = 自明化の代償）。per-pam 優越なし（hybs_vs_hyb
   0/16,691/11,991）。closed 21,076/22,999 ペアで merged より
   高い（+25,620）。
3. **TSM fin bound（per-side suffix fin bound の tighter
   化・K2398(b) の主目的）**: A = (r4 - d2)/4 が厳密である
   ことを用い、geometric bound minA/sufB の代わりに
   suffix の A/B の厳密 min/max（sufMin_pos/sufMax_neg・
   per-(dx,dy) memo・出版 suffix 配列と同一の会計基盤）を
   fetched probe の index で評価。**TSM-HYB blanket
   1,093,220（nf）/1,081,818（pf）= merged 1,541,607 比
   -29.1/-29.8%・出版最良単一順序（interleave pos/1
   1,328,980）比 -18.6%・出版 HYB 1,869,703 比 -41.5%**。
   constructive 優越（per-pair 機械検証）: tsm <= hybs
   （27,544 win / 1,138 tie / **0 loss**）。phase-1 depth
   （closed ペア）: 出版 885,876/890,605 → HYB-S
   911,579/916,223 → **TSM 468,016/457,068（出版比
   -47.2/-48.7%）**。closed 費用 633,698/620,602（hyb
   1,051,558/1,054,139 比 -39.7%・merged 406,255 との差は
   +147,691 まで縮小）・certified 費用 231,194/232,969（hyb
   571,475/571,951 比 -59.5%・merged 733,096 比 -68.4%）・
   exhausted 228,328/228,247。
4. **TSM-MERGED**: merged 順序の認証を per-side exact
   bound へ強化（境界チェックは出版 merged と同じ probe
   前・suffix 内含構造）。**blanket 1,142,463 = merged 比
   -25.9%**（tight-merged 1,541,012 も大幅に下回る）。
   closed は同一閉鎖点（費用一致 406,255・per-pair 等価
   を機械検証）・certified 333,984（merged 733,096 比
   -54.4%）・**exhausted 739 → 721（18 ペアが certificate
   を獲得・tight-merged と同数）**。優越 4,782/901/0。
5. **Blanket walk-order menus（K2398(b) の分解定量）**:
   22 変種（5 出版 + 12 interleave + 2 HYB-S + 2 TSM-HYB +
   1 TSM-MERGED）の per-group hindsight-best 単一順序選択。
   **(dm2, d2bucket) 76 グループ: all22 830,909（merged 比
   -710,698・floor22 777,516 との残差は 53,393 のみ = gap
   の 93.0% が per-group 選択で回収可能）**。wk 7 グループ
   862,385・(g,wk) 31 グループ 858,825・dm2 11 グループ
   1,033,852・g 10 グループ 1,049,394。sound18 メニュー
   （出版 SS/HYB 4 walk を除外した sound のみの 18 変種）
   は (dm2,bucket) 891,317。floors: pub17 1,122,179（pin）
   → sound18 812,448 → **all22 777,516**。per-pair argmin
   （all22）: ss_nf 13,967・merged 8,950・tsm_nf 3,240・
   tsm_pf 1,460・tsm_merged 908（certified で全勝）・他。
   certified ペアは TSM-HYB/TSM-MERGED が per-pair 最良
   （4,007/4,944）・closed ペアは ss_nf/merged（22,883/
   22,999）・exhausted は tsm 681/739。

## 検証層

- parts A..M verbatim で全出版 pin 再現（part M の walk
  totals・interleave 12 変種・hindsight 1,248,120・floor17
  1,122,179・closed/certified 構造・ext5 メニュー・phase-1
  885,876/890,605・tight-merged 1,541,012）。
- part N per-pair 機械検証: 全 22 変種で closed 一致・
  非 closed で最終極値一致（merged と）・全 closure で
  verify_cert・term 型有効・TSM-HYB/TSM-MERGED の exhausted
  ゼロ・tsm <= hybs（0 loss）・tsm_merged <= merged（0 loss・
  closed 費用一致）・phase-1 mirror の prefix 性・監査の
  improving_final ゼロ。
- TSMWALK_OK checks=18,301,995 failures=0・3 回実行
  byte-identical（run log sha256 cfda8464…・JSON sha256
  99f2491b…・stderr 空）・~178 s/run・stdlib のみ・
  float 不使用・乱数は開示済み固定 seed LCG のみ。

## grade と開示

- 命題は全て computed 完全測定（229 合成局面・開示済み
  固定 seed LCG）。walk 会計は census への測定であり普遍
  定数ではない。per-group メニューは hindsight（in-sample
  census fit・実 df-pn 局面での再フィットは mount 必須）。
- **11×11 空盤は UNKNOWN（不変）**・verdicts 不消費・
  check.py/build.py 未実行（repo checkout なし・慣例開示）・
  mount（bank/ledger/df-pn 環境）は scheduled task のため
  到達不可。
