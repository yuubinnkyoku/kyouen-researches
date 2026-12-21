---
id: K2069
title: "4行8点円テンプレートの唯一の未実現 mod-27 署名類 (19,0,0,19) は実現される（K2064 open problem の肯定的解決）: 最小実現 slope は (83,18)（case 3）・最小メンバーは (729,143)（case 2・弦102桁）で、A ≤ 1000 の全適格 slope は「64 slope が実現（case 3 が 59・case 2 が 5・unit 作用で各 slope 無限個の sig19 メンバー）」と「残りすべてのサイズで無条件排除」に完全二分。mod-27 の4署名類はすべて実現済みとなり分類完了"
kind: proposition
status: proved
date: 2026-12-10
experiment: research/experiments/four-row-q8-sig19-realized-20261210/
topics: [geometry, rectangles, variants, number-theory, continued-fractions]
aliases: [sig19 realized, (19,0,0,19) exists, 64 realizing slopes A<=1000, smallest realizing slope (83,18), mod-27 signature classification complete]
relations:
- type: extends
  target: K2064
  note: "K2064 の open problem「(19,0,0,19) を持つ4行8点円テンプレート（任意のサイズ）は存在するか?」に肯定的に解決（YES・明示的メンバー）。K2064 の双条件（case 2: 27|A ⟺ 9|L、case 3: 9|B ⟺ 9|M）を Pell 帰着に使い、A ≤ 1000 の完全二分（実現 64・無条件排除その他）を与えた。K2064 の『実現は新規 slope のみが可能』の予言どおり、実現 slope は既知4族（9/1・47/6・53/12・181273/40152）とすべて異なる"
- type: extends
  target: K2058
  note: "census で未観測だった第4署名類 (19,0,0,19) の実現により、mod-27 署名の4類すべてが出現確定。ただし新テンプレートのサイズは弦で 10^102 以上（census 窓 1.52×10⁸ のはるか外）であり、census の17型・f10 には影響しない"
artifacts:
- {path: research/experiments/four-row-q8-sig19-realized-20261210/scripts/sig19_slope_solver.py, role: scanner-python}
- {path: research/experiments/four-row-q8-sig19-realized-20261210/scripts/sig19_sweep.js, role: scanner-node}
- {path: research/experiments/four-row-q8-sig19-realized-20261210/scripts/test_sig19_solver.py, role: correctness-gate}
- {path: research/experiments/four-row-q8-sig19-realized-20261210/scripts/verify_members.py, role: member-verifier}
- {path: research/experiments/four-row-q8-sig19-realized-20261210/scripts/xcheck_sample.py, role: cross-check}
- {path: research/experiments/four-row-q8-sig19-realized-20261210/output/sweep_1000.jsonl, role: primary-output}
- {path: research/experiments/four-row-q8-sig19-realized-20261210/output/sweep_1000.log, role: sweep-log}
- {path: research/experiments/four-row-q8-sig19-realized-20261210/output/verify_members_out.jsonl, role: verification-output}
- {path: research/experiments/four-row-q8-sig19-realized-20261210/output/xcheck_sample.log, role: cross-check-output}
---

# (19,0,0,19) の実現と A ≤ 1000 適格 slope の完全二分

## 主結果

**定理（実現・無条件）**: 署名 (19,0,0,19) を持つ4行8点円テンプレートが存在する。
最小の実現 slope（A 最小）は **(A,B) = (83,18)**（case 3・9|B・g=1）で、族方程式
3973·M² − 6565·L² = 8 の 9|M 解（255 桁）から正規形 a = 83L−54M・b = 83M−18L・
c = 83M+18L・d = 83L+54M で弦（各257桁）が得られる。**最小のメンバー**（弦桁数
最小）は **(729,143)**（case 2・27|A・g=3）で、族方程式 38600·M² − 510992·L² = 8 の
9|L 解 (M,L)（100/102 桁・λ=2・CF 位置 180）から a = 729L−143M・b = 243M−143L・
c = 243M+143L・d = 729L+143M で弦（各102桁・キット README に全文）が得られる。
いずれも弦方程式 a²−2b²+c² = −8・b²−2c²+d² = −8・署名 (a²,b²,c²,d²) ≡ (19,0,0,19)
(mod 27)・b ≡ c ≡ 0 (mod 9)・a ≡ d ≡ ±37 (mod 81)（case 3 は a≡d・case 2 は
a≡−d）・正性のすべてが BigInt で直接検証される（(729,143) は a≡44・d≡37）。
これにより K2064 の open problem は **YES** として解決され、mod-27 署名4類
(1,9,9,1)・(10,0,9,10)・(10,9,0,10)・(19,0,0,19) はすべて実現済み
（3類は census・第4類は本項目）となり分類が完了する。

**定理（完全二分・A ≤ 1000）**: gcd(A,B)=1・3B < A・B < A/φ³ の適格 slope
（27|A または 9|B）は A ≤ 1000 に **8025 個**存在し、それぞれについて:

1. **6669 個は局所障害で空**（代入後の方程式 Q M²−81P L'² = 8 / 81Q M'²−P L² = 8 が
   mod m ∈ {8,9,16,5,7,11,13,17,19,23,25,29,31,37,41,43,47,49} のいずれかで非可解。
   局所非可解 ⟹ 整数解なし ⟹ この slope はいかなるサイズでも sig19 を生成しない）。
2. **1279 個は値不一致で無条件排除**: 連分数値パターン（周期 2p・符号交互）に
   N/λ²（λ²|N）が一度も現れない ⟹ ペル型方程式 X²−81PQ·Y² = 8Q（case 2）/
   −8P（case 3）は整数解を持たない ⟹ 9|L/9|M メンバーが存在しない（全サイズ）。
3. **13 個は割り切れ性排除**: 値一致解は存在するが Q|X / P|X を満たすものがなく、
   残差状態の反復検出により今後のブロックでも現れないことが厳密に確定（全サイズ）。
4. **64 個が実現**（case 3 が 59・case 2 が 5）: すべてについて明示的メンバーを
   BigInt 再構成し、族方程式・9|M/9|L・弦方程式・署名・mod 81 合同・正性を
   全検証（verify_members_out.jsonl・64/64 ALL_OK）。

実現64 slope（(A,B) case・メンバー弦桁数は output/verify_members_out.jsonl）:
case 3 が 59 個: (83,18)・(91,18)・(119,18)・(251,18)・(257,36)・(341,36)・(403,54)・
(437,72)・(457,36)・(461,108)・(473,72)・(505,108)・(515,54)・(559,18)・(571,126)・
(575,18)・(601,108)・(629,144)・(635,126)・(647,54)・(649,36)・(659,126)・(671,126)・
(695,126)・(707,18)・(737,36)・(749,72)・(749,108)・(769,108)・(781,72)・(791,162)・
(793,36)・(797,144)・(811,18)・(811,126)・(833,180)・(847,18)・(851,54)・(853,144)・
(857,72)・(871,198)・(883,126)・(893,72)・(899,198)・(901,36)・(931,162)・(931,198)・
(935,126)・(947,90)・(949,72)・(953,108)・(959,18)・(965,108)・(971,90)・(973,180)・
(983,54)・(991,126)・(991,198)・(995,234)。
case 2 が 5 個: (729,17)・(729,143)・(945,41)・(945,137)・(945,151)
（A = 27²・27·35 の2種のみに集中）。
弦桁数は (729,143) の 102 から最大 (995,234) の 196489 まで分布（中央値 8300）。

**系（無限個）**: 実現 slope の各々は無限個の sig19 メンバーを持つ。単元作用
(X,Y) → (X u+81PQ·Y v, X v+Y u)（u²−81PQ·v²=1）は両項が Q / P の倍数のまま
割り切れ性を保存するため、1 個の 9|L/9|M メンバーから無限個が生成される。

## 手法（K2064 双条件の Pell 帰着）

K2064 の双条件キャラクタ化により、slope (A,B) が sig19 を生成するかは
1 個の一般化ペル方程式の可解性と同値:

- case 2 (27|A・9∤B・g=3): 9|L メンバー ⟺ Q M²−81P L'² = 8 が可解
  （L=9L'）⟺ X²−D̃Y² = 8Q が Q|X の解を持つ（X=QM・Y=L'・D̃=81PQ・P=A²−B²・Q=(A²−9B²)/9）。
- case 3 (9|B・3∤A・g=1): 9|M メンバー ⟺ 81Q M'²−P L² = 8 が可解（M=9M'）
  ⟺ X²−D̃Y² = −8P が P|X の解を持つ（X=PL・Y=M'・Q=A²−9B²）。

|N| < √D̃（case 2・P ≥ 9Q から自動）/ |X/Y−√D̃| < 1/Y²（case 3・P/Q ≤ 1.9 から自動）
により解はすべて収束分数（case 2）・収束分数または中間分数（case 3）であり、
値は CF 状態 (m_i, d_i, a_i) のみで計算できる（恒等式
p_j²−D̃q_j² = (−1)^{j−1} d_{j+1}・中間分数値 = sign·(t²d_i−2tm_i−d_{i−1})・
T1 で直接検証）。値パターンは周期 2p（符号交互）なので **2周期走査が完全被覆**:
値不一致 ⟹ その slope は全サイズで sig19 生成不能（無条件）。割り切れ性は
p_j mod K の残差追跡（準同型像・T2/T3 検証）で判定し、一致解は真のペル解
X = λ·p_j として BigInt 再構成できる。局所障害は代入後方程式の小モジュラス
での非可解性（整数解の必要条件）。

## エピステミック状態

- 実現（64 slope・明示的メンバー）: 無条件。メンバーの弦が BigInt で直接検証済み
  （族方程式・割り切れ・弦方程式・署名 mod 27・mod 81 合同・正性・64/64 ALL_OK・
  Python/Node の found 位置も 64/64 一致）。
- 排除（局所障害 6669・値不一致 1279・割り切れ性 13）: 無条件（それぞれ整数解の
  必要条件・収束分数定理（Legendre・中間分数）による全解被覆・残差状態反復）。
  根拠となる恒等式・境界は test_sig19_solver.py（T1 値恒等式・T2 残差・T3 状態反復）
  と、A ≤ 150 の全非排除 18 slope における Python/Node 実装間の verdict 完全一致、
  excluded-div 全 13 slope と層化無作為サンプル 24 slope の Python 再走査一致
  （xcheck_sample.log）で機械検証。ただし A ≤ 1000 全 8025 slope の走査本体は
  Node 実装（sweep_1000.jsonl）であり、Python との全数一致までは検証していない
  （Python 版は巨大 a_i の中間分数走査が遅く全数走査が非実用的なため）。
- 実現64 slope はいずれも既知4族と異なる新規 slope（K2064 の系の予言どおり）。
  各新規族の最初のメンバー（任意署名・C8 階段の新項位置）は未確定: K2064 の
  窓走査により L > 3×10⁸ であることのみ既知。
- 11×11 空盤は UNKNOWN のまま・verdicts 不消費・WIN/LOSS 裁定は chain owner 専限・
  check.py/build.py 未実行（repo checkout なし・慣例開示）・パソコン到達不可
  （scheduled task 実行）。

## 次の課題

1. A > 1000 の走査（実現 slope の分布・case 2 の出現頻度の理論）。
   【2026-12-10 進展（K2072）: A ≤ 2000 まで拡張完了（適格 32012・実現 211・
   未解決 0（初回未解決 6 件は高 cap 再走査で排除確定）・147 新規実現は全メンバー BigInt 検証済み）。case 2 の実現は
   A′ ≡ 3 (mod 8) ∧ B ≡ ±1 (mod 8) サブブランチに集中（C2 予想）】
2. 実現64族の最初のメンバー（任意署名）の決定と C8 階段への反映
   （(83,18) 族は L > 3×10⁸・初出は sig19 メンバーより小さい可能性）。【2026-12-10 解決（K2084）: z-root 完全クラス列挙（418 クラス）で 211 族（K2072 拡張後）の first member を確定。最小は (729,143) 族の 35 桁 ≈ 1.417×10³⁴・(83,18) 族は 171 桁（L は 169 桁）。全 211 first member が f10 = 5766072158 を超えるため C8 階段に 5766072158 < m < 1.417×10³⁴ の新ステップなし。出版 211 sig19 メンバー（K2069 の 64 + K2072 の 147）は本列挙の軌道上の最初の 9|L/9|M 要素として桁数 211/211 完全一致】
3. 64 slope の構造的分類（なぜ (83,18)・(91,18)・(119,18) が最初か・
   B/9 の小さい族が有利か・case 2 の 5 族 (729,17)・(729,143)・(945,41)・
   (945,137)・(945,151) の A の平方型構造 27²・27·35 の意味）。
   【2026-12-10 進展（K2072）: 2進付値解析により構造法則を定理化（λ 補題・
   7 クラス別 parity・mod 64 必要条件・違反 8008 slope は紙証明排除）。
   実現は case 3 では 18|B クラスのみ（C1 予想）・case 2 では D1 クラス
   （A′,B 奇数・A′² ≢ B² (mod 16)・Q ≡ 8 (mod 64)）のみ】
