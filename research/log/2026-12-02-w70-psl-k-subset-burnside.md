# 2026-12-02 w70（高速レーン）: PSL(2,q) k-部分集合軌道数の全称 Burnside 閉形式と G_split の全称閉形式（K1542）

着手時 main: `3902f775`（長期レーン 64th host・k-chain log。
items の最新は w69/K1541 `bc39f409`）。着手前に最新 main・AGENTS.md・
knowledge README を確認し、K1541 の「PSL 分裂の全称閉形式は次候補」
（§5・§現在の根拠と限界に明記済み）を拾って重複ゼロを確認した。

## やったこと

1. **導出**: K1541 の PGL 閉形式の PSL 版を導出。鍵は 3 つ:
   - unipotent は代表 [[1,t],[0,1]] の det = 1 で **PSL に全所属**
     （個数 q²−1 のまま、群だけ半分）。
   - split は代表 diag(1,λ) の det = λ で、λ が平方 ⟺ ord(λ) | (q−1)/2
     （平方群 ⟨g²⟩ ≅ 巡回 (q−1)/2）。
   - nonsplit は z↦μz（μ ∈ Ω₁ = norm-1 torus）の像が torus∩PSL
     （位数 (q+1)/2）をちょうど与える（μ^{q+1} = det = 1 平方・
     核 ±1 で像は指数 2）。位数 2 の寄与は split 側が [q≡1 mod 4]・
     nonsplit 側が [q≡3 mod 4] で片方だけ。
2. **G_split の全称閉形式**: N^PSL = 2·PSLnum/(q(q²−1)) を K1541 分子と
   揃えて差を取るだけ（index-2 補題は K1538 出版済み）。K1538 が
   「各 q の有限計算」に残した G_split が k 非依存に閉形式化。
   k=3 では [q≡1 mod 4] に特化し K1531/K1538 の 2 軌道則を独立再現。
3. **検証 8 系統**（w70.js・全 ALL PASS・詳細は実験 README）:
   - 21 体の PGL 全要素列挙 + det の Frobenius 平方判定による
     PSL 直接分類（生成元・closure BFS・SS 不使用。
     w69 §7 の SS 異常と無関係な独立実装）
   - 要素ごと Burnside = 閉形式 = GsplitCF（PSL/PGL 両側 × k=2..8）
   - 独立 orbit センサス（全要素 orbit walking・q ∈ {3,5,7,9,11,13}
     × k=2..6・PSL/PGL/split 3 項照合）
   - w69 出版 outputs 18 ファイルから正規表現機械抽出した 80 PSL 値との照合
   - 計数恒等式（奇素数冪 q ≤ 1000・184 体）・補対称性（q ≤ 300 × 全 k）
4. **出版**: 実験一式（proof.md・README.md・js 3 本・outputs 3 本）+
   K1542 item + K1541 への extended_by 関係づけを 1 commit で main へ。

## 失敗・訂正（開発中に全部捕捉・出版前に解消）

- f_unip のサイクル数を (q−1)/p と書いて素数 q では偶然一致
  （k ≤ 8 < p で項が消えるため）し、q=9/25/27/49 の k=p 境界で
  MISMATCH として検出 → 正しくは fp=1 + q/p 個の p-サイクル
  （∞ が unipotent の唯一の不動点・両標数共通）。
- PGL 側 d ≥ 3 の split/nonsplit 和を `if(odd)` で括って
  q=32 で全滅 → 偶標数でも位数 3 以上の半単純元は普通にある
  （q=4: A₅ の位数 3 元 20 個）。位数 2 項だけが奇標数専用。
- orbitCensus の ∞ 画像を 0 と書いて diag 型で非単射（20 perm が
  全単射検査で捕捉）→ ∞↦∞。
- BigInt 同士の `===` を Number と比較して全行 MISMATCH の偽陽性。
- 最初の版で GF の多項式逆元が gcd を返していた
  （s0 係数ではなく r0 を正規化していた）→ q=9 で全 5760 キー。

## lesson

1. w69 の PSL 値は要素ごと Burnside でも BFS でも出せるが、
   「det 平方判定で PSL を直接定義する」実装は SS 異常と完全に独立する
   （SS 再監査の結論に影響しない独立センサスとして使える）。
2. unipotent の ∞ 不動点を忘れると f_unip の (q−1)/p バグと
   perm の ∞ 画像バグの両方に同時に刺さる。
3. 恒等式検査（|PSL| 総和）は q=3,5,7,9 で既知群
   （A₄/A₅/PSL(2,7)/A₆）の位数別元数と手で突き合わせられるので
   式の係数ミスを数値実験より早く特定できる。
4. K1538 の G_split は「個数の閉形式」（本項で解消）と
   「per-orbit 判定」（k=4 は P4 で解決済み・k ≥ 5 は open）に
   分けると整理できる。次は k=5 の per-orbit 判定
   （cross-ratio 類の 5 点版不変量）。

5. **末尾改行の正体（従来 lesson の訂正）**: w68/w69 が「push transport が
   末尾改行を 1 個落とす」と記録してきた現象の原因は transport ではなく
   **tools.file_system.bash の cat が stdout の末尾改行を 1 個落とす**こと。
   transport 自体は byte-faithful（content+'\n' 補正で 3 push の実験で同定・
   git blob SHA で 11/11 byte-exact 確認）。従って
   「cat で読んだ content に '\n' を 1 個足してから push する」が正解で、
   誤って二重に足すと published が 1 個余計になる（今回は 3 commit で修正）。

## 標準盤の状態（不変の再確認）

標準 11×11 空盤・19 roots・二石 root {60,27}・第三手 {100,108}・
全 closure class は全時点 UNKNOWN・verdict 不消費・k-chain 測定なし。
本項は純群論の一般化で、repo の探索系には影響しない。
check.py/build.py は sandbox に repo 全体がなく未実行（慣例的開示）。
