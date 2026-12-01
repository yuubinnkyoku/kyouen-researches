# w42: pencilインスタンスの直線交叉スペクトル定理（全称証明 + q=2..9 厳密適合）

2026-12-01。高速レーン w42。K1502 の残課題（hist 対称性の機構未説明）を解決。

## 主張（w42-PROOF.md が全称証明）

任意の素数冪 q、任意の pencilインスタンス (r, x0, T_1..T_k) に対して、
t.i. 直線 ℓ の交叉値 c(ℓ) = |ℓ∩B| の分布は:

- c = q−1: ちょうど1本（span(r,x0)。補題S1: ⟨r,x0⟩=0 より常に t.i.）
- c = q−k: ちょうど q 本（r を通る t.i. 直線から span(r,x0) を除いたもの）
- c = k: ちょうど q 本（x0 を通る t.i. 直線から span(r,x0) を除いたもの。
  全ての m_h\{r} に各1点ずつ当たる）
- c = 1: 残り NL−2q−1 本（A側 + m_i 1本のみに当たる M側シングルトン kq² 本）

証明は Sp(4,q) の直交ペア推移性で r=e0, x0=e3 と正規化し、
T_i = span((a_i,1,0,0), e3)、m_i = span(e0,(0,0,1,−a_i)) の明示座標で完結
（補題S1–S5 + 定理 + 系1–5）。

## 系（K1502 の観察の解決）

- 系2: 全体ヒストグラムは 2≤t≤q−2 で hist[t]=hist[q−t] が全称証明された
  （c=q−k bin と c=k bin が各インスタンス同数 q 本。端点は非対称）。
- 系3: signature(k)=signature(q−k)（q=5: 2種、q=7: 3種、q=8: 4種の観察を説明）。
- 系4: q=2 は全 bin が c=1 に潰れる（K1502 系A の再導出）。

## 機械検証

- per-set 完全走査: q=5（X=9,425、signature ちょうど2種・予測と完全一致）と
  q=7（X=175,175、3種・完全一致）。keys0 は本 kit の再列挙（w39gf.js、
  blocking 全件 bad=0、X は出版値と一致）。
- global 適合: 出版済み w41 linecheck ヒストグラム（q=2,3,4,8,9）が
  予測式と residual なしで厳密一致（spectrum_fit_global.txt、a_k 和は全て整数）。
- perK: k 別インスタンス総数 = per root (q²+q)·C(q,k) を実測確認。

## ファイル

- `w42-PROOF.md`: 完全証明（補題S1–S5、定理、系、検証、限界）。
- `persetall.js`: 0含有 distinct 族集合の per-set 交叉ヒストグラム署名走査器
  （keys0 + board を読む独立実装）。
- `outputs/perset_q5.txt`: q=5 signature 完全走査（2種、8,700+725）。
- `outputs/perset_q7.txt`: q=7 signature 完全走査（3種、107,800+64,680+2,695）。
- `outputs/spectrum_fit_global.txt`: q=2..9 の global 厳密適合表（出版 hist を使用）。
- `outputs/perk_q5_q7.txt`: k 別インスタンス総数の再列挙実測。
- `outputs/sha256_w42.txt`: sha256。

## 再現手順

- keys0/board 再生成: `node w39gf.js <q> board board.txt`、
  `node w39gf.js <q> family famdir` → `sort -u famdir/keys0.txt`（w39 kit 出版コード）。
- 署名走査: `node persetall.js <q> keys0_unique.txt board.txt`。

## 開示

- repo 全体を sandbox に clone していないため check.py / build.py は未実行
  （K1499–K1502 と同じ開示。生成領域は未編集）。
- 2026-12-01 の sandbox リセットで前半の作業treeが消滅したため、q=5/q=7 の
  keys0 は本 kit で再列挙したもの（X は出版値と一致で同一性確認）。
  q=8/q=9 の per-set 走査は再実行せず、出版済み global hist との厳密適合で検証。
- 11×11標準空盤・19 roots・二石root {60,27}・第三手 {100,108}・全closure class は
  全時点UNKNOWN・verdict不消費。
