# hhisixth-1225z-20261221 — 六次展開 N_hi/N_lo・e5_hi/e5_lo・R₅ 閉形式

K2781（hhififth-1225z）の次課題 1 をクローズする高速レーン実験。

## 結果（要点）

1. **e5_hi 閉形式 [EXACT]** — 交点方程式の j⁻⁶ 係数比較。
   e5_hi = [C_step·e4_hi + H″(γ_hi²−2γ_hi·d3_hi)/2 + Kc1·d3_hi
   − Kc2·γ_hi² − Kc3·γ_hi³/6 + Lc1·γ_hi + Lc2·γ_hi²/2
   − M_hi′(chi0)·γ_hi + N_hi(chi0)]/C_step
   = −3.16173487970241534058225651568642060701514029786291943080822。
   K2781 の Newton 観測 −3.162 を閉形式化。
2. **e5_lo 閉形式 [EXACT]** —
   e5_lo = [H_lo′·e4_lo + H_lo″·(D2²−2γ·d3_lo)/2 + K_lo′·d3_lo
   − K_lo″·γ·D2 − K_lo‴·γ³/6 + L_lo′·D2 + L_lo″·γ²/2
   − M_lo′(c₀)·γ + N_lo(c₀)]/C_step
   = −5.33786813822061014871079799263873245415174504251404361598728。
   K2781 の Newton 観測 −5.338 を閉形式化。
3. **R₅(D, parity) 閉形式** — m_hi·j の j⁻⁵ 係数。
   R₅ = −Z(parity,D) − S₆（Z_even/Z_odd・w₄ = 2τ(−x₄+2x₀x₂+x₁²−
   3x₀²x₁+x₀⁴)・x₄ = d3_lo/α* が cos 側に新規進入・cos Taylor の
   w⁶/720 項が初めて寄与）。R₅ は全サンプル点で負（R₄ と逆符号・
   絶対値単調増大）。K2781 の 5 つの R₅ 推定（−2.77 偶/−1.49 奇 at
   D=1.697・−1.94 at D=2.0・−3.59 at D=2.697・−5.16 at D≈2.55）が
   すべて確認。
4. **符号バグの発見と自己相殠の教訓**: ε² の j⁻⁴ 係数は
   **d²−2Γe**（ε の j⁻¹ 係数は −Γ）であり d²+2Γe ではない。
   誤りは E5_HI/E5_LO と S₆ に入ったが R₅ = −S₆−Z では
   −C_step·E5_LO 経由の誤差と自己相殠し、census/random-j の
   有限観測では検出不能だった。独立機械的反転（mech.py）が捕捉
   （pre-fix 残差 X_hi = −0.136・X_lo = −0.134）。
   検証方法論: 合成量の検証だけでなく各定数を独立観測と突き
   合わせる・手導出の交差方程式は独立な機械的反転と照合する。
5. 副産物 [COMPUTED]: N_hi(chi0)・N_lo(c₀)・M_hi′(chi0)・
   K_lo‴/L_lo″/M_lo′(c₀) の 60 桁値・a₆ 推定
   （(e5est−e5)·j → +4.948/+9.472）・R₆ 推定（dR5·j）。

## ファイル

- `PROOF.md` — 導出と検証の全体（§4 に符号バグと自己相殠）。
- `engine6.py` — engine5.py の六次版（ORD=7・B⁶ 項・cos 側
  d⁶/720・w⁶/720。x⁰..x⁵ 係数は engine5 と辞書単位で完全一致の
  回帰検証済み）。
- `hhisixth.py` — 検証スクリプト（mode 1-6・60 桁 Decimal・決定的）。
- `mech.py` — 独立機械的級数反転検証器（交差方程式不使用・
  a₁..a₅ の再導出と機械的 R₅）。
- `outputs/hhisixth-run{1,2}.txt` — 2 回実行（byte 一致・
  md5 aa63e657033310016549591d5965051d）。
- `outputs/mech-out.txt` — mech.py 出力
  （md5 d39a9b0943a561a9892f29a02cf21192）。
- `outputs/reg6.txt` — engine5↔engine6 回帰。
- `MANIFEST-sha256` — SHA-256。

## 検証モード

1. 恒等式・回帰（engine6 vs 公表閉形式・K2780/K2781 定数・
   e5 vs 観測）ALL OK
2. N_hi・N_lo vs 数値 Richardson ALL OK
3. Newton 両側交点（e5_hi・e5_lo）ALL OK
4. 18 census events R₅ 再現 ALL OK
5. random-j 12 点 ALL OK
6. R₅ 構造（D 依存・パリティ）
7. mech.py 独立機械的反転（a₅ = E5_HI/E5_LO・機械的 R₅ 全 5 点
   diff 0.000000）ALL OK

## エピステミック状態

11×11 空盤は UNKNOWN（不変）。N_hi・N_lo・e5_hi・e5_lo・R₅ は
PROVED級導出 + 60 桁 COMPUTED 検証 + 独立機械的反転による二重導出
（O(j⁻⁷) 剰余の明示定数は非明示）。R₆・a₆ 推定値は COMPUTED。
verdicts 不消費・check.py/build.py 未実施（repo checkout なし・
慣例開示）。
