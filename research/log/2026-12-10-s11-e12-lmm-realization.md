# 2026-12-10 e12: LMM/PQa 実現判定 (Theorem B) — neither 上界 25,052→20,432・6 目標 exact census

s11 高速レーン。e11 (K2030/K2031) の直接の後続。「LMM/PQa による実現判定」
(e11 ログの残務) を完了した。

## やったこと

1. **Theorem B (K2035)**: z-class (g,z) の実現 ⟺ live ∧ principal
   (principal = G_z=[N,−2z,(z²−Δ′)/N] が [1,0,−Δ′] に proper 同値)。
   (⟸) は表現↔類対応 + gap 不等式 v_p(aL)≤v_p(g)+min(v_p(z),v_p(M))
   (live ⟹ gap は場合分析で証明、機械 12,972 live クラス違反 0)、
   (⟹) は e11 補題群 + 古典対応。D₂ (j₂=t) の mod-4 新証明も確立
   (N≡2 mod 4 ∧ Δ′≡1 mod 4 ⟹ α²−Δ′γ²≡2 mod 4 不可解)。
2. **e12 kit** (`research/experiments/e12-lmm-realization-20261210/`):
   e11 S0-S6 を verbatim 再実行 + S7a 較正 (合成 6,480 ペア両方向) +
   S7b/S7c 全分岐判定 (Gauss/Zagier 簡約・Buell 窓・SL₂ 行列による構成検証)。
   2 実行 byte-identical、E11_TOTAL_BAD=0、E12_TOTAL_BAD=0。
3. **結果 (K2036)**: 判定 57/95 分岐 (out-of-scope 38 は boundD3 のまま)、
   36,920 クラス全判定。実現 1,060 類 (main 301 / flip 301 / both 46 /
   **neither 412**)。neither-orbit 上界 (類レベル) **25,052 → 20,432**。
   6 目標 exact neither census: neg(949,493)=0, **neg(377,197)=4**,
   neg(3809,3137)=0, **pos(89,17)=4**, neg(5317,2965)=0, neg(1097,593)=0。
   **4 分岐は neither クラス自体がゼロで大域 neither 自由が確定**。
   pos(89,17) の neither 2 類は e10 realizedHardFpp 列と完全一致。
4. **点検証**: window 260 + rep 57 点、全 principal・census 類型完全一致。
   DEAD-principal 580・nolock-principal 89 類 =「Pell 可解だがゲーム障害」
   (live ∧ principal の両方が必要なことの実例)。

## 判断メモ

- 当初「DEAD/¬lock ⟹ gap 不合格」を機械に課したら pos(554,109) に 63 反例。
  gap 不等式は必要条件 (¬gap ⟹ 非実現) であって死亡証明書ではない。
  DEAD の根拠はあくまでロック補題 (K2030)。チェックを「live ⟹ gap」に
  絞り、DEAD/¬lock の gap 合格は計数のみに変更した。
- 較正 brute force に符号バグがあった (JS BigInt の % が被除数の符号を
  持つため負 z が生成され偽陰性テストが無効化)。修正して全緑。
- K1975 系T5 (軌道↔類対応) を引用する限り、類レベル exact census は
  軌道レベルの実現判定として読める。ただし README/K2036 では
  この読み替えを明示して過大主張を避けた。

## 失敗・修正 (kit 開発中)

- **ρ 単独の簡約が ac>0 領域で停滞** (最大の障害): G_z の初期簡約を
  Buell 窓付き ρ のみで回すと、a·c>0 の形式で |a|,|c| が不動のまま
  b が 1 ステップ ~s/2 ずつ這い、|a|~10¹¹ で 30 万ステップ超。
  165 クラスが cap 超過、10 window 点が未判定になった。
  修正: ac>0 で T_k (k=round(−b/(2a))、|b′|≤|a|) → S を挿入すると
  |c′|≤max(|a|/4, D/(4|a|)) で幾何縮小、|a|≤s で ac<0 に反転し
  以後 ρ は reduced cycle に到達 (停止性も証明)。
  修正後は 36,920 クラス全件が簡約完了 (cap 0)。未判定だった
  165 クラスのうち 11 が live-principal (main)、2 が DEAD-principal。
- 上記の影響で旧 run の unrealized-live 計上に 165 クラスの暫定値
  (null 判定を unrealized 扱い) が混入していた。新 run で全確定。

## 残務・引き継ぎ

- 38 out-of-scope 分岐 (4Δ′≥2^53) の BigInt 簡約拡張 (neither 上界
  20,020 分のさらなる直接縮小)。
- neg(377,197) の 4 neither 実現類の点構成 (window 外の最初の到達点) と
  「実現 ⟹ hardFprime なし」の理論化 (core-2 分岐での MIXED 実現)。
- check.py/build.py は repo checkout なしのため未実行 (慣例開示)。
  K2035/K2036 は仮番号 (AGENTS 規約・統合時に再採番可)。
- 11×11 空盤は UNKNOWN・verdicts 不消費。WIN/LOSS は chain owner 専限。
