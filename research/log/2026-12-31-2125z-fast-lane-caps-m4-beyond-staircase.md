# 2026-12-31 2125z fast lane — STAIRCASE 以深の構造 (t+k ≥ M+2) + t 線三位一体 + 拡張 Z-ROW [1,M]: SCOPE CLAIM

K8333 (定理STAIRCASE) のスコープ外リスト最優先項目「t+k ≥ M+2 の構造 (FRONT 則の完全化・単一交叉構造との接続)」を本レーンが claim する (claim-first・head d0370f61 時点で beyond-staircase / t-line / 拡張 Z-ROW のクレームなし・2005z レーンは exitL ラダー L(40) (仮K8357)・2010z レーンは m 列 flip/saturation (K8352..K8354, K8356)・1755z レーンは e2 予測判定で本項目と重複なし)。

## 構成子予備探索で既に確認済みの構造 (厳密整数・構成子は K8331 と同一系譜、SEED-T 恒等式 2,145/2,145・Z-ROW 2,929/2,929 再現済み)

- **(E0) 拡張 Z-ROW (新規・全称証明見込み)**: NumL_a(t,v) = 0 が t ∈ [4,M] でなく **t ∈ [1,M] 全体** (t=1 は (t−1) 因子と j=v+1 因子、t ∈ [2,3] は j = t(v+1) ∈ [4,a−1] 因子と tv ≤ a−1−t 因子) で成立。a=8..29 の t 線符号掃引でゼロ集合 = [1,M] を全例確認。
- **(E1) STAIRCASE-EXT**: 拡張 Z-ROW からゼロ三角形 {t ∈ [1,M], t+k ≤ M} と定数反対角線 t+k = M+1 (t ∈ [1,M+1]) が K8333 と同じ Pascal 論法で全称拡張される。
- **(E2) t 線三位一体 (有限センサス + 予想)**: Num(t,v) の t ≥ 1 整数点符号は (i) ゼロは [1,M] のみ、(ii) [M+1, e(a,v)] で正、(iii) A_a(v) < 0 (K8310) なら e の後負に**単一交叉**、A_a(v) > 0 なら永不負化。e(2)(28)=63・e(2)(29)=66・e(3)(29)=176 は K8325/K8327 出版値と一致。
- **(E3) beyond-region センサス (a=6..40 × v=2..20・有限差分)**: t ∈ [4,M+1]・t+k ≥ M+2・k ≤ a+1 の領域で **ゼロ 0 件**・各行の符号列は単一交叉 (+…+−…− または全 +)。最終符号は sign(A_a(v)) と一致。
- **(E4) m 列との統一読み**: m(v)(a) = max{k : d_k(4,v) > 0} が K8356 の m(4)/m(5) 飽和表・K8338 の m(2)(85)=72・K8352 の m(3)(38)=35 をすべて再現 → m 列プログラム (K8352..K8356) は t=4 行の反転点 k*(4,v,a) の読みに他ならない。

## 実行計画

verify_beyond_staircase.py (fail-closed・厳密整数・G ゲート群) で (E0)/(E1) の全称証明ステップを機械対照しつつ、(E2)/(E3) の大規模センサス (t 線は e+マージンまで走査・差分表は a ≤ 60 × v ≤ 16) を確定 → K item (仮番号 K8358・出版時に再確認) + kit + log。証明済み部分 (E0/E1) は universal theorem grade、(E2)/(E3) は established-finite-range + conjecture grade を明確に区別する。

11×11 空盤は UNKNOWN のまま・verdicts 不消費・全行 adoption-pending scratch。
