# ag2q-uspectrum-4subsets-20261130 (K1444)

共円ゲーム研究・AG(2,q) 正規形 hyperoval チャートの高速レーン成果 K1444:
**4 点部分集合の決定方向数 u のスペクトル**。

## 結果の要約

- **定理 A [PROVEN・全称]**: tangent chart で u(S) ∈ {3,6}。
  （3 つの matching 方程式が char 2 ですべて u 総和=0 と同値、K1443 補題 T1 経由。）
- **定理 B [PROVEN・全称]**: conic-secant chart で u(S) ∈ {3,5,6}、u=4 は
  構造的に不在。4 ケース（4f / INF+3f / N+3f / INF+N+2f）すべてで
  「どの 2 つの matching 方程式も残りの第 3 式か矛盾を導く」ことを
  K1443 の方向公式 D1–D4 を用いて証明。
- **定理 C [PROVEN・全称]**: max_u(4) = q+1−min u(S):
  tangent 全 h（q≥4）で q−2、secant h 偶数で q−2、
  **secant h 奇数（q≥8）で q−4**（u=5 存在の構成的証明つき、
  K1443 の有限実測を全称定理に昇格）。
- **観察 D [EXHAUSTIVE + CONJECTURE]**: external chart でも u=4 が
  一切現れない（全 chart q≤16、3 chart で q=32,64 を完全列挙）。
  external h 奇数の max_u(4)=q−2 は K1442 から PROVEN。
  external h 偶数の q−4 は q≤64 で EXHAUSTIVE・全称は CONJECTURE。
- **補題 L [PROVEN・全称]**: external chart の方向ラベルのスカラー簡約
  λ(s,t)=(st+c)/(s+t+1)、λ(s,N)=s²+c、λ(s,INF)=s、λ(INF,N)=∞。
- 機械パターン（未説明）: secant h 奇数の u=5 witness が全 q で
  {P(2),P(3),P(4),P(5)}、external h 偶数の witness が {P(0),P(1),P(2),P(3)}。

## ファイル

- `probe_k1444.js` — 決定的 probe（P1 spectrum 全列挙 / P2 軌道均一性 /
  P3 #held 構造 / P4 witness 探索 q≤2048 / P5 λ-簡約照合 / P6 count3 再照合）。
  12 checks。実行約 2 分（q=64 全列挙と q=2048 witness が主要部分）。
- `verify_k1444.py` — 独立検証器（桁ごと多項式環 GF・行簡約交点計算・
  別 brute・probe 出力との cell-by-cell 突合）。V1..V11、ALL_OK。
- `PROOF.md` — 定理 A/B/C の証明、補題 L の導出、観察 D の限界と
  証明失敗の開示、機械検証の範囲。
- `out/probe_k1444.json`、`out/verify_k1444.json` — 出力（2 走 byte 同一）。
- `fresh_run.sh` — クリーン再実行手順。
- `MANIFEST.md` — ハッシュ・整合表。

## 再現

```bash
bash fresh_run.sh
```

## 前提知識との接続

H = {P(t)=(t²,t,1)} ∪ {INF,N}、チャート = PG(2,q)∖ℓ∞。
K1442（external 平行四辺形分類）、K1443（tangent/secant 分類）の続き。
u(S) = 6 − #held(S)（#held = 成立した matching 方程式の本数）で
u=4 ⟺ #held=2。標準 11×11 の verdict は全時点 UNKNOWN・不消費。
