# eps1-axis-lemma — 軸点 witness 定理・q0=2 転置対定理・鋭敏性（高速レーン 1245z・2026-12-18）

## 発見の経緯

K2616 の ε=1 予想（failure ⟹ witness 窓が上軸点を含む ⟹ M 平方）は
0900z センサス 1,245/1,245・948 witness レコード・fam20 63/63 という
強い有限証拠を持つが、証明は open だった。1110z セッションは
スプリット rest（m = ℓ^h p²）の 209/209 観測を追加し、resume 項目③
「ε=1 予想のスプリット側証明」を残した。

本セッションは family 個別のアプローチをやめ、**対称性から直接** ε=1 を
導くことを試みた。結果: q0=1 平方M クラスでは ε=1 は因数分解構造に
依らず一律に成立する（定理A）。証明は 3 要素の合成で、新しい深い技術は
不要である:

1. K2615 witness-window 定理（弦の存在）
2. 90° 回転不変性 ρ による水平化・180° による正号化
3. **軸点恒等式 m − t2 ≤ b**（b² = (m−t2)(m+t2) ≥ (m−t2)²・一行の初等不等式）

同時に、q0=2 の「type c/d が同一 M で対になる」センサス観測を
転置 τ(x,y) = (y,x) で全称化した（定理B）。

## 定理（詳細は proof.md）

### 定理A（軸点 witness 定理・全称・初等）

X ⊂ C_m、|X| ≥ 5、ρX = X（90° 回転不変）、(0,m) ∈ X、failure(X)
⟹ 水平 witness 弦 (±b, t2)（t2 > 0, 2b = W(X)）が存在しその窓が (0,m) を含む。

### 系1（q0=1・ε=1 の全称解決）

M = m² の q0=1 full circle クラスは定理A の仮定をすべて満たすので、
failure なら ε=1。fam20・不活性 rest・スプリット rest・サイズ12族・
任意の将来の q0=1 平方M failure に一律に適用。1110z resume 項目③ は閉じた。

### 系2（q0=1 における同値性）

q0=1 では ε=1 ⟺ failure ⟹ M 平方。ε=1 の残り全内容は
square-M 予想（非平方 M は failure しない）に帰着。

### 補題C（軸点恒等式・幾何・全称）

t2 > 0 の鏡映対弦の窓は幾何軸点 (0,m) のみを厳密に内部に含む
（(0,−m), (±m,0) は含まない）。t2 < 0 なら (0,−m) のみ。t2 = 0 の窓と
円の交点は 4 軸点のみ。

### 定理B（q0=2 転置対定理・全称・初等）

m 奇数の 2 コセット A = {x 奇, y 偶}（type d）/ B = {x 偶, y 奇}（type c）は
τ(x,y) = (y,x) で対応し、W(A) = W(B)、D(A) = D(B)、
failure(A) ⟺ failure(B)。witness 弦は h ↔ v 対応、窓点数は保存、
軸点 (0,±m) ∈ B ↔ (±m,0) ∈ A。センサス「type c/d 対」65 対観測の全称化。

### 鋭敏性（仮定の必要性）

- (a) X6 = {(±4,−3), (±3,−4), (0,−5), (0,5)} ⊂ C_5: W = D = 8 で failure だが
  (0,5) はどの witness 窓にも入らない（唯一の弦は t2 = −3）。ρ 不変でない。
  y-鏡映 X6flip は t2 = +3 で窓が (0,5) を含む。180° ステップが本質的。
- (b) m = 325, 493: X = A ∪ {(0,±m)}（type d コセット + 軸点）は failure のまま
  （W = D = 160 / 464）だが witness 弦は垂直のみで (0,m) はどの窓にも入らない。
  仮定 (ii) があっても (i) が必要。
- (c) m = 85, 255: 同じ構成では軸点追加が failure を破壊（W = 77 < D = 80 /
  W = 231 < D = 240）。軸点は無害ではない。

## 検証（有限機械・すべて不一致 0）

| 検証 | 範囲 | 内容 | 結果 |
|---|---|---|---|
| P1 (JS) | q0=1, m ≤ 500（268 クラス） | 独立列挙（exact sliding-window W/D）・90 failure が 0900z センサス（M ≤ 250,000 の q0=1 全件）と完全一致・全 90 件 topWindow/identityAllHpos/rhoCorrespondence・brute C(n,5) 再計算 116 件 | censusOnly=[] mineOnly=[] Wmis=0・90/90 ✓ |
| P2 (JS) | q0=2, m 奇 ≤ 500（286 クラス = 143 対） | 転置定理の直接検証・failure 4 対（m = 85, 255, 325, 493）がセンサス完全一致（W_p = 2·W_z）・B topWindow / A rightWindow / τ 対応・B の垂直のみ witness 0 件 | transposeMismatch=0 ✓ |
| P3/P3b (JS) | X6・X6flip・A+axis 構成 | brute C(n,5) 全再計算・witness 弦列挙・窓内容 | 全部一致 ✓ |
| P4 (JS) | 出版 chunk レコード 358 件（6 chunk） | q1 top 330/0・type c top 14/0・type d right 14/0・転置対照合 14/14 | 全部一致 ✓ |
| P6 (JS) | fam20/split 大規模直接検証 | m = 845 (W = D = 246)・m = 169 (非 failure)・m = 1681 (W = D = 1440)・m = 2969² = 8,814,961 (W = D = 2,735,040)・m = 5·2969² = 44,074,805 (非 failure) | 出版値完全一致・topWindow ✓・bruteOK ✓ |
| X1–X5 (Python) | m ≤ 100 / q0=2 m 奇 ≤ 99 | 定義からの総当たり独立実装・X1 19 failure・X2 24 対 transposeMismatch=0・X3–X5 JS との W/D 完全一致 | ALL_OK ✓ |
| 決定性 | 2 回実行 | byte-identical（elapsedMs 以外） | DETERMINISM_OK ✓ |

own-bug 2 件（開発中に発見・修正済み・最終実行は修正後のみ）:
① feasible() が sorted copy を破棄し minSpan5 が全面的に誤値 → 修正。
② P4 転置照合で両辺を転置していた・orientation フィールド未変換 → 修正。

## 制限・エピステミック状態

- 定理A・系1・系2・補題C・定理B は全称・初等・手証明（proof.md）。
  機械検証は有限支持であり、全称性の根拠ではない。
- 鋭敏性 (a)(b)(c) は有限構成だが「仮定を外せば結論は偽」の全称的主張の
  証拠（反例の存在証明）である。
- 残る open: ① square-M 予想（非平方 M は failure しない・q0=1 の ε=1 の
  残り全内容）② q0=2 向き残差（type c が垂直のみ witness を持ち得るか。
  持てないなら ε=1 は q0 ∈ {1,2} 平方M で完全に定理化）。
- 0900z proof.md の「ε=1 ⟺ 平方M 予想」の同値性は q0=1 では本キットで
  確定（系2）。q0=2 では (⟹) のみ自明で、(⟸) には向き残差が必要。
- 11×11 空盤は UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施
  （repo checkout なし・慣例開示）。

## ファイル

- `proof.md` — 定理A・系1/2・補題C・定理B・鋭敏性の手証明全文。
- `scripts/eps1_axis_lemma_check.js` — P1/P2/P3/P3b/P4/P6 検証本体
  （CHUNKS 環境変数で P4 chunk 指定・OUT で出力先）。
- `scripts/eps1_axis_lemma_xcheck.py` — Python 独立実装（X1–X5・総当たり）。
- `outputs/main-check.json` — 最新実行出力（P1–P6）。
- `outputs/main-check-run1.json` — 決定性比較用の第 1 回実行出力。
- `outputs/xcheck-python.json` — Python 出力。
- `MANIFEST-sha256` — 自己エントリ以外の全ファイル SHA-256。
