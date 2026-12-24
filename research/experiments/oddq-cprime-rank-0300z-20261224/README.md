# oddq-cprime-rank-0300z-20261224

高速レーン 0300z(2026-12-24)セッション: C'(z-kill) の残り
2ケース(偶数サイズ S、odd-full)の正確な線形帰着と、一様ランク
証明書による q ≤ 37 の完全閉包。

## 何をしたか

1. **Theorem ER(全称)**: 偶数サイズ |S| の行方程式系が、
   mod-4 接線ロックの下、±1 係数線形系 E_S z = 0(自由符号は
   ペアごとに 1 個)に**正確に同値**(必要十分)であることを導出。
   K3114 の mod-4 影(GF(2) 含意)の強化: 影は E_S の mod-2 像。
2. **一様ランク証明書(有限 q ≤ 37)**: E_S はフル行列
   E(h×h)の列部分行列なので、det(E) ≠ 0 なら全偶数 S が
   rank(E_S) = |S| で一括 kill。det(E) を厳密計算で
   q ∈ {3,...,37} 全て非ゼロ(Gram G = E^T E も全 q で正定値)。
   K3114 の例外 6 個(q=11,17)を例外なく吸収し、q=37 に拡大。
3. **Theorem OF(全称)**: odd-full(h 奇数 = q ≡ 1 mod 4 の全ペア)
   は負の mod-4 ロック(z_a z_b = −u_P)の下で接線和が厳密に
   消え、対角 0 の ±1 行列 F へ正確に同値。det(F) ≠ 0 を
   q ∈ {5,13,17,29,37} で厳密計算(全て非ゼロ)。
   **K3114 ノート §5.3「Theorem OK で閉じ済み」は誤帰属**
   (OK の仮定は S ≠ 全ペア)であり、本ノートがこの穴を埋める。
4. **Lemma HB(半ビット閉形式、全称証明)**:
   halfbit(x) = (N_{E/K}(x)/g2^c)^{(q−1)/2}。証明: g2 は K* の
   生成元なので N/g2^c = g2^{λ−c}·(GF(q)* 平方) と分解し、
   χ_q(g2^{q+1}) = g2^{(q²−1)/2} = −1 が弁別を与える。
   V0-V3b 検証 q ≤ 37 ALL PASS。u_P は Vieta により根を解かず
   計算可(固定点二次 Cr²−2Ar−B、C=0 の有限根は −B/(2A)。
   実ノルム積との差は GF(q) 平方で無害)。
5. **マイルストーン**: K3108(奇数・真の S、全称)+ 本キット
   (偶数・q≤37、odd-full・q≤37)により **C'(z-kill) は全 S・
   全 q ≤ 37 で証明済み**。全称証明は 2 つの行列式非消滅
   (U1: det(E_q) ≠ 0 ∀q、U2: det(F_q) ≠ 0 ∀q≡1 mod 4)に正確帰着。

## 構成

- `notes/cprime-rank-proof.md`: 定理・証明・検証設計の全文
- `scripts/cprime_data.py`: 模型データ抽出(pairs, rows, sec, u)
- `scripts/cprime_reduce.py`: R1(ER 同値性の全列挙検証)・
  R2(全 S のランク列挙)
- `scripts/cprime_gram.py`: GA1(G 構造)・GA2(正定値性、厳密
  コレスキー)・GA3(det E 厳密)・GA4(固有値、numpy あれば)
- `scripts/cprime_full.py`: OF1a/OF1b(OF 同値性の全列挙検証)・
  OF2(det F 厳密)・OF3(元系・F 系の全数探索)
- `scripts/cprime_e4.py`: V0-V3b(半ビット閉形式・Vieta 検証)
- `outputs/`: 上記の実行結果(JSON)
- `MANIFEST-sha256`: 全ファイルの SHA-256

依存スクリプト(oddq_norm_model.py・oddq_norm_model_fast.py・
oddq_census_q19.py)は 2210z/2350z/0100z キットと byte-identical
(repo の scripts/ から取得、sha256 は各キット MANIFEST 参照)。

## 再現

`notes/cprime-rank-proof.md` §6 の手順(約 15 分、q=37 の幾何構築
が支配的)。

## ステータス

- Theorem ER/OF(帰着): proved(全称、導出は整数論証のみ)
- det(E) ≠ 0 / det(F) ≠ 0: computed(q ≤ 37、厳密有理数計算)
- C'(z-kill) 全体: q ≤ 37 で証明済み(上記の合成)、全称は U1+U2 が開
