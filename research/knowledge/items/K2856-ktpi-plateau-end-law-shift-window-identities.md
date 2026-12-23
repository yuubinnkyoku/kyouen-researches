id: K2856
title: "ktpi プラトー終端法則の解明: 厳密トリグ恒等式による b_n → 1/5 の条件付き証明（D_n vs S⁺_n 交点方程式 cos(4nφ)sin(4s*φ) = cos((4n+1+3s*)φ)sin((1−s*)φ)、b_n = 1/5 − (128/625)(5n+1)φ² + O(φ⁴) < 1/5 単調増加）+ m 窓恒等式の一般化（ratio = cos(4mφ) は m ≤ ⌊s⌋ で ⌊s⌋ 非依存・m=5 at n=6 で 45 メンバー |diff|=0）+ S⁺/S⁻ シフト窓恒等式（j=724/950/1175/1401..1412 で ~1e-12）+ n=6 全構造の C=20 検証（dip j=1356 cos(24φ) 15 桁・プラトー 1356..1400・break j=1401 勝者 S⁺_6）+ C=16 カットオフの発見（n ≥ 6 でキット候補族が dip/シフト窓を欠く・verdict は無影響・n ≤ 5 公刊結果は無影響）"
kind: computation
status: computed
topics:
- k-ladder
- integer-failure
- resonance-rays
- theorem-tt
- eps1
relations:
- type: extends
  target: K2855
  note: K2855 の [CONJECTURE] b_n → 1/5 を条件付きで証明（[PROVED] 交点方程式 + [COMPUTED] antecedent n=3..6）。K2855 発見の +1 シフト混合窓に厳密恒等式を与え、プラトー帯の ratio = cos(4⌊s⌋φ) を m 窓一般化で説明。n=6 プラトー帯・dip 法則 cos(24φ) を C=20 スイープで新規検証。
- type: extends
  target: K2675
  note: K2675 の [PROVED] dip 恒等式 xspan = minTT·cos(4nφ) を m 窓一般化（ratio = cos(4mφ)、m ≤ ⌊s⌋、s* < 1/4、⌊s⌋ 非依存）へ拡張。K2675 帯 1 の対角下回り閾値 √2/8（b_1）と n ≥ 3 の 1/5 法則の違いを「対角窓スパン ∝ s で n ≥ 3 では競合しない」で説明。
- type: extended-by
  target: K2857
  note: open item（n=2 最終 break j=497 が S⁺ 交点 0.1999998 より早い点）は K2857 で解決（勝者は span-1 対角窓、S⁺_2 は minTT にすら勝たない）。さらに K2857 により本項の b_n → 1/5 は「打ち切り候補族 ((2m+1)k//8 ± 3 対角族) の法則」であり、真の点集合のプラトー終端は全 n で √2/8 であることが確定した（antecedent「終端競合は D_n と S⁺_n のみ」は真の点集合では偽）。verdict は全メンバー無影響。
artifacts:
- path: research/experiments/ktpi-plateau-law-0130z-20261223/notes/plateau-law-proof.md
  role: proof
  note: 補題 A（m 窓）、補題 B（S⁺/S⁻ シフト窓）、minTT 公式、交点方程式の完全な初等証明。すべて厳密トリグ（積和公式）で計算に依存しない。
- path: research/experiments/ktpi-plateau-law-0130z-20261223/scripts/ktpi_sweep_c20.py
  role: solver
  note: ktpi_sweep_hi.py（公刊キット + 桁上限 600000）の C=16→C=20 一行改変。n=6 の dip 窓（k/2−18）と S⁺_6（k/2−19）を候補族に含めるために必要。
- path: research/experiments/ktpi-plateau-law-0130z-20261223/scripts/plateau_law_analysis.py
  role: analysis
  note: 検証ドライバ（A: m 窓恒等式、B/B': シフト窓恒等式、C: n=6 dip、D: n=6 プラトー/break、E: 交点方程式 vs 実測ブラケット）。
- path: research/experiments/ktpi-plateau-law-0130z-20261223/outputs/plateau-n6-c20-slim.jsonl
  role: data
  note: C=20 厳密スイープ j=1356..1412（57 メンバー、全 NOFAIL）。dip j=1356（ratio = cos(24φ) 15 桁一致、勝者 = D_6）、プラトー j=1356..1400（ratio = cos(24φ) float 厳密）、break j=1401（勝者 = S⁺_6、公式一致 ~1e-12）。
- path: research/experiments/ktpi-plateau-law-0130z-20261223/outputs/plateau-n6-c16-slim.jsonl
  role: data
  note: C=16 run j=1356..1418（63 メンバー、全 NOFAIL）。C=16 カットオフの実証: 勝者が m=5 窓（j=1356..1400、ratio = cos(20φ) float 厳密 = m 窓恒等式の m<⌊s⌋ 検証）と S⁻_5（j=1401..1412、公式一致 ~1e-12）に誤同定される。
- path: research/experiments/ktpi-plateau-law-0130z-20261223/outputs/plateau-law-verification.txt
  role: certificate
  note: 全検証出力（A/B/B'/C/D/E、交点方程式の根と実測ブラケットの照合、1 次係数 128/625 の数値確認）。
- path: research/experiments/ktpi-plateau-law-0130z-20261223/README.md
  role: source
  note: 結果・エピステミック状態・再現手順。
aliases:
- KTPI PLATEAU-END LAW (computed + proved-conditional): the K2855 conjecture b_n -> 1/5 is now PROVED CONDITIONALLY for n >= 3 via exact trigonometry. The dip window D_n = {2m...} with m=n has xspan = 2N^k*cos(4n*phi)*sin(4s*phi) (K2675 identity, generalized to Lemma A: for EVERY m <= floor(s), the m-window D_m = {2m, k/2-n-2m, k/2-n+2m, k-2n-2m, k-2n+2m} has xspan = 2N^k*cos(4m*phi)*sin(4s*phi), ratio = cos(4m*phi), INDEPENDENT of floor(s), valid for s* in (0,1/4); first verification at m < floor(s): m=5, n=6, j=1356..1400, 45 members, |diff| = 0.00e+00). The post-plateau winner S+_n = {2n+1, k/2-3n-1, k/2+n+1, k-4n-1, k} has the EXACT identity xspan = 2N^k*cos((4n+1+3s*)*phi)*sin((1-s*)*phi), ratio = cos((4n+1+3s*)*phi)*sin((1-s*)*phi)/sin(4s*phi), verified at j=724/950/1175 (published) and j=1401..1412 (new) to ~1e-12; the S- variant {2m, k/2-n-2m, k/2-n+2m, k-2n-2m-1, k-2n+2m} has ratio = cos((4m+1-3s*)*phi)*sin((1-s*)*phi)/sin(4s*phi), verified at the C=16 winners j=1401..1412 to ~1e-12. Since the |delta|-sorted +x point line has gaps s* (intra-cluster) and 1-4s* (inter-cluster), every 5-consecutive window other than D_n has spread >= 1-s*, so IF only D_n and S+_n compete at the plateau end ([COMPUTED] for n=3..6), the end is the EXACT crossing equation cos(4n*phi)sin(4s*phi) = cos((4n+1+3s*)*phi)sin((1-s*)*phi), whose root b_n -> 1/5 as phi -> 0 with b_n = 1/5 - (128/625)(5n+1)*phi^2 + O(phi^4) < 1/5, monotonically increasing in n (implied coefficient 0.20480039/41/43 at n=3/6/20 vs 128/625 = 0.2048). The crossing roots at the break members' phi lie INSIDE all measured brackets b_3..b_6, and each break member (j=724/950/1175/1401) is exactly the first j with s_frac > 1/5. Diagonal windows do not compete for n >= 3 because their span grows proportional to s; for n=1 the odd-eighth diagonal cluster undercuts at b_1 = sqrt(2)/8 (K2675 first-order theory) and n=2 is transitional (final break j=497 at frac 0.199429 precedes the S+ crossing 0.1999998 — open 3-body detail). NEW n=6 STRUCTURE (computed, C=20 sweep j=1356..1412, all NOFAIL): integer dip j=1356 ratio = cos(24*phi) at 15 digits with winner = D_6 {12, k/2-18, k/2+6, k-24, k}; plateau j=1356..1400 (45 members) ratio = cos(24*phi) float-exact; break at j=1401 (s_frac = 0.200370, first above 1/5) with winner = S+_6 {13, k/2-19, k/2+7, k-25, k}, formula match ~1e-12; b_6 in (0.195944, 0.200370) contains 1/5. METHODLOGICAL FINDING: the published kit's candidate families use C=16, which EXCLUDES the n=6 dip window rung k/2-3n = k/2-18 and the S+_6 rung k/2-3n-1 = k/2-19; a C=16 sweep at n=6 misidentifies the winner as m=5 windows (verdicts unaffected — fewer candidates is conservative; 63/63 NOFAIL at C=16 too); n <= 5 (j <= 1300) published results are unaffected since 3n+1 <= 16; future sweeps at n >= 6 need C >= 3*floor(s)+2 (this kit uses C=20). CAVEAT (K2857): this law is a law of the TRUNCATED candidate family (diagonal families at (2m+1)k//8 +- 3); in the true point set the span-1 diagonal windows always exist and win for s* in (sqrt(2)/8, 1/4), so the true plateau end is sqrt(2)/8 for ALL n and the antecedent "only D_n and S+_n compete" is false for the true set; verdicts unaffected. 11x11 open-board UNKNOWN invariant; no verdicts consumed.

# ktpi プラトー終端法則 (k-ladder)

## 内容

1. **m 窓恒等式の一般化 [PROVED]**: 1 ≤ m ≤ ⌊s⌋、s* ∈ (0, 1/4) に対し
   D_m = {2m, k/2−n−2m, k/2−n+2m, k−2n−2m, k−2n+2m}（n = ⌊s⌋）の
   xspan = 2N^k·cos(4mφ)·sin(4s*φ)、ratio = cos(4mφ) が ⌊s⌋ に依存せず
   成立する（初等 trig、積和公式）。K2675 の dip 恒等式は m = n、
   K2855 のプラトー ratio = cos(4⌊s⌋φ) は m = ⌊s⌋ の特別ケース。
   **m < ⌊s⌋ の初検証**: m=5, n=6（C=16 スイープの勝者窓）、
   j=1356..1400 の 45 メンバーで ratio = cos(20φ) が |diff| = 0.00e+00。
2. **S⁺/S⁻ シフト窓恒等式 [PROVED]**:
   S⁺_n = {2n+1, k/2−3n−1, k/2+n+1, k−4n−1, k} の
   xspan = 2N^k·cos((4n+1+3s*)φ)·sin((1−s*)φ)、
   S⁻_m = {2m, k/2−n−2m, k/2−n+2m, k−2n−2m−1, k−2n+2m} の
   xspan = 2N^k·cos((4m+1−3s*)φ)·sin((1−s*)φ)。
   検証: S⁺ は j=724/950/1175（K2855 の break 勝者）と j=1401..1412
   （新 C=20）で ~1e-12、S⁻ は j=1401..1412（C=16 勝者）で ~1e-12。
3. **プラトー終端法則 [PROVED-conditional]**: |δ| 昇順の +x 点列の
   隙間は s*（クラスター内）と 1−4s*（クラスター間）のみなので、
   D_n 以外の 5 連続窓はスパン ≥ 1−s*。終端で D_n と S⁺_n のみが
   競合する限り（[COMPUTED] n=3..6）、終端は厳密交点方程式
   cos(4nφ)sin(4s*φ) = cos((4n+1+3s*)φ)sin((1−s*)φ) の解 b_n で
   与えられ、**b_n → 1/5**（φ → 0）、b_n = 1/5 − (128/625)(5n+1)φ²
   + O(φ⁴) < 1/5（n について単調増加）。交点の根は n=3,4,5,6 全てで
   実測ブラケット内にあり、break メンバー（j=724/950/1175/1401）は
   「s_frac が 1/5 を初めて超える j」と一致。K2855 の [CONJECTURE]
   b_n → 1/5 は n ≥ 3 で条件付き成立に格上げ。
   n=1 は対角クラスタが √2/8 で先に下回る（K2675 一次理論と整合）、
   n=2 は移行期で最終 break j=497 (0.199429) が S⁺ 交点 0.1999998 より
   早い点は未説明（open、3 体競合）。
4. **n=6 全構造 [COMPUTED]**（C=20 スイープ j=1356..1412・57 メンバー
   全 NOFAIL・~4.2s/j）: 整数 dip j=1356 で ratio = cos(24φ) 15 桁一致
   （勝者 = D_6 {12, k/2−18, k/2+6, k−24, k}）、プラトー j=1356..1400
   （45 メンバー・ratio = cos(24φ) float 厳密）、break j=1401
   （s_frac = 0.200370・勝者 = S⁺_6 {13, k/2−19, k/2+7, k−25, k}・
   公式一致 ~1e-12）、b_6 ∈ (0.195944, 0.200370) は 1/5 を含む。
5. **C=16 カットオフの発見 [DOCUMENTED]**: 公刊キットの候補族 C=16 は
   n ≥ 6 で D_n の rung k/2−3n と S⁺_n の k/2−3n−1 を含まない
   （3n+1 > 16）。C=16 run（j=1356..1418・63 メンバー全 NOFAIL）は
   勝者を m=5 窓に誤同定するが verdict は保守側で無影響。
   n ≤ 5（j ≤ 1300）の公刊結果は 3n+1 ≤ 16 で無影響。
   今後 n ≥ 6 相当のスイープは C ≥ 3⌊s⌋+2 を必要とする。

## エピステミック状態

- 補題 A/B・minTT = 2N^k sin(4s*φ)・交点方程式: [PROVED]
  （research/experiments/ktpi-plateau-law-0130z-20261223/notes/plateau-law-proof.md、
  計算に依存しない初等 trig）。
- 「終端の競合は D_n と S⁺_n のみ」: [COMPUTED] n=3..6
  （公刊スイープ + C=20 n=6 run。プラトー全メンバーで勝者 = D_n、
  break 後 12 メンバーで勝者 = S⁺_n）。
  **[K2857 caveat]** この antecedent は打ち切り候補集合（対角族
  (2m+1)k//8 ± 3）についてのみ成立。真の点集合では span-1 対角窓が
  常に存在し（K2857 補題 D2）√2/8 < s* < 1/4 で必ず勝つ（命題 D4）。
- b_n → 1/5: n ≥ 3 で条件付き [PROVED]（antecedent は [COMPUTED]）。
  **[K2857]** 打ち切り候補族の法則。真の点集合のプラトー終端は
  全 n で √2/8（真の break j = 226n+40 系列、全 bracket が √2/8 を含む）。
- n=2 の最終 break の早さ: [RESOLVED by K2857]（j=497 の勝者は
  span-1 対角窓・ratio 0.88647。S⁺_2 は ratio 1.00358 > 1 で minTT
  にすら勝てず、n=2 に S⁺ 勝ちの期間は存在しない。frac 0.199429 ≈ 1/5
  は coverage 算術 (j ≡ 1 mod 4) と j 速率の偶然一致）。
- 全 j ≥ 41 の no-resumption は引き続き [CONJECTURE]
  （厳密スイープ j ≤ 1418・無条件証明書 j ≤ 266 + 構造 6 点）。
- 11×11 空盤 UNKNOWN 不変・verdicts 不消費。
