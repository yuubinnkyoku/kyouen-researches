---
id: K2298
title: "s0境界ラダーL_kの到達可能性全称証明（Theorem R: 明示チェーンC_k(m)=(0,0),(0,1)×k,(1,1),(j,j)×(h−2)がW(m)→L_k(m)の合法パスで全ステップinc≥4・累積incが(m+k)(m+k+2)/2にテレスコープ→r(L_k(m))=inc(L_k(m))が全(k,m)で成立し任意cap Cでreachable⟺C≥(m+k)(m+k+2)/2）+ 打ち切り族T_t（Theorem T: T_t(m)=[−1,t−1]∪[t+1,m−2−t]∪[m−t,4m]・inc=2(t+1)(m−t)・B415=T_10でK2296のρ達成族[23,110]の達成側が証明昇格）+ cap c·m存在域の閉形式（Corollary R1: kmax(c)=⌊(c−1)²/(2c)⌋・c=20はK2297区間を正確に再現し存在側がcomputed→proved昇格）+ 統一図（単一descentチェーンがアフィン打ち切り状態T_tを通り二次崩壊状態L_0/L_1で終わる・426アフィン族と833ワンオフの両方がこの一対象から生じる）"
kind: theorem
status: proved
date: 2026-12-13
topics: [s0-parabola-moment-curve, boundary-families, quadratic-ladder, exchange-graph, reachability, rho-spectrum]
aliases: [theorem-R, ladder-reachability, truncation-family, theorem-T, family-T-t]
relations:
  - type: closes
    target: K2297
    note: "K2297残課題①「ラダーL_k到達可能性の全称証明（正準チェーンの構成）」をクローズ。明示チェーンC_k(m)=(0,0),(0,1)×k,(1,1),(j,j)×(h−2)（j=1 if k=0 else 2・h=(m−k)/2・ステップ数k+h・h=1は(0,1)runで打ち切り・h=2は(j,j)tailなし）が全k≥0・全m≡k mod 2, m≥k+2で合法な単位交換パスW(m)→L_k(m)であることを**記号証明**（Poly3: (h,k,u)係数Fractionの多項式機械。途中状態は全て(h,k,u)の純アフィン形式、merge/非merge・empty/非empty判定は各ステップ定義域上(h,k,u)一様であることを多項式恒等式+定義域コーナー符号チェックでassert。L0 base・L1g/L1f (0,1)step・L2 bridge・L3/L4 (j,j)step/finalの6種lemma・14インスタンス（merge判定がk依存する箇所はk=0/k≥1で分割、例: L2 bridgeは{0}が{−1}にマージする⟺k=0）を帰納的にステッチ）。全ステップinc=2(y−x)+2≥4>0（記号符号チェック）→累積incは厳密単調で(m+k)(m+k+2)/2にテレスコープ（h≥3/h=2/h=1の3ケースで(h,k)多項式恒等式assert）。帰結: **r(L_k(m))=inc(L_k(m))=(m+k)(m+k+2)/2が全(k,m)で成立**（「≥」はincが状態関数だから任意のパスはinc以上を支払う、「≤」は単調チェーン）→**任意cap CでL_k(m)∈reachable(m,C)⟺C≥(m+k)(m+k+2)/2**。K2297の存在区間の存在側がcomputed（[1,111)有限列挙）から**proved**に昇格"
  - type: extends
    target: K2296
    note: "K2296のρ閉形式ρ(m)=22m−220（[23,110]）の**達成側が証明昇格**。B415（ρ達成族・状態((−1,9),(11,m−12),(m−10,4m))）の正準親チェーンがm=23,24,30全てで(0,0)+(1,1)×10（固定長11ステップ・m非依存）であることをPart Eで発見（観測）し、一般化した**Theorem T（打ち切り族・全称証明）**: t≥0・m≥2t+3に対しT_t(m)=[−1,t−1]∪[t+1,m−2−t]∪[m−t,4m]はチェーン(0,0),(1,1)×t（t+1ステップ・m非依存長）でW(m)から到達可能・**inc(T_t(m))=2(t+1)(m−t)**（アフィン・傾き2(t+1)）・r(T_t(m))=inc(T_t(m))（Theorem Rと同一の単調チェーン論法）・T_t(m)∈reachable(m,C)⟺C≥2(t+1)(m−t)。**B415=T_10が厳密に成立**（[23,110]全mでassert）→ρ(m)=22m−220の達成側（到達可能性+inc）が証明され、cap 20mでのT_10存在区間は[23,110]と**両端から証明**。T族のcap 20m存在域: t≤9非有界（T_9はinc 20m−180<capが全m）・t=10..17有限（[23,110],[25,66],[27,52],[29,45],[31,42],[33,40],[35,38],[37,38]）・t≥18空（全てassert）。またU4（r(X)=inc(X)・[1,110]でcomputed）がラダー状態では**全m**（m≥111も含む・全k）で成立するようになった（Corollary R2）"
  - type: extends
    target: K2288
    note: "統一図（構造的発見）: **単一のdescentチェーン(0,0),(1,1),(1,1),...が、固定tのアフィン打ち切り状態T_t（整数傾きスキーマ＝出版426族pair-fitのアフィンレジーム）を通り、二次崩壊状態L_0（偶数m）/L_1（奇数m）で終わる**。奇数mでは純descentはシングルトン中間ブロックで失速する——これがラダーが(0,1)×kのk-シフト前置を必要とする正確な理由。426アフィン族と833ワンオフの両方がこの一つの対象から生じる: アフィン族はdescentの途中打ち切り、ワンオフ（二次族）はdescentの完全崩壊点。cap c·mでのL_k存在域の閉形式（**Corollary R1・proved**）: L_k(m)∈reachable(m,cm)⟺k≤kmax(c):=⌊(c−1)²/(2c)⌋ かつ k+2≤m≤mmax_c(k):=(c−1−k)+isqrt((c−1)²−2ck)（parity kに切り下げ）。c=20はK2297の区間を正確に再現（kmax(20)=9）・c=24はkmax=11で[2,46],[3,43],[4,40],...,[13,13]の12行・kmax(c)をc=0..40でスキャン"
artifacts:
  - path: research/experiments/parabola-ddim-moment-curve-s0-ladder-reachability-2259z3-20261213/scripts/ladder_reachability.py
    role: verifier
    note: "Theorem R: Part S（記号証明・14 lemmaインスタンス+テレスコープ3ケース）・Part B（byte-exact出版sym_applyで1908チェーン交差検証 k=0..12, m≤300+スポットm=411/500/1000/1001）・Part C（k=0,1のcanon==C_k assert・k=2,3,4は9/9一致の観測）・Part D（cap領域閉形式・c=20がK2297区間再現・c=24表・kmax(c)スキャン）・Part E（B415 canon観測）。Theorem T: Part S2/B2（5058チェーン t=0..17+B415==T_10ブリッジ[23,110]）・Part C2（B415 canon assert・T存在スポット）・Part D2（T族cap-20m領域の全assert）。2回実行byte-identical（sha256 62b72727...）・THEOREM_R_AND_T_OK"
  - path: research/experiments/parabola-ddim-moment-curve-s0-ladder-reachability-2259z3-20261213/output/ladder-reachability.json
    role: experiment-output
    note: "記号lemmaインベントリ・具象チェーン計数・cap領域テーブル（c=20,24・kmaxスキャン）・B415/Tブリッジデータ・T族存在区間"
---

# ラダーL_kの到達可能性全称証明（Theorem R）と打ち切り族T_t（Theorem T）

## 1. 対象と主張

d=2m・W=((0,m−1),(m+1,4m))・cap=20m・境界在庫B(m)=reachable(m,20m)\S20(m)。K2297は二次ラダーL_kのinc恒等式（代数）と存在区間（有限列挙+区間外不在証明）を確定し、到達可能性を残課題①として残した。本項はそれを全称証明でクローズし、副産物としてK2296のρ達成族の証明昇格と統一図を得る。

- **Theorem R（主成果・proved・全称）**: 明示チェーン **C_k(m) = (0,0), (0,1)×k, (1,1), (j,j)×(h−2)**（j = 1 if k=0 else 2・h=(m−k)/2・ステップ数k+h・h=1は(0,1)runの後で終了・h=2は(j,j)tailなし・ブロック添字は出版q20_extract.sym_apply意味論の現ブロックリスト参照）が、**全k≥0・全m≡k (mod 2), m≥k+2**で合法な単位交換パスW(m)→L_k(m)である。**全ステップinc=2(y−x)+2≥4>0**（定義域上の記号符号チェック）→累積incは厳密単調増加で**(m+k)(m+k+2)/2にテレスコープ**（h≥3/h=2/h=1の3ケースで(h,k)多項式恒等式としてassert）。よって **r(L_k(m)) = inc(L_k(m)) = (m+k)(m+k+2)/2**（「≥」: incは状態関数・任意のパスは終状態のinc以上を支払う。「≤」: 単調チェーンが実現する）→**任意cap Cで L_k(m)∈reachable(m,C) ⟺ C ≥ (m+k)(m+k+2)/2**。
- **Corollary R1（cap c·m存在域・proved）**: 整数c≥1に対し L_k(m)∈reachable(m,cm) ⟺ k ≤ kmax(c):=⌊(c−1)²/(2c)⌋ かつ k+2 ≤ m ≤ mmax_c(k):=(c−1−k)+isqrt((c−1)²−2ck)（parity kに切り下げ）。**c=20はK2297の出版区間を正確に再現**（[2,38],[3,35],...,[11,11]・kmax(20)=9）——K2297の存在側がcomputed（[1,111)有限列挙）から**provedに昇格**。c=24はkmax=11・[2,46],[3,43],[4,40],...,[13,13]の12行。kmax(c)をc=0..40でスキャン。
- **Corollary R2**: K2296のU4（r(X)=inc(X)・[1,110]でcomputed）がラダー状態では**全m**（m≥111を含む・全k）で成立。
- **Theorem T（打ち切り族・proved・全称・ボーナス発見）**: Part EでB415（K2296のρ達成族・inc 22m−220・状態((−1,9),(11,m−12),(m−10,4m))）の正準親チェーンがm=23,24,30全てで**(0,0),(1,1)×10（固定長11ステップ）**であることを発見（観測）。一般化: **t≥0・m≥2t+3に対し T_t(m)=[−1,t−1]∪[t+1,m−2−t]∪[m−t,4m] はチェーン(0,0),(1,1)×t（t+1ステップ・m非依存長）で到達可能・inc(T_t(m))=2(t+1)(m−t)（アフィン・傾き2(t+1)）・r(T_t(m))=inc(T_t(m))**（Theorem Rと同一の単調チェーン論法・記号証明）・T_t(m)∈reachable(m,C)⟺C≥2(t+1)(m−t)。**B415=T_10が厳密に成立**（[23,110]全mでassert）→**K2296のρ(m)=22m−220の達成側（到達可能性+inc）が証明昇格**し、cap 20mでのT_10存在区間は**[23,110]と両端から証明**。T族のcap 20m存在域: t≤9非有界（T_9はinc 20m−180<capが全m）・t=10..17有限（[23,110],[25,66],[27,52],[29,45],[31,42],[33,40],[35,38],[37,38]）・t≥18空（全てassert）。
- **統一図（構造的意味）**: **単一descentチェーン(0,0),(1,1),(1,1),...が固定tのアフィン打ち切り状態T_t（整数傾きスキーマ＝426アフィン族pair-fitのレジーム）を通り、二次崩壊状態L_0（偶数m）/L_1（奇数m）で終わる**。奇数mでは純descentがシングルトン中間ブロックで失速する——ラダーが(0,1)×kのk-シフト前置を必要とする正確な理由。**426アフィン族と833ワンオフの両方がこの一つの対象から生じる**: アフィン族=descentの途中打ち切り、二次ワンオフ=descentの完全崩壊点。

## 2. 証明方法（記号証明の構成）

- **Poly3機械**: (h,k,u)を変数とし係数Fractionの多項式で途中状態の全ブロック端点を表現。merge/非merge判定はgap多項式の符号、empty/非empty判定は幅多項式の符号で表され、**各ステップの定義域上で(h,k,u)一様**であることを多項式恒等式（gap≠0側は0でないことのコーナー確認）+定義域コーナーでの符号チェックでassert。
- **6種lemma・14インスタンス**: L0 ((0,0) base: W→{−1}∪[1,m−2]∪[m,4m])・L1g/L1f ((0,1) step: h≥2はt=0..k−1・h=1はt=k−1で中間ブロック崩壊)・L2 ((1,1) bridge: E_k→D_0（h≥3）/→終状態（h=2）・{0}の{−1}へのマージはk=0とk≥1で別インスタンス)・L3/L4 ((j,j) step/final: D_s→D_{s+1}（s=0..h−4）・D_{h−3}→L_k)。k=0とk≥1はmerge判定がk依存する箇所で分割し、各インスタンスは内部一様。帰納的にステッチ。
- **テレスコープ**: 累積incの(h,k)多項式恒等式をh≥3/h=2/h=1の3ケースでassert。
- **具象交差検証**: 出版byte-exact q20_extract.sym_applyで1908チェーン（k=0..12・全valid m∈[k+2,300]）の終点==L_k(m)・累積inc==代数値・単調性を全チェーンでassert。スポット: m=411, 500, 1000, 1001。Theorem T側は5058チェーン（t=0..17）+B415==T_10ブリッジ（[23,110]全m）。
- **canon整合（Part C）**: k=0,1では出版canon_ofの正準親チェーンがC_kと一致することをドメイン端点6 m値でassert。k=2,3,4は9/9一致（**観測**・BFS親木もラダーチェーンを実現する傍証）。

## 3. エピステミック状態

- **Theorem R (a)(b)・Theorem T・Corollary R1: proved**（記号多項式検証・帰納ステッチ・テレスコープ恒等式。具象交差検証は大有限box+出版byte-exact機械）。
- Part C k≥2のcanon一致・Part E B415 canon長: **computed observation**。
- K2297のm≥111定理・K2288は影響を受けない。むしろK2297の存在区間主張が全体でprovedに強化された。
- 11×11空盤はUNKNOWNのまま・verdicts不消費・n11レーン不接触・generated領域不接触・check.py/build.py未実行（repo checkoutなし・fast-lane慣例・開示）・パソコン到達不可（scheduled task実行）。

## 4. 残課題・次の接続

1. T_tとL_kの**合流構造の完全記述**: descentチェーン(0,0),(1,1)×∞はt→∞でL_0に収束するか（奇数mの失速シングルトンの正体）・T_t(m)とL_0(m)の間の中間状態の在庫。
2. K2297残課題②（ラダー外m²/2級二次族の完全分類）への接続: Theorem Rの証明技法（Poly3記号機械）は任意の明示的族に適用可能。off-ladder例inc=m²/2+3mの到達可能性を同様に全称証明できるか。
3. K2297残課題④: μスペクトルへの二次値列 m²/2+(k+1)m+k(k+2)/2 (k=0..9) とアフィン値列 2(t+1)m−2t(t+1) (t=0..17) の挿入（K2286 §6 block-sporadicモデル）。
4. K2297残課題⑤: cap 24mのU2類似構造——Corollary R1のc=24表がL_k側を提供。T族のc=24領域とU2の関係。
