# 立方曲面 64 体タワー / Frobenius gcd 構造シリーズ 最終総括 (2026-12-23)

対象: F2 上の滑らかな三次曲面 36 同型類の底変換タワー (q=2..2^64 他, 64 体) と
W(E6) の Frobenius クラス構造、および関連する rationality / twist / キャラクタ理論。
K 項目: K2977–K3038 (62 項目)。索引: `research/log/2026-12-23-cubic-tower-series-index.md`。

## 到達点

1. **64 体タワー** (K2977–K3002): F2 の 36 同型類を 64 体へ底変換し、Frobenius 類数・
   点/直線ヒスト・closure・bounds を確定。`output/tower_summary.json`。
2. **gcd(d,360) 型構造** (K3003–K3007):
   - class(g^d) は gcd(d,360) のみに依存し **24 型** (360 の約数)。
   - d=1..64 で 19 型、未出現 5 型を d=72,90,120,180,360 で実現 (K3004)。
   - 細分順序 = 360 の約数束 (46 covers, K3005); 合成は map_d∘map_e = map_{gcd(de,360)} の
     可換モノイド (K3007; units {1}, zero {360}, idempotents 8 個)。
3. **不変量表** (K3006) と **Aut** (K3000/K3006): n_blocks, n27, |Aut|;
   Aut_F(66880) = 25920 (d 偶数) / 720 (d 奇数) 全 d≥1。
4. **gcd 型不変量の一般論** (K3015, K3016): 直線数・trace 分布・任意のクラス関数が gcd 型;
   d=3..6 未カバー等の限界を明記。
5. **rationality** (K3009–K3014, K3017–K3019):
   - 「全 g で class(g^d) が gcd(d,|g|) のみに依存」⇔ G rational。
   - rational: S_n, W(B_n) n≤7, W(D_n) n≤7, F4, E6, E7 (全数計算), W(E8) (文献定理)。
   - 非 rational: H2=I2(5), H3, H4, A_n, D5, D7..D12。
   - H4 では gcd 型性が破れる (18 sigs vs τ(60)=12; d=1 vs 7, K3017); small groups 統計 (K3018)。
   - 用語訂正: 「指数」は最大位数だった (K3013); E8 char-poly サンプリングは vacuous → 撤回 (K3014)。
   - **W(E8) は文献 (MO 134581; Humphreys §8.10 引用) の定理「結晶的 Weyl 群は全て rational」で決着** (K3019)。
6. **twist 数** (K3020): Frobenius 類ごとの F_q 同型類数 (q=2..64)。
7. **mass 公式** (K3021): q=2 全 18 類で Σ1/|Aut_F2| = |C|P_C(2)/51840、全 mass 16=q⁴。
   **Aut_F2 位数分布** (K3027): rigid 形 181440 (56.25%) 等。
8. **W(E6) キャラクタ理論** (K3022–K3038):
   - t = 1 + χ₆ (反射表現; K3022); t_prefix = trace(g^k) 検証と FS indicator (K3023)。
   - χ_k (k≥2) は virtual (K3029) — K3023 の分解記述を撤回; χ₂ = 1 + χ₂₀ − ψ₁₅ (K3030)。
   - 27 直線置換キャラクタ π = 1 + χ₆ + χ₂₀ (K3025)。
   - sixers_fixed = 1 + χ₆ + χ₁₅' + χ₂₀ + χ₃₀ (K3026, K3034)。
   - abcd 係数から χ₁₅'=−a, χ₈₁=b, χ₃₀=f−π+a (K3034; K3031 から再採番)。
   - sign キャラクタ = C16..C25 で −1 (K3035); sign twist で新既約 7 個。
   - **完全既約キャラクタ表 (25 既約)** をキャラクタ環 closure で再構成 (K3036):
     degrees [1,1,6,6,10,15×4,20×3,24×2,30×2,60×3,64×2,80,81×2,90],
     Σd²=51840, Σd=892 (involutions), 正規直交。
   - 検証 (K3037): 行・列直交, FS indicator 全 1, sign-twist 対合 (固定 5 = deg 10,20,60,80,90)。
   - クラス構造定数 N_{ij}^k (25³=15625) が全て非負整数 (K3038)。
9. **訂正・再採番**: K3013, K3014, K3023→K3029, K3031→K3034 (別レーンとの K 番号衝突)。
10. **掃除**: __pycache__ 削除、disk 空き ~7.9GB 維持。

## 数値 (最終)

- ゲート: **793 ゲート 0 失敗** (`uv run --locked python run.py`, ~110 s)
- テスト: **472 テスト OK** (`uv run --locked python -m unittest test_sixer`, ~30 s)
- 知識 validation: common.validate エラー 0 (対象 K 項目)。
- 新規 K 項目: K2977–K3038 (62 項目)。新規ゲート 約 800。

## 残る未解決

- 他の 35 クラスの Aut (66880 のみ全 d で確定)。
- bounds 改善 (q≥128 は上下界のみ; 例 F63 11..30, F60 3..18 等)。
- twist/descent の群論的記述 (K3020 は数え上げのみ; H^1 記述は未)。
- 完全キャラクタ表の教科書表との照合。

## 注記

- サブエージェント (opencode CLI, deepseek v4.1 flash / muse ember) は free usage limit と
  PI_AI_ERROR のため序盤以降は lead 計算のみ。各 K 項目・ログに「subagent なし」を明記。
- W(E8) の rationality は web の二次情報に基づく (原典 Humphreys は未確認)。
