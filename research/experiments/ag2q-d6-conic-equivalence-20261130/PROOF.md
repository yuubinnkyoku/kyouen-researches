# K1455 PROOF: D6 退化と conic の全称同値 — 4-arc pencil の nucleus 単射性 (補題N4)

日付: 2026-11-30 / ステータス: **PROVEN (全称・任意 q=2^h・標数2)**
kit: probe_d6_equivalence.py (21 checks PASS) + verify_d6_equivalence.py (14 checks ALL_OK・独立実装)、
決定的・乱数不使用 (標本は固定シード LCG) / out/*.json。両スクリプト 2 走 byte 同一
(probe out sha256 `f5257adb…` / verify out sha256 `6462b75e…`)。

## 0. 設定

K1451–K1454 と同一の設定。q=2^h、PG(2,q)。4-arc の対角線 δ (char 2 で 3 対角点は
常に相異なる共線点・K1454 補題D′)、5-arc の pentagon 共有点 (5 つの部分四角形の
対角線の共有点 = その 5-arc が決定する唯一の conic の nucleus・K1454 定理P)、
6-subset の D6 退化 (6 つの部分 pentagon の共有点がすべて一致する)。

K1454 系D6 は「conic 上の 6-subset ⟹ D6 退化」を全称証明し、逆方向を
EXHAUSTIVE q≤16 の観察として残した。本項目は逆方向を含む同値を全称証明する。

## 1. 記号と既知の事実

二次形式 Q = aX²+bY²+cZ²+dXY+eXZ+fYZ。極形式の交代行列は
[[0,d,e],[d,0,f],[e,f,0]] で、radical (kernel) は非退化 conic の nucleus。
(d,e,f)≠0 なら kernel は (f,e,d) (3 行との内積がすべて 0)。
2 直線の積 l·m の kernel は交点 l∩m (l,m 独立なら kernel={l=m=0})。
nucleus n=(0,1,0) ⟺ d=f=0 (K1454 補題N2 の計算)。
4-arc の 3 対角点は相異なる (K1454 補題D′)。
5-arc はただ一つの非退化 conic を決める (K1454 補題N1)。

## 2. 補題N4 (4-arc を通る conic pencil の nucleus 単射性) [PROVEN・全称]

**主張**: A,B,C,D を 4-arc とする。
(i) A,B,C,D を通る二次形式全体は射影直線 (pencil) P¹ をなし、
ちょうど q+1 個の (mod スカラーの) 成員を持つ。
(ii) 3 つの line-pair L₁₂L₃₄, L₁₃L₂₄, L₁₄L₂₃ は P¹ の成員で、
その nucleus はそれぞれ対角点 AB∩CD, AC∩BD, AD∩BC (相異なる)。
(iii) **nucleus 写像 P¹ → PG(2,q)、Q ↦ rad(B_Q) は単射**:
相異なる 2 成員が同一 nucleus を持つことはない。
(iv) 系: 同一の nucleus を持つ非退化 conic で A,B,C,D を通るものは
高々 1 つ。

証明:
(i) 二次形式空間は 6 次元、PG で P⁵。4 点の通過条件は互いに独立
(例: L_AB·M (M は C を通り D を避ける直線) は A,B,C で消え D で消えない、
他の 3 点についても同様) なので解空間は 2 次元、射影的に P¹。
char 2 でも同一の線形代数。成員数は q+1。
(ii) l·m の kernel は交点 (§1)。3 対角点の相異なる性は補題D′。
(iii) nucleus n=(0,1,0) を持つ形式全体 {d=f=0} は P⁵ の線形部分空間 P³。
P¹ の相異なる 2 成員 Q,Q′ がともに nucleus n をもつとすると、
P¹ は 2 点 Q,Q′ を含む射影直線なので P³ ⊆ ならず P¹ ⊆ P³。
すると P¹ の全成員、特に 3 つの line-pair の nucleus がすべて n に
等しく、3 対角点が一致し補題D′ に矛盾。n は一般の点でも PGL 搬送で
この議論が適用できる。∎
(iv) (iii) による。∎

## 3. 定理D6c (6-arc の D6 退化 ⟺ conic) [PROVEN・全称]

**主張**: S = {p₁,…,p₆} を PG(2,q) (q=2^h) の 6-arc とし、
n_i を部分 5-arc S∖p_i の pentagon 共有点 (= C(S∖p_i) の nucleus、定理P)
とする。次は同値:

(i) S はある conic 上にある。
(ii) n_1 = n_2 = … = n_6 (D6 退化)。
(iii) ある i≠j で n_i = n_j。

証明:
(i)⟹(ii): conic C ⊇ S なら各 5-subset は C の 5 点部分集合で
n_i = n(C) (K1454 定理P・系D6 の既証明の向き)。
(iii)⟹(i): n_i = n_j とする。C_i := C(S∖p_i) と C_j := C(S∖p_j) は
ともに残る 4 点 T := S∖{p_i,p_j} を通る非退化 conic (5-arc 部分集合は
5-arc) で、nucleus が等しい。補題N4 (iv) より C_i = C_j =: C。
C_i は p_j を含み C_j は p_i を含むので、C = C_i = C_j は S の 6 点すべてを含む。
(ii)⟹(iii): 自明。∎

**系1 (計数の全称化)**: D6 退化 6-subset の個数は conic 上の 6-arc の個数に
等しい。正則 hyperoval H = C₀∪{N} 内では conic 6-subset は C₀ の 6-subset
のみ (K1454 §7 の conic 分類) なので、退化数 = C(q+1,6) が q に依らず成立
(K1454 の「q≤16 全列挙一致」が全称に昇格)。

**系2 (非退化の分離)**: conic 上にない 6-arc の 6 つの pentagon 共有点は
**相異なる** (どの 2 点も一致しない)。

**系3 (塔の意味論)**: δ の塔 (4点→直線、5点→点、6点→?) は 6 点で
「全点一致」への退化 (conic 検出) を除いて先に進まない。
6-arc の pentagon 共有点が一点に潰れることと 6 点が conic に載ることは
同じ事象である。

## 4. 検証 battery

probe_d6_equivalence.py (21 checks PASS・決定的):
- P0: GF(2^h) sanity (log 表・原始元探索・位数確認) h=3,4,5,6
- P1: 正則 hyperoval の無3点共線 (q=8,16,32)
- P2: **補題N4**: 4-arc 標本 (q=8:200, 16:150, 32:100, 64:60) の
  pencil q+1 成員の nucleus が相異なる、3 line-pair の nucleus = 3 対角点
  (相異なる)。pencil は 4x6 連立の nullspace 基底 Q₀,Q₁ の Q₀+tQ₁ で列挙。
- P3: conic 6-subset (標本 conic 上の 6 点・q=8,16,32,64) で
  6 pentagon 共有点 == nucleus (60/50/40/30 件)。
- P4: 一般 6-arc 標本 (q=16:800, 32:400, 64:250):
  「ある 2 つの pentagon 共有点の一致」⟺「5-subset conic が 6 点目を含む」、
  conic 上なら 6 点同一・conic 外なら 6 点相異なる。
  on-conic 陽性例 72/9/4 を含む。全 5-subset で幾何 pentagon 点 == 代数 nucleus。
- P5: 正則 hyperoval 内の 6-subset 全列挙 (q=8:210, q=16:18,564):
  退化数 84 / 12,376 = C(q+1,6)・退化点 = N・非退化は 6 点相異なる・
  非退化 6 点の全共線は 0 件 (観察・K1454 と整合)。
- P7: PG(2,4) の 6-arc 完全全列挙: 6-arc = hyperoval 168 個、
  各 6-arc の 6 pentagon 共有点は相異なる (conic は 5 点なので 6 点は
  conic 上に載れない・系2 の最強形)、各 5-subset conic は 6 点目を含まない。

verify_d6_equivalence.py (14 checks ALL_OK・独立実装):
- GF: log 表なし (carry-less 積 + Fermat 小定理 a^(q-2) 逆元)、
  別既約多項式 (h=3: x³+x²+1, h=4: x⁴+x³+x+1, h=5: x⁵+x³+1,
  h=6: x⁶+x⁵+1)
- conic: 5x6 ガウス消去でなく 2 つの line-pair 積の pencil Q₁+tQ₂ で構成
- nucleus: (f,e,d) 閉形式でなく極形式の 3 方程式を掃き出しで解く
- δ: 別対角点ペア (Y,Z で直線を作り X を検査)
- 標本: 別 LCG 定数
- V2: 補題N4 (line-pair 基底の pencil で q=8:120, 16:80, 32:50)
- V3: conic 6-subset (q=8,16,32)
- V4: 一般 6-arc 同値 (q=16:400, 32:200)
- V5: H q=8 全列挙 (退化 84 = C(9,6))
- V6: PG(2,4) 完全全列挙 (168 hyperoval・6 点相異なる)

両スクリプト 2 走 byte 同一 (probe out `f5257adb…`・stdout 2 走同一、
verify out `6462b75e…`・stdout 2 走同一)。

## 5. 主張の区分

- 補題N4・定理D6c・系1/2/3: **PROVEN・全称 (q=2^h)**。
  証明は本 PROOF.md。K1454 補題D′・補題N1・定理P に依拠 (いずれも全称証明済み)。
- q=2: 6-arc が存在しない (PG(2,2) は 7 点で最大 cap 4) ので空虚的。
- 「非退化 6 点の全共線は起こらない」は本項目でも EXHAUSTIVE (H 内
  q=8/16 全列挙・0 件) の観察のままで全称主張しない (系2 の相異なる性
  とは別の命題)。
- 標数奇数は対象外 (対角点が非共線・K1445)。
- 11×11 の盤面・closure class 等の未解決事項には一切触れない (verdict 不消費)。

## 6. 開示 (開発バグ・紆余曲折)

1. **pentagon 点の非正規化**: 初稿で pentagon 共有点を射影正規化せずに
   set 比較したため、conic 6-subset の共有点が (0,3,0),(0,5,0) のように
   異なる tuple で表現され P3/P4/P5 が誤 FAIL。norm_pt で正規化して解決。
2. **verify の Fermat 逆元の実装誤り**: clmul(a, q-2) は a·(q-2) (積) で
   あり a^(q-2) (冪) ではない。square-and-multiply の powm に修正。
3. **verify の h=5/h=6 候補多項式が可約**: x⁵+x⁴+x²+1 と x⁵+x³+x²+1 は
   x=1 を根にもつ可約多項式で、非可逆元上の位数計算が無限ループ
   (K1454 §10 lesson 1 と同種)。反復上限 cap を付け x⁵+x³+1 等に差し替え。
4. **stdout バッファリング**: リダイレクト時に出力が空に見え、一見ハングと
   誤認。python3 -u で解決 (実行内容には無影響)。
5. **V6 の GF(2) 辞書漏れ**: CAND_POLY に h=2 がなく KeyError。追加。
6. **verify nucleus の初稿**: 場合分けが混在した計算機械コードを含み、
   掃き出し版に全面置換 (主張には無影響・可読性のため開示)。
