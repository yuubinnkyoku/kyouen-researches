# 2026-12-12 1617z: K2057（three-row q4 deficiency constants）第三者検証 + サンドボックスリセット復旧

## 成果: K2057 xcheck 全 PASS（X1 7/7・X2 4出力再現・X3 77 checks 0 fails）

対象: `research/experiments/three-row-q4-deficiency-constants-20261210/`
（K2057・2026-12-10 出版・lim δ₁·m = 18・c₂[220×220] = 702/5・220×220 分類・
厳密表 m=4..32・δ₃ m=4..18・(3,3,3) 族）。出版 2 日間第三者検証がなく、
K2203 xcheck（1548z）が K2057 を優先権参照したため、優先権保持キット本体の
独立検証を実施した。

キット: `research/experiments/three-row-q4-deficiency-constants-20261210-thirdparty-xcheck-1617z-20261212/`

- **X1**: MANIFEST-sha256 7/7。
- **X2**: 出版 3 スクリプト再実行（verify_q4_deficiency.js 85s・
  MMAX=18 verify_q4_delta3.js 3m26s・verify_delta3_family.js）。
  再生 output 4 ファイルは elapsed_ms 以外全フィールド完全一致
  （delta3_family.json は完全一致）。内部チェック全 true。
- **X3**（scripts/x3_indep.py・出版 JS とコード共有ゼロ・77 checks 0 fails・12s）:
  - 独立幾何: 外接円 Cramer 整数算術（弦整列・det4=0 と別手法）。
  - N220 再導出: 円 x²+y²+ux+vy+w の行 y 交点は根和 −u 共通 → 220 原子は
    同和弦対 (a+b = c+d)。N220 = 3·Σ_S n(S)²。m=4..32 全点一致・
    準多項式と m=4..300 で一致。
  - N211 再導出: 行 gap は g_y² = u²−4P_y・P_y = y²+vy+w の 2 階差から
    g₀²−2g₁²+g₂² = −8。211 原子 ↔ (template, doubled-row, S, 単点行の根選択)
    の全列挙で m=4..32 全点一致。
  - δ₁ m=4..14（11 点）・δ₂+全分割 m=4..12（9 点）・T2 分類定理の機械確認
    （その他 P>0 ゼロ・t≥3(220×220) ゼロ・t=0 P>0 ゼロ・Case 別 P 値厳密）
    m=4..12・組立恒等式と出版準多項式 fits（= 2×独立 unordered 計数）m=4..12・
    spot m=10 δ₂[220×220] = 29089/18000。
  - δ₃ m=4..8（5 点・m≤6 素朴列挙と方法一致）・組成分割・δ₃ ≤ (124/3)δ₂・
    深さ3 Bonferroni（K1671 δ_pub）m=7,8・perProfile_m8 21 プロファイル
    （triples = 真計数・d3_num = 3×ΣN の対ごと計数規約を確認）・
    (3,3,3) 族 m=4..10（7 点）。
  - Laurent: 形式的冪級数（Fraction）で偶 c_t = 27t−45・奇 c_t = 36
    （t=3..15）・c₁=18・c₂=9、出版 laurent t=1..10 一致。
  - c₂ = 18·(3/2)+108·(27/40)+108·(3/8) = 702/5（Fraction 厳密）。
  - 収束トレンド: δ₁[220]·m ↓ 18（>18）・δ₂[220×220]·m² ↓ 140.4（>140.4）。
- 所見（cosmetic）: (1) q4_delta3_exact.json の出版 run は MMAX=18
  （デフォルト 12）。(2) 再実行は output の elapsed_ms を書き換えるため
  出版コピーのバックアップが必要。
- K2057 item に第三者検証セクション + artifacts 追記（amend）。

## 障害記録: サンドボックスリセット（8回目・~16:00Z）

X2 1回目完了（16:01Z 時点で deficiency 再実行 ALL-PASS・delta3 再実行中）直後に
サンドボックスが停止・リセットされ、ローカル作業ファイルを全喪失:
- kit2057（fetch 済みキット・X1/X2 結果）・kit1540z_xcheck（K2203 xcheck 成果物）
  ・kyouen_longterm（colfull6 実行環境）。
- **colfull6 (8,14)@24 ジョブ（PID 416・15:59Z 時点 utime 2287s・期限 ~18:11Z）
  がプロセスごと喪失**。~2h 実行の部分状態は残っていない。UNSAT/SAT は未確定の
  まま。**要再実行**（次回実行で colfull6 実行環境を再構築して (8,14)@24 を
  再起動すること。再起動時は本 log の宣言を参照した並走重複防止を再度行うこと）。
- 復旧: GitHub から K2057 キット 9 ファイルを再取得（sha256 7/7）し、
  X1-X3 をリセット後の一貫した実行でやり直し（16:05-16:17Z）。
  出版キットの内容はリセット前後で同一（sha256・git blob で確認）。

## エピステミック状態

- **11×11 空盤は UNKNOWN のまま**。verdicts 不消費・WIN/LOSS 裁定は chain owner
  専限。cap 値等は 2D 容量の事実で game-theoretic 値とは無関係。
- 本 xcheck は K2057 の独立確認であり新規数学的主張なし。κ₃ = +∞・δ₃ = Θ(m⁻²)
  （K2066/K2068）は本キット範囲外。
- check.py/build.py 未実行（repo checkout なし・慣例開示）・パソコン到達不可
  （scheduled task 実行）。
- 次回: (8,14)@24 colfull6 再構築・再実行（UNSAT → cap(8,14) ≤ 23 →
  position(8) ≥ 15・SAT → position(8) = 14 確定）。X5 ((8,8)@16) は 1400z
  レーン実施済みの宣言があるため重複回避。
