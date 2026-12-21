# K1485 — 単項 hyperoval センサス member の完全 o-equivalence 帰属

## 1. 主張

q ∈ {32, 64, 128, 256, 512, 1024} (q = 2^h) の各 q について、
K1481–K1484 の EXHAUSTIVE センサスで得た「単項 hyperoval を与える指数 d の集合」は、
既知構成 seed

- translation x^{2^i} (gcd(i, h) = 1)
- Segre x^6 (h 奇)
- Glynn x^{σ+γ}, x^{3σ+4} (h 奇, σ² ≡ γ⁴ ≡ 2 mod q−1)
- CN3 x^{q−2} (regular と同値)

に Theorem 2.13 の六変換

  n ↦ n, 1/n, 1−n, 1/(1−n), n/(n−1), (n−1)/n   (mod q−1)

を適用して得られる閉包と**精確一致**する (両方向 missing = [] extra = [])。

系 (erratum): K1481–K1484 で「古典族を超える (beyond-classical)」と
記述した追加指数は、すべて既知構成 (主として translation 2^3 軌道) の
正規化同値表現であり、新しい hyperoval の類型は**存在しない**。
これは Glynn (1982) の Theorem 2.14 (h ≤ 28 では既知構成のみ) と
完全整合する。

## 2. 出典と依存

- 六変換が projective equivalence を与えること: Theorem 2.13
  (Brown 講義ノート https://cage.ugent.be/~fdc/intensivecourse2/brown_2.pdf
  §2.3.1 が引用する既知定理。一次資料は Glynn の分類関係論文)。
  **本 kit はこの定理を証明せず、外部依存として引用する。**
  従って「member = 既知構成と projectively equivalent」は外部定理依存の
  帰属であり、「census = 六変換閉包 (mod q−1 の指数集合としての精確一致)」
  は本 kit の純計算事実として区別する。
- Theorem 2.14 (h ≤ 28 既知構成のみ): 同ノート。本結果はその
  h = 5..10 における計算的確認 (独立した一次資料確認ではない)。

## 3. 軌道分割 (計算事実・probe 出力)

- q=32 (h=5, 3 軌道): T2^1{2,16,30} T2^2{4,8,10,22,24,28} Segre{6,26}
  — Glynn(24) の軌道は T2^2 と合流 (x^{24} は x^4 と o-equivalent)。
  K1481 観察 2 の「{10,28},{22,24} = Glynn と逆元」は同一集合の別表現。
- q=64 (h=6, 1 軌道): T2^1{2,32,62} — 3 member すべて同値 (regular)。
- q=128 (h=7, 5 軌道): T2^1 T2^2 T2^3 Segre Glynn(20){20,108}。
  K1481 の追加 5 対 {18,120},{42,124},{76,122},{86,96},{110,112} は
  すべて T2^2/T2^3 軌道の要素。
- q=256 (h=8, 2 軌道): T2^1{2,128,254} T2^3{8,32,74,182,224,248}。
  K1482 の beyond-classical {74,224},{182,248} は T2^3 軌道の要素。
- q=512 (h=9, 5 軌道): T2^1 T2^2 T2^4 Segre Glynn(160){46,100,160,352,412,466}。
  K1483 の beyond-classical 7 対もすべて translation/Segre/Glynn 軌道の要素。
- q=1024 (h=10, 2 軌道): T2^1{2,512,1022} T2^3{8,128,146,878,896,1016}。
  K1484 の beyond-classical {146,1016},{878,896} は T2^3 軌道の要素。

偶数 h では translation 軌道のみ (Segre/Glynn は h 奇限定) で、
「追加対個数は偶数 h で 2 対」の観察 (K1483/K1484) は
translation 2^3 軌道が偶数 h で常に 6 要素中出现することの
構造的帰結として説明される。

## 4. 検証

- probe (6 checks): 各 q で census == 閉包 (missing=[] extra=[]) と
  軌道分割を出力。拡張 Euclid 逆元。2 走 byte 同一。
- verify (12 checks, 独立実装): brute-force 逆元 (x ∈ 1..m−1 全走査)
  で (i) census 全 member が seed×六変換のいずれかに直接一致、
  (ii) 閉包 ⊆ census。ALL_OK errors=0。

## 5. 意義

- K1481–K1484 の残務 (a) o-equivalence 判定と (d) Glynn (1982) 一次資料
  確認のうち、判定そのものを計算的に完結 (一次資料確認は Theorem 2.14
  の文言照合まで。文献原文の取得は別レーン)。
- 残務 (b)「beyond-classical の文献同定」は本結果で閉じた: 同値表現。
- 次候補: q=2048 (h=11) センサス (M 表 16MiB 問題の回避策が必要)、
  h ≥ 12 偶数の translation 軌道構造の一般命題化
  (h の素因数分解から軌道数・member 数を予測する closed form)。

## 6. 開発バグの開示

- probe の初版で orbit6 の (n−1)/n を誤って inv(n−1)·inv(n) と実装し、
  q=512 で spurious extras {5,13,27,...} と一時的な missing {86} を
  出した。正しくは (n−1)·inv(n) であり、修正で全 q 一致。
  成果物 (probe_k1485.ts / 出力) は修正済み版のみ保存。
