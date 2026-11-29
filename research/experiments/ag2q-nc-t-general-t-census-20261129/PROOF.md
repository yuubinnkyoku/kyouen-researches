# PROOF — NC_t^hyp の一般t閉形式と q=8 t=6..9 全数検証 (K1434, 2026-11-29)

宣言: `research/log/2026-11-29-ag2q-nc-t-general-t-census-K1434-declaration.md`
(宣言commit `39bbd379`、HEAD pin `b9e1543e`)。

## 0. 設定

- NC_t^hyp(q): ある hyperoval に含まれ、かつどの conic にも含まれない AG(2,q) の t-cap の個数
  (K1433 の NC_6^hyp の t への拡張)。t-set ⊆ arc は自動的に cap。
- 既知: t ≤ 5 では NC_t = 0。本 item は 6 ≤ t ≤ q+1 を扱う。

## 1. 主定理T1 [CONDITIONAL・一般偶数q・6≤t≤q+1]

**NC_t^hyp(q) = q³(q−1)²/2 · C(q+1, t−1) + q³(q²−1)/2 · C(q−1, t−1)**

条件は K1433 §7 と同一 (全 hyperoval 正則・hyperoval 内 conic 一意・t-set の hyperoval 包含一意)。
q ≥ 16 では不正則 hyperoval が存在するため本式は主張しない (K1433 と同様)。

導出 (K1433 §3 の t=6 議論の逐語的拡張):
1. hyperoval H = C ∪ {n} (正則)。アフィン t-set S ⊆ H は n ∈ S で二分される。
   - n ∉ S ⟹ S ⊆ C∩AG ⟹ S は conic C に含まれる (conic型・NC_t に不参加)。
   - n ∈ S: S = {n} ∪ S', S' ⊆ C∩AG, |S'| = t−1 ≥ 5。
2. nucleus型 S は conic を含まない: S ⊆ conic C' とすると |C ∩ C'| ≥ |S'| ≥ 5 > 4。
   非退化 conic 同士の交点は高々4 (Bézout・既約性) ⟹ C' = C ⟹ n ∈ C で L1 に矛盾。
3. nucleus の位置 (L1): |C∩ℓ∞| = 1 (k = q) の class は n ∈ ℓ∞ でアフィン t-set なし。
   k = q+1 (kinf=0) の class 個数 q³(q−1)²/2、k = q−1 (kinf=2) の class 個数 q³(q²−1)/2
   (K1429 char-free N_i)。寄与は C(k, t−1)。
4. 包含一意性: 同じ t-set が2つの hyperoval に nucleus型として含まれるなら
   |C∩C'| ≥ t−1 ≥ 5 > 4 ⟹ C = C' ⟹ n = n'。conic型と nucleus型の交わりも 2 と同じ論法で空。
   よって集合の個数 = 項の和。∎

## 2. 主定理T2 [EXHAUSTIVE q=8・t=6,7,8,9]

出版済み census (`out/hyperovals.txt`, 32,704行, sha 5079a533…) を入力に
(本 kit は K1433 src/ と独立の pure Python 実装):

- 各 hyperoval の nucleus を独立再特定: 各点 p を除いた9点のうち5点に conic を適合
  (GF(8) で 5×6 連立一次の kernel)・残り4点が乗るか検証、候補がちょうど1つ。
  これ自体が T1 (K1433 正則性) の独立再検証になっている。
- class 計数: k=9: 12,544 / k=8: 4,032 / k=9: 12,544... → k=9: 12,544, k=8: 4,032, k=7: 16,128、
  nucleus アフィン: k=9 全数・k=7 全数・k=8 ゼロ (L1 と整合)。
- nucleus型 t-set を全列挙し、pack された int key で global 多重度を検証:
  **全 t (6..9) で max_multiplicity = 1**。
- conic型 t-set (各 conic の C∩AG の t-subset 全て) との共通部分: **全 t で空**。
- conic型の unique 計数も多重度1 (C(k,t) の和と一致)。

結果 (すべて予測 (=閉形式) と厳密一致):

| t | NC_t^hyp(8) | conic型 |
|---|---|---|
| 6 | 1,919,232 | 1,279,488 |
| 7 | 1,166,592 | 499,968 |
| 8 | 467,712 | 116,928 |
| 9 | 112,896 | 12,544 |

t=6 の 1,919,232 は K1433/K1421/K1429 出版値との較正 (零逸脱)。

## 3. q=4 対照 [EXHAUSTIVE]

- 168 hyperoval・1,008 conic・各 hyperoval はちょうど6通りの (conic, nucleus) 正則表現
  (表現多重度6、K1433 §6 と一致)。
- t=6: nucleus型は counted 288 = 6×48、unique 48 = #AG6(4)、conic型との交わり空。
  項の和 (=条件つき式の t=6 値 288) は集合数の6倍 — q=4 では包含一意性が崩れることを全t構造で再確認。
- t=4,5 (t−1 < 5 で Bézout が効かない領域): nucleus型の counted/unique = 4 (t=4)・5 (t=5) で
  すべて conic型に一致 (unique = conic_type_unique = intersection)。
  これは「t ≤ 5 では nucleus型であっても conic に含まれて NC_t = 0」という既知事実の
  q=4 での具体的な現れとして記録する (既知 NC_t = 0 とは独立には再証明しない範囲で 正確には:
  本実験が示すのは q=4 の nucleus型 t-set がすべて何らかの conic に含まれること)。

## 4. 開示 (宣言からの偏差)

1. **宣言に記載した conic型 t=8 の対照予測 483,840 は宣言時の算術誤り**。
   正しい値は 12,544·C(9,8)+4,032·C(8,8) = 116,928 (C(9,8)=9 を C(9,7)=36 と取り違え)。
   スクリプトの期待値 exp_conic は正しい式で書かれており、機械結果 116,928 と一致。
   主張である NC_t 側 (t=6..9) の予測はすべて正確だった。
2. q=4 の t=4,5 は宣言では「全tで multiplicity 6」と書いたが、正確には
   hyperoval 表現多重度は 6 のまま、t-set の (C,n,S) による数え上げ多重度は 4 (t=4)・5 (t=5)。
   PASS 基準を「counted % 6 == 0 (t=4,5)」「counted == 6×unique ∧ unique = 48 ∧ conic型と非交 (t=6)」
   に修正した。t=6 の主張には影響しない。
3. 開発中バグ: lines_of の (0,1,0) 点 id 計算を n²+n−1 としていた (正しくは n²+n)。
   q8 run が class 計数で fail-close 検出 → 修正。fail-close 設計どおり。

## 5. 主張しないこと

- AG(2,8) の全 t-cap 総数 (t ≥ 7) は列挙していない。NC_t^hyp は hyperoval 包含集合のみの計数。
  (t ≥ 7 の conic型・nucleus型に「含まれない」AG t-cap の存在には本 item は触れない。)
- 中間層ゼロの一般偶数q化・q ≥ 16 への適用は主張しない。
- 標準11×11空盤・19 roots・二石root・第三手・S2・全 closure class は全時点 UNKNOWN・verdict 不消費。

## 6. 検証体制

- 実装: pure Python (`src/nc_t_census.py`)。GF(8)/GF(4) を多項式乗算から構築、
  PG(2,q) の直線・conic・nucleus を K1433 C++ 実装と独立に再構成。
- 決定性: 2連続実行で `out/nc_t_census.json` byte-identical (`expected_sha256.txt`)。
- 入力は出版 census byte のみ (sha pin 5079a533…)。fresh_run.sh は raw CDN から pin 付きで取得。

## 7. Addendum: t = q+2 (=10) と範囲延長、q=16 正則分の予測

- **[EXHAUSTIVE q=8・t=10]**: NC_10^hyp(8) = 12,544 (counted=unique=12,544・多重度1・conic型なし)。
  t=10 のアフィン集合は完全アフィンhyperovalそのもの (k=q+1 class のみから C(9,9)=1)。
  K1421/K1424 の完全サイズ10 cap 12,544 と一致。一般式の適用範囲は **6 ≤ t ≤ q+2**
  (t=q+2 は k=q+1 class のみ・C(q+1,q+1)=1)。K1434 宣言の「t ≤ q+1」は過少主張であった (誤りではない)。
- **[PREDICTION・q=16 正則分]**: PG(2,16) の全 1,048,320 conic は既に全数機械確認済み (K1433 addendum:
  |C∩AG|=15/16/17 が 522,240/65,280/460,800・k=16 は nucleus∈ℓ∞)。
  正則hyperoval分の寄与は一般式から
  NC_t^hyp,reg(16) = 522,240·C(15,t−1) + 460,800·C(17,t−1) (t=6..18:
  4,419,717,120 / 8,316,672,000 / 12,322,252,800 / 14,562,662,400 / 13,815,859,200 /
  10,529,925,120 / 6,415,718,400 / 3,089,049,600 / 1,151,539,200 / 321,177,600 /
  63,191,040 / 7,833,600 / 460,800)。
  これは q=16 の NC_t^hyp 全数の**下界** (正則分)。総数は不正則hyperovalの寄与が加算され得る
  (正則分の t-set が不正則hyperovalにも含まれる場合は重複し総数は和未満になり得る点に注意)。
  q=16 census lane の較正目標として記録する。多重度1・conic非包含の議論 (Bézout) は正則分内で
  q=16 にもそのまま成立する (証明済み・有限検査はt=6のq=16全数は未実施で将来課題)。
- 標準11×11空盤・19 roots・二石root・第三手・S2・全closure class は全時点UNKNOWN・verdict不消費。
