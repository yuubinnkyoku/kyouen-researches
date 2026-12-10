# three-row-q4-template-equation-20261210

3×m・q=4 行フルモデル（K1671 規約）のテンプレート集合の整数論的
特徴付け（K2070）の再現キット。

## 主張

1. テンプレート span k ⟺ 非縮退整数解 (k,a,b) of
   b²−kb+2a(k−a)+2 = 0（⟺ k²+w²+8 = 2u² ⟺ x²+y²+4 = u²）。
2. 解集合は無限（k≤20000 で 4949 解）→ C(m) = Θ(m²)。
3. per-U 構造: テンプレート U は 12 原子 + 3 弦、per-U (196,162,36,1)。
4. T(2,1,2) = 20·C(m)。(2,1,2) span 集合 ≡ テンプレート span 集合。
5. 普遍 γ 表（per-(profile,span) 係数・m 独立）とクラスリストの
   入れ子性。m=54 クラスリストで m=31..54 を再構成。
6. 211 原子の閉形式（Pell 型・行高さ 0,1,2）。
7. 出版 comp3 = Σ_S n_m(S)³（弦三重項の厳密閉形式）。
8. **曲面統一**: (1,2,2)/(2,2,1) クラスも同一曲面
   K²+W² = 2u²−8 の解から生成（E-方程式
   x²+q²−S(x+q)+2p(S−p)+2 = 0 ⟺ 曲面・span = (M⁺+M⁻)/2・
   per-U (4,6) 強制）。T(1,2,2) = 10·Σ_s n(s)(m−s)（m=31..100
   全点一致）。
9. **f′ 族の完全特徴付け（K2071）**: 非テンプレート (2,2,2)
   クラス = Type M（Σ₁・符号付き集合・行 0=行 2 同一対・
   1 クラス/解）+ Type O（Σ₃: D²−u²−8d² = 8・g = (4d−D−u)/2
   強制・2 鏡映/解）+ span 2 特殊 2 クラス。
   f′(m) = Σ_M n(s)(m−s) + Σ_O 2n(s)(m−s)（m=31..100 全点一致・
   f′/m² → 45·ln2/(8π) ≈ 1.2411）。全クラス族が Σ₁・Σ₃ で完全統一。
10. **解密度の解析的定数（K2073）**: D(X) = #{(x,y,u): 1≤y<x,
    x+y≤X, x²+y²+4=u²} に対し予想 D(X)/X →
    **c = 5·asinh(1)/(4√2π) ≈ 0.2479734**。導出: d-スワップ
    全単射（厳密）+ 窓積分 J′ = asinh(1)/(2√2)（厳密）+
    Euler 積留数 C_odd = 1/π・C_all = 3/(2π)
    （F_odd(s) = ζ(s)L(s,χ₄)ζ(2s)^{−1}(1+2^{−s})^{−1}・厳密）。
    H(10⁷)/X = 0.247974 が c と 10⁻⁶ 一致。帰結:
    C(m) ~ c·m²・T(2,1,2) ~ 20c·m² = 4.95947m²。
11. **f′ 族の解密度の解析的定数（K2074）**: Type M クラス密度
    **α_M = 5·ln2/π ≈ 1.1031780**・Type O 解密度
    **α_O = 25·ln2/(8π) ≈ 0.6894863**（比 5/8）・
    **f′/m² → α_M/2 + α_O = 45·ln2/(8π) ≈ 1.2410753**。
    鍵は span の厳密簡約: Type M は s_M = (x+y+u)/2
    （max(K,W) = x+y ≥ u ⟺ xy ≥ 2・境界 xy=2 の 4 解も同式）・
    Type O は span = max(4d, 2d+b)（g = 2d−b・±D 両枝が同一式に
    統一）。窓積分 J_Modd = J_Meven = ln2・J_A = J_B = (5/8)ln2
    （置換 μ = 2tan²θ・4∫sec³θ・√2 項厳密相殺）で Euler 積は
    K2073 と同一（C_odd = 1/π・C_all = 3/(2π)）。N_M(10⁷)/X =
    1.103100・N_O(10⁷)/X = 0.689568・f′(10⁶)/m² = 1.241046。
    旧経験則 f′/m² → 1.2（m=800 の 1.182 は span 表打ち切りの
    アーティファクト）は更新。IE 第 2 階層の f′ 項 = 1.24108。
12. **(1,2,2)/(2,2,1) 族のクラス密度の解析的定数（K2075）**:
    クラス ⟺ 曲面解 (K,W,u): K≥0, W≥1（2 クラス/解・K=0 は
    1 クラス）の span は (x,y) = ((K+W)/2,(K−W)/2) 座標で
    解 (x,y), x>y≥1 → **(x+y+u)/2**・解 (x,−y), x>y≥1 →
    **x+y**・x=y（Pell 族）→ **2x** に厳密分解され、
    **N₁₂₂(X) = 2B′(X) + 2D(X) + P(X)**（B′ は窓 x+y+u ≤ 2X・
    D は K2073 と同一・P は O(log X)）。窓積分
    J_Bodd = J_Beven = ln2/2（μ = 4(secθ−1) 置換・端点
    secθ\* = 3√2/4・√2 項厳密相殺）から
    **β_B = 5·ln2/(4π) ≈ 0.2757945**・
    **β = 2c+2β_B = (5/(2π))(asinh(1)/√2+ln2) ≈ 1.0475359**・
    **T(1,2,2)/m² → 5β ≈ 5.2376794**。N(10⁷)/X = 1.047451・
    H_N(10⁷)/X = 1.047535（解析定数と 10⁻⁶ 一致）・出版
    (1,2,2) span 表（≤99・41 span）と T(1,2,2)(73..100)（28 点）
    に完全一致（独立第 3 実装）。IE 第 2 階層定数 →
    10β+20c+45ln2/(8π) ≈ **16.6759**（全成分解析的・
    最後の経験則 5.2 を解決）。
13. **t ブロック contrib·m³ の厳密トラジェクトリ（K2076 アメンド 8・
    T6g）**: contrib·m³(m) = 2160·(A(m)+C(m))/(m−1)²（A = (1,2,2)
    スパン表和・C = テンプレート k 表和・重み 108/(m³(m−1)²) は
    厳密・m=26 → 1486.080・m=32 → 1478.959 は出版値 1486/1479 と
    一致）。V1（スパン表 ≤99・41）・V2（T(1,2,2) 73..100・28 点）・
    V3（C(m) 55..100・46 点）ALL PASS・テンプレート k 表は
    s(k) = hD[k] として O(1) 構成（X1: 独立 O(K²) 解法と SMAX=11000
    で厳密一致）。軌跡 m=26..10⁶: 1486.080(26) → 1478.672(33) →
    1483.636(34・スパン 33 流入で上昇転換・K2076 次課題 3 は YES) →
    1562.975(100) → 1652.165(10³) → 1664.315(10⁴) → 1666.921(10⁶)・
    限界 1666.9614 との差 0.04 @10⁶。A/m² → β/2・C/m² → c で
    2160(β/2+c) = 1666.96 が密度ブッキングと一致。
14. **m=100 クラスダンプによる全スパン表 ≤99 の直接検証
    （K2070/K2071 アメンド・同日第 2 セッション）**:
    classes_100.json（590 クラス・profile_counter.js DUMP=1）で
    (1,2,2)/(2,2,1) 41 スパン・Type M 27・Type O 30・テンプレート
    22・(2,1,2) 22 スパン（4 クラス/解・per-U (4,6)）が曲面予測と
    全点一致（span 76..99 は初検証・0 不一致）。per-U 構造
    590 クラス 0 違反（テンプレート (196,162,36,1)・Type M/O
    (0,1)・例外 2 クラス span 2 (1,0)）。ダンプだけから
    T(1,2,2) = 48720・f′ = 11416・20C・36C・196C+2(m−2) を再構成
    ALL PASS。構成全単射（construct_check.js）: (1,2,2) クラス
    キー 102 ↔ 102（K < u 解を含む）・鏡映 (2,2,1) 完全一致・
    m=76 出版ダンプでも span ≤75 全点 PASS。
15. **(1,2,3) 族の構造定理とスパン表（K2076 アメンド 9）**:
    counter123.js（4 分岐完備ドライバー・m=7..26 で出版重い検証器
    perProfile と全点一致・comp2/comp3 ≡ 0）。**comp1 厳密性定理
    （全称・紙証明レベル・行割当・行高さ・実数列に依存しない）**:
    3 平行線上の {3,2,1} 6 点集合を被覆する 3 原子トリプルは必ず
    1×220+2×211（comp0/comp2/comp3 不可能）。comp0 の Diophantine
    探索（(TX) 因数分解・|b| ≤ 3000・0 解）が独立確認。per-U トリプル
    数 = 1（m=7..20 全 1588 ユニオンが (有効 211=2, 220=1,
    トリプル=1) の単一シグネチャ・機械検証）から T(1,2,3)(m) =
    Σ_s n(s)(m−s)（m=26 で 500 = 出版値）。スパン表 m ≤ 26 =
    {6,7,9,15,17,18,21}（クラス数 8/4/4/4/4/12/4）でスロープ階段
    12→16→20→24→36→40 と厳密一致・スパン > 21 の流入は m ≤ 26 になし。

16. **(1,2,3) 族の 3 系ディオファントス特徴付け（K2076 アメンド 10・
    syscheck123.js）**: type-X 原子条件（c = 0 正規化）は行高順で
    3 式に帰着: 系 I（キー 2,3,1/1,3,2）b²−b(u+v)+2uv = −2・
    系 II（3,1,2/2,1,3）b²−b(u+v)−uv = −2・系 III（3,2,1/1,2,3）
    2b²−2b(u+v)+uv = 2 ⟺ u²+v²+4 = w²（(1,2,2) テンプレート曲面・
    K2070 と同一）。クラス = 系の整数解 (x,y,z,s,t)（原子 2 式 +
    Ω 弦和 x+y = s+t・(x,z,s) から t が決定的で実効 1 次元の稀疏
    解集合）。m ≤ 61 で両方向機械検証: forward 40+56 クラス
    ALL PASS（v = 2・両 type-X・共有脚 z・b 別・perU = (0,1,0,0)）・
    converse R = 130 列挙 EXACT MATCH（40/40・56/56）・per-key
    T(26)/T(61) がクラス表から厳密再現（CROSS-CHECK PASS）。
    予測スパン表 ≤ 99 = {6,7,9,15,17,18,21,47,51,54,87,99}
    （64 クラス・SIGNATURE 64/64）・T(1,2,3)(100) = 4292。
    スパン > 21 の流入は 47/51/54（m = 48/52/55 で実証・クラス数
    40→44→48→56）と 87/99（予測）・次期流入 102/123（予測・
    m = 103/124）。系 III クラスはスパン {15,51,87} のみで
    テンプレート解対（脚 6/9/34）+ Ω 弦和で構成。

17. **(1,2,3) 族の因数分解パラメトライゼーションと 8 族完全分解
    （K2076 アメンド 11・gen123.js / fam123.js）**: 3 系の原子 1 判別式
    条件は因数分解条件に厳密化（系 I/II: A = x∓3z で (A−w)(A+w) =
    8(z²+1) ⟺ de = 2(z²+1)・系 III: (w−x)(w+x) = z²+4）。独立
    2 列挙パス（因数分解 vs 判別式）が B = 54/130 で完全一致・出版
    済み両ダンプと EXACT MATCH。完備スパン表 ≤ 3·10⁴（36 スパン・
    184 クラス・T(30001) = 4794508・T(100) = 4292 再確認）。全
    184 クラスが 8 つの明示的無限族 + スポラディック（スパン 6・
    z = 0）に帰属（EXHAUST EXACT MATCH）: 系 I = A_k (L(2k+4))・
    B_k (3L(2k+2))・C_k (Q(2k+4))・D_k (Q(2k+2)+Q(2k−2))、系 II =
    E_k（スパンは D_k と同一式）・F_k (3L(6k))、系 III = G_k
    (3P(2k+1))・H_k (3F(6k+9)/2)（F/L = フィボナッチ/ルーカス・
    P/Q = ペル/半同伴・解の座標式は K2076 item 11）。8 族は k ≤ 100
    で全条件成立（機械支援証明・各恒等式は次数 ≤ 3 の線形漸化式
    なので 4 連続 k の検証が全 k を含意）。系 II スパン ⊆ 系 I
    スパン。次の流入予測: 39603・45381・100383・103682・114243・
    117606・118809…（fampredict123.log）。

18. **大ユニオン (1,3,3) 族の計数構造（K2081・counter133.js /
    analyze133.py）**: (1,3,3) 構造カウンター（2 分岐完備
    ドライバー・(1,3,3) ユニオンは有効 211 を 1 つでも含めば
    訪問完備・min-key 正準訪問）が出版重い検証器 perProfile と
    m=4..26 全 23 点 + m=32 で厳密一致（ALL PASS）。新規厳密値
    T(1,3,3)(m) m=27..38（12 点）と per-permutation 分解
    （3 キー・鏡映対 (1,3,3)=(3,3,1) は全 m で厳密・
    T('3,1,3') は m=7 から comp0 が出現）。**構造定理（全称は
    紙証明レベル・全 m=4..38 で機械検証）**: comp3 ≡ 0（220 は
    2 つの 3 点行間のみ・1 点行を覆えない）・クラスは平行移動類
    （類別ユニオン数 = m − span・全 104012 クラス × 全 m で
    恒等）・perU は類不変（m をまたいで一定）。**階段分解**:
    T(m) = Σ_s (m−s)·A(s) が全 m=4..38 で厳密（A(s) =
    Δ²T(s+1)・両方向機械検証）。完備スパン表 s=2..37
    （**全スパンに隙間なし**・104012 クラス・2 つの交わらない
    m レンジ（≤32 と 36..38）からの独立導出が 70922 共有
    クラス全部で perU/span 厳密一致）。**(1,2,3) との構造対比**:
    (1,2,3) は 8 つの幾何級数的スパン族（疎）だが (1,3,3) は
    全スパンに稠密な類支持 — 計数階層の違い（T = Θ(m³) vs
    Θ(m²)）の構造的起源。perU は 7 値のみ {1,3,4,8,9,10,24}
    （69% が剛性 comp2 単一トリプル (0,0,1)・16% が (0,6,4)）。
    (0,0,1) 剛性類の 220 整合シグネチャ分類（スパン 37 で
    9 型・最大 (MM,HH)/(LL,MM) 各 846 で鏡映対・合計 4156）。
    3 系の円方程式（c=0 正規化・det4zero 全列挙 m≤12 と
    厳密一致）: 系 R=0 は (y−p)(y−q) = 2(x−p)(x−q) − 2・
    系 R=1 は (x−p)(x−q)+(y−p)(y−q) = −2・系 R=2 は
    系 R=0 の鏡映（アメンド 10 の 3 系と同一原子集合）。
    **負の結果**: T(1,3,3)(m) は周期 p ≤ 6・意味ある次数の
    準多項式でない（厳密有理フィット・m=4..26 の 23 点・
    p=1 d≤6 は df=16・p=2 d≤6 は df=9・p=3 d≤6 は df=2・
    p=4 d≤4 は df=3 で全失敗）。**contrib·m⁴ 厳密軌跡の延長**
    （m=4..38・厳密分数）: 8334.88(13) → 7988.68(18・極小) →
    8285.82(27・極大) → 8129.00(37)・8132.65(38) と減衰振動
    しつつ ~8130 に収束傾向。計数側 m⁴ 係数（κ₄）は
    1.01-1.03 (m≤26) → 0.45-0.61 (m=32) → ~0.30 (m=32..38 窓)
    と単調減少 → **(1,3,3) の m⁻³ 階層成分は ≈ 0 と整合**
    （K2076 の大クラス m⁻³ 問題 ~0..350 の (1,3,3) 分は
    ゼロに向かう強い証拠）。A(s) = Θ(s)（偶奇振動付き・
    s ≤ 37 で A(odd) ≈ 525・A(even) ≈ 345 @s≈35）が
    T = κ₃m³ + o(m³) の構造機構（κ₃ = a/6 → m⁻⁴ 階層係数
    108κ₃ ≈ 8100-8160・未確定）。

## ファイル

- `scripts/profile_counter.js` — per-U 構造カウンター（VAL/DUMP 付）。
  m=4..30 で出版 perProfile と全一致（`VAL=1`）。`DUMP=1` で
  `output/classes_<m>.json` に per-クラス計数を書く。
- `scripts/comp2_direct.js` — 構造定理 D に基づく独立 comp2 計数器。
- `scripts/class_analysis.js` — クラスダンプの span 別集計。
- `scripts/coef_extract.js` — per-(profile,span) γ 係数の抽出と
  m 独立性検証（m=30/50/54）。
- `scripts/gamma_reconstruct.js` — γ 表からの m=31..54 再構成検証。
- `scripts/atom_arithmetic.js` — 211 閉形式の det4=0 との全数一致
  検証（81846 ケース）と Pell 構造のデモ。
- `scripts/template_equation2.js` — 方程式の求解（k≤20000）・
  テンプレート span ≤53 との照合・per-U (196,162,36,1) 直接検証
  （k≤200）・密度トレンド・C(m) 予測。
- `scripts/reform_check.js` — x²+y²+4 = u² 同値形の全単射検証。
- `scripts/check_comp3_m4.js` — m=4 の弦三重項の総当たり（12 = 出版値）。
- `scripts/comp3_closed.js` — comp3 = Σ_S n_m(S)³ の m=4..30 検証。
- `scripts/surface_unify.js` — 曲面統一の検証（(1,2,2) クラス表
  span≤53 ダンプ一致・T(1,2,2) = 10Σn(s)(m−s) の m=31..72 照合・
  T212=20C・T122 予測 m=72..100・span 表 ≤99）。
- `scripts/growth_analysis.js` — N(X) ~ 1.05X と T(1,2,2)/m² → 5.2
  の成長則分析（X ≤ 5000・m ≤ 800）。
- `scripts/fprime_surface.js` — f′ 族 130 クラスの型分解検証
  （Type M/O の曲面方程式・per-U 計数）。
- `scripts/fprime_enumerate2.js` — Type M/O の曲面列挙と
  クラス表照合・f′(m) 予測の fp 全点照合。
- `scripts/density_analysis.js` — D(X) の d-スワップ厳密計数
  （O(X log X)）と啓発和 H(X)・解析的定数 c の出力（K2073）。
  D(20000) = 4949 は出版ファイルと byte-exact。
- `scripts/density_analysis2.js` — f′ 族（Type M + Type O）の
  span 別厳密計数器（SPF 篩+Hensel+CRT 根列挙・O(X log X)・
  XS ラダー/TABLE=N で span 表+整合性+f′ 収束系列）。出版
  Type M/O span 表（≤99）と完全一致・f′(77..100) が K2071 §2
  出版表と全点一致（独立第 3 実装）。
- `output/density_analysis2.log` — N_M/N_O/H_M/H_O の X=10³..10⁷
  ラダーと TABLE=10⁶ 収束系列の実行ログ（K2074）。
- `scripts/density_analysis3.js` — (1,2,2) 族（枝 1 B′: 窓
  x+y+u ≤ 2X + 枝 2 D: 窓 x+y ≤ X + Pell 族）の span 別厳密
  計数器（K2073/K2074 と同一実装・XS ラダー/TABLE=N で
  span 表+concordance+T 収束系列）。出版 (1,2,2) span 表
  （≤99・41 span）と T(1,2,2)(73..100)（28 点）に完全一致
  （独立第 3 実装）。
- `output/density_analysis3.log` — N/B′/D/P の X=10³..10⁷ ラダーと
  TABLE=10⁶ 収束系列の実行ログ（K2075）。
- `scripts/tblock_trajectory.js` — t ブロック contrib·m³ の厳密軌跡
  （(1,2,2) スパン表は B1/D/P 枝列挙・テンプレート k 表は
  s(k) = hD[k] の O(1) 構成 + X1 で独立 O(K²) 解法と照合。
  V1/V2/V3 検証 + m=26..MMAX 軌跡 + ジャンプ点 + A/C 分解。
  SMAX/MMAX 環境変数・O(X log X)・K2076 アメンド 8）。
- `output/tblock_trajectory.log` — 軌跡ログ m=26..2000（SMAX=4000）。
- `output/tblock_trajectory_10k.log` — 軌跡ログ m=26..10000
  （SMAX=11000・A/m²・C/m² 分解付き）。
- `output/tblock_trajectory_1m.log` — 軌跡ログ m=26..1000000
  （SMAX=10⁶・m=10⁶ で限界との差 0.04）。
- `scripts/verify_q4_delta3_fast.js` — repo 出版版（verbatim・重い
  δ₃ 検証器・m=31..35 実行用）。
- `scripts/valdata.json` — m=4..30 出版 perProfile 抽出データ。
- `output/counter_31_60.log` — 構造カウンター m=31..54（JSONL・
  タイムアウトで m=54 まで・identities 付き）。
- `output/counter_55_100.log` — 構造カウンター m=55..100（JSONL・
  出版時点で実行中の部分を含む）。
- `output/counter_77_79.log` — 構造カウンター m=77..79（JSONL・
  C/f′/T(1,2,2)/T(2,1,2) 予測と全点一致・2026-12-10）。
- `output/counter_93_100.log` — 構造カウンター m=93..100（JSONL・
  同上・C(m) m=69..100・T(1,2,2) m=73..100・f′ m=77..100 の
  ライブ検証を完結）。
- `scripts/span100_check.js` — m=100/m=76 クラスダンプと曲面クラス表の
  span 別照合・per-U 構造検証・出版総量の再構成（K2070/K2071 アメンド）。
- `scripts/construct_check.js` — 曲面解 (K,W,u) からの (1,2,2)/(2,2,1)
  クラス座標の直接構成とクラスキー全単射検証（K < u 解を含む）。
- `output/classes_100.json` — m=100 per-クラス計数ダンプ（590 クラス・
  span 76..99 の曲面予測の直接検証に使用）。
- `output/span100_check.log` — span100_check.js + construct_check.js の
  実行ログ（m=100 と m=76 交叉検証・ALL PASS）。
- `output/counter_100_dump.log` — m=100 DUMP 実行のカウンターログ
  （identities は出版値と全一致）。
- `scripts/counter123.js` — (1,2,3) 構造カウンター（4 分岐完備
  ドライバー・出版 perProfile m=7..26 全点一致・スパン表印刷・
  DUMPCLASSES で per-クラス計数ダンプ・K2076 アメンド 9）。
- `scripts/atomdump123.js` — (1,2,3) ユニオンの原子レベル検査
  （有効 211・220・トリプルのヒストグラム・m ≤ 20 全 1588 ユニオン
  で単一シグネチャ (2,1,1)）。
- `scripts/comp0search.js` — comp0 の Diophantine 直接探索（(TX)
  因数分解 (u−2b)(v−2b) = 2(b²+1)・x=1/x=2 とも |b| ≤ 3000 で
  0 解・det4zero と 168 ケース一致）。
- `output/counter123_val_26.log` — counter123.js m=7..26 検証ログ
  （統合 20 点 + 6 perm キー 120 点・ALL PASS・スパン表印刷）。
- `output/atomdump123_20.log` — 原子ヒストグラムログ（単一
  シグネチャ "2,1,1,0100" × 1588）。
- `output/comp0search_3000.log` — comp0 探索ログ（0 解）。
- `scripts/syscheck123.js` — 3 系ディオファントス特徴付けの検証器
  （forward: クラスダンプの 2 原子構造 + 系方程式 + Ω 弦和 + t 決定式・
  converse: 系の整数解列挙との完全一致・PREDM=N でスパン表/T 予測・
  CHECKM/CHECKT で counter ログと交差検証・K2076 アメンド 10）。
- `output/classes123_26.json`・`output/classes123_61.json` —
  (1,2,3) per-クラス計数ダンプ（40/56 クラス・syscheck123.js の
  forward/converse 検証に使用）。
- `output/syscheck123.log` — 検証ログ（両ダンプ forward ALL PASS・
  converse EXACT MATCH・CROSS-CHECK PASS・m=100 予測・SIGNATURE
  64/64・次期流入 102/123）。
- `output/counter123_jumps.log` — スパン 47/51/54 流入の実証ログ
  （m=47/48/52/55 単独実行・クラス数 40→44→48→56）。
- `scripts/gen123.js` — 因数分解パラメトライゼーション列挙器
  （--selfcheck: 判別式パスとの両方向一致検証・--cmp: ダンプとの
  一致検証・--table B: 完備スパン表 ≤ B・K2076 アメンド 11）。
- `scripts/fam123.js` — 8 族の定義と検証器（verify: k ≤ 100 で
  両原子・弦和・t 決定式・非退化・スパン公式を BigInt で全検証・
  exhaust B: 因数分解列挙との完全一致で疲労性を検証）。
- `scripts/fampredict123.js` — 族帰属表と次期流入予測の生成。
- `output/gen123_table_10000.log` — 完備スパン表 ≤ 10⁴（30 スパン・
  152 クラス・T(10001) = 1368052・スパンごとの解）。
- `output/gen123_table_30000.log` — 完備スパン表 ≤ 3·10⁴（36 スパン・
  184 クラス・T(30001) = 4794508）。
- `output/fampredict123.log` — 族帰属表（全 36 スパン）と
  (30000, 10⁶] の予測流入。
- `output/density_analysis.log` — D(X)・H(X) の X=10³..10⁷ ラダー
  実行ログ（K2073・H/X → c = 0.2479734 の収束記録）。
- `output/classes_30.json`, `classes_50.json`, `classes_54.json`,
  `classes_76.json`, `classes_100.json` — per-クラス計数ダンプ
  （γ 表・再構成の根拠。classes_76.json は span 54..75・
  classes_100.json は span 76..99 の曲面予測の直接検証に使用）。
- `output/heavy_31_35.log` — 重い δ₃ 検証器の実行ログ（出版時点で m=31 計算中・空のため同梱せず）。
- `scripts/counter133.js` — (1,3,3) 構造カウンター（2 分岐完備
  ドライバー・出版 perProfile m=4..26 + m=32 全点一致・スパン表
  印刷・DUMPCLASSES で per-クラス計数ダンプ・K2081）。
- `scripts/analyze133.py` — 階段恒等式（Δ²T = A(s)・
  T(m) = Σ(m−s)A(s)）・contrib·m⁴ 厳密軌跡・(0,0,1)
  シグネチャ分類の検証器（スパン表内蔵・ダンプ任意）。
- `output/counter133_val.log` — (1,3,3) 検証ログ（m=4..38・
  出版一致 24 点 + 内部整合・完備スパン表 s=2..37・perU
  ヒストグラム付き）。
- `output/span133_table.json` — 完備スパン表（s=2..37・
  ncls/A(s)/perU ヒストグラム・K2081）。

## 再現手順

```sh
node scripts/profile_counter.js            # MMIN=4 MMAX=30 VAL=1 で出版値検証
MMIN=31 MMAX=54 node scripts/profile_counter.js       # 拡張
MMIN=55 MMAX=100 node scripts/profile_counter.js      # 予測照合
MMIN=54 MMAX=54 DUMP=1 node scripts/profile_counter.js # クラスダンプ
node scripts/coef_extract.js               # γ 表の m 独立性
node scripts/gamma_reconstruct.js          # m=31..54 再構成 ALL PASS
node scripts/template_equation2.js         # 方程式・密度・C(m) 予測
node scripts/atom_arithmetic.js            # 211 閉形式 81846 ケース
node scripts/comp3_closed.js               # comp3 閉形式 m=4..30
node scripts/reform_check.js               # x^2+y^2+4=u^2 全単射
node scripts/surface_unify.js               # 曲面統一（クラス表+T122）
node scripts/growth_analysis.js            # N(X)・T122/m^2 成長則
node scripts/fprime_surface.js            # f′ 族の型分解（130 クラス）
node scripts/fprime_enumerate2.js       # f′(m) 予測と fp 全点照合
XS=1000,20000,100000,1000000,10000000 node scripts/density_analysis.js # 密度定数（K2073）
XS=1000,100000,10000000 node scripts/density_analysis2.js # f′ 族密度（K2074）
TABLE=1000000 node scripts/density_analysis2.js          # span 表+f′ 収束系列
XS=1000,20000,100000,1000000,10000000 node scripts/density_analysis3.js # (1,2,2) 族密度（K2075）
TABLE=1000000 node scripts/density_analysis3.js          # span 表+T 収束系列
SMAX=4000 MMAX=2000 node scripts/tblock_trajectory.js   # contrib*m^3 軌跡（K2076 T6g）
SMAX=11000 MMAX=10000 node scripts/tblock_trajectory.js  # 拡張軌跡 m=10^4
SMAX=1000000 MMAX=1000000 node scripts/tblock_trajectory.js # 拡張軌跡 m=10^6
MMIN=100 MMAX=100 DUMP=1 node scripts/profile_counter.js # m=100 クラスダンプ
node scripts/span100_check.js output/classes_100.json 100  # 全スパン表 <=99 照合
node scripts/construct_check.js output/classes_100.json 100 # 構成全単射
python3 scripts/ie_tier_analysis.py            # IE 階層ブッキング検証（K2076）
MMIN=31 MMAX=35 node scripts/verify_q4_delta3_fast.js # 重い δ₃（数時間）
MMIN=7 MMAX=26 node scripts/counter123.js        # (1,2,3) 検証（出版値・K2076 T6h）
MMAX=20 node scripts/atomdump123.js              # (1,2,3) 原子ヒストグラム
BMAX=3000 node scripts/comp0search.js             # comp0 Diophantine 探索
MMIN=7 MMAX=26 DUMPCLASSES=output/classes123_26.json node scripts/counter123.js  # (1,2,3) クラスダンプ (m<=26)
MMIN=61 MMAX=61 DUMPCLASSES=output/classes123_61.json node scripts/counter123.js  # m=61 クラスダンプ
CHECKM=26 node scripts/syscheck123.js output/classes123_26.json  # 3 系特徴付け forward+converse（CHECKT は syscheck123.log）
CHECKM=61 node scripts/syscheck123.js output/classes123_61.json  # 同上 (m=61)
PREDM=100 node scripts/syscheck123.js              # スパン表 <=99・T(100) 予測・次期流入
node scripts/gen123.js --selfcheck 130           # 因数分解 vs 判別式パス一致
node scripts/gen123.js --cmp output/classes123_61.json  # 因数分解パス vs ダンプ
node scripts/gen123.js --table 30000             # 完備スパン表 <=30000
node scripts/fam123.js verify                    # 8 族 k<=100 全検証
node scripts/fam123.js exhaust 30000             # 疲労性: 8 族 vs 因数分解列挙
node scripts/fampredict123.js                    # 族帰属表・次期流入予測
MMIN=4 MMAX=26 node scripts/counter133.js        # (1,3,3) 検証（出版値・K2081）
MMIN=4 MMAX=32 DUMPCLASSES=output/classes133_32.json node scripts/counter133.js  # (1,3,3) m<=32 クラスダンプ（~4 分）
MMIN=36 MMAX=38 DUMPCLASSES=output/classes133_38ext.json node scripts/counter133.js  # スパン表 s<=37（~4.5 分）
python3 scripts/analyze133.py                    # 階段恒等式・contrib·m⁴ 軌跡
python3 scripts/analyze133.py output/classes133_38ext.json  # + (0,0,1) シグネチャ分類
```

## エピステミック状態

- 構造カウンター: m=4..30 で出版 perProfile と全一致（ALL PASS）、
  m=31..100 は方程式予測（C(m)・T(1,2,2)・f′）と全点一致
  （m=77..79・93..100 は 2026-12-10 の counter_77_79.log・
  counter_93_100.log で完結・80..92 はセッションログ追記 6）。
- 方程式 ⟺ テンプレート: k≤53 ダンプ一致、k≤200 per-U 直接検証、
  C(m) 予測 m=55..68 一致。k>200 は予測。
- 曲面統一: (1,2,2) クラス表 span≤53 ダンプ一致・T(1,2,2) は
  m=31..100 全点一致（2026-12-10 にライブ照合完了・予測は解消）。
- γ 表: m=30/50/54 検証済み。span>53 は未観測。
- 解密度（K2073）: D(X)/X → c = 5·asinh(1)/(4√2π) ≈ 0.2479734 は
  予想+強い数値検証（H(10⁷)/X = 0.247974・D(10⁷)/X = 0.247951。
  全単射・Euler 積留数・窓積分は厳密）。C(m) ~ cm²・
  T(2,1,2) ~ 4.95947m² はこの予想の帰結。旧経験則 0.2475・4.95
  は中間スケールの値。~~N(X) ~ 1.05X・T122/m² → 5.2 は引き続き
  経験則（未解決）~~（→ K2075 で解決: β ≈ 1.0475・5β ≈ 5.2377）。
- f′ 族密度（K2074）: α_M = 5·ln2/π ≈ 1.1031780（Type M クラス
  密度）・α_O = 25·ln2/(8π) ≈ 0.6894863（Type O 解密度）・
  f′/m² → 45·ln2/(8π) ≈ 1.2410753 は予想+強い数値検証
  （H_M(10⁷)/X = 1.103179・H_O(10⁷)/X = 0.689486 が解析定数と
  10⁻⁶ 一致・N/X は ±10⁻⁴ 振動収束・f′(10⁶)/m² = 1.241046・
  分岐比 A/B = 2/3 = C_odd/C_all）。span 簡約・窓導出・窓積分・
  Euler 積留数は厳密。構造カウンター m=80..86 はライブ照合済み
  （9 チェック全点 PASS・m=87..100 は実行中）。
- (1,2,2) 族密度（K2075）: β = (5/(2π))(asinh(1)/√2+ln2) ≈
  1.0475359・T(1,2,2)/m² → 5β ≈ 5.2376794 は予想+強い数値検証
  （H_N(10⁷)/X = 1.047535 が解析定数と 10⁻⁶ 一致・N/X は
  ±10⁻⁴ 振動収束・窓積分 ln2/2 は θ 形数値積分で 9 桁一致・
  T(10⁶)/m² = 5.237522）。span 分解 N = 2B′+2D+P・窓導出・
  窓積分・Euler 積留数は厳密。IE 第 2 階層 16.6759 は 3 予想
  （c・f′・β）の合成で経験則成分ゼロ。構造カウンターは
  m=80..92 までライブ照合（m=93..100 実行中）。
- IE 階層ブッキング（K2076・同セッションアメンド済み）:
  weight-assembly 恒等式・定理 A/B は m=4..26 全点で厳密機械検証
  （Fraction 演算・出版 δ₃ の全桁再構成）。出版チェーンの重み・
  階層の誤りを訂正: K2071 の t ブロック重み 216/m⁶ は
  108/(m³(m−1)²)) の取り違え（寄与は Θ(m⁻³)）・K2074/K2075 の
  「IE 第 2 階層定数 16.6759」は m⁻³（t ブロック 1666.96）と
  m⁻⁴（f′+394c = 21371.6）の混屬。訂正後
  δ₃ = 13.5/m² + [1667+18(+未解決 ~0..350)]/m³ +
  [21372+~59200..65100+~90]/m⁴ + O(m⁻⁵) → δ₃·m³ 転反点
  m* ≈ 77-82（K2068 の 45-55 から更新・予測）。アメンド:
  (1,2,3) は m⁻⁵ でなく m⁻⁴ スケール ~90/m⁴（増分のスパン階段
  16→20→24→36→40・ただし m=32 で contrib·m⁴ が下降に転換し
  究極階層はスパン流入依存で未確定）。アメンド 5（m=32 拡張・
  重い検証器 perProfile・C1x/C2x 厳密 PASS）: t ブロック (1,2,2)
  の contrib·m³ は 1479 に安定化 → m⁻³ 階層を確認。アメンド 6
  （T6e コリジェンダム + T6f 精密化）: 確認されたのは階層のみで
  定数は 1480 スケール（T/(m−1)² = 13.7・密度予想 15.43 の 11% 下）。
  1667 への収束自体は K2075 のスパン公式検証（T/m² が 10⁶ で
  限界と 1.6·10⁻⁴）で確立済みで、m=32 の 1480 は有限サイズ効果・
  1666.96 のブッキングは K2075 と同強度で維持。スパン階段計数の多項式
  フィットは窓不安定（主係数が窓縮小で 15.40→2.46 に漂流）・
  頑健なのは階層指標のみ。大クラスの m⁻³ 成分は m ≤ 32 では
  識別不能（~0..350 は上界・(2,3,3) の deg-5 フィットは lead≈0
  を好み純 m⁻⁴ への弱い証拠）。大クラスの m⁻³ 推定は全て下へ
  ドリフト（計数側 a も 20-60% 下落）。κ₄ は 80000-91000（窓依存）。
  階層分類・フィットは m≤32 の経験則。アメンド 8（T6g・
  tblock_trajectory.js）: contrib·m³ = 2160(A+C)/(m−1)² の厳密軌跡
  （V1/V2/V3 ALL PASS・m=26/32 は出版値 1486/1479 と一致）:
  m=26..10⁶ で 1486.080(26) → 1478.672(33) → 1483.636(34・
  スパン 33 流入で上昇転換・次課題 3 は YES) → 1562.975(100) →
  1664.315(10⁴) → 1666.921(10⁶)・限界 1666.9614 との差 0.04 @10⁶。
  A/m² → β/2・C/m² → c で密度ブッキング 2160(β/2+c) = 1666.96 と
  一致・m ≤ 10⁴ では C 側（テンプレート族）の相対ギャップが一貫して
  大きい。m ≤ 100 はスパン表 ≤99 経由の厳密値（スパン表は
  T(1,2,2)(77..100) のライブ一致で推移的に機械検証済み）・
  100 < m ≤ 10⁶ は曲面特徴付け条件付き。
  クラスダンプ検証（同日第 2 セッション）: m=76（432）と m=100（590）
  で全スパン表 ≤ m−1 が曲面予測と完全一致（span100_check.js・
  0 不一致）・(1,2,2) クラスは構成全単射でクラスキー単位まで機械
  検証済み（construct_check.js・102↔102・K < u 解を含む）。全 m での
  全単射は紙証明レベル（per-U 補題の整備は次課題）。
- アメンド 9（T6h・counter123.js）: (1,2,3) の comp1 厳密性は紙証明
  レベルの全称証明（行割当・行高さ・実数列非依存・K2076 アメンド 9 に
  スキーマ）で、結論は m=7..26 全列挙（出版 perProfile 全点一致・
  comp2/comp3 ≡ 0）と comp0 Diophantine 探索（|b| ≤ 3000・0 解）で
  機械確認。per-U トリプル数 = 1 は m ≤ 20 直接 + m ≤ 26 クラス一貫の
  機械検証（全称主張せず・m ≤ 100 拡張実行中）。T(1,2,3)(m) =
  Σn(s)(m−s) はこの機械検証範囲で厳密。
- アメンド 10（T6i・syscheck123.js）: 3 系特徴付けの導出は代数
  （type-X 円方程式の c = 0 正規化）で、「系の解 ⟹ トリプル持ち
  クラス」は無条件。「クラス ⟹ 系の解」は 2 原子アンザッツに依存し
  m ≤ 61 で両方向機械検証（forward ALL PASS・converse EXACT MATCH・
  per-key T(26)/T(61) CROSS-CHECK PASS・全称主張しない）。
  スパン 87/99/102/123 と T(1,2,3)(100) = 4292 は予測（R = 130 列挙・
  SIGNATURE 64/64・m = 100 実行完了後に直接検証・2026-12-10 の
  環境リセットで m ≈ 72 までの実行が消失し同日再開）。
- アメンド 11（T6j・gen123.js / fam123.js）: 因数分解パラメトライゼー
  ションは無条件の代数。8 族がクラスの無限族であることは機械支援
  証明（各恒等式は高々 3 基底の指数多項式 = 次数 ≤ 3 の線形漸化式
  なので 4 連続 k の検証が全 k を含意・k ≤ 100 を BigInt で検証）。
  「8 族 + スポラディックですべて」の疲労性はスパン ≤ 3·10⁴ の
  全列挙との一致のみ（2 列挙パスは独立だがアンザッツ条件下・
  予想として扱う）。30000 超の流入は予測。
- アメンド 18（K2081・counter133.js / analyze133.py）: (1,3,3)
  ドライバー完備性（有効 211 を含む全ユニオンの訪問・min-key
  正準訪問でちょうど 1 回計上）は counter123.js と同一スキーマの
  紙証明レベル議論 + 出版値一致（m=4..26 + 32 の 24 点）・
  類数恒等（m − span・全 104012 クラス）・階段再構成（全 m）に
  よる機械確認。comp3 不可能性は全称証明（紙・220 の行構造）+
  全 m 機械検証。準多項式否定は m=4..26 の有限厳密結果
  （高次数・長周期への外挿は構造的証拠どまり）。m=27..31・
  33..38 の T 値は単一ソース（内部整合のみ・重い検証器
  m=33..35 との交叉検証は次課題）。A(s) = Θ(s)・contrib·m⁴
  収束 ~8130・κ₄((1,3,3)) ≈ 0 は m ≤ 38 の経験則で全称主張
  しない。(0,0,1) シグネチャ分類は記述的（スパン 37 のみ
  機械集計・族パラメータ化は次課題）。
