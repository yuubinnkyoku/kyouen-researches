# Dot Phase60 — 多点外心分母、任意長方形固定相似型、有限体二次曲線（2026-12-31）

3つの独立な数学方向と、親の角度・四角形補題。Dot内のAstraを利用し、別のAstra3担当が証明レビュー（すべてPASS）。独立レビュー指摘に従い、角度監査の三角関数上界を下界に変更して再実行。既知の文献定理は初出と主張しない。

- [K8253](../knowledge/items/K8253-multiplicity-denominator-vandermonde.md)：4点では鋭かったq=O(A^{1/3})が5・6点でO(A^{3/10})、7・8点でO(A^{2/7})へ必ず改善する。Ramanaの既知Vandermonde恒等式に合理外心分子殻・共通因子除去を適用。点数依存上界、パリティ。915中心の幾何・22615閾値と独立Gaussian Bareiss検算。
- [K8254](../knowledge/items/K8254-angular-denominator-four-point-gap.md)：角度鳩ノ巣と面積単位による点数依存・四点定数の改善。119175円窓記録。m≥5はsinの有理下界以下を厳密に確認。
- [K8255](../knowledge/items/K8255-rectangle-similarity-slab-count.md)、[K8256](../knowledge/items/K8256-rectangle-similarity-affine-threshold.md)：固定相似型に対して任意W,Hを独立に入力する定数回算術の厳密計数。長辺一次化の鋭い閾値M(k)を容量交換で解き、終局周期を得る。独立小窓336、倍率走査160、巨大非飽和5:4板別法一致。別担当追加100型で計数・閾値・周期各300件。
- [K8257](../knowledge/items/K8257-inert-prime-conic-modular-capacity.md)：p≡3 mod4,p≥19で全アフィン二次曲線上の合同非零認証の正確な最大(p+1)/2、達成型を分類。Girard–Griffiths–Hamidouneの制限和定理を利用。p=19は位数18/20の全38位相を別担当の全数DPでも一致。
- [K8258](../knowledge/items/K8258-conic-modular-integer-separation19.md)：同じ20点で合同認証10、整数座標安全17（唯一の三点削除）、直接整数行列式と独立検証。全盤ではない。
- [K8259](../knowledge/items/K8259-center-preserving-circle-multiplicity-doubling.md)：四点の無限族から同じ外心の点数倍増。固定B=1,29で8点以上のq=Θ(A^{1/5})族、5・6点の最適指数[1/5,3/10]は未確定。

これらは幾何・数論・有限計算についての結果であり、実盤の勝敗・探索計算量改善・全格子の極値を示していない。巨大な未知盤探索は起動せず。
