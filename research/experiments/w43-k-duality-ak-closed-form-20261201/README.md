# w43: pencil族の k-双対性定理（root-swap complement duality）と a_k・X(q) の閉式

2026-12-01。高速レーン w43。K1503 の次課題「a_k の閉式」を解決。

## 主張（w43-PROOF.md が全称証明）

1. **定理A（root-swap complement duality）**: 任意の pencilインスタンス (r, x0, S) に対し
   B(x0, r, F_q∖S) = B(r, x0, S)。双対 T-line は m_a = T_a^⊥（a ∈ S^c）。
   (r,x0,S) ↦ (x0,r,F_q∖S) は生成タプル上の対合。
2. **系A1**: すべての distinct 族集合は param k と q−k の両方の生成タプルを持つ
   → a_k = a_{q−k}（同一集合）。K1503 の「a_k 和」はクラス計数 b_{k,q−k} の解釈。
3. **定理B**: 生成タプルの重複度はクラス {1,q−1} で各 param q+1、
   {k,q−k}（2≤k≤q−2）で各 1、{q/2} で 2（q ≥ 3）。
4. **定理C（閉式・q≥3）**:
   - with0_k = (q²+q)·C(q,k)·(q²+q−1)
   - b_{1,q−1} = q²(q²+q−1)、b_{k,q−k} = (q²+q)(q²+q−1)C(q,k)（2≤k<q−k）、
     b_{q/2} = (q²+q)(q²+q−1)C(q,q/2)/2（q 偶数）
   - **X(q) = (q²+q)(q²+q−1)(2^{q−1}−1−q+q/(q+1))**（K1499 の X の新規閉式）
5. **§5**: n_i のクラス細分 n_i^{(c)} とクラス別恒等式 Σ|O_i|n_i^{(c)} = b_c·C(K−1,2)
   （K1503 接続節の a_k↔n_i 写像の実現）。

## 検証サマリ

- 定理A: q=2..8 全 14,067,540 インスタンスで双対を独立構成し bit 比較、不一致 0。
- 定理B: q=2..8 全 0含有 distinct 集合で生成タプル数分布がクラスごとに定数
  （q+1 / 1 / 2）で完全一致。
- 定理C: with0_k・b・X とも q=2..8 列挙値と全一致、q=9 は出版値
  （X=1,977,669、クラス値 7209/288360/672840/1009260）と全一致。
- §5: q=5（9軌道）・q=7（11軌道）で n_i 再構成が出版値完全一致、
  クラス別恒等式 EXACT、軌道表は w39 出版と一致。
- q=2 は退化（X=2、0含有重複度30/集合）として定理B/C の対象外で開示。

## ファイル

- `w43-PROOF.md`: 完全証明（定理A/B/C、系A1、§5 軌道分解、§6 検証、§7 限界・開示）。
- `w39gf.js`: w39 出版コードの再転写 + 拡張モード（`family` が `keys0k.txt` に
  "k hex" を追加出力、`dualcheck`（定理A の全インスタンス検証）、`familydbg`（小 q 用
  生成タプルダンプ））。中核（board/orbits/family/constcheck）は出版値と全件一致で同一性確認。
- `ak.js`: keys0k から unique 集合ごとの k-集合・multiK 統計（系A1 の計測）。
- `genstats.js`: クラス別生成タプル数分布（定理B の計測）。
- `ncls.js`: クラス別 n_i^{(c)} と恒等式検証（§5。出版 n_i 表を内蔵照合）。
- `closedform.js`: 定理C の閉式 vs 列挙/出版値の全件チェック。
- `outputs/ak_multik.txt`: 系A1 計測（q=2..8）。
- `outputs/genstats.txt`: 定理B 計測（q=3..8）。
- `outputs/dualcheck_all.txt`: 定理A 全インスタンス検証（q=2..8、14,067,540 件・不一致 0）。
- `outputs/ncls_q5.txt`, `outputs/ncls_q7.txt`: §5 クラス細分表・恒等式。
- `outputs/closedform_check.txt`: 定理C チェック全出力。
- `outputs/orbits_q5.txt`, `outputs/orbits_q7.txt`: 軌道表（w39 出版と一致確認用）。
- `outputs/sha256_w43.txt`: sha256。

## 再現手順

```sh
# 列挙 (per q): node w39gf.js <q> family fam_q<Q>  (SKIPALL=1 で keys_all を省略可)
# keys0k.txt は "k hex" 行（本拡張）。unique 化は ak.js が行う。
node ak.js <q> fam_q<q>/keys0k.txt
node genstats.js <q> fam_q<q>/keys0k.txt
node w39gf.js <q> dualcheck
node w39gf.js <q> orbits > orbits_q<q>.txt
node ncls.js <q> fam_q<q>/keys0k.txt orbits_q<q>.txt
node closedform.js   # fam_q2..fam_q8 の keys0k.txt が必要
```

q=7 family 約 3 分、q=8 family 約 5 分、q=8 dualcheck 約 8 分（単ホスト）。

## 開示

- repo 全体を sandbox に clone していないため check.py / build.py は未実行
  （K1474–K1503 と同じ開示。生成領域は未編集）。
- w39gf.js は出版ソースからの再転写のため、転写バグを出版値
  （インスタンス総数・perK・X・軌道 reps/sizes・n_i・blocking 全件）との全件一致で検出
  （検出済みの初期バグは修正済み。同梱版は全出版値再現）。
- 11×11標準空盤・19 roots・二石root {60,27}・第三手 {100,108}・全closure class は
  全時点UNKNOWN・verdict不消費。
