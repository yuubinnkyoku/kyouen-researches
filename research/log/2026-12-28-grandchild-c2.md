# 2026-12-28 — Grandchild theorem C2 session (1100z fast lane, stage 2)

## Start state

- Stage 1 (K3634/K3635, commit a1d2b1b7) 出版済み。BND-OD の残ギャップは
  {L-CU c=2, L-NSA}。開始時 tip e3638362 (11x11 lane battery)。
- K3636 は search_commits で衝突なしを確認済み。

## Work done

1. **対角線特徴付けの実験確認** (diag_explore.py, E1-E4): 偏差 ⟺ Cval = u
   (対角線上で、下のセルが u なら必ず偏差、偏差なら下は u) を 0 違反で確認。
2. **子構造の集計** (child_struct.py): C1 交差集計、C2/C3/C5 は 0 違反、
   C4 (子S上方単調) は不成立を記録。
3. **Theorem C2 (Grandchild Theorem) の発見と証明**: A_X(d-1,z-1) = 2 ⟹
   A_X(d,z) = p(X)。証明: 2セルで child-S 必在 (CB により C-entry = u 排除、
   d=1 は TSI+E0+E1 で s 奇数強制 + C-parity で C-entry ≠ u)。
   上位 child-U (Y) と child-S (W₀) の**共通孫 Z** (二重デクリメント可換、
   4サブケース A1-A4、スロット表で全サブケースのスロット一致を確認)。
   Via Y: ¬child-S(Y) ⟹ A_Z ≠ p(Z)。Via W₀: ¬child-U(W₀) ⟹ A_Z ≠ u(Z)。
   DC at Z (和 s-2) で A_Z = p(Z) が強制され矛盾。依存順: C2(σ) は
   DC(≤σ-1) のみ使用し循環なし。
4. **F1/CB の定理化**: F1 (child-U downward) は DC at Y (s-1) から即従属。
   CB (Cval=p ⟹ stable) は F1+mex自己排除で K3634の「L-CU below」条件が不要に。
5. **DC (L-CU 完全形) の定理化**: 偏差 ⟺ Cval = u。⟸は自由、⟹は CB+C2+F1。
   値≤2の領域 (最小 H>2 反例の下) で全方向成立。
6. **最終帰着 BND-OD ⟸ L-NSA 単独**: 最小反例は child-T ∧ child-S ∧
   (child-U ∨ Cval=u) を持ち、C2/CB で Cval∈{2,p} が排除され、いずれの
   ケースも L-NSA 違反。K3635 のギャップが {L-NSA} に縮小。
7. **L-framework の定理化** (L_framework.py, L_verify.py): 対角線 δ=d-z の
   u-ラン長 L(δ) による形状 (h<L→u, h=L→2, h>L→p)、L-再帰
   (型Z/型D の B子オフセット)、Lipschitz (A子 |ΔL|≤1 の上界=C2、B子 +2/+1)。
   12チェック全0違反 (s≤11, |δ|≤5, h≤26)。
8. **IL の切り分け** (il_test.py): IL1 (f_t=2 ⟹ h_{t-1}=2) は一般には偽
   (212違反) だが、d=1 ギャップ構成 (s偶・アンカー2・下=0) は 0 件。
   実際には E0/E1 により s 偶数なら in-domain アンカーは 2 になり得ない
   (TSI で t=s-2m は偶数 ⟹ E0 で f_t≠2; z-1 奇数なら h_{s-2m-1} は t 奇 ⟹ E1)。
   これが d=1 ケース s偶数の閉じ方。
9. **最終監査** (audit_c2.py): s≤14, z≤11, d≤15 の 91,260 セルで
   T-DC双方向・T-C2・T-CB・T-F1・T-LNSA・T-NT0・T-BND・T-E0E1 全 BAD=0。

## Results

- K3636 (grandchild-c2): C2・DC・CB・F1 の証明と BND-OD⟸L-NSA 単独帰着、
  L-framework の定理化。BND-OD の残りは L-NSA のみ。

## Notes

- 11x11 探索・verdicts は不消費。WIN/LOSS 判定は chain-owner 専権。
- check.py / build.py は未実行 (PC 到達不可)。
- 次候補: L-NSA 攻略 (T子の2セル構造 child-S(Y)=孫V₀安定 と W₀ の
  ¬child-U を繋ぐ新議論が必要)、d*(X,z) 精密法則、top line (f_s, h_{s-1}) 法則化。
