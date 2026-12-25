# ra2-2030z-20261225: RAUT-E2MNK — パリティなし 3-grid の Aut 完全分類と E_2×E_m×E_n×E_p の Aut・R・A 交叉（K3282）

session: 2026-12-25 1930z fastlane 第6成果（K3282 として出版）

## 目的

K3281（THM-QAUT・THM-E2MN）の k=4 E_2 族への一般化。商符号として
現れるパリティなし 3-grid R_{m,n,p} = {a_x⊕b_y⊕d_z}
（E_m×E_n×E_p⊕⟨1⟩・dim m+n+p−2）の Aut を全パリティで完全分類し
（THM-RAUT）、その上に E_2×E_m×E_n×E_p の Aut・R・A 交叉を確定する
（THM-E2MNK・全奇ケース完結）。K3297 merged open 2 の k=4 E_2 族。

## 主張（すべて初等証明・紙証明は K3282 item 本文）

- **LEM-RMIN**（最小重量語・3 ≤ m ≤ n ≤ p・全称）: d(R) = mn で
  最小重量語は z-超平面指示語（m < n < p / m = n < p）・
  y∪z-超平面（m < n = p）・全 3m 超平面（m = n = p）。
  |G| = mnD + W(p−2D)（D = wt(d)・W = |a⊕b|）の場合分け。
  D=0 は pW ≥ pm（等号は W = m = 超平面）・D=1 は mn + W(p−2)
  （等号は W = 0）・2 ≤ D ≤ p/2 は ≥ 2mn・D > p/2 は
  mn(p−D) ≥ mn（等号は D = p−1 ∧ W = mn で超平面の補）・
  D = p は p(mn−W) ≥ pm（W ≤ mn−m・等号は超平面）。
- **THM-RAUT**（Aut(R_{m,n,p}) 完全分類・m,n,p ≥ 3・全パリティ）:
  **(Π サイズの S) ⋊ (サイズ類ごとの S_{多重度})**:
  - m < n < p: S_m×S_n×S_p
  - m = n < p: ((S_m×S_m)⋊C_2)×S_p
  - m < n = p: S_m×((S_n×S_n)⋊C_2)
  - m = n = p: (S_m×S_m×S_m)⋊S_3
  証明: LEM-RMIN で Aut は超平面族を保存 → π(x,y,z) =
  (ρ_z(x,y), τ(z)) → 面内制限符号 = Q_{m,n}（coset）なので
  ρ_z ∈ Aut(Q_{m,n}) → z-独立性は (a⊕b)∘ρ_z⁻¹ = F⊕c_z·1 で
  c_z = 0（Q が点を分離・K3281 THM-QAUT）→ ρ_z = ρ。
  等サイズ因子間の転置は語の因子交換で実際に Aut に入る。
- **COR-RAUT-PARITY**: 全奇では R = E-code⊕⟨1⟩ で
  Aut(E_m×E_n×E_p) ≤ Aut(R): K3235 の (Π S)⋊mult と同形で一致
  （E-code 側は K3235 既証・相互検証）。偶数因子を含む E-code
  3 因子の Aut は open のまま（K3235 open）。本項目は R 側を
  全パリティで確定した点が新規。
- **THM-E2MNK**（E_2×E_m×E_n×E_p・m,n,p ≥ 3・全称）:
  **Aut = C_2^{mnp}⋊Aut(Q'')**（Q'' = R_{m,n,p}（全奇）/
  E-code（偶数因子あり））。u_0 = u_1 の fiber flip 機構・
  R(p,q) ⟺ 同 fiber（m,n,p ≥ 3 で分離）。
  全奇のとき **R(Aut) ≠ ∅ ⟺ pairwise coprime**（商の full
  mnp-cycle: grid は single orbit ⟺ lcm = mnp・転置型は φ² が
  grid で軌道 ≤ 2·lcm ≤ 2mnp/3 < mnp）。このとき
  **#full = (m−1)!(n−1)!(p−1)!·2^{mnp−1} = |Aut|/(2mnp)・単一類・
  C(c) = ⟨c⟩**。sgn = (−1)^{Σε}（商の持ち上げは常に偶）で
  full は全て奇置換・**R(Aut∩A_{2mnp}) = ∅**（2mnp 偶・K3280
  THM-PRODA-R と整合）。偶数因子ありの商 Aut/fulls は K3235
  open に帰着（構造 C_2^{mnp}⋊Aut(E-code) のみ確定）。
- **REMARK-RM1K**（境界メモ・全称）: R_{2,2,...,2}（k 因子）=
  RM(1,k)（F_2^k 上のアフィン関数）: Aut = AGL(k,2)。
  k=3 は brute 確定（1,344 = |AGL(3,2)|・全偶 = A_8 内・
  K3280 COR-SQ-AGL の d=3 境界）。k ≥ 3 で AGL(k,2) ≤ A_{2^k}。

## 検証（verify_ra2.py・6 checks・ALL PASS・決定的・~1.2s）

1. **raut_brute**: (2,2,2): R = RM(1,3)（重量 {0,4,8}・
   weight-4 語 14 個）で brute |Aut| = 1,344 = |AGL(3,2)|
   ・全偶（AGL(3,2) ≤ A_8）。
2. **raut_minwords**: (3,5,7)/(3,3,5)/(3,5,5)/(3,3,3)/(4,5,7)
   の公式走査 + 達成語構成で LEM-RMIN が厳密一致（全パリティ
   を (4,5,7) でカバー）。
3. **raut_membership**: (3,5,7) grid・(3,3,5) +T_xy・
   (3,5,5) +T_yz・(3,3,3) 因子置換 6 個の membership。
4. **e2mnk_357**: E_2×E_3×E_5×E_7: fiber-equality 一括
   （8,192 語すべて X(0,f) = X(1,f) ⟹ flip 105 個が全語を固定）・
   商 = R_{3,5,7} の集合一致・grid/flip membership・full criterion
   （grid-full 34,560・標本 4×128: 違反 0・full ⟺ Σε 奇）・
   #full = 2·24·720·2^104 = |Aut|/(2·105) 算術・中心化群の代数解
   210 個が c の巾と完全一致（C_Aut(c) = ⟨c⟩）。
5. **e2mnk_335**: E_2×E_3×E_3×E_5: 商 = R_{3,3,5} 集合一致・
   grid/T_xy membership・full 90-cycle 標本 96 個で 0 件
   （lcm(3,3,5) = 15 < 45・転置型も φ² grid で ≤ 30 < 45）。
6. **regressions**: K3281（k=2 case・R_{m,n} = Q_{m,n}）・
   K3235（全奇 E-code 3 因子と同形）・K3236・K3223・K3280・K3297。

## 決定性・運用

- stdlib のみ・乱数なし。別 cwd 再実行で log/JSON byte-identical
  確認済み（outputs/run1 と outputs/run2 の cmp 一致）。
- 11×11 空盤 UNKNOWN 不変・verdicts 不消費。
- check.py / build.py は repo checkout なし運用（repo 慣例開示:
  本体 push 後の生成物再生成は次回統合時に実施）。

## ファイル

- scripts/verify_ra2.py: 検証器（上記 6 checks）
- outputs/verify_ra2.log / verify_ra2.json: 実行出力（run1 = 正本）
- MANIFEST-sha256: SHA-256 チェックサム
