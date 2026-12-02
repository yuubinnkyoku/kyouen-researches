# 2026-12-02 w72 高速レーン — k=5 安定化群の全称分類 + w71 延長脚の完遂（途中経過を含む）

着手時 main `2c6074a6`（HEAD は K1528 追記・n11 長期レーンとは無関係）。
前回 w71/K1543 が残した (a) 未実施延長脚 q ∈ {25..49}、(b) 「k-subset に現れる
安定化群型の完全な発生分類は残る」の 2 点のうち、(b) を k=5 で全称解決し、
(a) の q ∈ {25,27,29,31} を実行済み（37/41/49 は計算実行中・完了後に追記。

## 判断と経緯

1. **候補選定**: K1543 の open 残りのうち「安定化群型の発生分類」を
   k = 5 に絞って解決する方針。まず w71.js を改変なしに取得し
   q=13 較正（ALL OK・既知の K1538/K1543 観測と一致）後に legs を起動。
2. **補題2′（odd k の要素目録）を導出**: S を固定する偶数位数元は
   split semisimple で位数 2（2+2+1）か 4（4+1）のみ、unipotent は
   char 5 の 5+0 型のみ。nonsplit 偶数位数と位数 ≥ 6 はパターン計算で不可。
3. **型の除外を証明で閉じた**: faithful action（補題1）+ Borel の Sylow-2 が
   巡回（補題3）で V₄/D₄/A₄/S₄/A₅ を、位数 6 元の不可で S₅/C₆/D₆ を、
   normalizer lifting（反転対合・鏡映・アフィン反射の明示）で C3→S3・
   C5→D5 の単独出現を除外。結果は 6 型 {T1, C2, C4, S3, D5, F20}。
4. **classify.js を作成**: w71.js 出力の orbit 行（orders/fp プロファイル）から
   型を機械推定し、(A) 6 型リスト内 (B) 定理B 分裂予測 vs 観測
   (C) 発生必要条件 (D) fp 集計整合（偶数位数元数 ≤ fp2 数、
   fp0 数 ≤ 奇数位数元数、C2/V4 型は fp={2:#inv} 厳密）を照合。
   初回実装の自前バグ 3 件を出版前に解消:
   - leg ファイル名の `w71_leg_25.txt` から q を `f.match(/(\d+)/)` で
     取ると 71（prefix の w71）を拾う（legQ 修正）。
   - fp 集計に恒等元（fp = q+1）が混入しているのに fp={2:..} 厳密照合に
     使っていた（恒等を除外して再照合）。
   - C5 フレーバー判定の優先順序: fp1（unipotent）を先に見ないと
     F20 の char5 例を C5split と誤判別（fp1→fp0→fp2 の順に修正）。
5. **観測との整合**（q=5..31・61 軌道）: FAIL 0。D5 の split/nonsplit 両
   フレーバー、char5 F20（fp1）、q=25 の全 8 軌道分裂（f 偶 subfield 補題と
   整合）、q≡5 mod 8 での非分裂軌道が C4 型のみ、q≡3 mod 4 では
   自明・奇数位数型のみ分裂、など定理どおり。
6. **新たな全称命題（定理C 一部）**: S3 型は 3|q−1 でちょうど 1 軌道、
   D5 型は split/nonsplit 各 1 軌道（torus normalizer の推移性で証明）。
   char5 の unipotent pentad は x↦ax+c（a∈F₅^×）で常に F20 型に
   拡大するので D5 単独は char5 では出ない（q=25 の census と整合）。
7. **失敗・環境**: q=37 を前景実行したら 300s cap で sandbox reset され
   workspace（/home/user/w71）を喪失。current-chat 以下に再構築し、
   legs を setsid nohup の background runner に移して以降は損失ゼロ。
   なお w71.js の emit が書く w71_scratch.txt は本環境では書かれない
   （stdout のみ利用）。

## 追記（同セッション後半）: 定理E で C2 軌道数も閉形式解決

- q=25 で C4 型が出ない疑問（4 | 24 なのに census に stab-4 軌道なし）
  から始まって、対合入射数 I = q(q+1)(q−1)(q−3)/8 の型別差引きで
  C2 軌道数の閉形式を導出。q = 5..31 全 12 体で census と完全一致。
  途中で見つけた計数の落とし穴: split 位数 4 元は centralizer = torus
  （位数 q−1）で #位数4元 = |PGL|/(q−1)、対合は centralizer が
  dihedral 2(q−1) に拡大して #対合 = q(q+1)/2。また torus の個数
  |PGL|/|N(T)| = q(q+1)/2 と混同して一時 2 倍に勘違いした（q=25 で
  650 vs 325）が入射数検算で捕捉・訂正。
- char 5 では F_q^× の一意位数 4 部分群が素体 F₅^× と一致するため、
  位数 4 元の 4+1 型 5 集合がすべて素体 pentad（F20 型）に飲み込まれ
  C4 軌道が消える、という subfield 構造を同定。C4 = [4|q−1][char≠5]。
- classify.js に check (F)（定理E の型別軌道数予測 vs 観測）を追加し
  FAIL 0。q=37 leg は当初 CPU 1900s 超で前景実行の 300s cap reset に
  より一度全損、background runner で再開（37/41/49 は次回継続）。

## main 反映

- `research/experiments/w72-k5-stabilizer-classification-20261202/`
  （README.md・proof.md・classify.js・outputs/w71_leg_*.txt）
- `research/knowledge/items/K1545-k5-stabilizer-classification.md`
- K1543 は同時刻の並走と衝突する恐れがあるため直接編集せず、
  K1545 から relations で extends 参照。

## 次候補

- C2 型軌道数の全称閉形式（q=17:3, 23:5, 25:4, 27:6, 29:5, 31:5 の
  観測系列。対合作用の固定構造からの Burnside 系計数が本命）。
- F20 の q=5^f（f≥3）での軌道数、および Dickson 部分群分類による
  char≠5 の F20 不存在（q=41 leg が判定実験）。
- k=6（偶数集合）への拡張: nonsplit 対合 2+2+2・位数 6 元 6+0・
  unipotent 1+3a が可能になり、除外構造がどう変わるか。
- 11×11 への接続: この型分類は p0 避け直線上の点族（K1538 定理 R 系）の
  PSL 軌道の非自明安定化群構造の説明に直結する（どの k=5 族が
  対称配置を持つか）。ただし 11×11 自体には触れていない。

標準 11×11 空盤・19 roots・二石 root {60,27}・第三手 {100,108}・全 closure
class は全時点 UNKNOWN・verdict 不消費。check.py/build.py は sandbox に
repo 全体が無く未実行（慣例的開示）。
