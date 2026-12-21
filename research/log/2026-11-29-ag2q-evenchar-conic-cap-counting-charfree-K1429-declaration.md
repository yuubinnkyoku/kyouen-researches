# 宣言: AG(2,q) 円錐pencil cap計数の偶数q拡張・標数自由化 — K1429 仮番号

- 日時: 2026-11-29
- 形式: single-owner・publish-then-execute (本宣言を出版してから実験・検証を実行する)。
- HEAD pin: `e4fe024215656df1fed8dd871c636e4241c744b4` (宣言時点の main)。
- 主題: K1428 の開放問題「偶数qでは q-arc が conic に乗らない (hyperoval) ため L1-L3/T1/T2 の
  どこまで生きるか」に回答する。N_i (アフィン類型別非退化円錐個数) の閉形式が
  **標数自由**であることの証明と、偶数q (q=4,8,16) での機械検証、
  および偶数q特有の t=6 スロット (hyperoval・完全6-arc) の全数分類。
  高速レーン (有限幾何 bookkeeping)。実験dir予定:
  `research/experiments/ag2q-evenchar-conic-cap-counting-charfree-20261129/`

## 事前登録する主張 (宣言時点で証明方針は確定、数値はスクラッチ計算による予測値)

記号は K1428 と同一: N_0, N_1, N_2 = ℓ_∞ が external / tangent / secant となる非退化円錐の個数、
conic(t) = N_0·C(q+1,t) + N_1·C(q,t) + N_2·C(q−1,t)。

- **定理A [PROVEN方針・標数自由・q≥3]**: N_0 = q³(q−1)²/2、N_1 = q²(q²−1)、N_2 = q³(q²−1)/2 は
  **全素数冪 q** で成立する (K1422/K1428 の奇数q限定を解除)。
  証明方針: (i) 非退化円錐総数 = q⁵−q² (PGL(3,q) 軌道計算・標数自由)。
  (ii) N_1 = (q+1)·q²(q−1): ℓ_∞ の固定点で接する円錐の正規形 X²+dXZ+eYZ+fZ² は
  e≠0 のときちょうど非退化 (偶奇両標数で勾配計算により確認)。
  (iii) N_2 = C(q+1,2)·q²(q−1): ℓ_∞ の2点を通る円錐の正規形 XY+dXZ+eYZ+fZ² (b=1) は
  f≠de のときちょうど非退化 (偶奇両標数)。N_0 = 総数 − N_1 − N_2。
- **定理B [PROVEN方針・全素数冪]**: K1428 の L1/L2/L3 (標数自由・m_3=(q−1)², m_4=q−2 (q≥3),
  m_5=1) と定理Aを合わせ、T1 (conic(t) 計数)・T2 (#3-caps = C(q²,3)−q(q+1)C(q,3) =
  conic(3)/(q−1)²、#4-caps = conic(4)/(q−2)、#5-caps = conic(5)) は**全素数冪 q≥3** で成立
  (K1428 開放問題の肯定的解決・T3 の NC_t=0 for t≤5 も標数自由)。
- **[EXHAUSTIVE 予測] q=4**: cap census (サイズ0..6) = [1,16,120,480,840,288,48]、
  N=[288,240,480]、conic(6)=0、NC_6(4)=48 (=全6-capが非conic)、PG(2,4) hyperoval総数168、
  48個すべての6-capはhyperovalに含まれる。
- **[EXHAUSTIVE 予測] q=8**: cap census (サイズ0..10) = [1,64,2016,37632,404544,2145024,4158336,
  1666560,584640,125440,12544] (K1421出版 per_k と全セル事前一致)、N=[12544,4032,16128]、
  conic(6)=1,279,488、NC_6(8)=2,878,848。**6-cap全数 (4,158,336個) の三分岐**:
  conic内 1,279,488 / hyperoval内 (非conic) 1,919,232 / 中間サイズ7..9 ちょうど0 /
  PG(2,8)完全6-arc 959,616 (=K1421 AG最大6-cap数と一致・全数AG-maximal)。
- **[EXHAUSTIVE 予測] 多重度一様性**: q=4 で全3/4/5-capが m=9/2/1、q=8 で全3/4/5-cap
  (37,632/404,544/2,145,024個) が m=49/6/1、違反0。
- **[EXHAUSTIVE 予測] q=16 (円錐censusのみ)**: N=[460800,65280,522240] (=q⁵−q²=1,048,320)。
- **[VERIFIED-WITNESS 予測]**: AG(2,8) に「いかなるconicにもhyperovalにも含まれない完全PG 6-arc」
  が存在する。witness 5件 (point id = y·8+x, GF(8)=GF(2)[t]/(t³+t+1), modulus 0xB):
  [6,9,10,34,35,46], [11,32,48,53,59,62], [22,29,31,37,55,60], [16,29,33,43,58,61], [9,37,47,50,58,62]。
- **[HEURISTIC]**: 非conic 6-capのランダム標本 (seed 42・10,000件) での最大PG-arc拡張サイズは
  {6 (完全), 10 (hyperoval)} の二値のみ (中間7..9は標本ゼロ) — 全数分類が上記のとおり厳密に裏付ける。

## 検証計画 (宣言後に実行)

1. Node 円錐census (char 2 勾配判定): q=4,8,16 で正規化2次形式全走査により N_i を独立計数。
2. Node cap census: q=4 全数・q=8 全数 (BigInt mask DFS)・多重度一様性の全数検査。
3. Node 6-cap全数三分岐 (q=4: hyperoval拡張性、q=8: conic/hyperoval/中間/完全の4分類+AG-maximal判定)。
4. Python 独立検証器 (実装共有なし・GFは桁ごと多項式環・非退化判定は零点数 q+1 + double line排除・
   cap計数は直接組合せ): V1 円錐census q=4,8、V2 q=4全cap census、V3 q=4全cap多重度、
   V4 q=8 #3/#4-caps 直接計数、V5 witness 5件の独立性検査 (cap性・非conic・PG完全性)。
5. 正規形代数の機械検査 (pencil/net/N_1/N_2 の特異点計算を q=8,16 で直接確認)。

## 規約

- K1429 は仮番号 (宣言時 main は K1428 まで)。
- 有限計算・証明・ヒューリスティックを混同しない。三分岐・多重度は q=4,8 の全数であって
  一般qの全称主張ではない (定理A/Bのみ全称)。
- 標準11×11空盤・19 roots・二石root・第三手・S2・全closure class は全時点 UNKNOWN・verdict 不消費
  (本成果は有限幾何 bookkeeping のみ)。
