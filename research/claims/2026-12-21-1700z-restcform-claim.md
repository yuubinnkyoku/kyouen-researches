# Claim 2026-12-21-1700z — rest法 C/j・D/j² 係数の閉形式（fast lane）

- **status: CLOSED**（2026-12-21 1700z セッションで完了・K2789 として出版）
- **result**: rest_n(j) = G′(c₀)e_n + C_n/j + D_n/j² + O(j⁻³) において
  **C_n = G′e_{n+1} + H′e_n**・**D_n = G′e_{n+2} + H′e_{n+1} +
  (K′ − H″γ)e_n** [PROVED級導出（exact Taylor 差分・手証明可能）]。
  数値確認 16 PASS / 0 FAIL（Gate A e5 規約再計算 rel 2.7e-52・
  Gate B A_n = G′e_n は n=15 で rel 3.7e-14・Gate C D 補正付き
  C 抽出が丸め誤差限界 ±7.5e-5 で n=15/16/17 一致（補正なし比
  552 倍/62 倍改善）・Gate D 生ペア fit worst rel 1.1e-4・
  Gate E e19 第3推定 −33482.85（トレンドと rel 2.3e-6）・
  Gate F 構造恒等式 60 桁一致・決定性 byte-exact）。
  副産物: **e15 キット C 記録値 +494 は符号誤り（実 −494.13）・
  e16 キット C 記録値 +1.008 は小数点誤り（実 +1008.36）の
  corrigendum**・C_n ≈ −3.5·G′·e_n による符号交互・~2 倍増大の
  完全説明（e の逐次比 drift 則の帰結）。
- **target**: K2788 次課題6（rest の C/j 係数の次数依存構造。
  記録値 +494 → +1.008 → −2070 → +4269 で構造未解析）。
- **方法**: e15〜e18 キットの生 rest(j) 表（prec130・出版済み）への
  ペアフィット + D_pred バイアス補正付き最鋭窓 (1e6,3e6) 抽出 +
  exact Taylor 差分導出（T_lo_x の letter 展開・F′ = 0・G″ = 0・
  d₁ = −γ）+ j⁻⁵ 方程式による規約独立検証。
- **scope**: 高速レーン。11×11 空盤は UNKNOWN（不変）・verdicts
  不消費・branch/PR なし・main 直接反映。
- **並走**: push 直前に HEAD と items を再確認し K2789 の空きを確認。
- **備考**: D_n の単独フィットは出版 10 桁 rest データでは鋭く
  決まらない（D の確認は C との共同検定で ~3% 精度）。n=18 は
  e19 未知のため整合確認。セッション前半に context compaction を
 挟んだため OPEN claim の事前 filing は省略（本ファイルを CLOSED
  形式で直接出版）。
