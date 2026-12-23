# 奇数k dip窓の厳密恒等式・偶数k勝者構造の完成・b_n bracket の270倍細粒化 (0520z)

対象: K2859 次回レジューム項目 (1)(2)(3) の一括完了。記法・スイープ意味論は
0421z kit (research/experiments/ktpi-diag-coset-general-rays-0421z-20261223/)
と同一: レイ (k,t)、φ = atan(1/t)、kφ = π + 2sφ、s = k/2 − ρ、ρ = π/(2φ)、
n = ⌊s⌋、s* = s − n、N = t²+1、rung r の折り返し点 (±|x_r|, |H_r|)、
x_r = −N^k sin(2rφ)、H_r = N^k cos(2rφ)（ガウス整数 (t−i)^{2r} による厳密整数）。
minTT = 2 × (収集rungの2番小さい|x|)。verdict: NOFAIL ⟺ W < minTT（shadow or diag）。
数値検証: outputs/odd-dip-verification.txt（奇数k A-F、183レイ）、
outputs/bracket-analysis.txt（偶数k G-M、552レイ）。

## §1 奇数k: minTT の厳密式 (T1) [PROVED] — 0421z §4 typo 修正

奇数 k = 2m+1、band n（s = n + s*、s* ∈ (0,1/4)）。kφ = π + 2(n+s*)φ より

  2(m−n)φ   = π + (2s*−1)φ  →  |x_{m−n}|   = N^k sin((1−2s*)φ)
  2(k−2n)φ  = 2π + 4s*φ     →  |x_{k−2n}|  = N^k sin(4s*φ)

tt ペア（|x| 昇順）は s* < 1/6 で [k−2n, m−n]、s* > 1/6 で [m−n, k−2n]
（A: 183/183 一致）。よって

  **minTT = 2N^k sin(μφ),  μ = max(4s*, 1−2s*)**（n 非依存）。

0421z note §4 の compact formula「2N^k sin(2·max(4s*,1−2s*)φ)」は factor-2 typo。
正しくは sin(max(...)φ)。§4 の一階括弧内の値 (2(1−2s*)φN^k / 8s*φN^k) は正しい。
検証 B: max rel dev 1.5e-12。

## §2 奇数k: 最善 x-axis cluster 窓 U_n (T2) [PROVED]

  **U_n = {2n+1, m+n+1, k−4n−1, k, m−3n}**（n=0 で dip窓 {1, m+1, k−1, k, m}）。

各rungの|x|（2rφ の位相から直接）:

  rung 2n+1 : (4n+2)φ       rung m+n+1 : (4n+1+2s*)φ
  rung k−4n−1 : (4n+2−4s*)φ  rung k : (4n+4s*)φ
  rung m−3n : (4n+1−2s*)φ

−x 側の5点は角度 π/2 + |x|/N^k 順に並び、|x| の最小・最大は
ν = min(4n+4s*, 4n+1−2s*) と (4n+2) なので（介在rungなし、一階確認+C実測）、

  **W(U_n) = N^k (sin((4n+2)φ) − sin(νφ))**。

検証 C（regime 2/3 で winner == U_n）+ D: max rel dev 5.5e-13。

## §3 奇数k: 厳密 ratio 恒等式 (T3) [PROVED]

**(i) s* < 1/6**（μ = 1−2s*、ν = 4n+4s*）: 和積公式そのものによる manifest:

  sin((4n+2)φ) − sin((4n+4s*)φ)
    = 2 cos((4n+1+2s*)φ) sin((1−2s*)φ)

よって **ratio(U_n) = cos((4n+1+2s*)φ) < 1**（φ > 0 で厳密にstrict）。
n=0 では8/8本が float 最下位ビットまで完全一致（manifest ゆえ）。

**(ii) s* > 1/6**（μ = 4s*、ν = 4n+1−2s*）:
g_n(s*) := 2sin(4s*φ) − sin((4n+2)φ) + sin((4n+1−2s*)φ) = (minTT − W)/N^k とおくと

  g_n(1/6) = 2sin(2φ/3)(1 − cos((4n+4/3)φ)) > 0,
  g_n'(s*) = 2φ(4cos(4s*φ) − cos((4n+1−2s*)φ)) > 0
             （条件 4cos(4s*φ) > cos((4n+1−2s*)φ); φ < 1/400 で成立）

よって g_n > 0 on [1/6, 1/4)、つまり **ratio < 1**。両レジームは s* = 1/6 で
連続（値 cos((4n+4/3)φ) で一致）。検証 E: max rel dev 1.1e-12。

## §4 奇数k: NOFAIL の全称 (T6) [PROVED — 窓実在は per-ray COMPUTED]

T3 (i)(ii) から U_n は s* ∈ (0,1/4) 全域で W < minTT（strict）。
U_n がスイープの折り返し点集合中で実際に5連続窓であることは、
winner rung の同定（C: regime 2/3 全レイで winner == U_n）で per-ray 確認済み。
したがって **奇数kは全 s* ∈ (0,1/4)・全 n ≥ 0 で NOFAIL** = パリティ二分法の
厳密化。FAIL 領域は偶数k n=0 の s* < b_0 に固有。

## §5 奇数k: winner map (T5) [一階 PROVED + COMPUTED]

一階 ratio: U_n は regime 2 で cos((4n+1+2s*)φ) ≈ 1、regime 3 で (1+2s*)/(8s*)
（n 非依存）。span-1 対角窓（0421z §5 の基底分裂 (2s*, 1/2−3s*, 2s*, 1/2−s*)、
任意5連続の span = 1）は ratio → √2/(2μ)。比較:

  regime 1 (s* < (2−√2)/4): 対角 √2/(2(1−2s*)) < 1 → 対角勝ち
  regime 2 ((2−√2)/4, 1/6): 対角 > 1、U_n < 1 → U_n 勝ち
  regime 3 (1/6, (√2−1)/2): U_n (1+2s*)/(8s*) < 対角 √2/(8s*)（s* < (√2−1)/2）→ U_n 勝ち
  regime 4 (s* > (√2−1)/2): 対角勝ち

境界は O(φ²) シフト（データ一致: n=0 で 34 U_n / 27 span-1、境界近傍の
フリップ 1+2 本は regime 4 内の U_n 勝ちとして説明可能）。
検証 F: 0 violations、span = 1.0000（54折り返し対角窓）。

## §6 偶数k: 零対称窓補題 (ZS) [PROVED] — 0421z §6 の「ratio > 1」を訂正

任意のレイで、|x| の最小・2番の rung を ν, μ とすると（minTT = 2|x_μ|）、
折り返し点集合の5連続窓

  ZS = {μ(+), ν(+), 0, ν(−), μ(−)}   （0 は rung 0 の頂点 (0, N^k)）

は **W = minTT が厳密に等しい**:
xspan = 2|x_μ| = minTT（μ の ± コピーが窓の両端）、
yspan = N^k(1 − cos(θ)) < xspan（θ = asin 相当 < atan(2)、2sin²(θ/2) < 2sinθ）。
介在点は存在しない（|x| < |x_μ| は ν のみ、定義より）。

系: **W_best(shadow) ≤ minTT が常に成立し、FAIL-cand ⟺ W_best = minTT**
（knife-edge、ratio ちょうど 1）。0421z §6「cluster ratio > 1」は
「ratio = 1（ZS が同値境界で勝者）」に訂正。検証 H: 64/64 で
Wshadow と minTT の sha256 完全一致（slim レコード上で bit-exact）。
偶数k n=0 の FAIL-cand は全て勝者 rungs = {0, k/2, k}（ZS そのもの）。

## §7 偶数k: D_n プラトーと S窓 [PROVED]

**D_n 窓 {2n, k/2−3n, k/2+n, k−4n, k}**: |x| は
{(4n−4s*), (4n−2s*), 4n, (4n+2s*), (4n+4s*)}φ で、−x 側5連続窓の xspan は

  sin((4n+4s*)φ) − sin((4n−4s*)φ) = 2cos(4nφ)sin(4s*φ)

よって **ratio(D_n) = cos(4nφ) が厳密**（minTT = 2N^k sin(4s*φ)、偶数k全バンド共通）。
検証 I: 230/230 で float 完全一致（相対偏差 0）。

**S窓 {1, k/2−n−1, k−2n−1, k−2n, k/2−n}**（K2857 D4 の S型）:
|x| は {2, 2−2s*, 2−4s*, 4s*, 2s*}φ、−x 側5連続窓の xspan は

  **W_S = N^k(sin2φ − sin(2s*φ))**（= |x_1| − |x_{k/2−n}|、n 非依存）

yspan = N^k(cos2s*φ − cos2φ) = O(φ²) < xspan（L: bigint で厳密確認 3/3）。
**ratio(S) = (sin2φ − sin2s*φ)/(2sin4s*φ) → (1−s*)/(4s*)**。

**S窓は決して勝たない** [一階 PROVED + 552/552 COMPUTED]:
- s* < 1/5: ratio(S) > 1 で保護しない（ZS=1・D_n<1・対角 が上）。
- 1/5 < s* < 1/4: S は保護するが、S vs 対角の交点は
  (1−s*)/(4s*) = √2/(8s*) ⟺ s* = 1 − √2/2 ≈ 0.2929 > 1/4（band の外）なので
  対角が常に S に勝つ。
検証 K: 552/552 で S_ratio > winner_ratio、最小 margin 5.7e-2（s* = 0.2387）。
K2857 D4 の残留問（S型窓の一般レイでの挙動）をクローズ。

## §8 偶数k: winner map 完成形 [一階 PROVED + COMPUTED]

  band 0:  s* < b_0 → FAIL-cand（ZS knife-edge、対角 ratio √2/(8s*) > 1）
           s* > b_0 → span-1 対角窓（coset から各1点ずつ+隣接1点、n 非依存）
  band n≥1: s* < b_n → D_n（cos(4nφ) < 1 < 対角 ratio）
            s* > b_n → 対角（√2/(8s*) < cos(4nφ); crossover は √2/8 + O(φ²)）

分類 G: 552 レイで 'other' winner 0（ZS 64 / D_n 230 / diag 322）。

## §9 b_n bracket の270倍細粒化 [COMPUTED]

**手法**: t-scan の s*(t) = frac(−ρ(t)) は t に対しほぼ一様分布。純算術で
t ≤ 4×10⁵ を走査し |s*(t) − √2/8| < 2×10⁻⁵ の hit を探索（16件）、
掃引可能なサイズ（k ≤ 2.1×10⁵）の最良ペアを選んで厳密 sweep:
  - t = 31687: s* = 0.176776326 = √2/8 − 3.69×10⁻⁷（k ≈ 9.95×10⁴、φ = 3.16×10⁻⁵）
  - t = 64902: s* = 0.176790290 = √2/8 + 1.36×10⁻⁵（k ≈ 2.04×10⁵、φ = 1.54×10⁻⁵）

**結果（直接 verdict、n = 0..5 全バンド同一）**:

  **bracket = (0.176776326, 0.176790290]**、幅 1.40×10⁻⁵
  （0421z: (0.176373, 0.180464] 幅 4.1×10⁻³ → 270倍細粒化）
  √2/8 = 0.176776695 を含む。下側接近は 3.7×10⁻⁷（相対 2.1×10⁻⁶）。

t=31687 は band 0 が FAIL-cand（ZS、ratio=1 bit-exact）、band 1..5 は D_n 勝ち
（ratio = cos(4nφ) に float 完全一致）。t=64902 は全バンドで同一の対角窓が勝ち
（ratio 0.999928976、n 非依存）。**b_n の n 非依存性が n ≤ 5 で確定**。

**O(φ) 補正の実測** [heuristic estimate]: 精確対角 ratio の実測値から
b_est = s* + (ratio_diag − 1)/(4√2)（一階傾き −4√2）を見ると
  t = 31687: b_est − √2/8 ≈ +4.9×10⁻⁷ = +0.016φ
  t = 64902: b_est − √2/8 ≈ +1.0×10⁻⁶ = +0.067φ
直接 verdict は |b_0(64902) − √2/8| < 0.88φ と b_0(31687) > √2/8 − 0.012φ を保証。
（b_est は一階傾き仮定の heuristic。）

**t-scan grid の限界の説明**: 選択tは π/2 ≈ 11/7 の近接共鳴により刻み7で現れ、
s*(t+7) − s*(t) ≈ 11 − 7π/2 ≈ 0.0044。per-decade bracket はどの t 帯でも
~0.0044 で張り付き、φ 制限ではなく grid 制限。targeted hit はこれを300倍上回る。

## §10 エピステミック状態

- [PROVED]: T1（minTT 厳密式、0421z §4 typo 修正）、T2（U_n と W式）、
  T3（両レジームの ratio 恒等式、manifest + g_n 単調性）、ZS 補題、
  D_n ratio = cos(4nφ)、S窓 W式、S never-wins（一階）、winner map 境界（一階）。
  すべて初等三角・和積公式のみで計算非依存。
- [COMPUTED]: 奇数k 183レイ A-F PASS（tt 183/183、minTT dev 1.5e-12、
  U_n 同定、ratio dev 1.1e-12、F 0 violations、regime-2 float-exact 8/8）。
  偶数k 552レイ G-M PASS（分類 'other' 0、ZS 64/64 bit-exact、
  D_n 230/230 float-exact、S 552/552 never-wins、L bigint 3/3）。
  sweep_big.py は小レイで公刊 sweep と byte 互換（回帰 PASS、非時間フィールド）。
- [CONJECTURE]: b_n = √2/8（全 n・全 even-k レイで共通）の全称。
  根拠は bracket (0.176776326, 0.176790290]（n=0..5、t ≤ 64902）+
  一階機構（対角 ratio √2/(8s*) の 1 超過/未満が境界を決める）。
  no-resumption 全称も [CONJECTURE]。11×11 空盤 UNKNOWN 不変・verdicts 不消費。
- 11×11 長期レーンへの接続（記録のみ）: ZS 補題は任意レイで
  W_best ≤ minTT を無条件に与える（FAIL-cand 判定は knife-edge 等値検査に帰着）。
  U_n/D_n/S の W 公式は (k,t,s*) からの予測値を与えるので、候補窓の W を
  厳密掃引前に予測する枝刈りに使える。

## §11 再現

  # 奇数k検証（0421z kit の slim 出力を参照）
  python3 scripts/odd_dip_exact_analysis.py ../ktpi-diag-coset-general-rays-0421z-20261223/outputs
  # 偶数k解析（本キット + 0421z kit）
  python3 scripts/analyze_branchn.py ../ktpi-diag-coset-general-rays-0421z-20261223/outputs outputs
  # t-scan 拡張（901-1400、n=0..5; 公刊 tscan_rays.py を 0421z kit から使用）
  # targeted big-hit sweep（sweep_big.py: hex 監査シリアライズのみ変更、意味論同一）
  python3 scripts/sweep_big.py 31687 31687 0.1767 0.1768 0 5 OUT
  python3 scripts/sweep_big.py 64902 64902 0.1767 0.1768 0 5 OUT2
  # slim化（sha256 は保存文字列そのものに対する。big ray は hex のため encoding: "hex"）
  python3 scripts/slim_jsonl_hex.py IN OUT
