---
id: K3443
title: "ACCEPT-AUTO（全称: 正準母集団の Case-A MN-解はすべて m < tb ⟹ n > 2h² ⟹ root-1 受理条件 A3 < A2 が自動・K3434 ROOT2-EXCLUSION-A の双対・witness 条件は「正準 ∧ Case A ∧ root-1 積分 ∧ 原始」に簡約）+ Y3-POS（root-1 根は常に正）+ GCD-REFINE（h/gcd(tb,h) | σ・K3438 補題 A の一般化・root-2 積分候補は (t,b) 固定で高々 2d−1 個）+ SCALING-LEMMA（DESCENT/INT-ASCENT/ASCENT-PRIM・全称）+ OQ2-NEGATIVE（「非原始 witness は原始 witness の定数倍」予想に反例 64,603 個 = 91.0%・h=2..120 有限分類）+ PNEG-SCAN（σ-走査 den>0 フィルタが落とす t ≤ h・σ > h 側の本物の MN-解 312 個・h ≤ 500）+ M-H2-COUNT-ALT（K3439 公式の同値簡潔形 (d((h/2)²)−1)/2）+ K3439/K3440 の独立再発見に基づく相互検証（3,266/2,877/510/77/277/80,706/1,831 全一致）"
kind: theorem
status: proved
topics:
- rational-center
- circle-lattice-points
- class-invariant
- number-theory
- gcd
- divisor-function
- parity
- search-procedure
aliases:
- ACCEPT-AUTO (proved, universal): 正準母集団（b > t > h・t ≡ b mod 2）の Case-A (m < 2h²) MN-解（積分性不要）はすべて m < tb を満たす。証明: m ≥ tb なら n = 2h²tb/m ≤ 2h² で m+n < 4h² だが m+n = (t+h)(b+h) ≥ (2h+1)(2h+3) = 4h²+8h+3 > 4h²（t ≥ h+1・b ≥ t+2 ≥ h+3・奇偶条件）。よって n > 2h² であり、A3(root-1) = m−h(t+b) < A2 = tb−h²（受理条件）は A3 < A2 ⟺ n > 2h² により自動。K3434 ROOT2-EXCLUSION-A（root-2 受理 ⟺ m > 2h²・Case A で不能）の双対で、witness の受理条件は正準 Case-A 母集団では独立の条件を与えない（witness = 正準 ∧ Case A ∧ root-1 積分 ∧ 原始）。k = n/2h² > 1 も自動。機械検証: h=2..120 の正準 Case-A 解 95,839 個（積分 80,706 = K3434 probe 出版値）で受理違反 0・root-1 積分解 77,490 個すべて受理。
- Y3-POS (proved, universal): 正準 Case-A 解は m < 2h² < tb+h²（tb > h²）⟹ n = U−m > h(t+b) ⟹ root-1 根 y3 = (n−h(t+b))/(2h) > 0 が自動的に正。K3433 K-DIV の「ちょうど 1 本の非負根」の非負性側（y3+ ≥ 0）を厳密正（y3+ > 0）に強める（y3− < 0 は K3433 で証明済み・合わせて「ちょうど 1 本の正の根」が正準 Case-A で自動）。違反 0（95,839 全数）。
- GCD-REFINE (proved, universal; K3438 補題 A の一般化・K3440 open question 2 に寄与): Case-A root-2 積分解（t,b ≥ 1 任意母集団）で d := gcd(tb,h)・h₁ := h/d とすると h₁ | σ（σ = m/h）。とくに h | σ·d・h² | m·d・m = (h²/d)·s（1 ≤ s < 2d）で、(t,b) 固定の root-2 積分候補 m は高々 2d−1 個。証明: hσ²+2h·tb = σ(t+h)(b+h) を mod h で読むと σ·tb ≡ 0 (mod h)・h = dh₁・tb = dw・gcd(w,h₁)=1 より h₁ | σ。d=1 で K3438 補題 A（gcd(tb,h)=1 ⟹ m=h²）と h 偶制約を復元。機械検証 19,282/19,282（h=2..120・Pneg 込み）。有限観測: 正準 root-2 積分解の 94.7%（16,284/17,201・h=2..120）が gcd(tb,h) = h ちょうど（d=h では s が自由・d < h では h/d | σ が強い制約）。
- SCALING-LEMMA (proved, universal): DESCENT（MN-解で g := gcd(t,b,h) ≥ 2 なら g² | m,n かつ core (t/g,b/g,h/g,m/g²,n/g²) も MN-解・有理根定理・各解は coprime core に一意分解）・INT-ASCENT（core 積分 ⟹ g-スケーリングも積分・逆は不成立: 2h' | gX1' でも 2h' ∤ X1' があり得る）・ASCENT-PRIM（g ≥ 2 スケーリングは kx' = g·((g(t'b'+h'²)) mod 2h') で g | kx' ⟹ 常に kx 非原始）。機械検証 15,159/15,159（root-2 側・h=2..120）。core は t' ≡ b' (mod 2) を破り得る（root-2 側 15,159 中 11,092・root-1 側 54,365 中 34,300）。
- OQ2-NEGATIVE (computed, h=2..120 有限分類): K3434/K3439/K3440 open question「非原始 witness は原始 witness の定数倍か」への否定的回答。正準 Case-A root-1 積分解 77,490 個のうち kx 非原始（witness 条件から原始性だけ外したもの・受理は ACCEPT-AUTO で自動）70,993 個を分類: gcd(t,b,h)=1（16,628・スケーリングですらない）・core が root-1 非積分（35,850・積分性は g が供給）・core 積分かつ kx 非原始（12,125）・真の「原始 witness の定数倍」（6,390 = 9.0% のみ）。反例 64,603 個（91.0%）・最小反例 (h,m,t,b) = (4,16,6,12)（g=2・core は X1'=18 で 2h'=4 に非積分）。6,390 個はすべて core 偶奇 OK（h' 側では「core 偶奇崩れ ⟹ kx' 偶 ⟹ 非原始」で全称必然・h' 奇側は有限観測で 0）。
- PNEG-SCAN (computed): σ-走査（scan3.js/r2prim-check.js）の den>0 フィルタは正準母集団では無害（DIV-CENSUS 正値性）だが、t ≤ h・σ > h・den<0 側（t < σ−h < h）に本物の MN-解を残し、フィルタはこれを列挙しない: h ≤ 200 で 58 個・h ≤ 500 で 312 個（最小例 (h,σ,t,b) = (45,72,10,18)・m=3240・n=225・root-2-only・非原始・R2-PRIM と整合・GCD-REFINE 312/312 成立・170 個は root-1 も積分）。K3440 SIGMA-DOMAIN が訂正した混入側（σ < h・389 行）とは逆方向のギャップ。非正準解であり全称定理への影響なし。
- M-H2-COUNT-ALT (proved, universal; K3439 と同値): m=h² 族の個数公式の簡潔形 N(h) = 0（h 奇）/ (d((h/2)²)−1)/2（h 偶・d=約数関数）。K3439 の (e,f) 形式と全単射 2^j·g ↦ (j+1,g) で同値（本キットの独立導出・実装は 77（h≤50）・277（h≤120）で K3439 の 547（h≤200）と整合）。
- XCHECK-K3439-K3440 (verification): 本セッションは K3439 M-H2-COUNT・K3440 R2-COUNT（SIGMA-DOMAIN 訂正込み）を並走セッションの出版と独立に導出・実装した。除数 census（P1 = 3,266 = K3438 出版値・正準 P2 = 2,877・root-2-only 510・P1−P2 = 389 は K3440 訂正値と完全一致）・σ=h スライス 77/277・nInt = 80,706 = K3434 probe・K3432 mscan 名簿 1,831 witness の包含 1,831/1,831。2 セッションの独立実装が全計数で一致したことを相互検証として記録する（本キットは K3439/K3440 を新規定理として主張しない）。
relations:
- type: extends
  target: K3438
  note: 補題 A を GCD-REFINE で一般化（d=1 で補題 A と h 偶制約を復元）。open question（m=h² 族の個数公式）は K3439 が先着解決・本項目は M-H2-COUNT-ALT の同値簡潔形と独立実装による確認。open question（非原始 witness のスケーリング構造）を SCALING-LEMMA（全称）+ OQ2-NEGATIVE（有限・否定的回答）で回答
- type: related
  target: K3434
  note: ACCEPT-AUTO は ROOT2-EXCLUSION-A（root-2 受理不能）の双対（root-1 受理自動）で、witness 条件の受理項を消去。OQ2（非原始 witness = 原始 witness の定数倍か）に反例 64,603 個で否定的回答。probe 出版値 80,706 と本 census nInt が完全一致
- type: related
  target: K3439
  note: M-H2-COUNT の独立再発見（同値簡潔形 M-H2-COUNT-ALT・等価証明つき）。77（h≤50）/277（h≤120）vs 547（h≤200）は整合
- type: related
  target: K3440
  note: R2-COUNT（全 σ 約数双射）の独立再発見（DIV-CENSUS と同一の双射・本キットは検証器の基礎として保持）。SIGMA-DOMAIN 訂正値 2,877/510/389 と本 census P2/P1−P2 が完全一致。open question 2（gcd(tb,h) と合同条件の関係）に GCD-REFINE で寄与
- type: related
  target: K3433
  note: Y3-POS は K-DIV の「ちょうど 1 本の非負根」の非負性側を厳密正に強化（y3− < 0 は K3433 で証明済み）。k ≥ 2 の別経由説明（k = n/2h² > 1 が ACCEPT-AUTO から自動）
- type: depends_on
  target: K3432
  note: MN-REDUCE（(m,n) 系・正準母集団）・CASEA-WINDOW（L3 相互検証の相手ルート）。mscan 名簿 1,831 witness の包含検証で外部整合
artifacts:
- path: research/experiments/r2div-census-1115z-20261226/README.md
  role: experiment-report
  note: 出版状況（K3439/K3440 独立再発見）・定理 6 本 + 補題 3 本の証明全文・OQ2 分類表・PNEG-SCAN・機械検証 9 層・エピステミック区分
- path: research/experiments/r2div-census-1115z-20261226/scripts/r2div.js
  role: verification
  note: L1 除数 census・L2 厳密 t 上限 σ-走査・L3 CASEA-WINDOW m-走査・Pneg 掃引・M-H2-COUNT 公式検証・族直接検証 (h≤1000)・GCD-REFINE・ACCEPT-AUTO・Y3-POS・スケーリング・OQ2 分類（core 偶奇交叉集計つき・決定的・BigInt）
- path: research/experiments/r2div-census-1115z-20261226/scripts/mscan-xcheck.js
  role: verification
  note: K3432 出版名簿 1,831 witness の包含検証器（mscan 出力は参照のみ・複製なし）
- path: research/experiments/r2div-census-1115z-20261226/outputs/r2div-2-50.json
  role: data
  note: h=2..50 全層検証結果（P1=3,266・P2=2,877・L2/L3 集合一致・r2only 618/510・M-H2-COUNT 77/77・GCD-REFINE 3,267/3,267・OQ2 分類 11,266・スケーリング統計）
- path: research/experiments/r2div-census-1115z-20261226/outputs/r2div-2-120.json
  role: data
  note: h=2..120 拡張（P1=19,263・P2=17,201・nInt=80,706=K3434 probe・witness 6,497・OQ2 分類 70,993・corePrimParityOk 6,390/6,390）
- path: research/experiments/r2div-census-1115z-20261226/outputs/pneg-2-500.json
  role: data
  note: den<0 側（PNEG-SCAN）312 解の全リスト（h ≤ 500・BigInt 検証済み）
- path: research/experiments/r2div-census-1115z-20261226/outputs/mscan-xcheck-4-120.json
  role: data
  note: 1,831/1,831 包含・missing 0
- path: research/experiments/r2div-census-1115z-20261226/MANIFEST-sha256
  role: manifest
  note: キット全ファイルの sha256
scope: ACCEPT-AUTO・Y3-POS・GCD-REFINE・DESCENT・INT-ASCENT・ASCENT-PRIM・M-H2-COUNT-ALT は手証明（全称・初等・CASEB-EMPTY 非依存・正準母集団は b > t > h・t ≡ b mod 2）。DIV-CENSUS・M-H2-COUNT は K3440/K3439 と同一の結果の独立再発見であり新規主張ではない（相互検証として記録）。OQ2-NEGATIVE の分解比率と PNEG-SCAN の個数は有限計算（h=2..120・h ≤ 500）であって全称分類ではない（反例の存在は有限計算による提示・予想の反駁としては有効）。published census 数値 3,266/618 との差は母集団定義の違い（den>0・t > h 不問 vs 正準）で K3438/K3440 の全称定理を訂正するものではない。機械検証は独立確認であり証明の必要条件ではない。11×11 空盤は UNKNOWN 不変・verdicts 不消費・check.py/build.py は repo checkout なしのため未実施
evidence: 手証明 7 本（ACCEPT-AUTO・Y3-POS・GCD-REFINE・DESCENT・INT-ASCENT・ASCENT-PRIM・M-H2-COUNT-ALT・全称・初等）+ 機械検証 9 層（L1 除数 census = r2prim 出版値完全一致 3,266/77/3,108・L2 厳密 σ-走査集合一致・L3 m-走査集合一致 + nInt 80,706 = K3434 probe・ACCEPT-AUTO/Y3-POS 違反 0（95,839 全数）・M-H2-COUNT per-h 完全一致 77=77・277=277・族直接検証 h 偶 2..1000 4,486 員・GCD-REFINE 19,282/19,282・DESCENT/ASCENT-PRIM 15,159/15,159・mscan 名簿 1,831/1,831 包含・決定性 byte-identical）
---

# K3443: root-1 受理の自動性・GCD 精密化・スケーリング構造と OQ2 反例

## 概要

K3438 の open questions（m=h² 族の個数公式・非原始 witness の
スケーリング構造）に独立に取り組み、その過程で K3439 M-H2-COUNT・
K3440 R2-COUNT と同一の結果（約数双射・計数公式）に到達した。
最新 main 確認で先着出版を確認したため、これらは新規主張から
独立再発見による相互検証に格下げし、最新 main に存在しない
本キット独自の結果を本体とする:

1. **ACCEPT-AUTO**: 正準 Case-A 解はすべて root-1 受理（自動）。
   witness 条件の受理項が消え、K3434 ROOT2-EXCLUSION-A と対で
   「受理条件は正準 Case-A 母集団では一切フィルタしない」が確定。
2. **GCD-REFINE**: K3438 補題 A の一般化。(t,b) 固定の root-2
   積分候補は高々 2·gcd(tb,h)−1 個。
3. **SCALING-LEMMA + OQ2-NEGATIVE**: スケーリングの普遍補題と、
   「非原始 witness = 原始 witness の定数倍」予想への反例 64,603 個
   （91.0%・最小 (4,16,6,12)）。
4. **PNEG-SCAN**: σ-走査の den>0 フィルタが落とす非正準 MN-解
   312 個（h ≤ 500・最小 (45,72,10,18)）。
5. **M-H2-COUNT-ALT**: K3439 公式の同値簡潔形 (d((h/2)²)−1)/2。

## 意義

- witness の定義が「正準 ∧ Case A ∧ root-1 積分 ∧ 原始」に簡約され、
  witness 探索・名簿の条件式が短くなった。
- 非原始 witness の構造の大多数（91%）はスケーリングでは説明できず、
  「原始 witness の定数倍」仮説は有限反例で反駁された。残る説明は
  core の積分性 2h' | X1' の構造（次課題）。
- K3439/K3440 が2セッションの独立導出で全計数一致したことで、
  約数双射・計数公式の正しさの確度が大きく上がった。

## 未解決（次課題）

1. Pneg（den<0 側・312 解）の個数の理論化（h の特徴付け・漸近）。
2. gcd(tb,h) = h の支配性（94.7%）の理論化（GCD-REFINE の s=1 優勢）。
3. root-1 側の core 積分性 2h' | X1' の構造解析（OQ2 の全称分類）。
4. k の構造特徴付け（K3433/K3434 と共有・並走注意）。
