---
id: K2301
title: "s0クロスウォーク族W(p,a)の到達可能性全称証明（Theorem W: 明示チェーンC(p,a)=(0,0),(0,1)×p,(1,1),(1,2)×a,(2,2),(3,3)×hがW(m)→W(p,a)(m)={−1−p,−a}∪[1,(m−4−p−a)/2]∪[(m+2−p−a)/2,4m]の合法パスで全merge判定が定義域上無条件（ケース分割不要・Theorem R/Hより簡潔）・全ステップinc≥4・累積incがm²/2+(p+a+1)m+((p−a+1)²−1)/2にテレスコープ→r(W(p,a)(m))=inc(W(p,a)(m))が全1≤a≤p−1・m≡p+a mod 2・m≥p+a+6で成立し任意cap Cでreachable⟺C≥同値）+ Corollary W1: G~_s=W(2s−2,1)（K2299 Theorem Hはa=1スライス・多項式恒等式でinc公式再現・交差検証）+ Corollary W2: cap c·m存在域m²+(2p+2a+2−2c)m+(p−a+1)²−1≤0 + census双条件照合で93状態（出版14チェーン88+出版チェーン化不能だった5状態: len-2スライスW(7,2)@{15,17}と孤立W(6,4)@16, W(7,3)@16, W(8,1)@15）を特定し797中205状態がL_k+G_s+Wで構造化"
kind: proposition
status: proved
date: 2026-12-14
topics: [s0-parabola-moment-curve, boundary-families, quadratic-ladder, exchange-graph, reachability, census-reconciliation, two-parameter-family]
aliases: [theorem-W, cross-walk-family, cross-walk-ladder, corollary-W1-Gt-slice, corollary-W2-cap-region, five-new-census-states]
relations:
  - type: extends
    target: K2297
    note: "K2297残課題②「ラダー外m²/2級二次族の完全分類」の最大残塊をクローズ。出版census（slope signature [0,0,0,0,0,1/2,1/2,4]・4ブロック・左シングルトン{−1−p},{−a}・中央ブロック底1）のうち**14チェーン88状態**を2パラメータ族**W(p,a)**に統一し到達可能性を全称証明。**W(p,a)(m)={−1−p,−a}∪[1,(m−4−p−a)/2]∪[(m+2−p−a)/2,4m]**（1≤a≤p−1・m≡p+a mod 2・m≥p+a+6・m=2h+p+a+6）は明示チェーン**C(p,a)=(0,0),(0,1)×p,(1,1),(1,2)×a,(2,2),(3,3)×h**（p+a+h+3ステップ）でW(m)から到達可能・**全merge/非merge判定が定義域上無条件の多項式恒等式**（Theorem R/Hで必要だったケース分割が不要）・全ステップinc=2(y−x)+2≥4>0（Poly4環コーナー符号チェック）・累積incが**inc(W(p,a)(m))=m²/2+(p+a+1)m+((p−a+1)²−1)/2**にテレスコープ（Faulhaber和の多項式恒等式+出版byte-exact sym_applyでp=1..15全有効m∈[p+a+6,320]の15,722チェーン具象検証+スポットm≤4001）。よって**r(W(p,a)(m))=inc(W(p,a)(m))**→**任意cap CでW(p,a)(m)∈reachable(m,C)⟺C≥inc公式**。census照合（verbatim再生833/797プール）: **全(p,a)（p+a≤104）・全有効m∈[1,111)でプール所属⟺cap-20存在域が双条件的に一致（93状態）**。93=出版len≥3チェーン14本の88状態+**出版チェーン化構造的に不可能だった5状態**（W(7,2)@{15,17}のlen-2スライス・孤立W(6,4)@16, W(7,3)@16, W(8,1)@15=既知G~_5(15)）。これで**797中205状態（L_k 72+G_s 40+W 93）が構造化済み**（残592は右分割4m+1族・左ドリフトslope-1/2族・負傾き族・multi-pass close族など、W形式外のone-offのまま）。同一signatureクラスタは全40チェーン213状態で、残り26チェーン（シングルトン対{−1},{0}型・中央ブロック底2,3型など）はW形式外"
  - type: extends
    target: K2298
    note: "K2298のTheorem R証明機械（Poly3記号機械・単調チェーン論法）を**4変数Poly4環**（h,p,a,u・Fraction係数・単項式辞書）に一般化してW(p,a)に適用。状態が全ステップで(h,p,a,u)アフィン、skip条件（x==y, x==y+2）・ブロック非空性・merge隣接性をすべて多項式恒等式または定義域コーナー符号チェックでassert（43 lemma W0a..W6e）。ループ変数は上界でsubstして極値評価。テレスコープはFaulhaber和（Σ1, Σu, Σu², Σu³）の環内実装で多項式恒等式としてassert"
  - type: extends
    target: K2299
    note: "**Corollary W1**: K2299の奇数スプリットラダーは**G~_s=W(2s−2,1)**すなわちW族のa=1スライス。ブロック形式恒等式（G~_s(m)の全ブロックがW(2s−2,1)(m)と厳密一致・census box全s∈[2,30)×有効m でassert）・チェーンがステップごと同一（C(2s−2,1)=C^G~_s）・**inc公式がスライス代入m²/2+2sm+2s²−4s+3/2として多項式恒等式で再現**。より一般なパラメータ化によるK2299 Theorem Hの独立再検証"
  - type: verifies
    target: K2299
    note: "W族の全称証明のa=1・p=2s−2スライスとしてTheorem H（到達可能性・inc公式・cap-20存在区間[9,31],[11,27],[13,21],[15,15]）を独立に再現・機械検証。cap-20領域はc=20でW(2,1):[9,31], W(4,1):[11,27], W(6,1):[13,21], W(8,1):[15,15]と出版区間に正確一致（Part C）"
  - type: related
    target: K2288
    note: "境界分解のone-offプール（833→Q/Q~除去後797）のうちW(p,a)メンバー93状態がcap-20存在域と双条件的に一致（[1,111)で全(p,a)・全mを機械検証・両方向）。K2288のm≥111定理には影響しない。プール再生は出版oneoff_structure.decompose()の逐字実行（q20_patterns.jsonは出版ピン1900c3eaとbyte-exactのローカル再生・出版oneoff-structure.jsonもsha256一致で再現）"
artifacts:
  - path: research/experiments/parabola-ddim-moment-curve-s0-cross-walk-0110z-20261214/scripts/cross_walk.py
    role: verifier
    note: "Part X（inc閉形式をFaulhaber和のPoly4多項式恒等式としてassert+G~スライスinc再現）・Part S（記号チェーン証明・43 lemma W0a..W6e・全merge無条件性・非空性・単調性をコーナー符号チェック）・Part B（出版byte-exact sym_applyで15,722チェーン+8スポット）・Part C（cap領域c=20/24・出版14チェーンms==領域の双方向assert+BFS内10/外7スポット）・Part E（verbatim プール再生833/797・全(p,a)双条件・93状態の厳密会計〔88+5〕・G~ブロック形式恒等式・L/G/W被覆カウント72/40/93・残592の全リスト出力）。2回実行byte-identical・CROSSWALK_OK"
  - path: research/experiments/parabola-ddim-moment-curve-s0-cross-walk-0110z-20261214/output/crosswalk-log.json
    role: data
    note: "全92機械チェック（X:2, S:43, B:2, C:37, E:8）の逐次記録"
  - path: research/experiments/parabola-ddim-moment-curve-s0-cross-walk-0110z-20261214/output/crosswalk-partE.json
    role: data
    note: "797プールのL/G/W/none被覆カウントと、W形式外の残592状態の全リスト（m+ブロック状態）"
---

# クロスウォーク族W(p,a)の全称証明（Theorem W）、G~_sのスライス特定、census 5新状態

## 1. 対象と主張

d=2m・W=((0,m−1),(m+1,4m))・cap=20m・境界在庫B(m)=reachable(m,20m)\S20(m)。K2297は797ワンオフを同じparityチェーンに構造化し、二次ラダーL_k（K2297/K2298）・スプリットラダーG_s/G~_s（2259z4/K2299）の外に、最大の残クラスタ（4ブロック・slope signature [0,0,0,0,0,1/2,1/2,4]・左シングルトン{−1−p},{−a}・中央ブロック底1）を残していた。本項はこれを2パラメータ族W(p,a)に統一し、到達可能性を全称証明する。

- **Theorem W（主成果・proved・全称）**: **W(p,a)(m)={−1−p}∪{−a}∪[1,(m−4−p−a)/2]∪[(m+2−p−a)/2,4m]**（1≤a≤p−1・m≡p+a mod 2・m≥p+a+6・h=(m−p−a−6)/2≥0）に対し、明示チェーン **C(p,a)=(0,0),(0,1)×p,(1,1),(1,2)×a,(2,2),(3,3)×h**（p+a+h+3ステップ）が合法な単位交換パスW(m)→W(p,a)(m)である。**この族では全merge/非merge・skip・非空性判定が定義域上すべて無条件**（多項式恒等式またはコーナー符号チェックで機械証明・Theorem R（K2298）やTheorem H（K2299）で必要だったケース分割が不要）。構造: (0,1)^pプレフィックスが左シングルトンを1ステップずつ下げ、(1,1)ブリッジが{0}を切り出し、**(1,2)^aクロスウォークがシングルトン階段{0},{−1},…,{−a}を1ステップずつ降りながら**中央ブロック頂点を右へ上げ、単発(2,2)が中央を刳り貫いて{1}を解放し、(3,3)^h降下が中央ブロックをちょうど食べ尽くす（t=hで[h+3,h+2]として消滅）。
- **inc閉形式**: **inc(W(p,a)(m))=m²/2+(p+a+1)m+((p−a+1)²−1)/2**（Part X: Faulhaber和のPoly4環における多項式恒等式として証明、有限スキャンではない）。全ステップinc=2(y−x)+2≥4>0（記号符号チェック）→累積incは厳密単調で上式にテレスコープ。よって **r(W(p,a)(m))=inc(W(p,a)(m))**（「≥」incは状態関数、「≤」単調チェーン）→**任意cap CでW(p,a)(m)∈reachable(m,C)⟺C≥inc公式**。
- **Corollary W1（proved）**: **G~_s=W(2s−2,1)**（K2299 Theorem HはW族のa=1スライス）。ブロック形式・チェーン・inc公式がすべてスライスとして厳密再現（多項式恒等式）。W族の全称証明はTheorem Hの独立再検証を含む。
- **Corollary W2（cap c·m存在域・proved）**: W(p,a)(m)∈reachable(m,cm) ⟺ m≥p+a+6（パリティ成立）かつ **m²+(2p+2a+2−2c)m+(p−a+1)²−1≤0**。c=20で出版observed W形式チェーン14本のms列と正確に一致（双方向）。
- **census照合と5新状態（Part E・computed・[1,111)で完備）**: 再生プール（833→797）について、**全(p,a)（p+a≤104）・全有効mでプール所属⟺cap-20存在域が双条件的に一致**。W族メンバーは**93状態**で、その内訳は出版len≥3チェーン14本の88状態＋**出版チェーンcensusが構造上報告できなかった5状態**: len-2スライス**W(7,2)@{15,17}**、孤立**W(6,4)@16**・**W(7,3)@16**・**W(8,1)@15**（最後はK2299のG~_5(15)として既知・他4状態は新規の構造的同定）。これにより797のうち**205状態（L_k 72＋G_s 40＋W 93）が3族で構造化**され、残り592状態（右分割4m+1族・左ドリフトslope-1/2族・負傾き族・multi-pass close族など）が次の対象として明示的にリスト化された（crosswalk-partE.json）。

## 2. 証明方法

Poly4環（変数h,p,a,u・Fraction係数）で全状態をアフィン形式で表現し、(i) すべてのskip条件（x==y, x==y+2）を「x−yの符号」または到達不能な連立条件として否定、(ii) すべてのブロック非空性をループ変数の上界でのsubst＋コーナー最小値で検証、(iii) すべてのmerge隣接性を多項式恒等式（merge側）またはギャップ≥2（非merge側）で判定、(iv) 各ステップのinc≥4を符号チェック、(v) テレスコープをFaulhaber和の環内実装でinc閉形式と恒等式比較。43チェック（W0a..W6e）がすべてこの形。具象交差検証は出版byte-exactのq20_extract.sym_applyでp=1..15・全有効m∈[p+a+6,320]の15,722チェーン＋m≤4001の8スポット（パリティ整合）で全ステップ合法・終点一致・累積inc==公式==norm差をassert。

## 3. 未解決・次課題

- 同一signature残り26チェーン（シングルトン対{−1},{0}型・中央ブロック底2,3型など）の族化: Wの文法（中央底1・(1,2)クロスウォーク）の変種として、底2版・{−1},{0}ペア版が候補。canon解析資産（446チェーン全memberのcanon path）あり。
- 残592状態の族分解（右分割4m+1族・左ドリフトslope-1/2族・負傾き[−1,−1,…]族・multi-pass close族）。K2297残課題②の完結条件は「797全状態の族化」。
- W族とL_k/G_sのinc階層の代数的関係（iso-inc補題のW版）は未整理。
- 2259z2 kitのoneoff_structure.py fit_quadratic符号バグ修正は依然未実施（K2299 part Fでerratum記録済み・出版JSONはデータ正確）。
