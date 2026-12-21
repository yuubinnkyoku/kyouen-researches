---
id: K2691
title: "定理 R4-UNIV (s=6 ep>0 で q0 rank = 4 exactly) [PROVED]: K2688 §6 の 161 spot 有限列挙を全有理 spot に全称化。18 点盤面 C(18,5)=8568 集合 × φ∈(π/12,π/11] 全窓を 2 段階厳密認証 (strip: φ0=π/12 退化点は Q(√3) 正確テイラー C0/C1/(C2) + |T''|≤1.42·Σ|c|a² で ε0>0 を全 25722 タスクで保証、εbar≈8.51e-4、noStrip 0。interior: 2^256 scaled BigInt 区間演算 + Maclaurin 交代級数剰余つき厳密区間 + π=4(atan(1/2)+atan(1/3)) 区間 + 共有適応分割木 maxDepth 11)。分類は 3 gap 条件 (A) box≥box_q0∨box≤F4 (B) box≤minV∨box≥F4 (C) box≤D∨box≥minV の全称選言 + SHARP-core (box≥D) で box<box_q0 → box∈{D,minV,F4}。達成は 18 族集合の恒等式 pair (係数比較正確検証 18/18) + ∀pairs≤boundary 全窓認証 (T 族 4→D、minV 族 8→minV、F4 族 4→F4、apex/q0 族 2→box_q0)。区別 D<minV<F4<box_q0 は minV−D (C0=0, C1=6(√3−1)>0) 等 3 式の単独認証で NOCOLLIDE 非依存。境界閉形式: D/M=g(4φ)−g(8φ)=4AB[Im−Re](z⁶)、minV/M=f(8φ)−g(8φ)=−2Re(z⁸)、F4/M=f(6φ)−f(2φ)=4ABN[Re+Im](z⁴)、box_q0/M=f(8φ)+g(8φ)=2Im(z⁸)。polyid 36 恒等式 (閉形式 4 + 点座標 32) 係数比較、enum 161 spot 完全一致、sweep 360 spot box5===整数形 (BigInt)、独立 float クロスチェック 5000φ×8568 集合=42,840,000 組合せ違反 0、決定性 2 回 byte 一致"
kind: proposition
status: proved
aliases: []
topics:
- k-ladder
- q0-family
- rank-structure
- s6-special
- fourth-value
- third-value
- machine-certification
- interval-arithmetic
- rational-spot
- window-degenerate-endpoint
relations:
- type: extends
  target: K2688
  note: §6 の s=6 ep>0 rank = 4 exactly [COMPUTED] (161 spot) を [PROVED] (全有理 spot) に昇格。s=6 ep>0 は FOURTH-univ (K2690) のスコープ外で、第四値 Y が存在しない (rank 4 で止まる) ことが本項で確定
- type: extends
  target: K2687
  note: 系 THIRD (rank ≥ 4) の s=6 ep>0 での記述を sharp 化 (rank = 4 exactly)。3 値の区別 D<minV<F4<box_q0 を本項が単独認証するため NOCOLLIDE には依存しない
- type: related
  target: K2680
  note: SHARP-core (K2680+K2681) の box(S) ≥ D ∀S・等号分類を §4 の分類でのみ使用 (cited)
- type: related
  target: K2690
  note: 偶数 s ≥ 8 は rank ≥ 5 (Y が第四値) だが s=6 ep>0 は rank = 4 で Y 欠落。ep>0 rank 4 vs ep<0 rank ≥ 5 の非対称が s=6 で確定
artifacts:
- path: research/experiments/s6rank4-univ-0225z-20261220/proof.md
  role: proof
  note: §0 主張、§1 盤面 18 点の原子表 (u,v)=(±f,±g) (rung lemma・polyid 32 恒等式)、§2 境界閉形式 4 種、§3 φ 窓 (s=6 ⟺ φ∈(π/13,π/11]、ep>0 ⟺ φ>π/12)、§4 3 gap 条件の分類論法、§5 pair 分解 (162 型レベル)、§6 認証方法 (6.1 strip Q(√3) テイラー・6.2 interior BigInt 区間分割木・6.3 実装特記事項 5 種)、§7 達成と区別、§8 結論、§9 機械検証、§10 依存、§11 慣例開示
- path: research/experiments/s6rank4-univ-0225z-20261220/r4cert.js
  role: verifier
  note: polyid / enum / sweep / certify の 4 モード。certify は 8568 集合×3 gap + 18 ACH + 3 大域順序 = 25722 タスクの strip + interval 全称認証 (epsbar≈8.51e-4、maxDepth 11、nodeCache 586、約 3.7 秒)。決定性 2 回 byte 一致
- path: research/experiments/s6rank4-univ-0225z-20261220/xcheck.js
  role: verifier
  note: 独立 float クロスチェック。5000 φ × 8568 集合 = 42,840,000 組合せで 3 gap 条件 + 順序を直接計算、違反 0 (certify と独立のコード経路)
- path: research/experiments/s6rank4-univ-0225z-20261220/outputs/r4-certify.json
  role: certificate
  note: 25722 タスク allOK。taskFail 0、noStrip 0、achIdentityAllPresent true、globalIneqs 3/3、epsbar 8.51e-4
- path: research/experiments/s6rank4-univ-0225z-20261220/outputs/r4-enum.json
  role: certificate
  note: 161 spot (B≤40, A≤400, gcd=1, s=6, ep>0) allOK。vals[0..3]=D/minV/F4/boxq0、達成族 index 完全一致、rank 4、順序
- path: research/experiments/s6rank4-univ-0225z-20261220/outputs/r4-sweep.json
  role: certificate
  note: 360 spot (B≤60, A≤1200) allOK。18 族集合の box5 (model BigInt) === 整数形 (BigInt)
- path: research/experiments/s6rank4-univ-0225z-20261220/outputs/r4-polyid.json
  role: certificate
  note: 36 恒等式 allOK (閉形式 4 + 点座標 32 の多項式係数比較)
---

## 内容

K2688 (2355z) §6 は s=6 ep>0 の q0 rank = 4 exactly を 161 spot の
有限列挙 [COMPUTED] で示していた。本項はこれを**全有理 spot** に全称化した
([PROVED]、機械区間認証による全称証明)。
あわせて K2687 系 THIRD (rank ≥ 4) の s=6 ep>0 での記述が sharp になった。

### 主張

s=6, ep>0 (Re(z⁶) < 0) のすべての有理 spot (A,B) で、
M-normalized box_q0 未満の達成 box 値はちょうど {D, minV, F4} の 3 個で、

D < minV < F4 < box_q0 (φ ∈ (π/12, π/11] 全体)

が成立。box_q0 は apex/q0 族が達成。よって **q0 rank = 4 exactly**。

### 証明の構造 (proof.md 参照)

1. **盤面の原子化**: 18 点の (u,v) 値はすべて
   f_a = sin(aφ)−cos(aφ), g_a = sin(aφ)+cos(aφ) (a ∈ {2,4,6,8}) と
   ±1 の符号つき線形結合 (M 倍)。32 恒等式を多項式係数比較で正確認証
   (polyid)。これで 8568 集合すべての box が 9 原子の有限係数組合せに帰着。
2. **pair 分解**: box ≥ B ⟺ ∃ ordered pair (diff ≥ B)、
   box ≤ B ⟺ ∀ ordered pair (diff ≤ B)。差係数ベクトルは 162 型に坍縮し、
   型レベル認証を全タスクで共有。
3. **3 gap 条件**: (A) box ≥ box_q0 ∨ box ≤ F4、(B) box ≤ minV ∨ box ≥ F4、
   (C) box ≤ D ∨ box ≥ minV を全集合×全窓で選言認証。
   (A∧B∧C) + SHARP-core (box ≥ D) ⟹ box < box_q0 → box ∈ {D, minV, F4}。
4. **左端退化点の strip 処理**: φ0 = π/12 では D(φ0) = minV(φ0) = 1 で
   gap (D,minV) が消え、154 個の danger 集合 (Tier1 18 + 非 Tier1 136) の
   margin も 0 に退化する (素朴分割は収束しない)。
   各 pair 不等式 T(φ) について C0 = T(φ0), C1 = T'(φ0) を Q(√3) 正確計算
   (2φ0=π/6, 4φ0=π/3, 6φ0=π/2, 8φ0=2π/3 の特殊値) し、
   |T''| ≤ 1.42·Σ|c_k|a_k² と Taylor で ε0 > 0 を構成。
   C0 = C1 = 0 のケースは C2 = T''(φ0)/2 ∈ Q(√3) で処理。
   Q(√3) 要素の有理数下界は |p+q√3| ≥ |p²−3q²|/(|p|+2|q|)。
   全 25722 タスクで ε0 > 0 (noStrip 0)、εbar = min ε0 ≈ 8.51e-4。
5. **interior の区間認証**: [φ0+εbar, π/11] を 2^256 scaled BigInt
   固定小数点区間演算 (方向付き丸め) + Maclaurin 交代級数の剰余つき
   厳密区間 + π = 4(atan(1/2)+atan(1/3)) 厳密区間で共有適応分割木認証
   (maxDepth 11、全タスク成功)。
6. **達成**: 18 族集合 (T 4, minV 8, F4 4, apex/q0 2) に
   pairdiff ≡ boundary の恒等式 pair が存在することを係数比較で正確検証
   (18/18) + ∀pairs ≤ boundary を全窓認証 ⟹ box(族) ≡ boundary。
7. **区別**: minV−D (C0=0, C1=6(√3−1)>0)、F4−minV、box_q0−F4 の
   3 式を strip + interior で全窓 > 0 認証。**NOCOLLIDE (K2687) 非依存**
   (区別は φ 全称なので有理 spot での衝突は原理的に起こらない)。

### s=6 の特異性と ladder 上の位置

- 偶数 s ≥ 8 は FOURTH-univ (K2690) により rank ≥ 5 (第四値 Y が存在)。
  s=6 ep>0 は **rank = 4 で Y が欠落**する特異ケース。
  s=6 ep<0 側は K2688 のまま (rank ≥ 5)。
  ep>0 rank 4 vs ep<0 rank ≥ 5 の分岐非対称が s=6 で確定した。
- 窓の左端 φ0 = π/12 で D と minV が衝突する (D(φ0) = minV(φ0) = 1) のが
  s=6 ep>0 の構造的特徴で、strip 認証 (テイラー展開) が本質的に必要。
  この「退化端点は Q(√3) 正確テイラー、内部は区間分割」という
  2 段階認証パターンは他の s への rank 認証にも再利用可能。

### 補題 Y-COLLAPSE [PROVED] (addendum: Y 欠落の構造的機構)

s ≥ 8 で第四値を与える Y 族構成 {a(k−3),a(k−2),b(k−2),a(k−1),b(k−1)}
(K2688) の k=4 instantiate Y = {a1,a2,b2,a3,b3} は、s=6 ep>0 で

box(Y) = M(g(4φ)−f(2φ)) ≥ box_q0 = M(f(8φ)+g(8φ))

(等号は退化端点 φ0 = π/12 のみ)。証明: vspan−uspan = 2(sin4φ−sin2φ) > 0
で box(Y) = vspan、h := (g4−f2)−(f8+g8) は h(φ0) = 0 (Q(√3) 正確) かつ
h' = −4f4−2g2+16|cos8φ| ≥ 152/49 > 0 (f4 ≤ 25/49、g2 < 10/7、|cos8φ| ≥ 1/2)
で窓内厳密単調増加。よって Y 族は box_q0 未満の値を生成しない。
K2690 の I3 解析下界が s=6 で失効する (B(π/6,0) < 0) のは下界の甘さではなく
主張そのものが s=6 で反転するため (I1 (Y > F4) は s=6 でも成立し、
「F4 < Y かつ Y ≥ box_q0」が Y 欠落の正体)。I3 の s ≥ 8 境界が最適と確定。
機械検証 (ycollapse.js 4 モード: grid 20001 点・Q(√3) BigInt・認証定数・
sweep 360 spot BigInt で box5 === N²[Re+Im](z⁴)−N³[Im−Re](z²) かつ
box(Y) ≥ 2·Im(z⁸) 360/360、min margin 586278 at (7,2)) allOK・決定性 2 回 byte 一致。
詳細は kit の addendum-ycollapse.md。

### 機械検証 [COMPUTED] (全称主張の根拠は certify、他は独立確認)

polyid 36 恒等式、enum 161 spot 完全一致 (vals/達成族/rank/順序)、
sweep 360 spot (B≤60, A≤1200) の box5 === 整数形 (BigInt)、
certify 25722 タスク allOK (epsbar 8.51e-4、maxDepth 11、約 3.7 秒)、
独立 float クロスチェック 42,840,000 組合せ違反 0、
決定性 2 回 byte 一致。すべて allOK。

### 慣例開示

repo checkout なし (check.py/build.py 未実施)、PC 到達不可
(scheduled task)、verdicts 不消費、手証明の形式検証 (Lean 等) 未実施。
enum/sweep/xcheck は有限検証 (独立確認) であり、全称主張の根拠は
§4-§7 の数学的帰着 + §6 の厳密区間認証 (certify) である。
区間認証の実装は決定性・float クロスチェックで多重確認したが、
機械検証一般と同様に実装バグの可能性は完全には排除されない。
