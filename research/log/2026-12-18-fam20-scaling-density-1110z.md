# 2026-12-18 高速レーン 1110z — スケーリング定理・反証・密度 (K2618/K2619/K2620)

## 経緯

1030z セッション (K2617: サイズ20族 m=p² の完全 failure 条件) の
引き継ぎ①「スケーリングの rest·p² 側」と②「境界の数論」を着手。
まず不活性側 (rest = 2^a·∏(q≡3)) を初等数論で全称証明 (Lemma S)、
次にスプリット側 (ℓ ≡ 1 mod 4) の同じ予想を大規模実験で反証、
反証の構造を位相分解 (Lemma R) で全称化、最後に K2617+Hecke から
failure 密度の閉形式を導出した。

## 発見

1. **Lemma S (K2618・全称・初等手証明)**: q = 2 または q ≡ 3 (mod 4) に
   対し X_{q·m} = q·X_m (集合等式)。mod 4 の平方数 (q=2) と −1 非QR
   (q≡3) のみを使う。帰結: rest が不活性のとき failure(rest·p²) ⟺
   failure(p²) ⟺ b² ≥ 15a² が K2617 の全称拡張になる。
   0900z センサスの不活性側観測が観測から定理へ昇格。
2. **スプリット側は反証 (K2619)**: 「ℓp² fails ⟺ p² fails」は偽。
   最小反例 m=845=5·13² (W=D=246、13² は非failure) は 0900z センサス
   の size-60 failure に既に含まれていた。逆方向も 2969² (fail) →
   5·2969²=44,074,805 (非fail)。3,357 クラス (ℓ∈{5,…,61}×211素数、
   60/100/180点族+2ℓ対照) でスケーリング不一致 1,137 (両方向)。
   W(X_{ℓp²}) < ℓ·W(X_{p²}) が 3,357/3,357 で厳密成立
   (W はスプリット倍で決して乗法的でない)。
3. **Lemma R (全称)**: X_{ℓ^h p²} = (ℓ^h p²)·{unit·e^{i(2(e−2)α_p+2(j−h)α_ℓ)}}。
   failure は位相 (α_ℓ,α_p) ∈ (0°,45°)² のみの関数。per-ℓ failure 率
   (1/210〜38/210) とスワップ非対称 (56対中 both=2, exactly-one=8) の
   説明原理。ℓ∈{5,17,29,53} は p² failure と 210 標本で 100% 反相関。
   open: F_h ⊂ (0°,45°)² の特徴づけ。
4. **密度定理 (K2620・K2617+Hecke)**: fam20 failure 密度 =
   (4/π)·arctan(1/√15) = 0.32172249302066497508…。
   α < 22.5° で t=cot(2α)、α > 22.5° で t=tan(2α) の折り返しから
   failure 帯は (0°,7.2388°]∪[37.7612°,45°)。failure・非failureとも無限。
5. **ε=1 予想への新支持**: スプリットrest failure 209 件すべての
   witness 窓が上軸点 (0,m) を含む (209/209)。

## 検証

- Lemma S: 直接 scan 集合等式 12,000 (m,q) 対・fam20 族 2,321 クラス
  (W/D/failure 不変・基準一致)・m≤600 の 981 組 W/D。すべて不一致 0。
- スプリット: witness-window 基準一致 3,357/3,357・不一致 700 クラスの
  C(60,5)/C(100,5) 総当たり再計算 0 不一致・assembly vs scan 94 クラス
  一致・fast vs brute (100点含む) 一致。
- アンカー: 0900z センサス q0=1 failure 全 1,115 件を完全独立コード経路
  (一般M Gaussian assembly + span W/D) で再検証 0 不一致。
  対照 (m≤6324・族シグネチャ {1,2,1,1,1,2,1,3} の非failure 3,913 クラス)
  も両方向 0 不一致。自クラス 58 件がセンサス範囲内で全一致。
- 密度: p≤10⁶ は出版表と failList 完全一致・p≤10⁸ まで収束
  (2,880,504 素数・926,586 failure・0.321675)・Monte Carlo 2×10⁶ で
  折り返しロジック検証・60桁定数は Decimal 高精度+π逆算。
- own-bug 4件 (expW/expD 簿記 scale 誤り・assembleMClass の h=E 誤配・
  density アンカーのフィールド名 (pub.failures→pub.nFail)・
  scanCircleClass の (±m,0) 取りこぼし) を発見・修正。
  expW 簿記バグは本 push 直前に修正版で全再実行し、誤版の
  「W > expected 443件」が汚染であることを確定
  (修正後は W < scale·W(p²) が 3,357/3,357 で厳密成立)。
  誤った中間集計は出版値に影響なし。最終実行はすべて修正後。
- 並走確認: push 直前に最新 main (fcc27f36)・K2618〜K2620 未使用を再確認。
- 11×11 空盤は UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施
  (repo checkout なし・慣例開示)。ユーザーPC 到達不可 (scheduled task)。

## 出版

- kit: research/experiments/fam20-scaling-density-1110z-20261218/
  (README・proof・scripts 8本・outputs 6点・MANIFEST-sha256)
- K2618 (不活性スケーリング・proposition/proved。
  K2572 に depends_on、K2617 に extends、K2616 に related)
- K2619 (スプリットスケーリング・proposition/refuted + Lemma R。
  K2616 に refutes + supports (ε=1 209/209)、K2615/K2617 に depends_on、
  K2618 に related)
- K2620 (密度・proposition/proved。K2617 に depends_on、K2619 に related)
- 本ログ

## 引き継ぎ・次課題

1. **F_h の特徴づけ (K2619 open)**: failure(ℓp²) を (α_ℓ,α_p) の
   関数として特徴づける。ℓ∈{5,17,29,53} の完全反相関の全称性。
   各 ℓ の failure 密度定数の理論値 (Lemma R + Hecke で well-defined)。
2. **ε=1 予想 (K2616) の一般証明**: スプリット側でも witness 窓が
   上軸点を含む観測が 209/209。p² 側は K2617 で確定済み。
   不活性側は Lemma S で帰着済み。残りはスプリット側の証明。
3. **スプリット側の W 構造**: W(X_{ℓp²}) < ℓ·W(X_{p²}) の厳密な
   ギャップの理論 (どの位相混ざりが最適 5 点を改善するか)。
4. 高速レーンの他テーマ: 固定幅・q点版の真の安定化長、4×m・q=8、
   3×m・q=5/q=4、r人対戦・d次元版、s_n・K_n の未確定値。