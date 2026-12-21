# N11 TSMI-XCERT kit (K2409, long lane 1700z, 2026-12-15)

K2408 次課題 (a) の決着キット（phase-2 fin 待ち設計・
exhausted 739 ペアの cert bound による早期認証）。出版
K2408 kit（tsmi_cv.py・sha256 5fcc589f…）を verbatim 再利用
し、新規 part Q のみを追加する。

## 設計（never-cross cert bound・xcert）

出版の非閉鎖終端は両側の fin（hi/lo 確定）を待つ
（try_cert: hi_fin AND lo_fin）= phase-2 fin 待ち。しかし
ペアの verdict（閉じない）はそれより早く確定する:

- hp = hi が今後まだ到達できる最良（最小）A/B 値
  = min(現在の hi, 現 index の pos 側 suffix 最小
  sufMin_pos)。pos 側走査済みで hi 未設定なら hp = None
  （hi は永久に設定されない）。
- lp = lo が今後まだ到達できる最良（最大）A/B 値
  = max(現在の lo, sufMax_neg)。neg 側走査済みで lo 未設定
  なら lp = None。
- **hp > lp（または None側あり）なら発火**: 未来の全
  hi 値 >= hp > lp >= 未来の全 lo 値 ゆえ crossing 条件
  （hi <= lo）は二度と成立せず、ペアの非閉鎖が確定
  （term_type = "xcert"）。両側 fin の点では hp = hi >
  lo = lp が成り立つため xcert は certified を含み、
  try_cert を先に評価する規約により xcert は必ず
  strictly earlier で発火する（または同点で certified
  報告）。
- 計測会計: xcert は出版の会計点（r4 境界・update 直後・
  side 枯渇）で try_cert の後に評価し、会計単位を追加
  しない（各点は既に 1 bcheck で fin 評価を被覆）。
  bound は出版 TSM fin と同じ開示済み suffix 配列
  （(dx,dy) の決定論的関数）を使う整数演算で、残り全
  listed probe（ゆえに全 occupied probe）を被覆する
  （任意占有で sound・証明書は (発火時 hi, lo, 両 index)
  + 配列で独立検証可能）。

## 測定変種（13/ペア）

12 TSMI interleave 変種 + xcert（tsmixc_neg/pos_k）と
merged 順序 + exact per-side suffix bound + xcert
（tsmxm_merged）。

## 主結果

1. **tsmixc_pos_1 総計 545,589** = 出版 tsmi_pos_1
   917,356 比 **−371,767（−40.5%）**。merged tt 分解:
   closed 459,977（不変・pin）・certified 229,271 →
   **56,595（−75.3%）**・exhausted 228,108 → **29,017
   （−87.3%）**。
2. **tsmxm_merged 総計 523,462 = 新最良単一 sound 順序**
   （出版最良単一 tsmi_pos_1 917,356 比 **−43.0%**・
   tsm_merged 1,142,463 比 −54.2%・merged 1,541,607 比
   −66.1%）。closed 406,255（merged pin 不変）・
   certified 333,984 → **71,943（−78.5%）**・exhausted
   402,224 → **45,264（−88.7%）**。closed 優位（−53,722）
   が非閉鎖劣位（+31,595）を上回り、xcert 導入後は
   interleave 族の phase-1 depth 優位を merged 順序が
   逆転する。
3. **exhausted 739 ペア（K2408(a) の直接回答）**: 全変種
   で 734/739 が xcert 発火（残り 5 は try_cert と同点
   → certified 報告・tsmxm は 5 ペア exhausted）。739 上の
   コストは tsmixc_pos_1 228,108 → 29,017（**saving
   199,091 = 87.3%**）・tsmxm_merged 402,224 → 45,264
   （**saving 356,960 = 88.7%**）。phase-2 fin 待ちの
   削減余地はほぼ回収。
4. **発火 5,641/28,682 NONE ペア（19.7%）**・merged tt 別:
   certified 4,907/4,944 + exhausted 734/739 + closed 0
   （機械検証）。fin split（tsmixc_pos_1）: with_fin
   1,170 / **before_fin 4,471（79.2%）**——発火の 8 割は
   「どちらの側もまだ fin でない」段階で起こり、
   never-cross bound は fin 待ちを短縮するのではなく
   大半を迂回する。
5. k 曲線: tsmixc_pos 545,589（k=1）→ 742,405（k=32）
   で tsmi 曲線と同型（粗交互はやはり劣化）。

## 検証層

- K2408 kit の全 pin を同 run で再現（part O・part P
  完全一致: totals・tt cost・floors・menus・argmin・CV
  40 設定・exhausted 739/739・TSMICV 相当 checks）。
- part Q 固有の機械検証（ペア毎）: 優越 u_x <= u_ref・
  closed 一致・発火 ⟹ merged 非閉鎖 AND 同変種 tsmi
  非閉鎖・closed/certified term でのコスト等価・
  certified/exhausted term での extremes 一致。
- part Q pins: tsmixc closed cost == tsmi 同変種 closed
  pin・tsmxm closed cost == merged closed pin 406,255・
  739 baseline pins（tsmi 228,108/変種・tsm_merged
  402,224 = PIN_TOT−closed−certified）・total 優越・
  発火数整合・merged-closed での発火 0・term 数総和
  == 28,682。
- TSMIXC_OK checks=5,244,718 failures=0・3 回実行
  byte-identical（run log sha256 673ff261…・JSON sha256
  bcbd22bc…・stderr 空）・~25.5 s/run・決定論的 LCG・
  stdlib のみ・float 不使用。

## grade と開示

- 命題は全て computed 完全測定（229 合成局面・開示済み
  固定 seed LCG）。xcert の soundness は構成証明（未来
  hi >= hp > lp >= 未来 lo）+ census 全ペアでの機械検証
  （発火 ⟹ 非閉鎖）。CV と同様、実 df-pn 局面への外挿は
  別課題（mount 必須）。
- **11×11 空盤は UNKNOWN（不変）**。本 kit は証明会計の
  walk 順序・終端設計の改善であり、verdicts は不消費。
- check.py/build.py 未実行（repo checkout なし・慣例開示）。
  mount（bank/ledger/df-pn 環境）は scheduled task のため
  到達不可。
- 番号について: K2407〜K2408 と同様、push 直前スキャンで
  未使用を確認した番号（K2409 予定）を使用する。kit
  docstring の番号は暫定。

## ファイル

- scripts/tsmixc.py: kit 本体（K2408 kit verbatim +
  tsmixc/tsmxm walk + part Q・決定論的・stdlib のみ・
  float 不使用）。
- output/tsmixc-log.json: 全出力（part_o/part_p は K2408
  相当・part_q が xcert 測定）。
- output/run{1,2,3}.log / .err: 3 回実行の run log（byte-
  identical）・stderr は空。
- MANIFEST-sha256: sha256 manifest。
