# e2-collision-census-20261209 — 668点census完全same-w衝突センサス（必要性方向の全数検証）

s11 lane・2026-12-09。K1953の次課題(1)「同一w衝突の全点レベル完全センサス」。K1953 Thm A（十分性: Q=72⟹衝突構造）に対し、668点census全体で必要性方向（衝突⟹quartet?）を検証する。

## 入力

- scripts/e2_w_census_span16m.log — K1947 census正本（668点、W=33,073,696・R=44,000,000・span≤16,536,848完全、sha256 ef6249ba1dbf8349ff06eaa9295cb0baab75e5ad1a9d6173df26c00702f84b57）。行形式 `(d1,d2,r,span)`、w=d1−d2、span=max(0,d1,d2,r)−min(0,d1,d2,r)。各行は4点共円 (0,0),(1,d1),(2,d2),(3,r)（Dfun(d1,d2,r)=0）。除外行: d1=d2∧r=0、d2=2d1∧r=3d1。
- scripts/branches_110.txt — K1947の110分岐表（49 neg + 61 pos、sha256 e9935149…）。

## 手法（scripts/e2_collision_census.js）

- S0: provenance（censusログ・分岐表のsha256 pin照合）。
- S1: 668行の全検証。span再計算、T9 box、Dfun=0、除外行、M:N分類（disc=(r²−9w²)(r²−w²+8)の平方性・|M|≥|N|正規化）と110分岐方程式での一意マッチ、分岐ごとの#pts一致、110 min行の存在とspan一致、t=r+w−2d1=r−w−2d2・t=±τ(r+3w)・h₁,h₂整数性・d₁再構成。
- S1b: Φ構造。49 neg分岐のΦ像三つ組と61 pos分岐の比例照合（same-fieldペア）、61 pos分岐すべてのΦ⁻¹有理前像（s²/t²=9(A−B)/(A−9B)、平方判定→簡約(n,d)）。
- S2: wバケット化。同一分岐グループ（r-flip/twin）と複数分岐衝突グループの完全列挙。
- S3: 衝突グループ全解析。neg-neg（Q計算・quartet判定・3|d₁d₂・w=±d₁d₂/3・|r|パターン dᵢnⱼ・span等値性・primary h₁共有）、pos-pos（前像対のQ・w=±n₁n₂・|r|パターン）、neg-pos（same-field・quartet-Φ像）。
- S4: quartet実例列挙。49 neg分岐1176ペアのQ=72走査（K1953の7対と集合一致を照合）、各対の構成点（neg側 w=±d₁d₂/3・pos側 w'=±n₁n₂、Φ像分岐への所属）のcensus所属照合、プルバック対（非census中心 neg(548,325)×neg(221425,141121)）、族k=5（k=6はbox外として記録）。
- S5: 同一(d1,d2)グループ（同一円のx=3両根=5点円）の完全列挙・分類（same-branch twin / 異分岐quartet / その他）。
- S5b: twin対合 T(d1,d2,r)=(r−d2, r−w−d2, r)。Dfun∘T=Dfun の多項式恒等式をZ[d2,w,r]上で係数完全展開により機械証明、不動点=t=0、census T閉包の全数検証。
- S6: 集計・TOTAL_BAD。決定論的（タイムスタンプなし・BigIntのみ）。2回実行byte-identical。

## 結果（TOTAL_BAD=0・全検査パス）

1. **衝突28グループ = 14 |w|値 × ±鏡映。全28分岐ペアがquartet原因**:
   - 14 neg-neg = K1953の7 Q=72対（{neg(1,1),neg(5,4)}, {neg(5,4),neg(25,13)}, {neg(5,4),neg(949,493)}, {neg(5,4),neg(36037,18721)}, {neg(5,4),neg(1368457,710905)}, {neg(53,41),neg(33973,17876)}, {neg(65,41),neg(46804,28013)}）× 両w符号。Q=72・3|d₁d₂・w=±d₁d₂/3・|r|=dᵢnⱼ・span等値（マルチセット単位）が全例で厳密一致。
   - 14 pos-pos = 上記7対のΦ像衝突（w=±n₁n₂）+ プルバック対 {pos(257,34),pos(301729,60817)}（w=±8953896）。すべて前像対のQ=72。
   - **neg-pos衝突は0**。same-field 14ペア（K1948）は同じwを共有しない。
2. **5点円センサス**: 同一(d1,d2)グループ108組すべてが**異分岐quartet円**（Q=72）。同一分岐5点円・非quartet 5点円はcensusに存在しない。5点円のx=3両点は常にquartetペアの2分岐に属し、一方がprimary・他方がr-flip（またはtwin）にあたる。
3. **twin対合補題（証明済み）**: Dfun(T(P))=Dfun(P) がZ[d2,w,r]で係数完全一致（9モノミアル）。Tは対合、不動点はちょうど t=r−w−2d2=0 の線（censusではneg(1,1)の4線）。除外行はTで保存（twin除外⟹元除外）。よってcensusはT閉包: 668線 = 332 twin対 + 4不動点。これが「251 w値すべてが複数線を持つ（単独w=0）」という観測を説明する。
4. **族k=5のpos像はin-boxだがcensus不在**: R₁=(n₁n₂,−n₁d₂)=(12498330,−39480499) はpos(2,1)の分岐方程式 r²=10w²+1（Pell(10) k=5解 (n₅,d₅)）を満たしbox内だが、censusに存在しない。すなわちこの(w,r)を実現する整数4点円は存在しない（master阻害）。**Pell(10)族のcensus実現はpos側でちょうどk=0..4**（(0,±1),(6,±19),(228,±721),(8658,±27379),(328776,±1039681)はすべてcensus点）。k=6（w=474094764）はbox外。族quartetのcensus足跡は有限かつ完備: k≤4。
5. **pos分岐の前像全射**: 61 pos分岐すべてが有理neg前像を持つ。censusのpos側はneg中心世界のΦ像として完全に記述される（うち14がcensus neg分岐とのsame-field、残り47の前像はcensus外中心）。
6. **quartet構成員**: 668線中220線がquartet構成点（neg側・pos側含む。7対+プルバックの全構成点）。

## 主張の位置づけ

- 1, 2, 4, 5, 6は668点box（W=33,073,696・R=44,000,000・span≤16,536,848完全 + box内span超過点）での有限全数検証（computed）。box外への外挿はしない。
- 3は多項式恒等式の機械証明（proved・K1955として昇格）。
- K1953 Thm A（十分性）と合わせ、**box内で「same-w衝突 ⟺ quartet」が両方向で確定**した。

## ファイル

- scripts/e2_collision_census.js — 検証器（S0-S6・S5b多項式エンジン込み・決定論的）
- scripts/branches_110.txt / scripts/e2_w_census_span16m.log — 入力（repo正本と同一bytes）
- output/e2_collision_census_run1.log / _run2.log — 2回実行（byte-identical）
