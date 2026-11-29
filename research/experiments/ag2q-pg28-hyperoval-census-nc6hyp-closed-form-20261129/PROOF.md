# PROOF — PG(2,8) hyperoval全数census と NC_6^hyp(8) 閉形式 (K1433, 2026-11-29)

宣言: `research/log/2026-11-29-ag2q-pg28-hyperoval-census-nc6hyp-closed-form-K1433-declaration.md`
(HEAD pin `2a99c0bd`、宣言commit `0a40ab98`)。宣言からの偏差ゼロ (事前登録1〜10が全て確定)。

## 0. 記号と設定

- GF(8) = GF(2)[x]/(x³+x+1) (mod 0xB)。PG(2,8): 73点・73直線・各直線9点。
- 点id: アフィン (x,y,1) = x+8y ∈ {0..63}、無限遠 (1,t,0) = 64+t、(0,1,0) = 72。
- cap = 3点共線を含まない点集合 (AG は id<64 に制限)。arc = PG での cap。
- hyperoval = (q+2)-arc = 10-arc (偶数qでは (q+2)-arc は自動的に極大・完全)。
- 正則hyperoval = 円錐曲線 (conic) の9点 ∪ nucleus。
- nucleus: char 2 では conic の全接線が一点で交わる点 (下の補題L1)。
- NC_6^hyp(q): 「あるhyperovalに含まれるがどのconicにも含まれないAG 6-cap」の個数。
  q=8 の従来値 1,919,232 は K1421/K1429 で全数確定済み。

## 1. 補題L1 [PROVEN・標数2・一般q]

conic C (非退化2次形式の零点集合、q+1点) に対し:

(a) 各 P∈C の接線 (polar) t_P は B(P,v)=0 (B = f(u+v)+f(u)+f(v) の双線形部分) で与えられ、
    q+1 本の接線はすべて一点 N (nucleus) で交わる。N ∉ C。
(b) N を通る直線はちょうど q+1 本で、全て接線である。よって N∈ℓ (直線) ⟺ ℓ が C の接線。
(c) 系: N ∈ ℓ∞ ⟺ C が ℓ∞ に接する ⟺ |C∩ℓ∞| = 1。
    |C∩ℓ∞| ∈ {0,2} のとき N はアフィン。

証明: (a) は char 2 の polar 計算 (主実装・独立実装の両方で機械全数確認)。(b): 接線は N を通る q+1 本で、
N を通る直線も q+1 本だから一致。(c) は (b) の直接の帰結。∎

機械確認: q=8 で全 32,704 conic について nucleus を polar 交点として計算し、
(a) 第3接線上にあること・C 上にないことを確認、(c) k=9 (|C∩AG|=9): nucleus 全数アフィン、
k=8: 全数 ℓ∞ 上、k=7: 全数アフィン (`out/classify_summary.txt`)。q=4 でも同一パターン
(`out/q4_contrast.json`)。

## 2. 主定理T1 [EXHAUSTIVE q=8]: hyperoval全数と正則性

- **PG(2,8) の hyperoval はちょうど 32,704 個で、すべて正則**。
- 構成: (i) DFS (増加順・blocked-mask) で全 10-arc を列挙 → 32,704 個 (hyperovals.bin/txt, node計数は census_counts.txt)。
  (ii) 2次形式をスカラー違いで正規化して 37,449 個走査 → 零点数9・非二重直線 (全零点共線でない) で conic 32,704 個、
  各 conic に nucleus を付けて 10 点集合を構成 → 32,704 個すべて互いに異なり、すべて 10-arc。
- (i) と (ii) の集合が一致 (両方向包含を key 比較) ⟹ **全 10-arc が正則**、かつ hyperoval↔conic は全単射。
- 独立検証 (Python, `src/verify_indep.py` V1/V2): 別実装 (frozenset 直線・辞書式GF表) で
  census の 32,704 個がすべて 10-arc・重複なし、conic+nucleus 構成と集合一致、を再現。

## 3. 主定理T2 [EXHAUSTIVE q=8 + 組成]: 閉形式

**NC_6^hyp(8) = N₀·C(9,5) + N₂·C(7,5) = 12,544·126 + 16,128·21 = 1,580,544 + 338,688 = 1,919,232**

ここで N₀=12,544 (|C∩AG|=9 の conic 数)、N₁=4,032 (|C∩AG|=8)、N₂=16,128 (|C∩AG|=7)
(K1429 char-free N_i 公式と一致)。

導出:
1. hyperoval H = C ∪ {n} (T1)。H に含まれるアフィン6点集合 S は、n を含むかどうかで二分される。
   - n を含まない: S ⊆ C∩AG (conic型・既知クラス)。
   - n を含む: S = {n} ∪ (C∩AG の5点) — **nucleus型**。n∈ℓ∞ (k=8) ならアフィン6点集合は存在しない。
2. nucleus型は conic を含まない: 6点が conic C' 上なら |C∩C'| ≥ 5 > 4 (Bézout) ⟹ C'=C ⟹ n∈C で矛盾 (L1)。
3. 個数: k=9 conic (n アフィン) から C(9,5)=126、k=7 conic (n アフィン) から C(7,5)=21、k=8 から 0。
4. 一意性: (i) hyperoval 内の conic は一意 (C'⊆C∪{n} なら C'∩C ≥ 8 > 4 か C'⊆C ⟹ C'=C)。
   (ii) 6点集合の hyperoval 包含多重度は全数 1 (`out/classify_summary.txt` の hyp6 集計:
   entries 3,198,720 = unique 3,198,720、max_multiplicity 1、conic型 1,279,488 + nucleus型 1,919,232 + other 0)。
   よって集合としての個数は項の和に等しい。
5. 較正: 1,919,232 = K1421/K1429 の出版値 (hyperoval型非conic 6-cap) と零逸脱。
   また 1,279,488 = conic型 (K1429)・2,878,848 = NC_6(8) (K1432閉形式) と整合。

## 4. 主定理T3 [EXHAUSTIVE q=8]: AG(2,8) 6-cap partition の再導出

**#AG6(8) = 4,158,336 = conic型 1,279,488 + hyperoval(nucleus)型 1,919,232 + 完全 959,616 + 中間層 0**

- C++ DFS (blocked-mask・増加順) と Python 独立 DFS (8 chunk 合算) の両方で全数再導出 (`out/ag6_chunks_merged.json`)。
- 完全 = AG-maximal かつ PG-完全 (u=0): complete_but_pg_ext = 0 (無限遠点を追加できる完全6-capはゼロ)。
  K1424 の完全6-cap 959,616 (u=0) と一致。
- K1429 の「中間層 (7..9) ちょうど0」をhyperoval側から再確認: 不完全・非conic 6-cap はすべて nucleus型。
- 完全アフィンhyperoval = 12,544 = K1421/K1424 の完全サイズ10 cap 数と一致
  (k=9 conic + アフィンnucleus の正則hyperoval がちょうどこの class)。

## 5. 主定理T4 [EXHAUSTIVE q=8]: 軌道構造

- PGL(3,8) (位数 |GL(3,8)|/(q−1) = 511·504·448/7 = 16,482,816) の生成元
  {diag(λ,1,1) (λ=2), 3-cycle 置換, transvection I+E₁₂} によるBFSで、
  hyperoval の軌道は閉じて size 32,704・census に一致。
- 安定化群位数 = 16,482,816/32,704 = 504 = |PGL(2,8)| (conic 上の既約作用として実現)。
- 全 hyperoval が単一軌道 (全ての conic が PGL(3,8) で推移的であることと整合)。

## 6. q=4 対照 [EXHAUSTIVE] (`src/q4_contrast.py`, `out/q4_contrast.json`)

- PG(2,4): hyperoval 168 (古典値)・conic 1,008・**各hyperovalはちょうど6通りの (conic,nucleus) 表現を持つ**
  (表現多重度 6)・完全アフィンhyperoval 48 = #AG6(4) = 48 (すべてPG完全・K1424のu=0完全6-cap 48と一致)。
- つまり素朴な項の和 (288) は集合数 (48) の 6 倍。**一意性は q=8 で初めて成立**し、
  閉形式が「項の和=集合の個数」になるのは q=8 の構造的事実。
- nucleus 位置規則 (L1c) は q=4 でも同一 (k=3,5 でアフィン、k=4 で ℓ∞)。

## 7. 一般偶数qへの条件つき式 (過大主張の回避)

**NC_6^hyp(q) = q³(q−1)²/2 · C(q+1,5) + q³(q²−1)/2 · C(q−1,5)**

は「全hyperoval正則 + hyperoval内conic一意 + nucleus型6-capのhyperoval包含一意」の下で導出される。
これらの条件は q=8 で機械全数検証済み。**q≥16 では不正則hyperovalの存在が知られるため
本式は q≥16 では主張しない** (条件が崩れた場合の寄与は別課題)。q=4 では表現多重度6のため
項の和 (288) は集合数 (48) に一致しない。

## 8. 開発バグ (2件・宣言に開示済み)

1. `normId` が z≠0 の点を「最初の非零係数=1」で正規化し、アフィン代表 (x,y,1) の規約と不一致。
   nucleus 座標が不正 id になり fail-close。z=1 正規化に修正。
2. census 読み込みで `int buf[10]` に `fread(buf,1,10,...)`: 10バイト読み込みが最初の2.5要素を破壊し
   census 集合が 32,704 → 13,815 に潰れて fail-close 検出。`unsigned char` に修正。

両バグとも修正前に主張は一つも確定していない (fail-close 设计)。

## 9. 11×11 接続 (bookkeepingのみ)

AG(2,11) は奇数標数で hyperoval は存在しない。q=8 閉形式に 11×11 への直接適用はない。
標準11×11空盤・19 roots・二石root・第三手・S2・全closure class は全時点 UNKNOWN・verdict不消費。

## 10. 検証体制

- 主実装: C++ (zig 0.13.0, tarball sha `d45312e6…`)。census 1.4s・分類 4.9s。
- 独立検証: pure Python (`verify_indep.py`, 別GF表・frozenset直線・5段 V1..V4)。AG6 DFS 全数 23s。
- 2連続 fresh run で全ピン対象 (7+1ファイル) が byte-identical (`expected_sha256.txt`・
  wall_s 系の計時行を除く)。chunk中間ファイル (out/chunk_*.json, res_*.json) は非出版・fresh_runで再生成。

## 11. Addendum: 補題L1のq=16全数確認 [EXHAUSTIVE]

`src/l1_q16.cpp` (GF(16)=GF(2)[x]/(x⁴+x+1), mod 0x13)。PG(2,16) の全 1,048,320 conic
(= q²(q−1)(q²+q+1) = 256·15·273 = 1,048,320 ✓、2次形式スカラー違い1,118,481本から零点17個・非二重直線で特定) について:

- k = |C∩AG| ∈ {15,16,17}: 522,240 / 65,280 / 460,800 — **K1429 char-free N_i の q=16 出版値と完全一致**。
- **nucleus ∈ ℓ∞ ⟺ |C∩ℓ∞| = 1 が全conicで成立**: kinf=1 の conic 65,280 個はすべて nucleus が ℓ∞ 上、
  kinf≠1 の 983,040 個はすべて nucleus がアフィン。tangency/on-conic/norm の各failはゼロ。

これにより L1(c) の機械確認は **q=4, 8, 16 (偶数q ≤ 16 の全素数冪)** で全数成立。L1自体は標数2の全称証明 (§1)。

開発バグ (addendum分・1件): 初版は GF(16) の modulus に 0x25 (これは GF(2^5) 用) を誤用し、
体になっていない演算表で conic 13,056 個という不正計数を出して fail-close 検出。
正しい 0x13 (x⁴+x+1) に修正後に上記の全数PASS。GF modulus pin (e4:0x13/e5:0x25) の知識通り。
