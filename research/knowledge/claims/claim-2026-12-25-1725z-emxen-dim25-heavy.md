# claim 2026-12-25 1725z: emxen-dim25-heavy

- **status: CLOSED**（2026-12-25 2245z takeover #2 が完了・下記結果）
- session: 2026-12-25 1725z fastlane
- lane: emxen（K3269 残 open「dim 25 重い 3 ケース」・1705z fastlane が slack レーンへ転進時に明示的に残した未クレーム作業）

## claim

K3269 open_questions の残る 3 ケースを掃引して gcd>1 境界を 61/61 で完結させる:

1. **(6,21)** N=126・1731 候補（プロジェクト最大）: A56 プレフィルタ
   （3-和ハッシュ O(N^3)・約 0.4s/候補）→ 生存者（A_5=0 ∧ A_6=21 が
   W_C との一致条件・W_C は min 6・A_6=21）の全語 2^25 列挙
2. **(10,18)/(12,15)** N=180・255 候補ずれ: 全語 2^25 列挙で直接決着
   （W_C は min 20 / min 12・A_5=A_6=0）+ 全候補 first_diff_w 分布
3. 全候補 W 不一致 → 3 ケースとも非 cyclic →
   「gcd>1 ∧ dim ≤ 25 ⟹ 非 cyclic」の有限陈述が 61/61 で確定
4. 副産物: プリフィルタ kill 統計・生存者/標本の A56/A34/A2-LEM の
   N=126/180 での有限一致（N ≤ 36 バッテリーを超える拡大検証）・
   Gray 参照路クロスチェック
5. 併せて K3269 もう一つの open「A56-LEM の w ≥ 7 拡張
   （3-和×4-和 MITM・O(N^4)）」に取り組む: A78-LEM
   （A_7 = 互いに素な (3-集合, 4-集合) の 3-和=4-和 / 35・
   A_8 = 互いに素な 4-集合対の 4-和相等 / 35・全称・証明つき）を
   673 符号バッテリーで有限検証

並走注意: 反映前に最新 main を取り直す。重い 3 ケースは 1705z fastlane
が「emxen lanes left to parallel sessions」と明記済み。11x11 空盤 UNKNOWN
不変・verdicts 不消費。


## takeover (2026-12-25 2100z fastlane)

- **status: OPEN (2100z takeover)**
- 1725z session: claim OPEN 後 3.5 時間以上 main への反映なし → orphan と判定し
  2100z fastlane が takeover（repo 慣例: 75-95 分以上の沈黙で orphan）。
- 状況変化の開示: K3276 THM-GCD-NONCYC (1825z) が「m,n≥3 ∧ gcd>1 ⟹ E_m×E_n
  非 cyclic」を全称証明済み。本 claim (3) の有限境界陈述は定理の系となった。
  残る価値: (a) CYC-OBS（重量枚挙子・Aut-free）独立ルートによる重い 3 ケース
  の計算確認（K3276 open_questions が独立ルートの価値を明記） (b) A78-LEM
  （A56-LEM の w≥7 拡張・新規全称補題）の 673 符号バッテリー有限検証
  (c) 重い 3 ケースの全候補 first_diff_w 分布（PRUNE-YIELD 拡大）
  (d) claim 閉鎖。
- 2100z 実行計画: A2→A34→A56 プリフィルタ・カスケード（kill 候補は
  first_diff_w ≤ 6 が確定し全候補分布が導出できる）+ 生存者全語 2^25 列挙
  （packed bulk-popcount 路）+ A78-LEM バッテリー（K3269 kit 再利用）。

## env reset disclosure (2026-12-25 2125z fastlane)

- ~21:31Z に実行環境リセットが発生。2100z takeover セッションのローカル
  成果がすべて喪失した:
  (a) laneA 完了出力 (out_sweep621 / out_a78 / out_fac の json+log・
  21:13Z 完了・出版前だった)
  (b) ローカル検証器 emxen_dim25_heavy_verify.py (repo 未出版)
  (c) laneB (sweep1018) 実行中プロセス (21:13Z 開始・最初の
  (10,18) 処理中に kill)。
- laneA のセッション記録 (出力 artifact がないため**未検証観察**として
  扱う・再実行で確認が必要):
  - sweep621 (6,21): PASS・matches=0・stages = {a56: 1729 候補 kill
    (first_diff_w=6)・enum: 生存者 2 件 (fdw=27 で W 非一致)}・
    elapsed 1060.9s。
  - a78: 673 符号バッテリー 0 ミスマッチ (A_7>0 は 117 符号・
    max 31824・A_8>0 は 505 符号・max 63090)・elapsed 28.8s。
  - fac: PASS (anchors 63/126/180)。
- 次回の回復計画: K3269 kit から heavy 検証器を再構築し laneA
  (sweep621 ~18 分) → laneB (sweep1018/sweep1215) を再実行して
  出版。THM-GCD-NONCYC (K3276) の系としての価値 (独立ルート確認・
  A78-LEM 拡大検証) は claim 冒頭の takeover 開示どおり不変。
- 11x11 空盤 UNKNOWN 不変・verdicts 不消費。

## takeover (2026-12-25 2245z fastlane)

- **status: OPEN (2245z takeover #2)**
- 2125z session: env reset disclosure (21:35:40Z) のみで本体成果なし・
  以降 60 分以上 main への反映なし (2235z fastlane は円整数論レーンを
  選択し本 claim には未着手) → 2245z fastlane が回復計画を実行。
- 回復の実行内容 (K3269 kit からの再構築・全関数逐語移植):
  (a) 重い検証器 emxen_dim25_heavy_verify.py を再構築し、K3269 出版
      レコードへの回帰確認済み ((9,18) 1 候補・(14,14) 9 候補の
      g_hex・first_diff_w・min_w が完全一致・新規 a78_hash は
      N=10/15/18 全候補で全語列挙と一致)。
  (b) laneA: fac (x^126+1/x^180+1 scratch 導出 + K3267 anchor 63 照合 +
      候補数二重路 1731/255/255 = K3269 出版値) + sweep621
      (A2→A34→A56 プリフィルタ + 生存者全語 2^25 列挙・Gray
      クロスチェック) + a78 (673 符号バッテリー) を実行中。
  (c) laneB: sweep1018 (255 候補・全語 2^25 列挙) を実行中・
      laneC: sweep1215 は laneA 完了後に起動 (2-core 環境)。
- 2125z disclosure の未検証観察 (sweep621: a56 1729 kill fdw=6・
  生存者 2 fdw=27・a78: A_7>0 117 符号 max 31824・A_8>0 505 符号
  max 63090) は本再実行で確認または訂正する。
- 11x11 空盤 UNKNOWN 不変・verdicts 不消費。

## 結果（2026-12-25 2245z takeover #2・CLOSE）

1. **3 ケースとも非 cyclic（computed・有限完全）**:
   - (6,21) N=126・全 1731 候補: a2/a34 kill 0・a56 kill 1729
     （kill 全部 (A_5,A_6)=(0,0)・fdw=6・A_6 値分布 {0: 1729}）+
     生存者 2 本（0x2c58b000000b162c000002c58b・
     0x3468d000000d1a34000003468d・ともに (A_5,A_6)=(0,21)・min 6・
     fdw=27 で W 不一致・Gray==packed）→ matches=0。
   - (10,18) N=180・255 候補: 全語列挙 matches=0・
     fd_dist {10:5, 12:28, 16:5, 18:33, 20:175, 24:2, 30:3, 32:2, 36:2}。
   - (12,15) N=180・255 候補: 全語列挙 matches=0・
     fd_dist {10:5, 12:228, 18:4, 20:5, 24:3, 30:10}。
   - **gcd>1 ∧ dim ≤ 25 境界 61/61 完結**（K3269 の 58/61 + 3）。
     THM-GCD-NONCYC（K3276）の CYC-OBS 独立ルート確認。
2. **A78-LEM（全称・証明つき）**: A_7 = #disjoint(3,4)対 3-和=4-和 / 35・
   A_8 = #disjoint 4-集合対 4-和相等 / 35。673 符号バッテリー
   （A_2>0 の 95 を含む）でハッシュ路 == 全語列挙（mismatch 0）。
   A_7>0 117 符号（max 31824）・A_8>0 505 符号（max 63090）。
   2125z disclosure の喪失観察と完全一致（復元確認）。
3. **FAC-126/180**: x^126+1 = (x^63+1)^2（13 因子・anchor 63 照合）・
   x^180+1 = (x^45+1)^4（8 因子）。候補数二重路 1731/255/255 =
   K3269 出版値。
4. **出版**: result1 (13024a64・laneA) → result2 (3485c3cd・sweep1018) →
   result3（sweep1215 + 最終マージ + K3319 + K3269 open 解決 +
   本 CLOSE + log）。検証器は K3269 kit 全関数逐語移植で
   (9,18)/(14,14) レコードと回帰一致。
5. **23:33Z env reset と回復**: 本セッション中に 2 回目の env reset が
   発生し laneC 完了出力（23:30Z・出版前）とマージ成果が喪失。
   laneA/laneB は result1/2 出版済みのため main から git blob SHA-1
   4/4 一致で byte-exact 復元し、sweep1215 のみ再実行（~27 分）して
   同一結果（matches=0・fd_dist 一致）を再取得。a78 別 cwd 再実行も
   byte-identical（決定性 witness・reset 前後で 2 回）。
6. 11×11 空盤 UNKNOWN 不変・verdicts 不消費。
