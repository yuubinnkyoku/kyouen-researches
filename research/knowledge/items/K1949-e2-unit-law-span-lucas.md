---
id: K1949
title: "E2分岐のPell単位法・軌道spanのLucas型漸化式・mod 3構造定理: D≡1 (mod 3)ならu(9D)=u(D)・v(9D)=v(D)/3でK1948の14同一場ペアは同一基本単位を共有（12/14をCF厳密検証・最大490桁・残り2ペアはε>CF上限で機械検証保留・法の適用は証明済み）・単項対応写像はautomorphismと正確に可換（P∘act_lo=act_hi∘P・12/12・両側同一εで軌道を軌道に写す）・全軌道でspan_{k+2}=2u·span_{k+1}−span_k（k≥k0・span_k=Aε^k+O(ε^−k)・候補対差の安定化+u≥2帰納法+整数性でk0常在の全称証明・138/138トラック機械検証・K1946の共通span 141,385,148/5,368,912,382はQ(√10)のLucas列隣接項）・7ペアで歩行span列完全一致・5ペアで一致なし（K1948整数像予測と整合）・全pos/neg(p,q)の原始D=abはD≢2 (mod 3)でD≡1⟺p≡±q (mod 3)（9倍約分込みケース解析全称証明・1,001,000分岐機械検査で違反0）"
kind: proposition
status: proved
topics: [circle-4, number-theory, pell-equation, generalized-pell, fundamental-unit, quadratic-field, orbit-structure, lucas-recurrence, mod-3-structure]
aliases: [pell unit law, unit sharing theorem, span lucas law, span lucas recurrence, mod 3 discriminant theorem, intertwining monomial map, pair span-sequence identity]
relations:
- type: extends
  target: K1948
  note: 同一場ペア（D比9）の両側が同一基本単位を持つことを予測・検証（単位法）。単項対応写像の有理全単射をautomorphism-intertwiningに強化（12/12）。整数像を持つ7ペアで歩行span列の完全一致を機械確認し、整数像なし5ペアで一致なし（K1948「整数像は軌道深部」予測と整合）。quartet導出証明への足場（同一ε・d1保存）
- type: extends
  target: K1946
  note: K1946の整数線形漸化式をspanにまで拡張し、全軌道のspanが因子εで幾何級数増大することを決定（K1946が未決定だったspan漸近挙動）。K1946が記録した同一場ペアの共通span 141,385,148・5,368,912,382がQ(√10)のLucas列（2u=38）68, 2582, 98048, 3,723,242, 141,385,148, 5,368,912,382 の隣接項であることを機械確認
- type: extends
  target: K1944
  note: K1944の分岐分類（全pos/neg(p,q)）の上に原始判別式のmod 3構造定理を載せた: D≢2 (mod 3)は常に、D≡1はp≡±q (mod 3)（共通因子3除去後）ちょうどの場合
- type: verifies
  target: K1947
  note: 110分岐すべてでmin-class span表値との交叉チェックOK（CF上限超過の55分岐を含む・単位計算不要）。K1947センサス行6点（neg(5,4) w=±13853287 span 16,536,848・neg(1338397,1020548) 3,753,086・neg(24373,12356) 4,219,532・pos(9962,6997) 5,400,451・neg(13108,9113) 9,559,807）の点レベル再構成完全一致
artifacts:
- path: research/experiments/e2-unit-law-span-lucas-20261209/scripts/unit_law.js
  role: verifier
  note: 単位法S1-S5（a+c=9b全検証・14ペアCF単位一致・D mod 3センサス・intertwining）
- path: research/experiments/e2-unit-law-span-lucas-20261209/scripts/span_lucas.js
  role: verifier
  note: span Lucas法（108シード216トラック歩行・安定化k0・span漸化式・SPOT点レベルチェック・ペア同期集計）
- path: research/experiments/e2-unit-law-span-lucas-20261209/scripts/mod3_scan.js
  role: verifier
  note: mod 3定理広域機械検査（q<=p<=1000・1,001,000分岐・raw/原始ともmod3=2は0件）
- path: research/experiments/e2-unit-law-span-lucas-20261209/scripts/common.js
  role: source
  note: 共有ユーティリティ（CF基本単位6000反復8000bit上限・rawBranch/primitive/tauOf/spanOf/actOf）
- path: research/experiments/e2-unit-law-span-lucas-20261209/scripts/branches_110.txt
  role: data
  note: K1947の110分岐表verbatim（e2_branch_table_16m.log・p>=q規約）
- path: research/experiments/e2-unit-law-span-lucas-20261209/output/unit_law.log
  role: log
- path: research/experiments/e2-unit-law-span-lucas-20261209/output/span_lucas.log
  role: log
- path: research/experiments/e2-unit-law-span-lucas-20261209/output/mod3_scan.log
  role: log
- path: research/experiments/e2-unit-law-span-lucas-20261209/MANIFEST-sha256.txt
  role: manifest
---

# E2分岐のPell単位法・spanのLucas法・mod 3構造定理（K1949）

K1948の同一場ペア（14ペア・D比ちょうど9）とK1946の軌道漸化式を土台に、E2分岐のPell構造を3つの全称定理として確立した。走査対象はK1947の110分岐表（p≥q規約）。

## 定理1: Pell単位法（全称証明）

**定理**: Dを平方数でない正整数、D≡1 (mod 3) とする。このとき x²−Dy²=1 のすべての整数解は 3|y を持つ。写像 (x,y)↦(x,y/3) は x²−Dy²=1 の解群から x²−9Dz²=1 の解群への群同型であり、**u(9D)=u(D)、v(9D)=v(D)/3**（u+v√Dは基本単位）。

**証明**: mod 3で x²−y²≡1。3∤yとすると y²≡1 (mod 3)（平方はmod 3で0,1のみ）なので x²≡2 (mod 3) を要するが、2はmod 3の平方剰余でない。矛盾。∎

**K1948への適用**: 同一場ペアは D_hi=9·D_lo。14ペアすべてで Dsm≡1 (mod 3)（機械）なので、両側は**同一の基本単位 ε** を共有する（vだけ3倍違う）。12/14ペアをCFで厳密検証（uの桁数2〜490・u完全一致・v_lo=3·v_hi完全一致・例: pos(2,1)/neg(5,4) u=19、neg(277,145)/pos(409,13) u=10677865249、neg(949,493)/pos(1405,37) u=490桁）。残り2ペア（neg(36037,18721)×pos(53353,1405)・neg(1368457,710905)×pos(2026009,53353)）はεがCF上限（反復6000・convergent 8000bit）を超え、周期末端プローブ（200k反復）でも d=1 事象0回。機械検証は保留するが、法は証明済みなので適用は成立。

## 定理2: 単項写像のintertwining（機械検証・12/12）

K1948の単項対応写像 P(w,r)=(|τ(lo)|r, 3|τ(lo)|w) について、両分岐のautomorphism act: (w,r)↦(uw+bvr, avw+ur) に対し **P∘act_lo = act_hi∘P** が正確に成立する（有理演算・s=t=+1とs=t=−1両組合せ・12/12ペア）。定理1より両側のεは同一なので、Pはlo側軌道を**同一εで成長する**hi側軌道に写す。K1948の「解集合の有理全単射」を「軌道を保存する同変写像」に強化した。

## 定理3: 軌道spanのLucas型漸化式（全称証明）

**定理**: E2分岐（D=ab非平方）のautomorphism軌道に沿い、w・r・t・各点座標は X_{k+2}=2u·X_{k+1}−X_k に従う（K1946・ε²−2uε+1=0）。span候補 {0,d1,d2,r} の任意の対の差 Δ_k も同じ漸化式に従う。連続2指数 k0, k0+1 で Δ が同一の非零符号を持ち |Δ_{k0+1}|≥|Δ_{k0}| なら、|Δ_{k+2}|≥(2u−1)|Δ_{k+1}|≥|Δ_{k+1}|（u≥2）と符号固定により以後すべての k で成立（帰納）。よって argmax/argmin は k≥k0 で定数となり

**span_{k+2} = 2u·span_{k+1} − span_k（k≥k0）、すなわち span_k = Aε^k + O(ε^−k)**。

整数軌道では k0 は常に存在する: Δ_k=Bε^k+Cε^−k と書けば、B=0 なら |Δ_k|=|C|ε^−k→0 であり、Δが整数であることから十分大きい k で Δ_k=0、漸化式の決定性から Δ≡0（候補として恒等的に等しく比較から除外）。B≠0 なら十分大きい k で sign(Δ_k)=sign(B)・|Δ|単調増大。∎

**帰結**: すべての軌道のspanは1歩あたり因子εで幾何級数的に増大する。K1946のQ(√10)同一場ペアの共通span 141,385,148・5,368,912,382 は Lucas列 68, 2582, 98048, 3,723,242, 141,385,148, 5,368,912,382（2u=38）の隣接項（機械確認・38·141,385,148−3,723,242=5,368,912,382）。

**機械検証**: 基本単位計算可能な54分岐（110分岐中・CF上限超過55分岐は保留・neg(1,1)はD平方で有限）のmin-class (w,±r)シード108個（r=0では±一致）×t符号±=216トラック中、138がUNIFORM（全11メンバー再構成・残り78は再構成なし符号面・mixed=0）。138/138で安定化（k0=3: 58・k0=4: 80）かつ span漸化式3項検証OK・TOTAL_BAD=0。

**ペアのspan列一致（有限観察）**: 単項写像が表repで整数像を持つ7ペア（pos(2,1)×neg(5,4)・neg(25,13)×pos(37,1)・neg(949,493)×pos(1405,37)・neg(53,41)×pos(65,29)・pos(16690,593)×neg(33973,17876)・neg(65,41)×pos(89,17)・pos(21865,3074)×neg(46804,28013)）では、対応する歩行軌道のspan列が7〜8項にわたり**完全一致**（例: 68, 2582, 98048, 3,723,242... が両側で同一・定理1+2から構造的に予測される振る舞い）。整数像を持たない5ペア（pos(25,2)×neg(52,29)・neg(29,17)×pos(41,5)・neg(277,145)×pos(409,13)・pos(1018,101)×neg(2137,1220)・neg(3977,2105)×pos(5849,233)）は歩行深度内に一致なし（K1948「整数像は軌道深部に存在」予測と整合）。単位保留2ペアは比較トラックなし。

## 定理4: mod 3構造定理（全称証明）

**定理**: すべてのE2分岐 pos(p,q)/neg(p,q)（p,q∈ℤ₊）の原始判別式 D=ab は **D≢2 (mod 3)**。さらに、共通因子3を除去した (p₀,q₀)（少なくとも一方が3で割れない）について **D≡1 (mod 3) ⟺ p₀≡±q₀ (mod 3)（両方非零）**、それ以外のケースはすべて D≡0 (mod 3)。

**証明**: raw三つ組は pos: (A,B,C)=(9pq+2(p−q)², pq, −2(p−q)²)、neg: (9pq−2(p+q)², pq, 2(p+q)²)。

(i) 3|p かつ 3|q のとき (A,B,C)=9·(A',B',C')（(p/3,q/3)のraw三つ組・成分ごとに代入確認）なので原始三つ組は同一・新しい原始分岐を生まない。帰納的に、少なくとも一方が3で割れない (p₀,q₀) に帰着。

(ii) mod 3で A_pos≡2(p−q)²・A_neg≡−2(p+q)²・B≡pq・C_pos≡−2(p−q)²・C_neg≡2(p+q)²。ケース解析:
- pos・p≡q≠0: (A,B,C)≡(0,1,0)。B≢0 より 3∤g=gcd(A,B,C)。D≡0·1=0。
- pos・p≡−q≠0: (2,2,1)。3∤g。D≡2·2=4≡1。
- pos・片方だけ≡0: B≡0、p−q≢0 より A,C≢0、3∤g。D≡2·0=0。
- neg・p≡q≠0: (1,1,2)。3∤g。D≡1。
- neg・p≡−q≠0: (0,2,0)。B≢0 より 3∤g。D≡0。
- neg・片方だけ≡0: B≡0、p+q≢0 より A,C≢0、3∤g。D≡0。

全ケースで 3∤g なので約分後も D mod 3 はrawと同一で、いずれも 0 または 1。∎

**帰結**: D≡2 (mod 3) のE2分岐は存在しない。同一場ペア（D_hi=9·D_lo）では常に D_hi≡0 (mod 3)、小側は14ペアすべて D_lo≡1（観測・必要性は未証明）。

**機械検査**: q≤p≤1000 の全 pos/neg 1,001,000分岐で raw・原始とも mod3=2 は0件（N=300: 90,300分岐・N=2000: 4,002,000分岐でも0件）。110分岐表の原始Dセンサスは mod3=0: 78・mod3=1: 32・mod3=2: 0。

## 検証と交叉チェック

- 110分岐すべて（CF上限超過55分岐を含む）で min-class span がK1947表値と一致（単位計算不要）。
- K1947センサス行6点の点レベル再構成完全一致（neg(5,4) w=±13853287 span 16,536,848・neg(1338397,1020548) 3,753,086・neg(24373,12356) 4,219,532・pos(9962,6997) 5,400,451・neg(13108,9113) 9,559,807）。
- K1946の19分岐sweepログ（e2-branch-orbit-closure-20261209/output/sweep_branches.log）の基本単位と重複範囲で完全一致（相互検証）。
- 全スクリプト2回実行byte-identical（CFキャッシュなしコールド実行含む）。

## エピステミック状態

- 定理1・3・4は全称証明付き（本項目本文に証明）。定理2とペアspan列一致は機械検証・有限観察（構造的には定理1+K1948から従う）。
- CF上限超過55分岐のspan法機械検証、2ペアの単位直接検証、Dsm≡1の必要性の証明は次回課題。
- 歩行で得たbox外メンバーspan 1,310個は構成による存在（明示点つき・厳密）だが網羅性は非主張。
- check.py/build.py未実行（repo checkoutなし・慣例開示）・パソコン到達不可（scheduled task実行）。
