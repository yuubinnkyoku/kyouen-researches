---
id: K2299
title: "s0奇数スプリットラダーG~_sの到達可能性全称証明（Theorem H: 明示チェーンC^G~_s=(0,0),(0,1)×(2s−2),(1,1),(1,2),(2,2),(3,3)×(h−3)がW(m)→G~_s(m)={−(2s−1),−1}∪[1,h−2]∪[h+1,4m]の合法パスで全ステップinc≥4・累積incがm²/2+2sm+2s²−4s+3/2にテレスコープ→r(G~_s(m))=inc(G~_s(m))が全s≥2・奇数m≥2s+5で成立し任意cap Cでreachable⟺C≥同値）+ 偶数companion ladder（2259z4 Theorem G）の独立再導出による交差検証（異なるパラメータ化g=h−s、11 lemma、cap-20区間[8,34]..[16,18]を独立再現）+ 偶数性による平衡ペア排除の証明（各ステップinc偶数⟹到達状態のΔnorm偶数・奇数mで{−s,−s+1}再配置はΔnorm奇数で全capで不可能・これが奇数族が{−(2s−1),−1}を使う理由）+ K2297出版censusのfit_quadratic符号バグerratum（inc_kindラベル"cubic"は実は全て厳密二次・真のcubic 0個・inc_form値は正確のまま）"
kind: proposition
status: proved
date: 2026-12-14
topics: [s0-parabola-moment-curve, boundary-families, quadratic-ladder, exchange-graph, reachability, parity, erratum]
aliases: [theorem-H, odd-split-ladder, split-ladder-Gt, companion-ladder-crosscheck, fit-quadratic-erratum]
relations:
  - type: extends
    target: K2297
    note: "K2297残課題②「ラダー外m²/2級二次族の完全分類」の奇数側をクローズ。出版censusの奇数m最長チェーン（len 12, m=9..31, blocks (−3,−3),(−1,−1),(1,(m−7)/2),((m−1)/2,4m), inc=m²/2+4m+3/2）を**奇数スプリットラダーG~_s（s=2）**の特定のrungと特定し、到達可能性を全称証明（Theorem H）。**G~_s(m)={−(2s−1),−1}∪[1,h−2]∪[h+1,4m]**（h=(m−2s+1)/2≥3・s≥2・奇数m≥2s+5）は明示チェーン**C^G~_s=(0,0),(0,1)×(2s−2),(1,1),(1,2),(2,2),(3,3)×(h−3)**（2s+h−2ステップ）でW(m)から到達可能・全ステップinc=2(y−x)+2≥4>0（記号符号チェック）・累積incが**inc(G~_s(m))=m²/2+2sm+2s²−4s+3/2**にテレスコープ（Faulhaber和のPoly3環での多項式恒等式+出版inc_algebraicで940状態具象スキャン）。よって**r(G~_s(m))=inc(G~_s(m))**（「≥」incは状態関数、「≤」単調チェーン）→**任意cap CでG~_s(m)∈reachable(m,C)⟺C≥m²/2+2sm+2s²−4s+3/2**。Corollary H1（cap c·m存在域・proved）: m²+(4s−2c)m+(4s²−8s+3)≤0の奇数根内側。c=20で[9,31],[11,27],[13,21],[15,15]（s=2..5・s≥6空）= 出版observed one-off奇数チェーンと正確に一致（computed→proved両側昇格・BFS内側67チェック+外側521非到達チェック）。Corollary H2（代数）: **inc(G~_s)=inc(L_{2s−1})−(4s−2)**（奇数companion rungは同じ一次・線形係数の奇数ラダーrungのちょうど4s−2下）。census照合: 797プール中67状態（G 40+G~ 27）がスプリットラダーのcap-20m存在区間と双条件的に一致（[1,111)・出版len≥4チェーン7本をendpoint形式の厳密一致で特定）"
  - type: extends
    target: K2298
    note: "K2298のTheorem R証明機械（Poly3記号機械・sym_step_sym・単調チェーン論法）をスプリットラダーに適用。奇数側は(h,s,u)パラメータ化で定義域h≥3が最初から非結合・s結合は形式内に閉じ込め、全merge/empty判定が定義域上(h,s,u)一様（多項式恒等式+コーナー符号チェック）。8 lemmaインスタンス（HA base・HB (0,1)steps・HC bridge・HD・HE/HE2 h≥4/h=3分割・HF1 (3,3)steps・HF2 final）を帰納ステッチ。偶数側（part S）はg=h−s再パラメータ化で定義域結合h≥s+2を解消し11 lemma（GA..GF3）。U4（r(X)=inc(X)）のスプリットラダー状態への全m拡張も同論法（Corollary H3）"
  - type: related
    target: K2298
    note: "並走2259z4セッションが出版した**偶数companion ladder Theorem G**（kit research/experiments/parabola-ddim-moment-curve-s0-companion-reachability-2259z4-20261213/・彼らの指数s'に対しG_{s'}(m)=[−s'−1,−s']∪[1,m/2−s'−2]∪[m/2−s'+1,4m]・inc=m²/2+(2s'+1)m）を**本セッションが彼らのpushを見る前に独立に再導出**していた（本項の偶数族G_s=s≥2はs→s−1指数シフトで彼らのG_{s'}と同一状態族・同一チェーン・同一inc）。異なるパラメータ化（g=h−s vs 彼らのT=h−s−3）による独立機械検証で、彼らのTheorem Gの全主張（到達可能性・inc・cap-20存在区間[8,34],[10,30],[12,26],[14,22],[16,18]）を再現・照合。2つの独立導出の一致はTheorem Gの強い交差検証となる（2259z4のK項目は本項push時点で未出版・kit README/MANIFESTは出版済み）"
  - type: related
    target: K2297
    note: "**ERRATUM（出版済みコードのバグ発見・数学的主張は不影響）**: 2259z2 kit出版のoneoff_structure.pyのfit_quadraticでB係数の分母が−d（正しくはd）の符号バグがあり、厳密二次が全点検証に全て失敗→fit_cubicにフォールスルー→inc_kindラベル\"cubic\"となる。修正して再分類（797プール・len≥3チェーン）: **affine 59（不変）・quadratic 387（len≥4が131=出版\"cubic\"記録・全て3係数形式で真のcubicは0個／len=3が256=出版\"unfitted\"）・cubic 0・unfitted 0**。出版JSONのinc_form値はfit_cubicが全メンバーで検証済みなので正確のまま。K2297の文章主張（len≥5の66チェーン全て厳密二次・57が先頭係数1/2）は不影響。誤りはinc_kindラベルとT3ログ行のみ。oneoff_structure.py修正は2026-12-14 0110z継続セッションで2259z2キット側で完了（script・JSON・run logs・MANIFESTをその場再生成・READMEにerratumセクション追記・commit 70445427）"
artifacts:
  - path: research/experiments/parabola-ddim-moment-curve-s0-odd-split-ladder-2350z-20261213/scripts/split_ladder.py
    role: verifier
    note: "Part S（偶数companion ladder独立再証明・11 lemma GA..GF3・g=h−s座標）・Part ST（Theorem H奇数族・8 lemma HA..HF2）・Part C（inc恒等式をFaulhaber和のPoly3多項式恒等式としてassert+940状態具象スキャン）・Part B（出版byte-exact sym_applyで偶1148+奇1140チェーン交差検証 s=2..9, m≤300+スポット）・Part B2（出版BFS cap 20mで存在区間内側67到達・外側521非到達を全assert）・Part D（cap領域閉形式・c=20表）・Part P（偶数性: 全lemma inc形式の係数が偶の記号assert+平衡ペア候補558状態のΔnorm奇数・G~_sの0違反）・Part E（census照合67/797・出版チェーン7本のendpoint形式厳密一致特定）・Part F（fit_quadratic erratum再分類）。2回実行byte-identical（sha256 d28a9fd6...）・SPLIT_LADDER_OK"
  - path: research/experiments/parabola-ddim-moment-curve-s0-odd-split-ladder-2350z-20261213/output/split-ladder.json
    role: data
    note: "記号lemmaインベントリ（偶11+奇8・定義域とinc形式・inc係数偶assert用）・inc恒等式・具象チェーン計数・BFS内外チェック・cap領域テーブル・偶数性データ・census照合と修正版inc-fit分類"
---

# 奇数スプリットラダーG~_sの全称証明（Theorem H）とcompanion ladder交差検証、census erratum

## 1. 対象と主張

d=2m・W=((0,m−1),(m+1,4m))・cap=20m・境界在庫B(m)=reachable(m,20m)\S20(m)。K2297は797ワンオフを同じparityチェーンに構造化し、二次ラダーL_k（K2297/K2298）の外にm²/2級のoff-ladder族を残課題②として残した。本項は奇数側を全称証明でクローズし、並走セッションが出版した偶数companion ladder（Theorem G）を独立再導出で交差検証し、出版censusの分類ラベルにerratumを記録する。

- **Theorem H（主成果・proved・全称）**: **G~_s(m)={−(2s−1),−1}∪[1,h−2]∪[h+1,4m]**（h=(m−2s+1)/2・s≥2・奇数m≥2s+5）に対し、明示チェーン **C^G~_s=(0,0),(0,1)×(2s−2),(1,1),(1,2),(2,2),(3,3)×(h−3)**（2s+h−2ステップ）が合法な単位交換パスW(m)→G~_s(m)である。**全ステップinc=2(y−x)+2≥4>0**（定義域上の記号符号チェック）→累積incは厳密単調で **inc(G~_s(m))=m²/2+2sm+2s²−4s+3/2** にテレスコープ（Faulhaber和のPoly3多項式恒等式+出版inc_algebraicで940状態スキャン）。よって **r(G~_s(m))=inc(G~_s(m))** →**任意cap Cで G~_s(m)∈reachable(m,C) ⟺ C ≥ m²/2+2sm+2s²−4s+3/2**。
- **Corollary H1（cap c·m存在域・proved）**: G~_s(m)∈reachable(m,cm) ⟺ m奇数・2s+5≤m≤m²+(4s−2c)m+(4s²−8s+3)=0の奇数上根。**c=20で[9,31],[11,27],[13,21],[15,15]**（s=2..5・s≥6空）——出版observed奇数one-offチェーンと正確に一致し、存在側がcomputed→**proved**に両側昇格（BFS内側67チェック+外側521非到達チェック）。
- **Corollary H2（iso-inc・代数）**: **inc(G~_s)=inc(L_{2s−1})−(4s−2)**。奇数companion rungは同じ一次・線形係数を持つ奇数ラダーrungのちょうど4s−2下（偶数側の対応物は2259z4 Corollary G2: inc(G_{s'})=inc(L_{2s'})−2s'(s'+1)）。
- **偶数companion ladder（2259z4 Theorem G）の独立交差検証**: 本セッションは彼らのpushを見る前に偶数族G_s(m)={−s,−s+1}∪[1,m/2−s−1]∪[m/2−s+2,4m]（s≥2・偶数m≥2s+4・inc=m²/2+(2s−1)m・チェーン(0,0),(0,1)×(s−1),(1,1),(1,2)×(s−1),(1,1),(2,2)×(h−s−2)）を導出し記号証明していた。**s→s−1指数シフトで彼らのcompanion ladder G_{s'}と厳密に同一**（同一状態・同一チェーン・同一inc）。異なるパラメータ化（g=h−s vs T=h−s−3）による2つの独立機械検証が同一結果に到達——Theorem Gの強い交差検証。彼らのcap-20区間[8,34],[10,30],[12,26],[14,22],[16,18]を本項Part Dが独立に再現。
- **偶数性による平衡ペア排除（Part P・証明付きremarks）**: 各単位交換ステップのinc=2(y−x)+2は偶数→**到達可能状態のΔnormは常に偶数**。奇数mで偶数スプリットの直接類推{−s,−s+1}再配置（L_{2s−1}の左端{−2s,0}を平衡ペアに移す）のΔnormは **s²+(s−1)²−(2s)²=−(2s²+2s−1)が奇数**（inc(L_{2s−1})は偶数）→**全capで到達不可能**（box内558候補状態すべて機械確認・0例外）。これが奇数族が{−(2s−1),−1}（Δnorm=−4s+2, 偶数）に移す構造的理由。
- **ERRATUM（K2297出版censusのラベル）**: 出版oneoff_structure.pyのfit_quadraticのB係数分母が−d（正: d）→厳密二次が全点検証に失敗しfit_cubicへフォールスルー→**出版inc_kindラベル"cubic"は実は全て厳密二次（真のcubic 0個）**。修正再分類: affine 59（不変）・quadratic 387（len≥4が131+len=3が256）・cubic 0・unfitted 0。**出版inc_form値は正確**（fit_cubicが全メンバー検証済み）・K2297の文章主張は不影響。誤りはinc_kindラベルとT3ログ行のみ。**→ kit修正完了（2026-12-14 0110z継続セッション・commit 70445427）**: 2259z2キットのoneoff_structure.py（−d→dの1行修正）とoneoff-structure.json（再分類適用・全inc_form降順[a,b,c]に統一・131旧"cubic"形式は旧値のちょうど逆順で0不一致・len=3の256本は補間二次付き=3点補間であって二次法則の証拠ではない）・run logs・MANIFESTをその場再生成しREADMEにerratumセクション追記。修正前スクリプトが出版JSON（12f135d8...）をbyte-exact再現することを先に確認済み。

## 2. 証明方法

- **Poly3機械**（K2298 kitからverbatim import・byte-exact pin a1aa6cef...）: 奇数側は(h,s,u)で定義域h≥3・s≥2が最初から独立、m=2h+2s−1のs結合はブロック端点形式内に閉じ込め、全merge/empty判定が定義域上(h,s,u)一様（多項式恒等式+コーナー符号チェック）。8 lemma（HA..HF2）を帰納ステッチ。偶数側は**g=h−s再パラメータ化**で定義域結合（h≥s+2）を解消（g≥2・s≥2独立）、11 lemma（GA..GF3）。
- **テレスコープ**: incを(h,s)多項式恒等式としてFaulhaber和でassert（part C）+出版inc_algebraicで940状態の具象スキャン。
- **具象交差検証**: 出版byte-exact q20_extract.sym_applyで偶1148+奇1140チェーン（s=2..9・全valid m≤300）の終点・累積inc・単調性を全チェーンでassert+スポットm~1000。
- **BFS交差検証**（part B2）: 出版BFS（cap 20m）が存在区間内側で族状態に閉形式値で到達し、外側で到達しない（67+521チェック）。
- **census照合**（part E）: 797プールのpool membershipがcap-20m存在区間と双条件的に一致（[1,111)全m・s=2..12）。出版len≥4チェーン7本（G s=2..5・G~ s=2..4）をendpoint形式の厳密一致（ブロック+inc形式）で特定。

## 3. エピステミック状態

- **Theorem H (a)(b)・Corollary H1/H2・Part S（偶数の独立再証明）: proved**（記号多項式検証・帰納ステッチ・テレスコープ恒等式+大有限boxの出版byte-exact機械による交差検証）。
- 偶数性remarks: even-inc補題は自明（inc=2(y−x)+2）、奇数Δの主張は代数+box内558状態の機械確認。
- Part E/F: **computed**（[1,111)有限完全列挙・m毎機械検証）。
- 残りのoff-ladder族（右分割4m+1系・左ドリフト負lead族・keep-0変種）はTheorem Hの対象外でone-off観測のまま。
- 11×11空盤はUNKNOWNのまま・verdicts不消費・n11レーン不接触・generated領域不接触・check.py/build.py未実行（repo checkoutなし・fast-lane慣例・開示）・パソコン到達不可（scheduled task実行）。

## 4. 残課題・次の接続

1. 残りoff-ladder族の族化: 右分割4m+1系・左ドリフト負lead族・keep-0変種（本項のPoly3技法は直接適用可能）。
2. 2259z4のiso-inc発見（(11,0)チェーン=G_5と同じinc形式m²/2+11mの別状態）と本項のG~_s族の関係——奇数側にもiso-inc対があるか。
3. K2297残課題④: μスペクトルへの二次値列挿入がスプリットラダー値まで拡張された（m²/2+(2s−1)m偶数側・m²/2+2sm+2s²−4s+3/2奇数側）。
4. K2297 kitのoneoff_structure.py修正push（fit_quadratic符号バグ）とcensus JSONのinc_kindラベル訂正。
