# K1429: 円錐pencil cap 計数の偶数q拡張・標数自由化

実験dir: `research/experiments/ag2q-evenchar-conic-cap-counting-charfree-20261129/`
宣言: `d967484e` (HEAD pin `e4fe0242`,
log `research/log/2026-11-29-ag2q-evenchar-conic-cap-counting-charfree-K1429-declaration.md`)。
K1428 の開放問題「偶数qでは Segre の q-arc⊂conic が成り立たない (hyperoval が存在する)ため
L1-L3/T1/T2 のどこまで生きるか」に完全回答する: **すべて生きる**。
N_i の閉形式は標数自由であり、L1/L2/L3/T1/T2 は全素数冪 q≥3 で成立する。
さらに偶数q特有の t=6 スロット (q=4, 8) の全数分類を行う。

## 0. 記号 (K1428 と同一)

- AG(2,q): 素数冪 q のアフィン平面。cap: 3点共線を含まない点集合。
- N_i := ℓ_∞ が external / tangent / secant となる非退化円錐の個数 (i = 0, 1, 2)。
- conic(t) := N_0·C(q+1,t) + N_1·C(q,t) + N_2·C(q−1,t)。
- NC_t(q) := (# t-cap) − conic(t)。

## 1. 定理A [PROVEN・標数自由・全素数冪 q≥3]

N_0 = q³(q−1)²/2、N_1 = q²(q²−1)、N_2 = q³(q²−1)/2、N_0+N_1+N_2 = q⁵−q²。

証明方針 (K1422/K1428 の奇数q議論の偶標数適用可能性の確認):

1. **総数**: 非退化円錐の PGL(3,q)-軌道計算は標数自由: |PGL(3,q)| = q³(q²−1)(q³−1)、
   非退化円錐の安定化群は PGL(2,q) ⋊ (偶標数で現れる) elation 群を含み位数 2q·|PGL(2,q)|。
   商は全標数で q⁵−q² (機械検査: q=4,8,16 の円錐census総数が正確に一致)。
2. **N_1 (tangent)**: ℓ_∞ の固定点 P で接する円錐の正規形は X²+dXZ+eYZ+fZ²
   (ℓ_∞ 制限 = X²、接点 (0:1:0))。勾配 (dZ, eZ, dX+eY) の同時零点:
   e≠0 なら Z=0 → dX+eY = e ≠ 0 (点 (0:1:0)) で矛盾し非退化。
   e=0 なら (0:1:0) 自身が特異点 (d≠0 のとき)、d=0 かつ f が平方のとき
   X²+fZ² = (X+√f·Z)² の二重直線。よって非退化 ⟺ e≠0。
   固定接点あたり q²(q−1) 個、接点は q+1 個 → N_1 = (q+1)q²(q−1) = q²(q²−1)。
3. **N_2 (secant)**: ℓ_∞ の2点 (1:0:0),(0:1:0) を通る円錐の正規形は
   XY+dXZ+eYZ+fZ² (b=1)。勾配 (Y+dZ, X+eZ, dX+eY) の同時零点:
   X = eZ, Y = dZ と解き、F = (ed+f)Z²。よって特異点 (e:d:1) が存在 ⟺ f = de、
   非退化 ⟺ f ≠ de。固定2点あたり q³ − q² = q²(q−1) 個、点対は C(q+1,2) 個 →
   N_2 = q(q+1)/2 · q²(q−1) = q³(q²−1)/2。
4. N_0 = 総数 − N_1 − N_2 = q³(q−1)²/2。∎

**機械検査**: `kit/normal_forms.js` が q=4,8,16 で全 (d,e,f) ∈ GF(q)³ を
PG 全点走査の勾配判定と突き合わせ、e≠0 / f≠de の判定基準と個数
q²(q−1) を完全確認 (`out/normal_forms.json`)。
`kit/conic_enum.js` は独立に正規化2次形式全走査で N_i を計数し
q=4: [288,240,480]、q=8: [12544,4032,16128]、q=16: [460800,65280,522240] に一致
(`out/conic_census.json`)。
Python 独立検証器 `kit/verify_k1429.py` V1 は桁ごと多項式環 GF(2^h)・非退化判定は
「零点数 = q+1 かつ二重直線でない (交叉係数 b,d,e がすべて 0 ⟺ 平方)」という
完全に異なる方法で q=4,8 を再現 (`out/verify_k1429.json`)。

## 2. 定理B [PROVEN・標数自由・全素数冪 q≥3]

K1428 の L1/L2/L3 と定理Aを合わせ、T1/T2 は全素数冪で成立:

- **L1/L2/L3** [標数自由・K1428]: m_3 = (q−1)²、m_4 = q−2 (q≥3)、5-cap の円錐は一意。
  証明は線形代数 (斉次2次形式の空間の次元と評価汎関数の独立性) のみで、
  標数に依存しない (K1428 §1-2)。
- **T2**: #3-caps = C(q²,3) − q(q+1)C(q,3) = conic(3)/(q−1)²、
  #4-caps = conic(4)/(q−2)、#5-caps = conic(5)、NC_t = 0 (t ≤ 5)。
- **T1**: conic(t) 計数は t ≤ 5 で cap 側からの単射性 (L3) により標数自由。
  (t ≥ q の Segre「q-arc⊂conic」は奇数q限定のままで、偶数qの t=6, q=8 hyperoval 分類は§4参照。)

**機械検査 (全数)**:
- `kit/census.js`: AG cap census。q=4: [1,16,120,480,840,288,48]、
  q=8: [1,64,2016,37632,404544,2145024,4158336,1666560,584640,125440,12544]
  (q=8 は K1421 出版 per_k と全セル一致)。
- `kit/mult_check.js`: 多重度一様性の全数検査。q=4: 480/840/288 個すべての 3/4/5-cap が
  m=9/2/1、q=8: 37,632/404,544/2,145,024 個すべてが m=49/6/1、違反0 (`out/mult_check.json`)。
- Python V2 (q=4 全 cap census、DFS なしの直接拡張列挙)・V4 (q=8 #3/#4-caps を
  DFS なしの直接計数: C(64,3)−共線triples = 37,632、C(64,4) 全走査 = 404,544) が一致。

## 3. t=6 はどこで壊れるか: 偶数qの三分岐 [EXHAUSTIVE・q=4,8]

奇数qでは Segre により6-cap のかなりの部分が conic-contained だが、偶数qでは
hyperoval (PG(2,q) の (q+2)-arc) が新たな包含先になる。q=4, 8 で全数分類した:

**q=4** (`kit/classify6.js` q4): PG(2,4) の hyperoval 総数 168 (古典値と一致)。
AG(2,4) の6-cap は 48 個 (NC_6(4) = 48、conic(6) = 0 なので全6-cap が非conic)、
**48個すべてがhyperovalに含まれる**。中間サイズ・完全6-arc は存在しない。

**q=8** (`kit/classify6.js` q8、6-cap 4,158,336 個の全数三分岐):
- conic 内: 1,279,488 (= conic(6) と一致)
- hyperoval 内 (非conic): 1,919,232
- 中間 (7..9-arc まで拡張可、10 不可): **ちょうど 0**
- PG(2,8) 完全6-arc (いかなる7-arc にも含まれない): 959,616。
  **全数が AG-maximal** (アフィン点を1点も追加できず)、K1421 の AG 最大6-cap 数
  (=完全PG 6-arc のアフィン部分としての計数) と正確に一致。

すなわち偶数qの6-cap は「conic ⊂ hyperoval ⊃ 完全6-arc」の3層に**空きなく**分かれ、
中間層がない。q=4 では完全6-arc 層が消え、q=8 では3層すべてが現れる。

**witness** [VERIFIED]: 完全6-arc の例 (point id = y·8+x, GF(8)=GF(2)[t]/(t³+t+1),
modulus 0xB):
[6,9,10,34,35,46], [11,32,48,53,59,62], [22,29,31,37,55,60], [16,29,33,43,58,61],
[9,37,47,50,58,62]。
Node DFS と Python V5 (cap 性・全conic 非包含・PG 73点全走査による完全性・AG-maximal) の
両方が検証 (`out/classify6_q8.json` witnessChecks、`out/verify_k1429.json` V5)。

**[HEURISTIC]**: 非conic 6-cap の seed 42・10,000 標本 (`kit/sample_q8.js`) での
最大 PG-arc 拡張サイズは {6: 3341, 10: 6659} の二値のみ、中間7..9 は標本ゼロ
(`out/sample_q8.json`)。上の全数分類がこれを厳密に裏付ける。

## 4. 開放問題 (次の高速レーン候補)

1. **中間層ゼロの全称化**: q=8 で「6-cap が7..9-arc に拡張できるが hyperoval に入らない」
   ケースが全数0。これは一般偶数qで成り立つか? (q ≥ 16 は cap census が重く高速レーン外。
   構造補題候補: 6-arc を含む minimal arc の minimal complete arc は 6 か q+2 かの二値、
   という Projective Tallini カテゴリとの関係。)
2. **NC_6(q) の閉形式**: q=8 で NC_6 = #6-cap − conic(6) = 4,158,336 − 1,279,488 = 2,878,848。
   これを hyperoval 計数と完全6-arc 計数に分解する閉形式 (hyperoval を含む6-subset の
   数え上げは軌道計算で可能な見込み: hyperoval の6-subset はすべて cap であることを
   q=8 全数で確認済み)。
3. **完全6-arc の計数理論**: 959,616 = 2,878,848 − 1,919,232 の導出を PG(2,q) の
   complete arc 計数 (Glynn らの結果との関係) から独立に導けるか。
4. **q=16**: 円錐census N=[460800,65280,522240] は確定済み。cap census は長期レーン。
5. **奇数qとの統一**: K1428 が示した t=8, q=9 での NC>0 と、偶数qでの hyperoval 層を
   「ℓ_∞ を含む arc 拡張」として統一する枠組み。

## 5. バグ開示 (開発過程・結果への影響評価)

スクラッチ開発で見つかり修正したバグ。最終kitはすべて修正済みで、
Python 独立実装・byte再現性検査が別系統で同じ値を返すため最終結果への影響はない:

1. `evalF` 初期版で X² を a·x (2次のべきを落とす) と計算していた。
2. `idOf` の z=0 正規化で y=0,z=0 の点を (1:0:0) に潰すべきところを
   (0:1:0) 側に潰すバグ (PG 点 id の一貫性を壊す)。
3. `inv` のべき指数バグ: g^(q−2−k) とすべきところを逆に実装。conic 側の
   クラス列挙は「一貫した非正規化代表」で動いていたため結果に無影響、
   PG 正規化側のみ影響 (修正済み)。
4. q8 標本分類で「最小到達サイズ」を記録していた (本来は最大到達サイズ。
   10→9→8→7 の降順判定に修正)。
5. `isCap` 初期版が自分自身の点をマスク検査に含め常に false を返していた。

## 6. 規約の遵守

- 定理A/Bのみ全称主張。三分岐・多重度・witness は q=4,8 の全数 [EXHAUSTIVE] であり
  一般qの主張ではない (§4 を参照)。
- 標準11×11空盤・19 roots・二石root・第三手・S2・全closure class は全時点 UNKNOWN・
  verdict 不消費 (本成果は有限幾何 bookkeeping のみ)。
- 出力の byte 再現性: `kit/fresh_run.sh` を2回実行し out/*.json の sha256 が
  全ファイル一致することを確認済み (`MANIFEST.json`)。
