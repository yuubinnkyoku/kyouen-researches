# 2026-12-09 s11高速レーン: K_circ証人の曲線安全監査 — 曲線容量2全称列の確定（K1928）

## セッション状況

- bash実行環境はDB障害のまま停止中（05:03Z〜）。引き続きrun_typescript
  サンドボックス（2秒予算）で計算。
- K1927出版（05:14〜05:16Z・item ae7482f3・kit・log）に続き、K1927で確立した
  「curve-safe証人+厳密K_circ上界」の挟み撃ち経路を、既存のK_circ証人表
  （dimensional-circle-kyouen-20261206のcap_*/seed_*/greedy_*）に全面適用した。

## 主結果（K1928 item・実験キットに正本）

1. **全称列定理2本**:
   - capacity(2,2,m) = 12 ∀m≥8（上界: K1744全称。下界: cap_2_2_8の12点
     curve-safe証人の埋め込み）
   - capacity(2,3,m) = min(m+7,18) ∀m≥5（上界: K1755/K1756全称閉形式。
     下界: m=5,6 census・m=7 K1927/cap_2_3_7・m=8,9,10 seed/greedy証人・
     m≥11 greedy_2_3_11の18点埋め込み）
2. **census-free確定7箱**: (2,3,8)=15・(2,3,9)=16・(2,3,10)=17・(2,3,11)=18・
   (2,4,5)=14・(3,3,6)=16・(3,4,4)=15。
3. **構成的bounds**: (3,3,7)≥18・(3,3,8)≥19・(2,4,m)≥m+10 (m=6..14)・
   (2,5,5)≥16・(2,5,6)≥18・(2,5,7)≥19・(2,5,8)≥20。
4. **監査**: K_circ証人44件すべてcurve-safe（collinear4=0・cocircular4=0）。
   多くはrepo側witness_check.pyでround4/5にsafe確認済み（共線も禁止扱い・
   負の対照で7点直線reject）であり二重確認。

## 方法メモ

- 証人ファイルのindex規約は x + a·y + a·b·z（boxlibのx外側規約と異なる。
  最初にboxlib規約で解釈して公表値と矛盾する禁止組数を検出し、規約を
  特定して全通過。誤規約ではランダム水準の禁止組が出るため検出可能）。
- 埋め込み補題（S⊆(a,b,c) curve-safe ⇒ 上位箱でもcurve-safe）により
  有限個の証人で列の全称下界が立つ。これがcensus不要の全称化の鍵。

## 出版物

- research/knowledge/items/K1928-3d-box-curve-capacity-universal-columns.md
- research/experiments/k1928-kcirc-witness-curve-audit-20261209/
  （README・kirc_witness_curve_audit.json・verify_kirc_witness_curve.py・
  MANIFEST-sha256.txt）
- K1927への訂正（Addendum 1）: quads3値は既出版値
  （cap_2_2_10/cap_2_3_7のn_forbidden_quads・cat_big_3_3_5_slim）の
  独立再確認だった。item・kit README・JSON・MANIFESTを更新。

## 開示

- check.py/build.py未実行（repo checkoutなし）。パソコン到達不可（scheduled task）。
- bash DB障害中のためNode/Python未実行。全計算はin-session TS runner。
  Python検証器2本（K1927/K1928キット）は同梱したが未実行（開示済み）。
- 11×11標準盤・19 rootsは全時点UNKNOWN・本結果はverdictを消費しない。

## 次回課題

1. census.js 3箱（(2,2,10)/(2,3,7)/(3,3,5)）完全列挙（bash復旧時）: s正確値・
   極大ヒストグラム（予測: s=8/9/9・容量行はK1927/K1928と一致するはず）。
2. guard.js・grundy.js・g(∅)予測検証（(3,3,5)=3・(2,3,7)=0）。
3. Python検証器2本の実行（未実行開示の解消）・sha256sum再確認。
4. (2,4,m)族・(2,5,m)族のK_circ厳密化（boundsはm+10など直線的・閉形式の
   可能性あり。ペアリング法・bb3の適用）。
5. (3,3,m)族のK_circ厳密化（m=7,8は下界18/19・上界未確定）。
6. 8×8 k=8第三実装再現・7×7 k=12行（前回ログから継承）。
