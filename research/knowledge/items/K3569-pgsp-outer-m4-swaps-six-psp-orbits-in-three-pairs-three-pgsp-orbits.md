---
id: K3569
title: "GSp(4,7)外側similitude M4（multiplier3非平方、det2、projective order14、M4²∈PSp order7）はK3566六PSp軌道を三対に互換：g(O1)=O2, g(O2)=O1; g(O3)=O5, g(O5)=O3; g(O4)=O6, g(O6)=O4。各gOiは五PSp transvections完全BFS閉包で既知partnerと同一size・target flags row-identical。よってknown unionは **三つのPGSp軌道** O1∪O2 size17,287,200(stab16)、O3∪O5 size17,287,200(stab16)、O4∪O6 size69,148,800(stab4)、合計103,723,200でouter-twist不変。外側像に新PSp軌道なし（六軌道外は未分類）。Large O4/O6のPSp stabilizerはexplicit stabilizer wordsで **V4=C2×C2** と確定（order16四軌道の抽象型は未確定）"
kind: computation
status: computed
topics: [geometry, verification, search-methods]
aliases:
- PGSp outer M4 swaps six PSp orbits three transpositions
- known 2covers three PGSp orbits sizes17.2872M 17.2872M 69.1488M
- outer twist invariant six-orbit union
relations:
- type: extends
  target: K3566
  note: "K3566 six PSp orbits O1–O6 sizes/stabs/membership.本項はexplicit outer M4 actionを全6軌道へ閉包確認し三PGSp軌道pairingへ統合"
- type: related
  target: K3290
  note: "Explicit outer M4=[[4,0,6,1],[4,4,0,0],[4,4,6,1],[5,1,6,0]] tracked K3290 outer overlap4 witness, M4^T J M4=3J nonsquare, g(Y0)=O2 outer partner consistent K3290 outer_GSp/16. Extends from Y0 pair to all six known orbits"
- type: related
  target: K3518
  note: "PGSp/outer coset picture; Y0 PSp stabilizer order16 and outer partner O2. Here all three PSp pairs outer-swapped; no PSp orbit outer-stable"
- type: related
  target: K3550
  note: "Large orbit O4 seeded K3550 A1 maps by outer g to O6; O6 maps back O4. Large orbits form one PGSp orbit69,148,800 with PGSp/PSp stabilizer order4"
artifacts:
- path: research/experiments/w37-outer-pgsp-round37-20261227/out/outer_apply.json
  role: certificate
  note: "Explicit M4 matrix,det2, c=3 nonsquare,outer coset,g² multiplier2∈PSp,g proj order14,g² proj order7,line perm SHA b63e5b3f…, tracked Y0 validation, six seed images hex/u64,overlaps,loads2"
- path: research/experiments/w37-outer-pgsp-round37-20261227/README.md
  role: source
  note: "Final summary outer mapping three PGSp orbits, stabilizer orders+V4 certificates, artifacts/reproduction"
- path: research/experiments/w37-outer-pgsp-round37-20261227/REPORT.md
  role: source
  note: "Detailed outer M4 verification, six full PSp closures/hist/target flags, PGSp census, V4 meet-in-middle words, order16 type unresolved, limits"
- path: research/experiments/w37-outer-pgsp-round37-20261227/out/results.json
  role: certificate
  note: "Machine summary outer mapping/closure counts/raw SHA/hist equality/stabilizer orders and V4 status"
- path: research/experiments/w37-outer-pgsp-round37-20261227/out/stabilizer_verify.txt
  role: certificate
  note: "Independent recheck O4 two distinct order2 words length18,19 product nonidentity order2 generates order4=|Stab|→V4; O6 words lengths6,19 similarly→V4"
- path: research/experiments/w37-outer-pgsp-round37-20261227/out/stab_words_O4_K3550A1_d9.json
  role: certificate
  note: "Exact PSp word certificates for two independent involutions stabilizing K3550A1 seed,O4 stabilizer V4"
- path: research/experiments/w37-outer-pgsp-round37-20261227/out/stab_words_O6_lit12_d9.json
  role: certificate
  note: "Exact PSp word certificates for two independent involutions stabilizing literal row12 seed,O6 stabilizer V4"
- path: research/experiments/w37-outer-pgsp-round37-20261227/src/stab_words.py
  role: verifier
  note: "Meet-in-middle exact word search radius9 and stabilizer verification"
- path: research/experiments/w37-outer-pgsp-round37-20261227/out/gO1_Y0.hex
  role: data
  note: "g(Y0) valid100-line2cover hex; belongsO2"
- path: research/experiments/w37-outer-pgsp-round37-20261227/out/gO2_lit1.hex
  role: data
  note: "g(literal1) valid cover belongsO1"
- path: research/experiments/w37-outer-pgsp-round37-20261227/out/gO3_lit7.hex
  role: data
  note: "g(literal7) valid cover belongsO5"
- path: research/experiments/w37-outer-pgsp-round37-20261227/out/gO4_K3550A1.hex
  role: data
  note: "g(K3550 A1) valid cover belongsO6"
- path: research/experiments/w37-outer-pgsp-round37-20261227/out/gO5_lit34.hex
  role: data
  note: "g(literal34 H_B) valid cover belongsO3"
- path: research/experiments/w37-outer-pgsp-round37-20261227/out/gO6_lit12.hex
  role: data
  note: "g(literal12 H_A) valid cover belongsO4"
- path: research/experiments/w37-outer-pgsp-round37-20261227/out/scan_gO1.json
  role: certificate
  note: "g(O1) PSp closure size8,643,600 complete, membership target flags row-identical O2 found7424"
- path: research/experiments/w37-outer-pgsp-round37-20261227/out/scan_gO2.json
  role: certificate
  note: "g(O2) closure size8,643,600 complete flags identical O1 found7298"
- path: research/experiments/w37-outer-pgsp-round37-20261227/out/scan_gO3.json
  role: certificate
  note: "g(O3) closure size8,643,600 complete flags identical O5 found7345"
- path: research/experiments/w37-outer-pgsp-round37-20261227/out/scan_gO4.json
  role: certificate
  note: "g(O4) closure size34,574,400 complete flags identical O6 found9915"
- path: research/experiments/w37-outer-pgsp-round37-20261227/out/scan_gO5.json
  role: certificate
  note: "g(O5) closure size8,643,600 complete flags identical O3 found7332"
- path: research/experiments/w37-outer-pgsp-round37-20261227/out/log_gO1.txt
  role: log
  note: "gO1 BFS END complete count8643600 targets found7424"
- path: research/experiments/w37-outer-pgsp-round37-20261227/out/log_gO4.txt
  role: log
  note: "gO4 BFS END complete count34574400 targets found9915"
- path: research/experiments/w37-outer-pgsp-round37-20261227/out/log_gO6.txt
  role: log
  note: "gO6 BFS END complete count34574400 targets found9877=O4"
scope: "Explicit tracked outer PGSp element M4 applied to six seeds; each image closed completely under five PSp generators and matched by orbit size,target membership flags,overlap profiles. Establishes known six-orbit union is PGSp-invariant and splits into three PGSp orbits. Does NOT classify PGSp/PSp orbits outside known union; seventh orbit/asymmetric/E0 outside six remain open. O4/O6 PSp stabilizers exactly V4=C2xC2 by explicit words; four order16 small-orbit stabilizer abstract types not determined. Computational exact finite permutations/BFS/words, no Lean."
evidence: |
  **(1) Explicit outer similitude**
  Tracked K3290 `w37-frame-pgl-orbit-20261225` outer overlap4 witness：
  ```
    M4 = [[4,0,6,1],
          [4,4,0,0],
          [4,4,6,1],
          [5,1,6,0]]
    det M4 = 2
    M4^T J M4 = 3 J, c=3 nonsquare mod7 ⇒ outer coset GSp(4,7)\PSp
    g projective order14, matrix order84（tracked K3290 witness）
    g² symplectic multiplier2 square ⇒ g²∈PSp, g² projective order7
    line permutation SHA256 b63e5b3f66062877aa239d2dbf9b58d87257ed677b78e99fcb21d587f206a40a
  ```
  Tracked Y0 mask再構成一致・g(Y0) hex
  `c1042186008289c0808c2085089280a2204434110428840c8a05012182806111282206414121203808c0182a4211230a1214`
  はvalid100-line loads2、Y0 overlap4（O2 min4と一致）。六seed画像全loads2 hexは
  `out/gO*.hex`。

  **(2) Outer images under full PSp closure — three transpositions**
  各g(Oi)を五PSp transvectionsでBFS完全閉包（queue empty,complete1）、
  size・K3566 tracked per-orbit target membership flagsとrow-by-row一致・
  Y0 overlap histで同定。
  ```
    seed orbit   g(image) PSp orbit  gO size      target rows found  matched known membership
    O1 Y0        O2                   8,643,600    7424              O2 exact
    O2 literal1  O1                   8,643,600    7298              O1 exact
    O3 literal7  O5                   8,643,600    7345              O5 exact
    O4 K3550A1   O6                  34,574,400    9915              O6 exact
    O5 lit34     O3                   8,643,600    7332              O3 exact
    O6 lit12     O4                  34,574,400    9877              O4 exact
  ```
  BFS walls gO1 13.631s/gO2 33.830/gO3 34.487/gO5 32.687/gO4 146.462/
  gO6 192.665秒（共有CPU負荷で変動）、各complete1 aborted0/pool checks bad0。
  g²∈PSpかつPSpは各Oiを保存するので、gのPSp軌道集合上の作用はinvolution。
  六像全てが既知partner(O1↔O2,O3↔O5,O4↔O6)で固定点なし。
  ⇒ **gは六軌道を三つの転換対に置換、六軌道以外の新PSp軌道を生じない。**
  O4/O6大軌道も互換、O4/O6は同一PGSp orbit。

  **(3) Known union = three PGSp orbits**
  PGSp(4,7)射影位数276,595,200、PSp index2。
  ```
    PGSp orbit     PSp components  size          PGSp stabilizer order  PSp stab
    G12            O1∪O2           17,287,200    16                     16
    G35            O3∪O5           17,287,200    16                     16
    G46            O4∪O6           69,148,800     4                      4
    合計                           103,723,200
  ```
  各pairはsize互換・disjoint。Outer gはpair内をswapしPGSp orbit自体を保存
  （orbit-stabilizerより|Stab_PGSp|は各PSp stabilizerと同order16,16,4）。
  Known tested union103,723,200はちょうど三PGSp軌道のunionで、explicit outer
  twistの下で閉じている。K3290がY0について見たPGSp orbit17,287,200=O1∪O2を
  他四軌道へ拡張し、O3/O5 pair・O4/O6 large pairを確定。
  
  **(4) 意味・限界**
  Known universeはPSpで6軌道、PGSpで3軌道。Outer twistは既知六軌道を
  置換するだけで、そこから新PSp軌道/E0は出ない。K3566で全六軌道actual-Y0
  走査zero0だったので、PGSp known three orbitsにもY0-disjoint E0なし。
  ただしPGSpの全2cover軌道を分類したわけでなく、known union外の第七PSp軌道
  や更なるPGSp軌道、asymmetric/trivial-stabilizer cover、E0非存在は未解決。
  **Large O4/O6のstabilizer型V4確定**：outer workerがexplicit exact PSp
  stabilizer wordsをradius9 meet-in-middleで取得。
  - O4(K3550A1 seed): distinct nontrivial involutions h0 length18
    `[2,4,4,3,3,1,4,2,3,3,4,4,1,3,3,3,1,1]`、h1 length19
    `[0,0,0,0,1,1,4,2,2,3,3,4,4,4,1,1,3,0,2]`、both permutation order2
    かつseed固定。積h0h1はnonidentity order2でh0,h1とdistinct、
    生成部分群order4=|Stab|=|PSp|/orbit4 ⇒ **Stab_PSp(O4)≅V4=C2×C2**。
  - O6(lit12 seed): h0 length6 `[1,3,0,2,1,0]`、h1 length19
    `[0,0,0,0,1,3,4,4,2,3,4,4,3,3,4,1,3,2,2]`、同様に2独立involutions
    product nonidentity order2→**Stab_PSp(O6)≅V4**。
  - `out/stabilizer_verify.txt`で独立再確認。Large known orbitsは
    asymmetric/trivial stabilizerでなくV4型非自明対称性を持つ。
  - Small O1/O2/O3/O5 stabilizer order16の抽象型は未確定。
  Tracked `w37-outer-pgsp-round37-20261227`compact outer apply/hex/scan/BFS logs。
---

## 要約

K3290のexplicit outer similitude M4（multiplier3非平方、det2、g order14、g²∈PSp
order7）をK3566の六PSp軌道全seedへ適用し、各outer像を五transvectionsで完全BFS
閉包して既知軌道と同定しました。結果は三つの互換対：
**O1(Y0)↔O2、O3↔O5、O4(K3550A1)↔O6**。各g(Oi)閉包はpartnerと同size
（小8,643,600・大34,574,400）・target membership flags完全一致・loads2。
固定軌道なし。よってknown union103,723,200はouter-twist不変で、PGSp軌道は
**G12=O1∪O2 size17,287,200(stab16)、G35=O3∪O5 size17,287,200(stab16)、
G46=O4∪O6 size69,148,800(stab4)**の三つ。Outer twistから新PSp軌道/E0は
生じません。Large O4/O6のPSp stabilizerはexplicit stabilizer wordsで **V4=C2×C2** と確定（order16小軌道の抽象型は未確定）。Known union外の第七軌道・asymmetric・E0非存在は未解決です。
