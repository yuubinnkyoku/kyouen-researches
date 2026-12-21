# 2026-12-20 2350z ep+ band claim (fast lane s11)

status: CLOSED
scope: K2750 の OPEN 項目「ep+ band（r = k−c, 1 ≤ c ≤ j+2, caseB 外）の条件付き不在の全称化」と
K2749/K2750 の OPEN 項目「j=0 flicker パターンの特徴化」を本セッションで着手:

1. **ep+ band の符号の全称決定**: band member（実効的に 1 ≤ c ≤ j+1・c = j+2 は 2r = fi で常に除外メンバー）
   の h^+ が ep+ 窓内で終始負であること（⟹ 条件付き不存在の全称化）の初等証明。
   分解 h^+_c = 2[T1(c) − T1(j+2)]（T1(n) = sin(nθ)·g(x′−nθ)・x′ = 2kθ−π/2）を軸に
   c ≥ 3 / c = 2 / c = 1 × j の場合分けで証明する見込み。例外 (j,k,c) = (0,3,1) の条件付きは
   窓端符号の厳密認証で確定予定。
2. **系 E+ の全称化**: band が全称決定されれば edge-sign 判定（内部根 ⟺ h_lo < 0 < h_hi）が
   ep+ 側でも全 member（caseA/caseB は K2750 M+・band は本項）で成立し、
   K2749 追補⑦の 70716/70716 観測が両窓とも全称定理になる。
3. **PIVOT 構造の出版**: h^+_c = 2[T1(c) − T1(j+2)] は全 member で成立し、
   除外メンバー c = j+2（2r = fi・g 原子と f 原子の引数が一致するメンバー）が
   ep+ 窓の全 member の条件付き判定の普遍ピボットであること。
4. **j=0 flicker のクローズ**: j=0, r=1（s=1 member）は ep− 窓では h_lo = f(3u/2)−f(5u/2) < 0
   （f 単調）かつ共有境界値 ≡ 0 で、M− 単調性より開窓内常に負 ⟹ いかなる k でも条件付きにならない。
   散発ヒットは境界接触アーティファクト（K2749 追補⑥・K2750 remark の全称化）。

重複回避: 2245z mono-edgesign セッション（K2750/K2751・CLOSED）の OPEN リストのみを着手。
長期レーン（2330z class-34934・2215z class-9478）は無関係・ファイル重複なし。
K 番号は push 直前に main で空きを確認して採番（K2752 が候補）。
11×11 空盤 UNKNOWN 不変・verdicts 不消費。

## 結果（2026-12-21・CLOSED）

1. **ep+ band の符号の全称決定**: 達成 [PROVED・K2752 BAND-NEG]。
   ただし claim 予想の分解 h^+_c = 2[T1(c) − T1(j+2)] は **訂正**:
   正しくは h^+_c = 2[T1(c;θ) − T2(θ)]（T2(θ) = sin((j+2)θ)·g((j+2)θ−x′)
   ≠ T1(j+2)・g は偶関数でないため）。DECOMP 恒等式自体は全メンバーで
   成立（機械 1.11e-15）。例外 (j,k,c) = (0,3,1) のみ条件付き
   （h_lo = 1−√2 < 0・h_hi ∈ (0.0429, 0.0431) > 0・BigInt 認証・IVT）。
2. **系 E+ の全称化**: 達成 [PROVED]。有効メンバーは caseA ∪ band で
   被覆（caseB は不要）⟹ edge-sign 判定は ep+ 側も全メンバー全称。
   K2749 追補⑦の 70716/70716 観測は両窓とも全称定理に昇格。
3. **PIVOT 構造の出版**: **撤回・訂正**。T2 = T1(j+2) は誤りで、除外
   メンバー c = j+2 は h ≡ 0 ではなく 2sin(fiθ)−2sin(2kθ) に退化する
   のみ。普遍ピボット構造は存在しない。DECOMP の正しい形のみ K2752 に収録。
4. **j=0 flicker のクローズ**: 達成 [PROVED・FLICKER-CLOSE]。
   (j,r) = (0,1) はどの k でも条件付きにならない（両窓・全称）。
   散発ヒットは境界接触アーティファクト確定。

成果物: K2752（status: proved）・experiment kit
research/experiments/epplus-band-2350z-20261220/（bandneg.js・PROOF.md・
README.md・outputs/bandneg-results.txt・20 OK・違反 0・2 回実行 byte 一致）。
K2750/K2749 に追補で OPEN クローズを反映。
