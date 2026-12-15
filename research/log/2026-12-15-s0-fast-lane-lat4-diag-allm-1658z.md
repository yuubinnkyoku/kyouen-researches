# 2026-12-15 s0 fast-lane: LAT4-DIAG-ALLM (1658z)

## 経緯

前回高速レーン（K2400, 1347z）の次課題(b)「diagonal族 m-parity 3分類の
一般 m 定理化」に着手。前セッション（同一継続）で Hermite 基底による
full run（40実行・26 skip）と rho2 閉形式の発見まで進んでいたが、
guard サイトの解析で t2 = numT·adjG のスケーリングに D² の誤りがあること
が判明（双対ノルムの ambient/true 混同）。正しくは adjG_jj = m⁶·|N_j|²/m²
で、Hermite 基底の利得は因子2のみ。しかし第4双対を Cauchy-Schwarz
最小の平坦ベクトル w（Σw = m・|w|² = m²/4）にすると adjG_44 = m⁶/4
まで下がり、4|m が 36→44 に延長できることを見出した。

## 本回の成果（K2405）

1. **平衡基底（双対余因子構成）**: 双対行
   N = {(1,−1,0,0),(0,1,−1,0),(0,0,1,−1),w}（w = ⌊m/4⌋/⌈m/4⌉ 平坦）の
   余因子行列 B = cof(N)。B·Nᵀ = m·I で membership と det = m³ が
   構成的に保証される（旧版の w=(⌈m/2⌉,⌊m/2⌋,0,0) は利得因子2のみで
   40+ が通らないことを実測確認済み）。これで Z4d40 = 501/1600・
   Z4d44 = 303/968 が新規に走破（Theorem B と完全一致）。
2. **m=48 の intrinsic skip 特定**: t2 = numT·m⁶/4 ≈ 2.03e16 > 2^52 で、
   Σw = m ⟹ |w|² ≥ m²/4（Cauchy-Schwarz）より如何なる基底でも不可能。
   実測 skip が下界どおりの値（6644736·3057647616）で発生。
3. **full run ×3**: RAN 42・SKIPPED 1（Z4d48 のみ）・checks=236224・
   failures=0・3回 byte-identical・JSON sha256 58b69d77…。
4. **Theorem A の代数導出（新規・手証明2補題）**:
   - Lemma A1: relevant は 2Λ_m コセットの厳密最小（平行四辺形恒等式で
     手証明）。
   - Lemma A2: relevant は v = v1+v2 (v1·v2 ≥ 0) なる分解を持たない
     （同様に手証明）。
   - 16コセットの最小値（rounding 計算）から A2 で除外すると予測集合が
     ちょうど残る: odd は等号（30=30）、偶数の余分（12/28個）は全て
     予測 relevant 2本の直交和。→ relevant ⊆ 予測（全 m 一様・手証明）。
   - δ の relevance も全 m≥2 で手証明（Σ(w_i²−w_i) > 0）。
   - coset_minima_xcheck.js で26値 failures=0。
5. **Theorem B rho2 の手証明**: relevant 16半空間から BigInt Cramer で
   厳密頂点列挙すると48頂点が全て距離² ちょうど 5m²/16+1（iso-vertex）・
   座標は 2x_i = c+(m/2)j_i（j 連続・c = m/4±1）型。凸性で
   rho2 = 5/16+1/m²。rho2_vertex_xcheck.js が30格子1222 checks failures=0
   （odd/≡2(4)/D4d の rho2 も代数 relevant 集合から独立確認）。
6. **rho2 閉形式4本**・**分類 signature 確定**・**ACH_UNION/MISSING**:
   item・receipts 参照。

## K番号

前セッションでは K2403 を仮番号としていたが、最新 main で K2403 が
他レーン（TSM-INTERLEAVE）に取得済み・K2404 が skip-why レーンの次回
予約（log に明記）だったため **K2405** に変更した。

## 検証

- kit: lat4-diag-allm-1658z-20261215（scripts 3本・output・receipts・
  MANIFEST）。README に開示変更2件（relevant_set 返却・平衡基底）と
  guard 境界解析を明記。
- 11×11 空盤は UNKNOWN 維持・verdicts 不消費・check.py/build.py は
  repo checkout なし（fast-lane 慣例・開示）。

## 引き継ぎ

- 並走は活発（本日 K2370〜K2403・15:45Z 別レーン merge・16:46Z 再採番
  commit）。push 前の最新 main 再取得と K 番号スキャンは必須。
- 次課題は K2405 item 参照: (a) Theorem A 逆包含の一般 m 手証明
  (b) odd/≡2(4) rho2 の頂点構造一般化 (c) D4d 代数導出 (d) 2次対角族
  （2d-cap2-diagonal 系）との接続。
