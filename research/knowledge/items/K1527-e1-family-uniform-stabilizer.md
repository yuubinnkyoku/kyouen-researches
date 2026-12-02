---
id: K1527
title: "e1-族の一様安定化群補題: Stab_ord(e1, e1+w+tp0) = {l_M : Mw=w}（tに依らない・全標数）。P5=P6nc同一部分群U⁻の幾何的理由（e1がκを殺しp0はG0-固定で不可視、残余L作用はX-射影wのみを見る）とP6collのw=0退化を一つの式に統一。N_G0(U⁻)={l_[a,0,c,a⁻¹]κ(c0,0,x3)}（位数q³(q−1)）、K'={κ(c0,0,x3)}はU⁻を各成分ごとに中心化、C_G0(U⁻)=⟨l_{−I}⟩·U⁻·K'、P(e2,t)は順序対軌道として全部互いに相異（無秩序では{t,−t}）。系としてS_P3=U⁻×K'（P3可換性の構造的理由）とStab(e2)=N_G0(U⁻)（K1511位数と整合）"
kind: theorem
status: proved
topics: [geometry, group-theory, verification]
aliases: [w54, e1-family-stabilizer, p5-p6nc-same-subgroup-reason]
relations:
  - {type: extends, target: K1525, note: "K1525の残候補(b)「P6nc/P5で同一部分群U⁻になる理由の幾何的説明」を解決。K1525表のP5/P6nc/P6collの3行を一つの式Stab_ord P(w,t)={l_M: Mw=w}に統一し、P5はt=0・P6ncはt≠0のP(e2,t)として同一の安定化群を持つことを機構で説明。"}
  - {type: extends, target: K1522, note: "系D: P(e2,t)（t∈F_q）は順序対軌道として相異るのに安定化群は同一U⁻（正規化群N_G0(U⁻)の完全決定による）。無秩序化はK1522のswap族表（P5常時・P6nc標数2のみ）と完全整合。"}
  - {type: extends, target: K1521, note: "無秩序軌道の合流{s: P(e2,t)~unord P(e2,s)}={t,−t}はK1507のt-classと整合。|Stab_unord|（t=0→2q、t≠0→q奇/2q偶）をq≤7でG0全要素列挙により独立再確認。"}
  - {type: extends, target: K1516, note: "基本式の成分比較をe1-族に特化。補題1（κ-kill）: g(e1)~e1 ⟹ g=l_M。N_G0(U⁻)={l_[a,0,c,a⁻¹]κ(c0,0,x3)}はK'={κ(c0,0,x3)}がU⁻を各成分ごとに中心化することでStab(e2)と一致。"}
  - {type: extends, target: K1511, note: "Stab(e1)=L（位数q(q²−1)）・Stab(e2)={l_[a,0,c,a⁻¹]κ(c0,0,x3)}（位数q³(q−1)）を機構つきで再導出し閉形式と一致。"}
  - {type: extended_by, target: K1528, note: "系Eで予言したe2-族の統一導出をmaster equationとして完全実現: Stab_ord(e2,v)が全v≁e2について5ケースA-Eの閉形式族に決定され、P1-P4はケースB/C/D/Aの特殊ケース、ペア(e2,p0)はS=N・軌道q(q+1)として新規決定。共役閉形式l_[1,0,s,1]kappa(c0,c2,x3)l_[1,0,s,1]^-1=kappa(c0-s*c2,c2,x3)もc2=0系としてK'可換性を再導出。"}
  - {type: extended_by, target: K1529, note: "系Dとの対照が閉じた: e1-族P(e2,t)はtごとに別順序対軌道（Stab(e1)=Lにトーラス自由度なし）に対し、e2-族ケースDのスライス(e2,e2+tp0)はトーラスl_[a,0,0,a⁻¹]のスカラーa⁻¹でtをatに再スケールでき単一順序対軌道に合流（同一安定化群・同一軌道）。定理Gのe1-族flipと合わせ、K1522 swap族表の両サイドが「第1点ごとのflip存在則」で統一。"}
artifacts:
  - {path: research/experiments/w54-e1-family-stabilizer-20261202/w54-PROOF.md, role: proof, note: "定理A・系B・定理C（正規化群）・系C'（中心化群）・系D（軌道分離）・系E/Fの全称証明（全標数・成分比較）"}
  - {path: research/experiments/w54-e1-family-stabilizer-20261202/w54.js, role: verifier, note: "独立実装。q∈{2,3,4,5,7,8,9,11,13,16,25,27}でT1..T9全ALL PASS（q=13はG0全列挙4,798,248要素でN_G0(U⁻)集合一致、q≤9でC_G0(U⁻)・点安定化群の全列挙集合一致、q≤7で無秩序軌道全数）"}
  - {path: research/experiments/w54-e1-family-stabilizer-20261202/w54b.js, role: verifier, note: "定理G（flip族）検証。q∈{2,3,4,5,7,8,9,11,13,16,25,27}でT10A..T10D全ALL PASS（q≤7はG0全要素列挙でflip元集合の完全一致、標数2はStab_unord=flip族∪向き保存安定化族と一致）"}
  - {path: research/experiments/w54-e1-family-stabilizer-20261
202/README.md, role: manifest, note: "主張表・再現方法・実行環境開示"}
  - {path: research/experiments/w54-e1-family-stabilizer-20261202/outputs/w54_q13.txt, role: output, note: "q=13（G0全列挙・|N|=26,364）ALL PASS・10.7s"}
---

# K1527: e1-族の一様安定化群補題と P5=P6nc 同一部分群の幾何的理由

## 定理（全称・全標数・証明済み）

設定は K1521/K1522/K1525 と同一（V = F_q⁴、p0 = e3、G0 = K⋊L、|G0| = q⁴(q²−1)、
X = ⟨e0,e2⟩）。**e1-族** P(w,t) := (e1, e1 + w + t p0)（w ∈ X、t ∈ F_q、(w,t) ≠ (0,0)）は
K1525 の代表ペアをすべて含む: P(e2,0) = P5、P(e2,t) (t≠0) = P6nc、P(0,t) (t≠0) = P6coll。

1. **補題1（κ-kill）**: g(e1) ~ e1 ⟹ g = l_M（κ 部分自明）。基本式の
   (−c2a+c0b, −c2c+c0d) = (−c2,c0)·M = 0 と det M = 1 から。
2. **定理A**: **Stab_ord P(w,t) = { l_M : M w = w } =: L_w。t に依らない。**
   - **P5=P6nc 同一部分群の幾何的理由**: 第1点 e1 が κ 部分を完全に殺し（補題1）、
     p0 は G0-全域固定なので第2点の p0-成分 t は残余作用に不可視、
     l は e1 を固定し X にのみ作用する。よって安定化群は第2点オフセットの X-射影 w のみで
     決まり、P5・P6nc の代表はともに w = e2 を共有するから L_{e2} = U⁻ = {l_[1,0,c,1]}。
   - P6coll は w = 0 の退化で L_0 = L ≅ SL(2,q)。K1525 表の3行が一つの式に統一。
3. **系B**: w ≠ 0 で |L_w| = q、L_w ≅ (F_q,+)（単冪根群、パラメータ族 M(α)M(β) = M(α+β)）。
   w = e2 のときちょうど U⁻。
4. **定理C**: **N_G0(U⁻) = { l_[a,0,c,a⁻¹] κ(c0,0,x3) }**（位数 q³(q−1)）。
   部分事実: **K' := {κ(c0,0,x3)} は U⁻ を各成分ごとに中心化**する
   （κ と l_λ の基底4ベクトルでの作用一致）。これは Stab(e2)（系E）と同一集合で、
   L-部分は N_{SL(2,q)}(U⁻) = B⁻。
   **C_G0(U⁻) = ⟨l_{−I}⟩ · U⁻ · K'**（位数 q³ 標数2 / 2q³ 奇標数）。
5. **系D（軌道分離）**: t ≠ s なら **P(e2,t) と P(e2,s) は異なる順序対 G0-軌道**
   （安定化群はすべて同一 U⁻）。正規化群の元の形を代入すると g(e1) ~ e1 が c0 = x3 = 0 を、
   第2点の射影固定が a = 1 ∧ s = t を強制する。すなわちペア族 P(e2,t) は t = 0 で
   key 境界（P5/P6nc）を跨いでアフィン直線を描くが、安定化群は不変・軌道は跨がない。
   無秩序化では {s : P(e2,t) ~_unord P(e2,s)} = {t,−t}（K1507 の t-class と整合）。
6. **系E**: Stab(e1) = L（位数 q(q²−1)）、
   Stab(e2) = { l_[a,0,c,a⁻¹] κ(c0,0,x3) }（位数 q³(q−1)）= N_G0(U⁻)。
   K1525 の P1–P4 の代表はすべて e2 を第1点に持つので、その安定化群は
   Stab(e2) 内の第2点追加固定部分群として一律に導出できる（K1511 の位数閉形式と整合）。
7. **系F**: **S_P3 = U⁻ × K'**（各成分ごとに可換な直積）。
   K1525 で観測された P3 の可換性 (F_q,+)³ の構造的理由は、
   L の単冪根群 U⁻ と κ の p0-シア部分 K' が互いに各成分ごとに可換だからである。
8. **定理G（flip 族の統一・全標数）**: P(e
2,t) → P(e2,−t) の向き反転写像を与える元は
   ちょうど **flip_1(t) = { l_[−1,0,c,−1] κ(−1,0,−t) : c ∈ F_q }**（位数 q）、
   P(0,t) → P(0,−t) はちょうど **{ l_M κ(0,0,−t) } = L·z_{−t}**（位数 q(q²−1)、z 中心）。
   t = 0 の前者は K1522 の P5 swap 族、標数2 では両者は setwise swap になって
   P6nc/P6coll の swap 族（K1522/K1526）を再生し、奇標数では異ペア間の向き反転写像として
   **K1507 の t-class {t,−t} 合流を明示元で構成的に実現**する。

## 現在の根拠

- 証明: w54-PROOF.md（成分比較による全称証明、全標数）。
- 機械検証: w54.js が q ∈ {2,3,4,5,7,8,9,11,13,16,25,27} で全 ALL PASS:
  (1) T1 補題1 の全数、(2) T2 定理A の両方向（全 w × 全 t × 全 M ∈ SL(2,q)）、
  (3) T3 系B の全数（パラメータ族の集合一致と積法則）、(4) T4 族の不変性、
  (5) T5 定理C: G0 全要素列挙（q=13 で 4,798,248 要素）で N_G0(U⁻) の集合一致、
  (6) T5B/C: K' の各成分中心化（全 q）と C_G0(U⁻) の全列挙集合一致（q ≤ 9）、
  (7) T6 系D の方向検査（期待族全要素 × 全 t≠s、q ≤ 5 は G0 全列挙 brute）、
  (8) T7 無秩序軌道 {t,−t} と |Stab_unord|（q ≤ 7、G0 全要素）、
  (9) T8 点安定化群の全列挙集合一致（q ≤ 9）と方向検査、(10) T9 系F の積法則全数。
- 機械検証（addendum）: w54b.js が定理G を検証: T10A flip 族の全要素検査と族サイズ
  （q と q(q²−1)）、T10B q ≤ 7 で G0 全要素列挙による flip 元集合の完全一致
  （標数2 では期待集合 = Stab_unord となり K1521 偶標数位数 2q・2q(q²−1) と一致）、
  T10C setwise swap ⟺ t = −t、T10D P5 swap（全標数）。全 q で ALL PASS。

## 限界・開示

- q = 25, 27 は T5（正規化群の全列挙集合一致）と T7 を計算量のため省略
  （定理C の証明自体は全称。T5B/T6/T8-方向の構成的検査は q = 25, 27 でも ALL PASS）。
- T2/T3 の w は q ≥ 11 で20サンプル（w = e2, 0 は常に含む）。
- l_{−I} を最初の期待集合から見落とし、C_G0 の |C| が q=3,5,7 でちょうど2倍になった
  ことで検出し解析的に補完した（検証器が仮説の誤りを捕捉した事例）。
- check.py/build.py は sandbox に repo 全体が無く未実行（K1489/K1504/K1505/K1506/K1525 と同じ慣例的開示）。
- 標準11×11空盤・19 roots・二石root {60,27}・第三手 {100,108}・全closure class は全時点UNKNOWN・verdict不消費・本項はk-chain測定なし（新規WIN/LOSS行なし）・WIN行裁定はchain owner待ち。
