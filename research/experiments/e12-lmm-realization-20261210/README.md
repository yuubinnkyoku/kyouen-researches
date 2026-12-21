# e12: LMM/PQa 実現判定 (Theorem B) — realized ⟺ live ∧ principal と neither 上界 25,052→20,432

date: 2026-12-10
lane: 高速レーン (s11)
status: 完了 (2 回実行・byte-identical, E11_TOTAL_BAD=0, E12_TOTAL_BAD=0)

## 概要

e11 (K2030/K2031) の直接の後続。類モデルの z-class (g,z) の**実現判定を完全決定**する
機械 (Gauss/Zagier 不定二元二次形式の簡約 + principal cycle) を実装し、
**Theorem B: クラス (g,z) が実現される ⟺ live ∧ principal** を確立した。
57/95 分岐 (4Δ′<2^53 の全候補) の 36,920 クラスを全判定し、
neither-orbit 上界 (類レベル) を **25,052 → 20,432** に精密化した。
うち 6 小 bound 目標分岐の neither は **exact census** (0/4/0/0/0/4)、
4 分岐は neither クラスが**大域的にゼロ** (neither 自由が確定)。
260 window 点 + 57 census 代表点がすべて判定と一致 (実現点は全て principal、
census 類型も全一致)。決定論的・2 実行 byte-identical。

## 理論 (K2035 に昇格)

分岐 (aL, pq, cL)、N′=aL·cL、Δ′=aL·pq、クラス (g,z): g²|N′、M=|N′|/g²、
N=N′/g² (符号付)、z²≡Δ′ (mod M)。実現点 (X=aL·w, r) から
g=gcd(X,r)、z≡X₁r₁⁻¹ (mod M)。

**Theorem B**: クラス (g,z) が整数点で実現される ⟺ live ∧ principal。
- **principal**: G_z=[N,−2z,(z²−Δ′)/N] (disc 4Δ′) が [1,0,−Δ′] に proper 同値
  (⟺ G_z の簡約形が principal cycle 上にある)。
- **live**: 非 DEAD ∧ j₂≠t ∧ ロック適合 (e11 K2030)。

**(⟸) principal ∧ live ⟹ 実現**。principal ⟺ α²−Δ′γ²=N の原始解で
αγ⁻¹≡z (mod M) を満たすものが存在 (表現↔類対応、構成的に検証)。このとき
w=gα/aL, r=gγ は (E) を満たし (g²N/aL=cL)、z-class も一致する。
積分性 aL|gα は**gap 不等式** v_p(aL) ≤ v_p(g)+min(v_p(z),v_p(M)) (∀p|aL)
で十分 (原始解は α≡zγ (mod M) を満たすので v_p(α)≥min(v_p(z),v_p(M)))。
live ⟹ gap は素数ごとの場合分析で証明され、機械は 12,972 live クラス全件で
違反 0 を確認。→ principal live クラスはすべて実現 (構成的検証 536 件、
行列が小さい分岐で方程式・gcd・合同・aL|gα 全 PASS)。

**(⟹) 実現 ⟹ live ∧ principal**。live 側は e11 の DEAD/DEAD2/ロック補題。
principal 側は古典対応 (実現点の (α,γ)=(X/g,r/g) が原始解で根 z を与える)。
較正 (S7a): 合成 81 Δ′×N=±1..±40、5,372 z-class の両方向検証 —
brute 実現 1,889 z は全て principal (偽陰性 0)、principal 判定 1,901 は
全て構成検証 PASS (偽陽性 0)。M=1 (負 Pell) も同格 (162 ペア、81 件中 19 件可解)。

**D₂ (j₂=t) の新証明**: j₂=t クラスは N≡2 (mod 4) かつ Δ′≡1 (mod 4) ⟹
α²−Δ′γ²≡2 (mod 4) は原始解なし ⟹ ¬principal。機械: 57 分岐全 j₂=t クラスで
principal 判定 0 (K2028 の j₂=t⟹非実現が form レンズで再証明)。

**gap 不等式は必要条件であって死亡証明書ではない**: ¬gap ⟹ 非実現は有効だが、
逆 (DEAD/¬lock ⟹ ¬gap) は偽 — pos(554,109) に 63 反例 (¬lockOK ∧ gapOK ∧ ¬principal)。
DEAD-principal 580 類・nolock-principal 89 類は「Pell 可解だがゲーム障害」
(実現には live ∧ principal の両方が必要、どちらか片方では不十分)。

## 数値結果 (K2036)

- 判定 57/95 分岐 (目標 6、out-of-scope 4Δ′≥2^53 は 38、cycle-cap 失敗 0)、
  クラス 36,920 全件判定 (簡約 cap 到達 0)。
- live 12,972 / principal-live (実現) 1,060 / unrealized-live 11,912。
  実現の内訳: **main=301, flip=301, both=46, neither=412** (和 1,060 ✓)。
- 6 目標分岐 exact neither census: **neg(949,493)=0, neg(377,197)=4,
  neg(3809,3137)=0, pos(89,17)=4, neg(5317,2965)=0, neg(1097,593)=0**。
  4 分岐は neither クラス自体が存在せず、**大域 neither 自由が確定**。
  pos(89,17) の 4 neither 類のうち 2 類 (z=10225605, z=17405115) は e3 window
  点 (±55,±219) で到達済みの hardFpp 類 (e10 realizedHardFpp 列) と完全一致。
- neither-orbit 上界 (類レベル): **25,052 → 20,432**
  (57 分岐 exact 412 + 38 分岐の従来 boundD3 20,020)。
  軌道への読み替えは K1975 系T5 の軌道↔類対応による。
- principal cycle 長は 2 〜 1,273,422 (pos(12385,109))、最大でも
  Number 安全域 (D<2^53) 内で歩行完了。
- 点検証: window 260 点 (57 分岐上の 412 点のうち) + census 代表 57 点、
  全て principal・census-cat 完全一致 (trichotomy K2012 系I / K2022 系L/M/N
  の実データ検証)。

## 実装ノート (方法論的発見)

**ρ 単独の簡約は ac>0 領域で停滞する**: G_z の初期簡約を Buell 窓付き ρ のみで
回すと、a·c>0 (b²>4ac) の「正定風」領域で |a|,|c| が殆ど動かず b が
1 ステップ ~s/2 ずつ這う crawl が起こり、|a|~10¹¹ では 30 万ステップ超
(旧実装で 165 クラスが cap 超過・10 window 点が未判定)。修正:
ac>0 のとき T_k (k=round(−b/(2a))、|b′|≤|a|) を施してから S で交換すると
|c′|≤max(|a|/4, D/(4|a|)) で幾何縮小し、|a|≤s になると同時に ac<0 に反転、
以後の ρ は reduced cycle に O(log) + サイクル入場ステップで到達する。
全 36,920 クラスが簡約完了 (cap 0)。この停止性の証明も README 上記の通り。

## 入力 (sha256 ピン・S0 で照合、e11 と同一 8 ファイル)

| ファイル | repo 内パス | sha256 |
|---|---|---|
| branches_110.txt | research/experiments/e3-neither-patterns-20261209/scripts/branches_110.txt | e9935149…08dcbc6 |
| e10.log | research/experiments/e10-census-closedform-20261210/output/run1/e10.log | b464a9b9…cc2ea2f8 |
| e3_analysis.log | research/experiments/e3-neither-patterns-20261209/output/run1/e3_analysis.log | 92a3d66c…a3b430 |
| e3_search-1..5.log | 同 output/run1/ | e11 MANIFEST 参照 |

e11_corelock.js (S0-S6 を verbatim 再実行) は make_e12.py が sha256 ピン検証
(41291ee2…) の上で e12_block.js と連結し e12_lmm_realization.js を生成する。

実行: `node scripts/e12_lmm_realization.js [input_dir]` (input_dir 省略時 ../input)。
出力は決定論的 (2 回実行で byte-identical、run1/run2 参照)。

## 検証の限界・免責

- 本 kit は repo checkout 上ではなくサンドボックスで実行したため、
  check.py / build.py は未実行 (慣例開示)。
- 38 out-of-scope 分岐 (4Δ′≥2^53) は従来の boundD3 のまま (保守的で健全)。
  BigInt 実装への拡張は可能だが今回の範囲外。
- 「exact census」は類レベルの厳密値。軌道レベルの読み替えは K1975 系T5
  (軌道↔類対応) の引用として提示し、それ以上の全称主張はしない。
- 11×11 空盤は UNKNOWN・verdicts 不消費。WIN/LOSS 判定は chain owner 専限。
