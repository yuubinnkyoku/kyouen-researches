---
id: K1956
title: "E2 668点census完全same-w衝突センサス（必要性方向）: 衝突28グループ（14 |w|×±鏡映）はすべてquartet原因 — 14 neg-neg = K1953の7 Q=72対×両w符号（Q=72・3|d₁d₂・w=±d₁d₂/3・|r|=dᵢnⱼ・span等値が全例厳密一致）、14 pos-pos = 同7対のΦ像衝突（w=±n₁n₂）+プルバック対 {pos(257,34),pos(301729,60817)}（前像対Q=72・w=±8953896）、neg-pos衝突は0（K1948 same-field 14ペアはwを共有しない）、同一(d1,d2)の5点円108組すべてが異分岐quartet円（Q=72）でsame-branch/非quartet 5点円はcensusに存在せず、Pell(10)族k=5のpos像はbox内かつcensus実在（正しい値(w,r)=(12484830,−39480499)・8行。旧記載(12498330,−39480499)はキット定数の桁誤りで分岐方程式を満たさず、master阻害は存在しない。族のcensus実現はpos側ちょうどk=0..5・neg側k=0..4。K1973正誤）、61 pos分岐すべてが有理neg前像を持つ（pos census=neg中心世界のΦ像）、quartet構成員220/668線 — K1953 Thm A（十分性）と合わせbox内でsame-w衝突⟺quartetが両方向で確定"
kind: proposition
status: computed
topics: [circle-4, census, branch-structure, quartet, monomial-map, phi-pair, pell-equation, collision, five-point-circle, pullback]
aliases: [collision census, necessity direction, quartet iff collision, five-point circle census, pos preimage surjectivity]
relations:
- type: extends
  target: K1953
  note: 次課題(1)「同一w衝突の全点レベル完全センサス」を閉じる。K1953のmin行衝突6組の必要性方向有限検証を668点全点に拡張し、28/28衝突がquartet原因と確定。Thm Aの構成点（neg側Pᵢ・pos側Rᵢ）のcensus所属を全例で照合
- type: verifies
  target: K1953
  note: 7 Q=72対の再走査（1176ペア）で集合一致、各対のquartet構成点がcensus行として実現することを|w|・|r|・分岐所属つきで全照合
- type: related
  target: K1948
  note: same-field 14ペア（Φ像比例照合）を再確認し、それらが同じwを共有しない（neg-pos衝突0）ことを全点レベルで検証
- type: related
  target: K1947
  note: censusログ668点（sha256 ef6249ba）と110分岐表（sha256 e9935149）を検証データに使用。S1で668行の全構造検証（span・T9・Dfun・除外・分類・一意分岐マッチ・#pts・min行・t/τ・h₁h₂）を実施
- type: related
  target: K1955
  note: twin対合のcensus閉包（332対+4不動点）がsame-wグループ解析の「単独w=0」を説明
- type: related
  target: K1954
  note: 衝突quartetの型構造（OO×EO中心対）はK1954のパリティ解析と整合。族k=5のneg側box外（w=−3d=−118441497）で族quartetのneg側census足跡はk≤4に制限（pos側はk≤5。旧記載の「pos側master阻害によるk≤4制限」はK1973正誤で撤回）
artifacts:
- path: research/experiments/e2-collision-census-20261209/scripts/e2_collision_census.js
  role: verifier
  note: S0-S6+S5b（provenance・668行全検証・Φ構造・same-wグループ・衝突ペア解析・quartet実例列挙・5点円センサス・twin対合）。TOTAL_BAD=0・2回実行byte-identical・決定論的。ただし539行目のハードコード定数に桁誤りあり（n2=12498330、正しくは12484830。K1973正誤。S4のfamily quartet k=5セクションのみが影響を受け、他セクションは不影響）
- path: research/experiments/e2-collision-census-20261209/scripts/e2_w_census_span16m.log
  role: input
  note: K1947 census正本と内容同一（668行）だがbytesは末尾改行1バイトのみ異なる（20145 bytes・sha256 88071f036357d80ae88f8b196a890905b74d142a1ebe3e7ef4cf0290791eaa38。正本は20146 bytes・ef6249ba1dbf8349ff06eaa9295cb0baab75e5ad1a9d6173df26c00702f84b57。K1973正誤）
- path: research/experiments/e2-collision-census-20261209/scripts/branches_110.txt
  role: input
  note: K1947の110分岐表repo正本と同一bytes（sha256 e9935149）
- path: research/experiments/e2-collision-census-20261209/output/e2_collision_census_run1.log
  role: log
- path: research/experiments/e2-collision-census-20261209/output/e2_collision_census_run2.log
  role: log
- path: research/experiments/e2-collision-census-20261209/README.md
  role: derivation-record
---

# E2 668点census完全same-w衝突センサス（K1956）

## 正誤（2026-12-09、K1973）

**主張4は撤回・修正された。** 真のPell(10) k=5 pos像は (w,r)=(12484830,−39480499)。旧記載の12498330はキット e2_collision_census.js 539行目のハードコード定数の桁誤りで、39480499²−10·12498330² = −3,372,726,599,999 ≠ 1（分岐方程式を満たさない）。正しいk=5 pos像の円はcensusに8行実在（R1・鏡映・rフリップ・フリップ鏡映、span 39,480,499と141,385,148）。**master阻害は存在しない**（K1974系1: pos(2,1)はP−Q=1ゆえPell(10)全解が無条件master-valid。census不在は常にgrid除外で、k=6以降）。族のcensus実現は**pos側k=0..5・neg側k=0..4**。実行ログ746-753行のfamily quartet k=5セクションが誤った観察を含む（R2のrも誤り: 正しくは−112,363,470）。主張4以外の本項目の結果（衝突28/28・5点円108/108・220/668・前像全射61/61）はすべて不影響。詳細はK1973・検証キット e2-master-validity-criterion-20261209（9211アサーション ALL PASS）。下位の主張4本文は記録のため元の文言を残す。

## 命題（668点box内の有限全数検証）

対象はK1947の668点census（W=33,073,696・R=44,000,000・span≤16,536,848完全+box内span超過点、行=(d1,d2,r,span)、w=d1−d2、各行は4点共円 (0,0),(1,d1),(2,d2),(3,r)）。

1. **衝突の完全列挙**: distinct w値は251（すべて複数行、単独w=0）。うち同一分岐グループ223、**複数分岐衝突グループ28 = 14 |w|値 × ±鏡映**。
2. **全衝突がquartet原因**:
   - 14 neg-negペア = K1953の7 Q=72対（{neg(1,1),neg(5,4)}, {neg(5,4),neg(25,13)}, {neg(5,4),neg(949,493)}, {neg(5,4),neg(36037,18721)}, {neg(5,4),neg(1368457,710905)}, {neg(53,41),neg(33973,17876)}, {neg(65,41),neg(46804,28013)}）× 両w符号。Q=72・3|d₁d₂・w=±d₁d₂/3・|r|パターン dᵢnⱼ・span等値（マルチセット）が全例で厳密一致。
   - 14 pos-posペア = 上記7対のΦ像衝突（w=±n₁n₂、|r|=n₁d₂/d₁n₂）+ プルバック対 {pos(257,34),pos(301729,60817)}（w=±8953896）。すべて前像対（Φ⁻¹簡約中心）のQ=72。
   - **neg-pos衝突0**。same-field 14ペア（K1948）は同じwを共有しない。
3. **5点円センサス**: 同一(d1,d2)グループ（同一円のx=3両根）108組すべてが**異分岐quartet円**（2分岐のQ=72）。同一分岐5点円・非quartet 5点円はcensusに存在しない。5点円のx=3両点はquartetペアの2分岐に一方primary・他方r-flip/twinとして分布する。
4. **【撤回（K1973正誤）: 以下は誤り】** 族k=5のpos像はin-boxだがcensus不在: R₁=(n₁n₂,−n₁d₂)=(12498330,−39480499) はpos(2,1)の分岐方程式 r²=10w²+1（Pell(10) k=5解）を満たしbox内だがcensusに存在しない（この(w,r)を実現する整数4点円が存在しない=master阻害）。**Pell(10)族のcensus実現はpos側ちょうどk=0..4**（(0,±1),(6,±19),(228,±721),(8658,±27379),(328776,±1039681)はすべてcensus点）。k=6（w=474094764）はbox外。族quartetのcensus足跡は有限かつ完備: k≤4。
   - **修正後**: 真のk=5 pos像 (12484830,−39480499) の8行はcensus実在。pos側実現はk=0..5、neg側（w=3d）はk=0..4（k=5は3d=118,441,497>W）。master阻害はpos(2,1)では原理的に発生しない（K1974）。
5. **pos分岐の前像全射**: 61 pos分岐すべてが有理neg前像（Φ⁻¹）を持つ。censusのpos側はneg中心世界のΦ像として完全に記述される（14がcensus neg分岐とのsame-field、47の前像はcensus外中心）。
6. **quartet構成員**: 668線中220線がquartet構成点（7対+プルバックのneg側・pos側全構成点。退化対は12線、非退化6対は各32線、プルバック16線）。

## 結論の位置づけ

- K1953 Thm A（十分性: Q=72⟹同一w衝突構造）と本項目（必要性: box内の全衝突がquartet原因）により、**box内で「same-w衝突 ⟺ quartet」が両方向で確定**。
- ただし本項目は668点boxでの有限計算（computed）であり、box外での「衝突⟹quartet」は未確定のまま（一般の全称命題ではない）。
- 5点円構造（108/108）も同様にbox内有限検証。

## 次の課題

- box外の衝突（例: 族k=5のneg側 w=−118441497、span 128,900,318）に対する同種の必要性検証は、census拡張（W・Rの拡大）か理論的な全称証明が必要。K1953 Thm Aの部分的逆（「同一w衝突⟹Q=72」の代数的証明）が残る。
- ~~k=5 pos像のmaster阻害の一般則化（どのPell(10)点がmaster-validになるかの判定条件）は未解決。~~【解決（K1974）: master阻害は存在しなかった。判定は統一線形条件 (P−Q)|(r+3w) [pos] / (p+q)|(r+3w) [neg] に常に帰着し、pos(2,1)はP−Q=1ゆえPell(10)全解が無条件に有効】
