# three-row q4 deficiency constants (K2057) 第三者検証 xcheck 1617z（2026-12-12）

対象キット: `research/experiments/three-row-q4-deficiency-constants-20261210/`
（K2057: lim δ₁·m = 18・c₂[220×220] = 702/5・220×220 原子対完全分類・
厳密表 m=4..32・δ₃ 厳密値 m=4..18・(3,3,3) 族下界）。2026-12-10 出版以降
2日間第三者検証なし、かつ K2203 xcheck（1548z）が K2057 を優先権参照した
ため、優先権保持キット本体の独立検証として実施。

## 結果: X1-X3 全 PASS（X3: 77 checks / 0 fails・X2: 4出力再現・X1: sha256 7/7）

- **X1（輸送）**: MANIFEST-sha256.txt 7/7 一致（fetch → sha256 検証）。
- **X2（逐語再実行）**: 出版 3 スクリプトを再実行し、再生 output 4 ファイルを
  出版コピーと比較。**elapsed_ms（実行時間記録）以外は全フィールド完全一致**
  （q4_deficiency_constants・q4_deficiency_brute・q4_delta3_exact・delta3_family。
  delta3_family.json は elapsed フィールド自体がなく完全一致）。
  注意: q4_delta3_exact.json の出版 run は `MMAX=18`（デフォルト 12）。
  再実行内部チェックも全 true（classification_exact_all・naive_match_all・
  bonf3_all・config_bound_all・bonf_all 等）。
- **X3（独立検証・scripts/x3_indep.py・出版 JS とコード共有ゼロ）**: 77 checks。
  独立幾何: 外接円 Cramer 整数算術（弦整列・det4=0 と別手法）。
  独立閉形式: N220 は円の行交点「根の和」整列（a+b = c+d = −u）から再導出、
  N211 は行 gap 恒等式 g₀²−2g₁²+g₂² = −8（円が 3 行とも実 2 点で交わることから
  P_y = y²+vy+w の 2 階差 −8）による (S, g, doubled-row) テンプレート全列挙。

### X3 検証内容（全点で出版値と厳密一致）

1. **T1 Laurent（形式的冪級数・Fraction）**: δ₁[220] の x=1/m 展開は
   偶数 m: c_t = 27t−45 (t≥3)・奇数 m: c_t = 36 (t≥3)、c₁ = 18・c₂ = 9。
   t=3..15 で厳密検証、出版 laurent_delta1_220（t=1..10）と全一致。
2. **c₂ = 702/5**: 18·(3/2) + 108·(27/40) + 108·(3/8) = 702/5（Fraction 厳密）。
   出版 constants と一致。
3. **atoms 閉形式 m=4..32（58 点）**: 私の N220 弦和公式・N211 テンプレート法
   が出版 brute 表の n220/n211 全点一致。N220 公式==準多項式は m=4..300。
4. **brute atoms + δ₁ m=4..14（11 点）**: 外接円幾何による全列挙が
   atoms・n220・n211・δ₁・δ₁[220]・δ₁[211] 全点一致（Fraction 厳密比較）。
5. **δ₂ + 分割 m=4..12（9 点）**: 全原子対の和が δ₂・δ₂[220×220]・
   cross(220×211)・cross(211×211)・t 分割 (tNum)・型別寄与 (caseNum)・
   unordered Case 計数 (typeCnt[0..2]) 全点一致。
6. **T2 分類定理の機械確認 m=4..12**: 220×220 対で P>0 は Case I/II/IIb のみ
   （その他 P>0 ゼロ）・t≥3 ゼロ・t=0 で P>0 ゼロ・各 Case の P 値
   （C(m,3)・(m−2)²・(m−2)³）も厳密確認。
7. **組立恒等式 + 準多項式 m=4..12**: [OrdI·C + OrdII·(m−2)² + OrdIIb·(m−2)³]/(2C³)
   が私の brute δ₂[220×220] と全点一致、かつ OrdI/II/IIb（出版 fits・周期は
   m mod period 類）= 2×私の unordered Case 計数。spot m=10:
   δ₂[220×220] = 29089/18000 一致。
8. **δ₃ m=4..8（5 点・Fraction 厳密）**: 独立 triple 列挙（m≤6 は素朴全列挙、
   m=4..8 は「P>0 対 + 第3原子」で各 triple を最下位対経由で 1 回だけ数える
   方法、両者 m=4..6 で一致）が出版 d3 全点一致。組成分割 (d3_comp) 一致。
   δ₃ ≤ (124/3)δ₂ 成立。深さ3 Bonferroni（S₃ ≥ K1671 δ_pub）m=7,8 成立。
9. **perProfile_m8**: 21 union プロファイル全一致（triples = 真 の triple 計数、
   d3_num = 3×ΣN は対ごと計数の生値で最終 δ₃ は 3 で割る規約と確認）。
10. **T6 (3,3,3) 族 m=4..10（7 点）**: 独立実装の族計数が出版 family 全点一致
    （m=10: 132864・族寄与 = family/D も一致）。
11. **T4 算術**: C(n,3) = (n−2)/3·C(n,2) は n=4..126 全点・n ≤ C(9,4) = 126。
12. **収束トレンド**: δ₁[220]·m は 19.33(10) → 18.046(200) と単調減少で >18、
    δ₂[220×220]·m² は 161.61(10) → 140.86(300) と単調減少で >140.4
    （c₂ = 702/5 と整合・上から収束）。

## 所見（影響なし）

- 出版 q4_delta3_exact.json の mmax は 18 だがスクリプトデフォルトは 12。
  README の実行例に `MMAX=18` の明示があると再現が迷わない（cosmetic）。
- X2 で elapsed_ms が変わるため、出版 output を上書きしない運用では
  再実行前にバックアップが必要（本キットの x2_compare.py は elapsed_ms を
  差し引いて比較する）。

## エピステミック状態

- 本 xcheck は K2057 の数値・分類・定数の独立確認であり、新規の数学的主張は
  含まない。κ₃ = +∞・δ₃ = Θ(m⁻²) 等の後続判定（K2066/K2068）は本キットの
  範囲外。
- 11×11 空盤は UNKNOWN のまま・verdicts 不消費・WIN/LOSS 裁定は chain owner
  専限・check.py/build.py 未実行（repo checkout なし・慣例開示）・
  パソコン到達不可（scheduled task 実行）。
- 実行環境: 1 コア cgroup・node/python3 は事前インストール版のみ。
  X2 再実行中にサンドボックスリセット（8回目）が発生し、作業ファイルを
  全喪失したため、本キットはリセット後の一貫した再取得・再実行による
  （16:05-16:17Z）。colfull6 (8,14)@24 ジョブ（PID 416・期限 ~18:11Z）は
  リセットで喪失 → session log に記録。

## ファイル

- `scripts/x3_indep.py` — 独立検証本体（77 checks・12s）
- `scripts/x2_compare.py` — X2 比較スクリプト（elapsed_ms 差し引き）
- `output/x3_indep_output.txt` — X3 全ログ（77 PASS）
- `output/x2_rerun_summary.txt` — X2 再実行記録
- `MANIFEST-sha256.txt` — 全ファイル SHA-256
